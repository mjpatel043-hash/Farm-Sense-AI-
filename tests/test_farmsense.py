"""
Automated test suite for FarmSense AI.
Covers i18n parity, Rice & crop custom solutions, safety guardrails,
real ViT inference & scope checks, voice sanitization, continuous Gemini prompt handling,
no-extra-key-prompt compliance, and Streamlit AppTest in Dark & Light modes.
"""

import os
import sys
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch
from PIL import Image, ImageDraw, ImageOps

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
os.environ.setdefault("HF_HOME", str(ROOT / ".cache" / "huggingface"))
os.environ.setdefault("HF_HUB_DISABLE_SYMLINKS_WARNING", "1")

import crop_knowledge  # noqa: E402
import gemini_service  # noqa: E402
import i18n  # noqa: E402
import leaf_classifier  # noqa: E402
import ui_styles  # noqa: E402
import voice_assistant  # noqa: E402


class TestFarmSenseCore(unittest.TestCase):
    def test_i18n_key_parity_and_non_empty(self):
        en_keys = set(i18n.STRINGS["en"].keys())
        hi_keys = set(i18n.STRINGS["hi"].keys())
        self.assertEqual(en_keys, hi_keys)
        for lang in ("en", "hi"):
            for k, v in i18n.STRINGS[lang].items():
                self.assertTrue(v.strip(), f"Empty i18n value for {lang}.{k}")

    def test_crop_knowledge_look_alike_hi_present(self):
        for crop, guide in crop_knowledge.CROP_GUIDES.items():
            for issue in guide["common_leaf_issues"]:
                self.assertIn("look_alike_hi", issue, f"Missing look_alike_hi in {crop} -> {issue['name']}")
                self.assertIn("solution_hi", issue, f"Missing solution_hi in {crop} -> {issue['name']}")

    def test_rice_custom_solutions_bilingual(self):
        sol_en = crop_knowledge.get_custom_crop_solution("Rice", "yellow leaves in rice", lang="en")
        sol_hi = crop_knowledge.get_custom_crop_solution("Rice", "धान की पत्ती पीली हो रही है", lang="hi")
        self.assertTrue(len(sol_en["steps"]) >= 2)
        self.assertTrue(len(sol_hi["steps"]) >= 2)

    def test_chemical_dosage_safety_guardrail(self):
        reply_en = crop_knowledge.offline_chat_fallback("What ml per liter pesticide dosage to spray?", "Rice", lang="en")
        reply_hi = crop_knowledge.offline_chat_fallback("कितने ml दवा मिलाकर स्प्रे करें?", "Rice", lang="hi")
        self.assertIn("never prescribes pesticide mixing", reply_en)
        self.assertIn("सटीक मात्रा नहीं बताता", reply_hi)

    def test_real_vit_and_honest_scope_guard(self):
        img = Image.new("RGB", (224, 224), (42, 130, 48))
        ImageDraw.Draw(img).ellipse((45, 45, 175, 175), fill=(70, 165, 65))
        res_rice = leaf_classifier.classify_leaf_image(img, "Rice")
        self.assertTrue(res_rice.success)
        self.assertTrue(res_rice.is_real_prediction)
        self.assertEqual(res_rice.result_kind, "REAL_VIT")

        res_cotton = leaf_classifier.classify_leaf_image(img, "Cotton")
        self.assertFalse(res_cotton.success)
        self.assertFalse(res_cotton.is_real_prediction)
        self.assertEqual(res_cotton.result_kind, "SCOPE_SKIPPED")

    def test_simulated_demo_marked_not_real(self):
        demo = leaf_classifier.create_simulated_demo_result("Cotton", "Suspected Disease")
        self.assertTrue(demo.success)
        self.assertFalse(demo.is_real_prediction)
        self.assertEqual(demo.result_kind, "DEMO_SIMULATED")

    def test_voice_sanitization_preserves_hindi(self):
        cleaned = voice_assistant.clean_text_for_speech("**धान** में `यूरिया` रोकें! [KVK](https://example.com)")
        self.assertIn("धान", cleaned)
        self.assertNotIn("**", cleaned)
        self.assertNotIn("https://", cleaned)

    def test_gemini_prompt_history_no_duplicate_and_sanitizes_errors(self):
        hist = [
            {"role": "user", "content": "Why do rice leaves have spots?"},
            {"role": "assistant", "content": "Could be Brown Spot or Leaf Blast."},
            {"role": "user", "content": "What should I do tomorrow?"},
        ]
        prompt = gemini_service._build_chat_prompt("What should I do tomorrow?", "Rice", hist, "English", "en", None)
        self.assertEqual(prompt.count("What should I do tomorrow?"), 1)
        self.assertIn("Why do rice leaves have spots?", prompt)
        sanitized = gemini_service._sanitize_error("Failed with key SECRET_ABC_123", "SECRET_ABC_123")
        self.assertNotIn("SECRET_ABC_123", sanitized)
        self.assertIn("[REDACTED]", sanitized)

    def test_no_extra_api_key_prompts_and_theme_css_selectors(self):
        app_txt = (ROOT / "app.py").read_text(encoding="utf-8")
        self.assertNotIn("runtime_gemini_key", app_txt)
        self.assertNotIn("sidebar_gemini_key_input", app_txt)
        self.assertNotIn("inline_gemini_key_input", app_txt)
        for theme in ("dark", "light"):
            css = ui_styles._build_theme_css(theme)
            for sel in ('[data-testid="stBottom"]', '[data-testid="stChatInput"]', '[data-testid="stFileUploaderDropzone"]', '[data-testid="stPopoverBody"]', '[data-testid="stAlert"]', '[data-testid="stMetricValue"]'):
                self.assertIn(sel, css, f"Missing {sel} in {theme} CSS")

    def test_streamlit_apptest_pages_light_and_dark(self):
        from streamlit.testing.v1 import AppTest

        at = AppTest.from_file(str(ROOT / "app.py"), default_timeout=60)
        at.run()
        self.assertFalse(at.exception)
        self.assertEqual(len(at.sidebar.radio), 0)
        self.assertEqual(at.session_state["theme"], "light")

        for expected_theme in ("light", "dark"):
            if at.session_state["theme"] != expected_theme:
                toggle = [b for b in at.button if b.key == "top_theme_toggle"][0]
                toggle.click().run()
                self.assertFalse(at.exception)
                self.assertEqual(at.session_state["theme"], expected_theme)

            for label_frag in ("Farmer Dashboard", "Leaf Disease Check", "Crop Assistant & Voice", "Crop Disease Guide", "About & Architecture"):
                btns = [b for b in at.button if label_frag in b.label]
                self.assertTrue(btns, f"Missing top nav button {label_frag} in {expected_theme} theme")
                btns[0].click().run()
                self.assertFalse(at.exception, f"Exception on {label_frag} ({expected_theme}): {at.exception}")

    def test_query_params_persistence_across_refresh(self):
        from streamlit.testing.v1 import AppTest

        at = AppTest.from_file(str(ROOT / "app.py"), default_timeout=60)
        at.query_params["theme"] = "light"
        at.query_params["lang"] = "hi"
        at.query_params["crop"] = "Wheat"
        at.query_params["page"] = "Crop Disease Guide"
        at.run()
        self.assertFalse(at.exception)
        self.assertEqual(at.session_state["theme"], "light")
        self.assertIn("हिन्दी", at.session_state["voice_lang"])
        self.assertEqual(at.session_state["selected_crop"], "Wheat")
        self.assertEqual(at.session_state["active_page"], "Crop Disease Guide")

    def test_exif_transpose_and_transient_retry_recovery(self):
        img = Image.new("RGB", (100, 60), (40, 140, 45))
        exif = img.getexif()
        exif[274] = 6  # Orientation: Rotate 90 CW
        transposed = ImageOps.exif_transpose(img)
        self.assertEqual(transposed.size, (60, 100))

        calls = {"n": 0}

        class _FakeModels:
            def generate_content(self, **kwargs):
                calls["n"] += 1
                if calls["n"] == 1:
                    raise RuntimeError("429 RESOURCE_EXHAUSTED")
                return SimpleNamespace(text="Recovered OK")

        fake_client = SimpleNamespace(models=_FakeModels())
        with patch.object(gemini_service, "_get_client_and_key", return_value=(fake_client, "FAKE_KEY")), \
             patch.object(gemini_service.time, "sleep", return_value=None):
            txt, model_used, err = gemini_service._generate_with_fallback_models("hi")
            self.assertEqual(txt, "Recovered OK")
            self.assertIsNone(err)
            self.assertEqual(calls["n"], 2)


if __name__ == "__main__":
    unittest.main()
