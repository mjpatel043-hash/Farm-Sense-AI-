"""
Server-side Gemini API integration using the official `google-genai` Python SDK.

Reuses existing server-side configuration (`st.secrets`, environment variables, or `.env`)
without prompting the user for extra API keys. Supports continuous multi-turn chat,
streaming responses, multimodal leaf screening, spoken audio Q&A, and safe error handling.
"""

import hashlib
import importlib.util
import os
import time
from typing import Dict, Generator, List, Optional, Tuple
from PIL import Image
import streamlit as st

from config import BASE_DIR, GEMINI_MODEL_CANDIDATES, SAFETY_SYSTEM_RULES
from crop_knowledge import get_explanation_for_label, offline_chat_fallback


def _read_local_env_key() -> Optional[str]:
    env_path = BASE_DIR / ".env"
    if not env_path.exists():
        return None
    try:
        for raw_line in env_path.read_text(encoding="utf-8").splitlines():
            line = raw_line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            k, v = line.split("=", 1)
            if k.strip() == "GEMINI_API_KEY":
                val = v.strip().strip('"').strip("'")
                if val and "YOUR_GOOGLE" not in val:
                    return val
    except Exception:
        return None
    return None


def _get_api_key() -> Optional[str]:
    try:
        key = st.secrets.get("GEMINI_API_KEY", None)
        if key and str(key).strip() and "YOUR_GOOGLE" not in str(key):
            return str(key).strip()
    except Exception:
        pass

    env_key = os.environ.get("GEMINI_API_KEY", "").strip()
    if env_key and "YOUR_GOOGLE" not in env_key:
        return env_key

    return _read_local_env_key()


def _sanitize_error(err: str, api_key: Optional[str]) -> str:
    msg = str(err or "Unknown error")
    if api_key and api_key in msg:
        msg = msg.replace(api_key, "[REDACTED]")
    return msg


@st.cache_resource(show_spinner=False)
def _get_cached_genai_client(key_fingerprint: str):
    """Cache client by non-secret SHA-256 fingerprint; resolves key server-side."""
    from google import genai
    from google.genai import types

    api_key = _get_api_key()
    if not api_key:
        return None
    try:
        opts = types.HttpOptions(
            timeout=15000,
            retry_options=types.HttpRetryOptions(attempts=2),
        )
        return genai.Client(api_key=api_key, http_options=opts)
    except Exception:
        return genai.Client(api_key=api_key)


def _get_client_and_key():
    api_key = _get_api_key()
    if not api_key:
        return None, None
    fp = hashlib.sha256(api_key.encode("utf-8")).hexdigest()[:16]
    return _get_cached_genai_client(fp), api_key


def is_gemini_configured() -> Tuple[bool, str]:
    if importlib.util.find_spec("google.genai") is None:
        return False, "Missing `google-genai` package"

    if _get_api_key():
        return True, "Connected via server-side configuration"
    return False, "Server API key not configured (Offline Solutions Active)"


def _build_fast_config(temperature: float, max_output_tokens: int = 500, use_thinking_zero: bool = True):
    from google.genai import types

    if use_thinking_zero:
        try:
            return types.GenerateContentConfig(
                system_instruction=SAFETY_SYSTEM_RULES,
                temperature=temperature,
                max_output_tokens=max_output_tokens,
                thinking_config=types.ThinkingConfig(thinking_budget=0),
            )
        except Exception:
            pass
    return types.GenerateContentConfig(
        system_instruction=SAFETY_SYSTEM_RULES,
        temperature=temperature,
        max_output_tokens=max_output_tokens,
    )


def _is_transient_error(err_msg: str) -> bool:
    low = err_msg.lower()
    return any(tok in low for tok in ("429", "503", "504", "timeout", "temporarily", "unavailable", "rate"))


def _generate_with_fallback_models(
    contents,
    temperature: float = 0.25,
    max_output_tokens: int = 500,
) -> Tuple[Optional[str], Optional[str], Optional[str]]:
    if importlib.util.find_spec("google.genai") is None:
        return None, None, "The `google-genai` library is not installed."

    client, api_key = _get_client_and_key()
    if not api_key or client is None:
        return None, None, "Gemini API key is not configured on the server."

    cfg_fast = _build_fast_config(temperature=temperature, max_output_tokens=max_output_tokens, use_thinking_zero=True)
    cfg_plain = _build_fast_config(temperature=temperature, max_output_tokens=max_output_tokens, use_thinking_zero=False)
    last_error = "Unknown API error"

    for model_name in GEMINI_MODEL_CANDIDATES:
        for cfg in (cfg_fast, cfg_plain):
            for attempt in range(2):
                try:
                    response = client.models.generate_content(
                        model=model_name,
                        contents=contents,
                        config=cfg,
                    )
                    if response and getattr(response, "text", None):
                        return response.text.strip(), model_name, None
                    break
                except Exception as exc:
                    last_error = _sanitize_error(str(exc), api_key)
                    if attempt == 0 and _is_transient_error(last_error):
                        time.sleep(0.6)
                        continue
                    break
            if not ("thinking" in last_error.lower() or "400" in last_error):
                break

    return None, None, f"Gemini service temporarily unavailable ({last_error})."


def test_gemini_connection() -> Tuple[bool, str]:
    """Verify live Gemini API connectivity using existing server-side key."""
    text, model_used, err = _generate_with_fallback_models(
        "Reply with just two words: Connection Ready.",
        temperature=0.0,
        max_output_tokens=24,
    )
    if text:
        return True, f"Verified live connection ({model_used})"
    return False, err or "Could not verify Gemini connection."


def _format_offline_solution(offline: dict, lang: str = "en") -> str:
    imm_md = "\n".join(f"- {s}" for s in offline.get("immediate_steps", []))
    care_md = "\n".join(f"- {s}" for s in offline.get("safe_care", []))
    if lang == "hi":
        return (
            f"{offline['summary']}\n\n"
            f"**तुरंत करने योग्य समाधान (24–48 घंटे):**\n{imm_md}\n\n"
            f"**सुरक्षित जैविक एवं दीर्घकालिक उपाय:**\n{care_md}"
        )
    return (
        f"{offline['summary']}\n\n"
        f"**Immediate Action Solution (Next 24–48 Hours):**\n{imm_md}\n\n"
        f"**Safe Organic, Nutrient & Prevention Steps:**\n{care_md}"
    )


def explain_leaf_prediction(
    selected_crop: str,
    raw_label: Optional[str],
    confidence: Optional[float],
    image: Optional[Image.Image] = None,
    crop_supported_by_vit: bool = True,
    is_demo: bool = False,
    lang: str = "en",
) -> Dict[str, object]:
    lang_label = "Hindi (Devanagari script, simple farmer-friendly words)" if lang == "hi" else "English"

    if is_demo:
        offline = get_explanation_for_label(raw_label or "", selected_crop, lang=lang)
        prefix = "**[डेमो वॉकथ्रू समाधान — केवल प्रदर्शन के लिए]**" if lang == "hi" else "**[DEMO WALKTHROUGH SOLUTION]**"
        return {
            "text": f"{prefix}\n\n{_format_offline_solution(offline, lang=lang)}",
            "source": "Demo Simulation Guide (Mock)",
            "fallback": True,
            "error": None,
        }

    if crop_supported_by_vit and raw_label:
        conf_pct = f"{confidence * 100:.1f}%" if confidence is not None else "Unknown"
        prompt = (
            f"Crop: {selected_crop} | Predicted class: '{raw_label}' ({conf_pct}).\n"
            f"Respond ONLY in {lang_label} using well-structured Markdown headings and short bullet points:\n"
            "1. **Summary & Leaf Symptoms:** What this looks like on the leaf.\n"
            "2. **Immediate Action Solution:** 2-3 practical steps (water, nitrogen/urea balance, sanitation).\n"
            "3. **Live Field Example:** Give 1 concrete real-world farmer scenario showing how to inspect and apply the step in the field.\n"
            "4. **Safe Organic Care & KVK Check:** Safe IPM/organic steps + KVK reminder (no chemical dosages)."
        )
        text, model_used, err = _generate_with_fallback_models(prompt, temperature=0.25, max_output_tokens=580)
        if text:
            return {"text": text, "source": f"Gemini AI ({model_used})", "fallback": False, "error": None}

        offline = get_explanation_for_label(raw_label, selected_crop, lang=lang)
        return {
            "text": _format_offline_solution(offline, lang=lang),
            "source": "Offline Solution Guide" if lang == "en" else "ऑफलाइन समाधान मार्गदर्शिका",
            "fallback": True,
            "error": err,
        }

    if image is not None:
        rgb_img = image.convert("RGB")
        rgb_img.thumbnail((640, 640))
        prompt = (
            f"Crop: '{selected_crop}'. Respond ONLY in {lang_label} with concise short bullets:\n"
            "1. Visible leaf symptoms.\n"
            f"2. 1-2 possible {selected_crop} look-alike conditions (educational screening only).\n"
            "3. Immediate safe & preventive steps + KVK check (no chemical dosages)."
        )
        text, model_used, err = _generate_with_fallback_models([prompt, rgb_img], temperature=0.2, max_output_tokens=450)
        if text:
            return {
                "text": text,
                "source": f"Gemini Vision Advisory ({model_used})",
                "fallback": False,
                "error": None,
            }
        return {
            "text": offline_chat_fallback(f"{selected_crop} leaf symptoms", selected_crop, lang=lang),
            "source": "Offline Solution Guide" if lang == "en" else "ऑफलाइन समाधान मार्गदर्शिका",
            "fallback": True,
            "error": err,
        }

    return {
        "text": offline_chat_fallback(selected_crop, selected_crop, lang=lang),
        "source": "Offline Solution Guide",
        "fallback": True,
        "error": "No image or API available.",
    }


def _build_chat_prompt(
    user_question: str,
    selected_crop: str,
    chat_history: List[Dict[str, str]],
    language_hint: str,
    lang: str,
    last_scan_summary: Optional[str],
) -> str:
    # Avoid duplicating user_question if the caller already appended it to chat_history
    prior_turns = list(chat_history)
    if prior_turns and prior_turns[-1].get("role") == "user" and prior_turns[-1].get("content") == user_question:
        prior_turns = prior_turns[:-1]
    recent_history = prior_turns[-10:]
    history_text = "\n".join(
        f"{msg['role'].capitalize()}: {msg['content']}" for msg in recent_history
    ) or "None (first turn)"
    target_lang = "Hindi (Devanagari script, simple farmer-friendly language)" if lang == "hi" else language_hint
    scan_block = f"\nRecent Leaf Scan: {last_scan_summary}\n" if last_scan_summary else ""
    return (
        f"Crop: {selected_crop} | Language: {target_lang}{scan_block}\n"
        f"Conversation History:\n{history_text}\n\n"
        f"Current Farmer Question: {user_question}\n\n"
        "Answer continuously based on the conversation history with a clean, well-structured layout:\n"
        "1. **Quick Summary:** 1-2 clear sentences directly answering the question.\n"
        "2. **Immediate Field Actions:** 2-3 short, practical bullet points.\n"
        "3. **Safe Organic / IPM Solution:** 2-3 short safe steps (no chemical dosages).\n"
        "4. **Live Field Example:** 1 concrete real-world farmer example showing how to spot or apply this in the field.\n"
        "5. **Next Step:** End with 1 short helpful follow-up question."
    )


def ask_crop_assistant(
    user_question: str,
    selected_crop: str,
    chat_history: List[Dict[str, str]],
    language_hint: str = "English",
    lang: str = "en",
    last_scan_summary: Optional[str] = None,
) -> Dict[str, object]:
    prompt = _build_chat_prompt(user_question, selected_crop, chat_history, language_hint, lang, last_scan_summary)
    text, model_used, err = _generate_with_fallback_models(prompt, temperature=0.3, max_output_tokens=720)
    if text:
        return {"text": text, "source": f"Gemini AI ({model_used})", "fallback": False, "error": None}

    return {
        "text": offline_chat_fallback(user_question, selected_crop, lang=lang),
        "source": "Offline Crop Assistant" if lang == "en" else "ऑफलाइन कृषि सहायक",
        "fallback": True,
        "error": err,
    }


def stream_crop_assistant(
    user_question: str,
    selected_crop: str,
    chat_history: List[Dict[str, str]],
    language_hint: str = "English",
    lang: str = "en",
    last_scan_summary: Optional[str] = None,
) -> Tuple[Generator[str, None, None], Dict[str, object]]:
    """
    Return (text_chunk_generator, meta_dict) for live Streamlit `st.write_stream`.
    Falls back cleanly to offline solution if server key is unavailable or streaming errors.
    """
    meta: Dict[str, object] = {
        "source": "Offline Crop Assistant" if lang == "en" else "ऑफलाइन कृषि सहायक",
        "fallback": True,
        "error": None,
    }
    if importlib.util.find_spec("google.genai") is None:
        meta["error"] = "The `google-genai` package is not installed."
        offline_txt = offline_chat_fallback(user_question, selected_crop, lang=lang)
        return (x for x in [offline_txt]), meta

    client, api_key = _get_client_and_key()
    if not api_key or client is None:
        meta["error"] = "Server Gemini API key is not configured."
        offline_txt = offline_chat_fallback(user_question, selected_crop, lang=lang)
        return (x for x in [offline_txt]), meta

    prompt = _build_chat_prompt(user_question, selected_crop, chat_history, language_hint, lang, last_scan_summary)
    cfg_fast = _build_fast_config(temperature=0.3, max_output_tokens=720, use_thinking_zero=True)
    cfg_plain = _build_fast_config(temperature=0.3, max_output_tokens=720, use_thinking_zero=False)

    def _gen() -> Generator[str, None, None]:
        last_err = None
        for model_name in GEMINI_MODEL_CANDIDATES:
            for cfg in (cfg_fast, cfg_plain):
                for attempt in range(2):
                    emitted = False
                    try:
                        for chunk in client.models.generate_content_stream(
                            model=model_name,
                            contents=prompt,
                            config=cfg,
                        ):
                            txt = getattr(chunk, "text", None)
                            if txt:
                                emitted = True
                                yield txt
                        if emitted:
                            meta["source"] = f"Gemini AI ({model_name})"
                            meta["fallback"] = False
                            meta["error"] = None
                            return
                        break
                    except Exception as exc:
                        last_err = _sanitize_error(str(exc), api_key)
                        if emitted:
                            return
                        if attempt == 0 and _is_transient_error(last_err):
                            time.sleep(0.6)
                            continue
                        break
                if not ("thinking" in (last_err or "").lower() or "400" in (last_err or "")):
                    break

        meta["error"] = last_err or "Gemini returned an empty stream."
        meta["source"] = "Offline Crop Assistant" if lang == "en" else "ऑफलाइन कृषि सहायक"
        yield offline_chat_fallback(user_question, selected_crop, lang=lang)

    return _gen(), meta


def ask_crop_assistant_with_audio(
    audio_bytes: bytes,
    mime_type: str,
    selected_crop: str,
    language_hint: str = "English",
    lang: str = "en",
    chat_history: Optional[List[Dict[str, str]]] = None,
) -> Dict[str, object]:
    if not _get_api_key():
        return {
            "text": offline_chat_fallback(selected_crop, selected_crop, lang=lang),
            "source": "Offline Crop Assistant" if lang == "en" else "ऑफलाइन कृषि सहायक",
            "fallback": True,
            "error": "Server Gemini API key is not configured.",
        }

    try:
        from google.genai import types

        target_lang = "Hindi (Devanagari script)" if lang == "hi" else language_hint
        prior = (chat_history or [])[-4:]
        hist_txt = "\n".join(f"{m['role'].capitalize()}: {m['content']}" for m in prior)
        audio_part = types.Part.from_bytes(data=audio_bytes, mime_type=mime_type)
        prompt = (
            f"Crop: '{selected_crop}'. Respond ONLY in {target_lang}.\n"
            f"Recent context:\n{hist_txt}\n\n"
            "Briefly write what the farmer asked, then give 4 concise bullet solutions without chemical dosages."
        )
        text, model_used, err = _generate_with_fallback_models([prompt, audio_part], temperature=0.25, max_output_tokens=480)
        if text:
            return {"text": text, "source": f"Gemini Voice AI ({model_used})", "fallback": False, "error": None}
        return {
            "text": offline_chat_fallback(selected_crop, selected_crop, lang=lang),
            "source": "Offline Crop Assistant" if lang == "en" else "ऑफलाइन कृषि सहायक",
            "fallback": True,
            "error": err,
        }
    except Exception as exc:
        return {
            "text": offline_chat_fallback(selected_crop, selected_crop, lang=lang),
            "source": "Offline Crop Assistant" if lang == "en" else "ऑफलाइन कृषि सहायक",
            "fallback": True,
            "error": _sanitize_error(str(exc), _get_api_key()),
        }
