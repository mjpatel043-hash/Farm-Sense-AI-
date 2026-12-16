"""
FarmSense AI - Main Streamlit Application
Refactored bilingual (English & Hindi), Light/Dark themed interface with cached diagnostics,
MD5-keyed bounded audio cache, native containers, and decluttered Crop Disease Guide.
"""

from datetime import datetime
import hashlib
import html
from PIL import Image, ImageOps
import streamlit as st

from config import (
    APP_TITLE,
    APP_VERSION,
    CONFIDENCE_WARNING_THRESHOLD,
    HF_LEAF_MODEL_ID,
    LOCAL_VIT_SUPPORTED_CROPS,
    MEDICAL_AGRI_DISCLAIMER,
    SUPPORTED_CROPS,
)
from crop_knowledge import (
    CROP_GUIDES,
    CUSTOM_RICE_SYMPTOMS,
    format_label_for_display,
    get_custom_crop_solution,
    search_crop_diseases,
)
from gemini_service import (
    ask_crop_assistant_with_audio,
    explain_leaf_prediction,
    is_gemini_configured,
    stream_crop_assistant,
    test_gemini_connection,
)
from i18n import t
from leaf_classifier import (
    check_custom_keras_availability,
    check_local_model_availability,
    classify_leaf_image,
    create_simulated_demo_result,
)
from ui_styles import (
    inject_theme,
    render_action_header_tile,
    render_architecture_pipeline,
    render_disclaimer_box,
    render_hero_banner,
    render_kpi_card,
    render_probability_bars,
    render_result_verification_banner,
    render_svg_confidence_gauge,
    render_top_brand_bar,
)
from voice_assistant import (
    check_offline_tts_availability,
    render_browser_tts_button,
    synthesize_speech_audio,
)

st.set_page_config(
    page_title=f"{APP_TITLE} | Bilingual Crop Intelligence",
    page_icon="🌿",
    layout="wide",
    initial_sidebar_state="collapsed",
)

PAGES = [
    ("Farmer Dashboard", "🏡", "nav_dashboard"),
    ("Leaf Disease Check", "🔬", "nav_scanner"),
    ("Crop Assistant & Voice", "🎙️", "nav_assistant"),
    ("Crop Disease Guide", "📖", "nav_guide"),
    ("About & Architecture", "🧭", "nav_about"),
]

DEFAULT_STATE = {
    "active_page": "Farmer Dashboard",
    "selected_crop": "Rice",
    "voice_lang": "English (en-IN)",
    "theme": "light",
    "chat_history": [],
    "last_analysis": None,
    "scan_history": [],
    "feedback_stats": {"helpful": 0, "not_helpful": 0},
    "feedback_given": {},
    "tts_audio_cache": {},
    "custom_solution_result": None,
}
for k, v in DEFAULT_STATE.items():
    if k not in st.session_state:
        st.session_state[k] = v

# Restore persisted preferences from URL query parameters across browser refreshes
_VALID_PAGES = {p[0] for p in PAGES}
if "prefs_initialized" not in st.session_state:
    st.session_state.prefs_initialized = True
    qp = st.query_params
    qp_theme = qp.get("theme")
    if qp_theme in ("dark", "light"):
        st.session_state.theme = qp_theme
    qp_lang = qp.get("lang")
    if qp_lang == "hi":
        st.session_state.voice_lang = "हिन्दी / Hindi (hi-IN)"
    elif qp_lang == "en":
        st.session_state.voice_lang = "English (en-IN)"
    qp_page = qp.get("page")
    if qp_page in _VALID_PAGES:
        st.session_state.active_page = qp_page
    qp_crop = qp.get("crop")
    if qp_crop in SUPPORTED_CROPS:
        st.session_state.selected_crop = qp_crop


def _sync_query_params():
    """Persist theme, language, active page, and crop in URL query params across F5 refresh."""
    st.query_params["theme"] = st.session_state.theme
    st.query_params["lang"] = "hi" if "Hindi" in st.session_state.voice_lang or "हिन्दी" in st.session_state.voice_lang else "en"
    st.query_params["page"] = st.session_state.active_page
    st.query_params["crop"] = st.session_state.selected_crop


def _append_scan_history(entry: dict, max_items: int = 30):
    history = st.session_state.scan_history
    if len(history) >= max_items:
        history.pop(0)
    history.append(entry)


inject_theme(st.session_state.theme)


@st.cache_resource(show_spinner=False)
def get_system_diagnostics():
    """Cache static system readiness checks across reruns (ViT, Keras, TTS)."""
    return {
        "vit": check_local_model_availability(),
        "keras": check_custom_keras_availability(),
        "tts": check_offline_tts_availability(),
    }


def get_lang_short() -> str:
    return "hi" if "Hindi" in st.session_state.voice_lang or "हिन्दी" in st.session_state.voice_lang else "en"


def get_lang_code() -> str:
    return "hi-IN" if get_lang_short() == "hi" else "en-IN"


def get_lang_name() -> str:
    return "Hindi" if get_lang_short() == "hi" else "English"


def _store_tts_cache(cache_key: str, audio_bytes: bytes, mime_fmt: str):
    cache = st.session_state.tts_audio_cache
    if cache_key not in cache and len(cache) >= 10:
        oldest_key = next(iter(cache))
        cache.pop(oldest_key, None)
    cache[cache_key] = (audio_bytes, mime_fmt)


def render_voice_output_controls(text: str, key_prefix: str, compact: bool = False):
    """Render Neural Audio (bounded MD5 cache) + Browser Read-Aloud control."""
    if not text:
        return
    lang_short = get_lang_short()
    lang_code = get_lang_code()
    digest = hashlib.md5(text.encode("utf-8")).hexdigest()
    cache_key = f"{lang_code}_{digest}"

    if compact:
        if st.button(t("tts_btn", lang_short), key=f"tts_btn_{key_prefix}_{lang_code}", use_container_width=True):
            with st.spinner(t("tts_spinner", lang_short)):
                audio_bytes, mime_fmt, err = synthesize_speech_audio(text, lang_code=lang_code)
            if audio_bytes:
                _store_tts_cache(cache_key, audio_bytes, mime_fmt)
            else:
                st.warning(err or "Voice audio unavailable.")
        if cache_key in st.session_state.tts_audio_cache:
            data, fmt = st.session_state.tts_audio_cache[cache_key]
            st.audio(data, format=fmt)
        render_browser_tts_button(
            text, widget_id=f"{key_prefix}_{lang_code}", lang=lang_code, theme=st.session_state.theme
        )
        return

    c_audio, c_browser = st.columns([1.3, 1.15])
    with c_audio:
        if st.button(t("tts_btn", lang_short), key=f"tts_btn_{key_prefix}_{lang_code}", use_container_width=True):
            with st.spinner(t("tts_spinner", lang_short)):
                audio_bytes, mime_fmt, err = synthesize_speech_audio(text, lang_code=lang_code)
            if audio_bytes:
                _store_tts_cache(cache_key, audio_bytes, mime_fmt)
            else:
                st.warning(err or "Voice audio unavailable.")
        if cache_key in st.session_state.tts_audio_cache:
            data, fmt = st.session_state.tts_audio_cache[cache_key]
            st.audio(data, format=fmt)
    with c_browser:
        render_browser_tts_button(
            text, widget_id=f"{key_prefix}_{lang_code}", lang=lang_code, theme=st.session_state.theme
        )


def render_feedback_widget(item_id: str, context_label: str):
    lang_short = get_lang_short()
    st.caption(t("was_helpful", lang_short))
    col1, col2, col3 = st.columns([1, 1.25, 3.5])
    already_voted = st.session_state.feedback_given.get(item_id)

    with col1:
        if st.button(t("helpful_btn", lang_short), key=f"up_{item_id}", disabled=already_voted is not None):
            st.session_state.feedback_stats["helpful"] += 1
            st.session_state.feedback_given[item_id] = "helpful"
            st.rerun()
    with col2:
        if st.button(t("not_helpful_btn", lang_short), key=f"down_{item_id}", disabled=already_voted is not None):
            st.session_state.feedback_stats["not_helpful"] += 1
            st.session_state.feedback_given[item_id] = "not_helpful"
            st.rerun()
    with col3:
        if already_voted == "helpful":
            st.success(t("helpful_thanks", lang_short))
        elif already_voted == "not_helpful":
            st.info(t("not_helpful_thanks", lang_short))


def render_custom_solution_widget(crop: str, widget_ns: str):
    lang_short = get_lang_short()
    is_hi = lang_short == "hi"
    crop_display = CROP_GUIDES[crop]["name_hi"] if is_hi else crop

    render_action_header_tile(
        title=f"🎯 {t('custom_title', lang_short)} ({crop_display})",
        subtitle=t("custom_sub", lang_short),
        icon="💡",
        grad_cls="grad-amber",
    )

    c1, c2 = st.columns([1.2, 1.4])
    with c1:
        if crop == "Rice":
            preset_keys = ["__NONE__"] + list(CUSTOM_RICE_SYMPTOMS.keys())

            def _fmt_preset(key: str) -> str:
                if key == "__NONE__":
                    return t("select_rice_sym_ph", lang_short)
                return CUSTOM_RICE_SYMPTOMS[key]["label_hi"] if is_hi else key
        else:
            preset_keys = ["__NONE__"] + [
                issue["name"] for issue in CROP_GUIDES[crop]["common_leaf_issues"]
            ]
            hi_map = {
                issue["name"]: issue.get("name_hi", issue["name"])
                for issue in CROP_GUIDES[crop]["common_leaf_issues"]
            }

            def _fmt_preset(key: str) -> str:
                if key == "__NONE__":
                    return t("select_sym_ph", lang_short)
                return hi_map.get(key, key) if is_hi else key

        chosen_preset = st.selectbox(
            t("custom_select", lang_short),
            preset_keys,
            format_func=_fmt_preset,
            key=f"preset_{widget_ns}_{crop}",
        )
    with c2:
        custom_txt = st.text_input(
            t("custom_input", lang_short),
            placeholder=t("custom_placeholder", lang_short),
            key=f"custom_txt_{widget_ns}_{crop}",
        )

    if st.button(t("custom_btn", lang_short), key=f"solve_btn_{widget_ns}_{crop}", type="primary", use_container_width=True):
        query = custom_txt.strip() if custom_txt.strip() else (
            chosen_preset if chosen_preset != "__NONE__" else crop
        )
        sol = get_custom_crop_solution(crop, query, lang=lang_short)
        st.session_state.custom_solution_result = {
            "crop": crop,
            "query": query,
            "solution": sol,
        }

    res = st.session_state.custom_solution_result
    if res and res["crop"] == crop:
        sol = get_custom_crop_solution(crop, res["query"], lang=lang_short)
        steps_html = "".join(f"<li style='margin-bottom:6px;'>{html.escape(s)}</li>" for s in sol["steps"])
        st.markdown(
            f"""
<div class="fs-card-solution fs-scroll-reveal">
<div style="display:flex;align-items:center;gap:10px;margin-bottom:8px;">
<span class="fs-icon-badge grad-emerald">✅</span>
<div>
<div style="font-size:0.75rem;font-weight:700;color:var(--fs-accent-text);text-transform:uppercase;">{html.escape(t('custom_res_badge', lang_short))}</div>
<div style="font-family:'Plus Jakarta Sans','Noto Sans Devanagari',sans-serif;font-weight:800;font-size:1.08rem;color:var(--fs-text);">{html.escape(sol['title'])}</div>
</div>
</div>
<ul style="margin:6px 0 0 18px;padding:0;color:var(--fs-text-body);font-size:0.93rem;line-height:1.55;">{steps_html}</ul>
</div>
""",
            unsafe_allow_html=True,
        )
        spoken_sol = f"{sol['title']}. " + " ".join(sol["steps"])
        render_voice_output_controls(spoken_sol, key_prefix=f"custom_sol_{widget_ns}_{crop}")


# Cached static diagnostics + live Gemini configuration check
diag = get_system_diagnostics()
vit_ok, vit_msg = diag["vit"]
keras_ok, keras_msg = diag["keras"]
tts_ok, tts_msg = diag["tts"]
gemini_ok, gemini_msg = is_gemini_configured()

lang_short = get_lang_short()
is_hi = lang_short == "hi"
cur_theme = st.session_state.theme

# Sidebar: collapsed by default, read-only System Diagnostics & Feedback (no duplicate nav or API key prompt)
with st.sidebar:
    st.markdown(f"### ⚙️ {t('sidebar_title', lang_short)}")
    st.caption(t("sidebar_caption", lang_short))
    st.markdown(f"**{t('diag_vit', lang_short)}:** {'🟢' if vit_ok else '🟠'} {vit_msg}")
    st.markdown(f"**{t('diag_keras', lang_short)}:** {'🟢' if keras_ok else '⚪'} {keras_msg}")
    st.markdown(f"**{t('diag_gemini', lang_short)}:** {'🟢' if gemini_ok else '🟡'} {gemini_msg}")
    st.markdown(f"**{t('diag_voice', lang_short)}:** {'🟢' if tts_ok else '🟡'} {tts_msg}")
    st.divider()
    if st.button(t("api_test_btn", lang_short), key="sidebar_test_gemini", use_container_width=True):
        with st.spinner("Checking Gemini service..."):
            ok, msg = test_gemini_connection()
        if ok:
            st.success(msg)
        else:
            st.error(msg)
    st.divider()
    fb = st.session_state.feedback_stats
    st.caption(f"{t('feedback_summary', lang_short)}: 👍 {fb['helpful']}  •  👎 {fb['not_helpful']}")
    st.caption(f"v{APP_VERSION.split()[0]}")

# Top Brand Bar + Compact Utility Toggles
top_l, top_lang, top_theme = st.columns([5.2, 1.0, 1.0], gap="small")
with top_l:
    render_top_brand_bar(
        title=APP_TITLE,
        subtitle=t("app_subtitle", lang_short),
        vit_ok=vit_ok,
        gemini_ok=gemini_ok,
        tts_ok=tts_ok,
        active_crop=CROP_GUIDES[st.session_state.selected_crop]["name_hi"] if is_hi else st.session_state.selected_crop,
        lang=lang_short,
        vit_pill_label=t("vit_active_pill", lang_short),
        vit_unavail_label=t("vit_unavail_pill", lang_short),
        gem_label=t("gem_conn_pill", lang_short),
        offline_label=t("offline_pill", lang_short),
        voice_label=t("voice_pill", lang_short),
        browser_speech_label=t("browser_speech_pill", lang_short),
    )
with top_lang:
    if st.button(t("lang_toggle", lang_short), key="top_lang_toggle", use_container_width=True):
        st.session_state.voice_lang = "English (en-IN)" if is_hi else "हिन्दी / Hindi (hi-IN)"
        _sync_query_params()
        st.rerun()
with top_theme:
    theme_btn_lbl = t("theme_to_light", lang_short) if cur_theme == "dark" else t("theme_to_dark", lang_short)
    if st.button(theme_btn_lbl, key="top_theme_toggle", use_container_width=True):
        st.session_state.theme = "light" if cur_theme == "dark" else "dark"
        _sync_query_params()
        st.rerun()

# Spacious 5-column primary navigation bar
nav_cols = st.columns(len(PAGES), gap="small")
for idx, (page_id, icon, i18n_key) in enumerate(PAGES):
    is_active = st.session_state.active_page == page_id
    with nav_cols[idx]:
        if st.button(
            f"{icon} {t(i18n_key, lang_short)}",
            key=f"top_nav_{idx}",
            type="primary" if is_active else "secondary",
            use_container_width=True,
        ):
            if not is_active:
                st.session_state.active_page = page_id
                _sync_query_params()
                st.rerun()

st.write("")


def render_dashboard():
    render_hero_banner(
        eyebrow=t("hero_eyebrow", lang_short),
        heading=t("hero_heading", lang_short),
        body=t("hero_body", lang_short),
    )

    crop_col, info_col = st.columns([1.2, 2.2], gap="medium")
    with crop_col:
        chosen_dash_crop = st.selectbox(
            f"🌾 {t('crop_label', lang_short)}",
            SUPPORTED_CROPS,
            format_func=lambda c: f"{CROP_GUIDES[c]['emoji']} {CROP_GUIDES[c]['name_hi']} ({c})" if is_hi else f"{CROP_GUIDES[c]['emoji']} {c}",
            index=SUPPORTED_CROPS.index(st.session_state.selected_crop),
            key="dash_crop_sel",
        )
        if chosen_dash_crop != st.session_state.selected_crop:
            st.session_state.selected_crop = chosen_dash_crop
            _sync_query_params()

    crop = st.session_state.selected_crop
    guide = CROP_GUIDES[crop]
    crop_name = guide["name_hi"] if is_hi else crop
    season_txt = guide["season_hi"] if is_hi else guide["season"]
    overview_txt = guide["overview_hi"] if is_hi else guide["overview"]
    scouting_txt = guide["scouting_tip_hi"] if is_hi else guide["scouting_tip"]

    with info_col:
        st.info(f"{guide['emoji']} **{crop_name}** ({season_txt}) — {scouting_txt}")

    history = st.session_state.scan_history
    real_scans = sum(1 for item in history if item["is_real"])
    demo_scans = sum(1 for item in history if item["kind"] == "DEMO_SIMULATED")
    fb_stats = st.session_state.feedback_stats
    total_fb = fb_stats["helpful"] + fb_stats["not_helpful"]
    fb_rate = f"{(fb_stats['helpful'] / total_fb * 100):.0f}%" if total_fb else "—"

    k1, k2, k3, k4 = st.columns(4, gap="medium")
    with k1:
        render_kpi_card(t("kpi_crop", lang_short), f"{guide['emoji']} {crop_name}", season_txt, "🌱", "grad-emerald")
    with k2:
        render_kpi_card(t("kpi_real", lang_short), str(real_scans), t("kpi_real_sub", lang_short), "🔬", "grad-sky")
    with k3:
        render_kpi_card(t("kpi_demo", lang_short), str(demo_scans), t("kpi_demo_sub", lang_short), "🧪", "grad-amber")
    with k4:
        render_kpi_card(t("kpi_rating", lang_short), fb_rate, f"{total_fb} {t('kpi_votes', lang_short)}", "👍", "grad-violet")

    st.write("")
    q1, q2, q3 = st.columns(3, gap="medium")
    with q1:
        render_action_header_tile(t("cta_scan_title", lang_short), t("cta_scan_sub", lang_short), "🔬", "grad-sky")
        if st.button(t("cta_scan_btn", lang_short), use_container_width=True, type="primary"):
            st.session_state.active_page = "Leaf Disease Check"
            _sync_query_params()
            st.rerun()
    with q2:
        render_action_header_tile(t("cta_chat_title", lang_short), t("cta_chat_sub", lang_short), "🎙️", "grad-violet")
        if st.button(t("cta_chat_btn", lang_short), use_container_width=True):
            st.session_state.active_page = "Crop Assistant & Voice"
            _sync_query_params()
            st.rerun()
    with q3:
        render_action_header_tile(t("cta_guide_title", lang_short), t("cta_guide_sub", lang_short), "📖", "grad-amber")
        if st.button(t("cta_guide_btn", lang_short), use_container_width=True):
            st.session_state.active_page = "Crop Disease Guide"
            _sync_query_params()
            st.rerun()

    st.write("")
    with st.expander(t("custom_exp_title", lang_short), expanded=False):
        render_custom_solution_widget(crop, widget_ns="dash")

    st.write("")
    col_left, col_right = st.columns([1.2, 1], gap="large")
    with col_left:
        st.subheader(f"{guide['emoji']} {t('field_intel', lang_short)}: {crop_name}")
        st.markdown(
            f"""
<div class="fs-card fs-card-accent fs-scroll-reveal">
<h4>{html.escape(t('weekly_scout', lang_short))} • {html.escape(season_txt)}</h4>
<p>{html.escape(overview_txt)}<br><br><strong>{html.escape(t('action_tip', lang_short))}</strong> {html.escape(scouting_txt)}</p>
</div>
""",
            unsafe_allow_html=True,
        )

        for issue in guide["common_leaf_issues"]:
            sev = issue.get("severity", "Moderate")
            sev_cls = "fs-sev-high" if "High" in sev else "fs-sev-mod"
            issue_name = issue.get("name_hi", issue["name"]) if is_hi else issue["name"]
            signs = issue.get("visual_signs_hi", issue["visual_signs"]) if is_hi else issue["visual_signs"]
            sol_list = issue.get("solution_hi", issue["preventive_steps"]) if is_hi else issue["preventive_steps"]
            first_sol = sol_list[0] if sol_list else ""
            st.markdown(
                f"""
<div class="fs-disease-card fs-scroll-reveal">
<div style="display:flex;justify-content:space-between;align-items:center;gap:8px;margin-bottom:4px;">
<strong style="font-size:0.98rem;">{html.escape(issue_name)}</strong>
<span class="fs-sev-pill {sev_cls}">{html.escape(sev)}</span>
</div>
<div style="font-size:0.88rem;color:var(--fs-text-body);margin-bottom:5px;"><strong>{html.escape(t('signs_lbl', lang_short))}</strong> {html.escape(signs)}</div>
<div style="font-size:0.85rem;color:var(--fs-accent-text);background:var(--fs-surface-soft);padding:6px 10px;border-radius:8px;"><strong>{html.escape(t('key_sol_lbl', lang_short))}</strong> {html.escape(first_sol)}</div>
</div>
""",
                unsafe_allow_html=True,
            )

        if is_hi:
            briefing_text = (
                f"{crop_name} फसल के लिए मुख्य सलाह। {overview_txt} {scouting_txt} "
                + " ".join(
                    f"{i.get('name_hi', i['name'])}: {(i.get('solution_hi', i['preventive_steps'])[0])}"
                    for i in guide["common_leaf_issues"]
                )
            )
        else:
            briefing_text = (
                f"Crop briefing for {crop}. {overview_txt} {scouting_txt} "
                + " ".join(f"{i['name']}: {i['preventive_steps'][0]}" for i in guide["common_leaf_issues"])
            )
        st.caption(t("listen_briefing", lang_short))
        render_voice_output_controls(briefing_text, key_prefix=f"dash_{crop}")

    with col_right:
        st.subheader(f"🕒 {t('recent_scans', lang_short)}")
        if not history:
            st.markdown(
                f"""
<div class="fs-card fs-scroll-reveal">
<h4>{html.escape(t('no_scans_title', lang_short))}</h4>
<p>{html.escape(t('no_scans_body', lang_short))}</p>
</div>
""",
                unsafe_allow_html=True,
            )
        else:
            for item in reversed(history[-6:]):
                pill = (
                    '<span class="fs-pill fs-pill-green">REAL MODEL</span>' if item["is_real"]
                    else ('<span class="fs-pill fs-pill-amber">DEMO MOCK</span>' if item["kind"] == "DEMO_SIMULATED"
                          else '<span class="fs-pill fs-pill-blue">ADVISORY</span>')
                )
                conf_txt = f"{item['confidence'] * 100:.1f}%" if item["confidence"] is not None else "—"
                st.markdown(
                    f"""
<div class="fs-log-item fs-scroll-reveal">
<div><strong>{html.escape(item['crop'])}</strong> • {html.escape(item['label'])}<br>
<span style="font-size:0.76rem;color:var(--fs-text-muted);">{html.escape(item['time'])} • {html.escape(t('confidence_lbl', lang_short))}: {conf_txt}</span></div>
{pill}
</div>
""",
                    unsafe_allow_html=True,
                )
            if st.button(t("clear_timeline", lang_short)):
                st.session_state.scan_history = []
                st.rerun()

        safety_html = "<br>".join(html.escape(line) for line in t("safety_body", lang_short).splitlines())
        st.markdown(
            f"""
<div class="fs-card fs-card-accent fs-scroll-reveal">
<h4>🛡️ {html.escape(t('safety_title', lang_short))}</h4>
<p>{safety_html}</p>
</div>
""",
            unsafe_allow_html=True,
        )

    render_disclaimer_box(MEDICAL_AGRI_DISCLAIMER, lang=lang_short)


def render_leaf_check():
    st.markdown(f"## 🔬 {t('scanner_heading', lang_short)}")
    render_disclaimer_box(MEDICAL_AGRI_DISCLAIMER, lang=lang_short)

    col_left, col_right = st.columns([1, 1.28], gap="large")

    with col_left:
        with st.container(border=True):
            st.markdown(f"#### {t('step1_input', lang_short)}")
            crop = st.selectbox(
                t("crop_label", lang_short),
                SUPPORTED_CROPS,
                format_func=lambda c: f"{CROP_GUIDES[c]['emoji']} {CROP_GUIDES[c]['name_hi']} ({c})" if is_hi else f"{CROP_GUIDES[c]['emoji']} {c}",
                index=SUPPORTED_CROPS.index(st.session_state.selected_crop),
                key="leaf_crop_select",
            )
            st.session_state.selected_crop = crop

            if crop in LOCAL_VIT_SUPPORTED_CROPS:
                st.success(f"✅ **{t('real_vit_msg', lang_short)}** `{crop}` (`{HF_LEAF_MODEL_ID}`)")
            elif keras_ok:
                st.success(f"✅ **{t('keras_active_msg', lang_short)}** `model/model.h5` -> `{crop}`")
            else:
                st.info(f"ℹ️ {t('scope_notice', lang_short)}")

            input_mode = st.radio(
                t("img_source", lang_short),
                ["Upload Image File", "Live Camera"],
                format_func=lambda m: t("img_upload_opt", lang_short) if m == "Upload Image File" else t("img_cam_opt", lang_short),
                horizontal=True,
            )

            uploaded_file = None
            if input_mode == "Upload Image File":
                uploaded_file = st.file_uploader(t("upload_label", lang_short), type=["jpg", "jpeg", "png"], key="leaf_file_uploader")
            else:
                uploaded_file = st.camera_input(t("cam_label", lang_short), key="leaf_camera_input")
                st.caption(t("cam_help", lang_short))

            uploaded_image = None
            if uploaded_file is not None:
                try:
                    uploaded_file.seek(0)
                    uploaded_image = ImageOps.exif_transpose(Image.open(uploaded_file)).convert("RGB")
                    st.image(
                        uploaded_image,
                        caption=f"{t('preview_lbl', lang_short)} • {uploaded_image.size[0]}×{uploaded_image.size[1]} px",
                        use_container_width=True,
                    )
                except Exception as exc:
                    st.error(f"Image error: {exc}")
                    uploaded_image = None

            analyze_clicked = st.button(
                t("analyze_btn", lang_short),
                type="primary",
                use_container_width=True,
                disabled=(uploaded_image is None),
            )

        with st.expander(t("demo_exp", lang_short)):
            st.caption(t("demo_cap", lang_short))
            demo_scenario = st.radio(
                t("demo_scen", lang_short),
                ["Suspected Disease", "Healthy Sample"],
                format_func=lambda s: t("demo_scen_dis", lang_short) if s == "Suspected Disease" else t("demo_scen_hlth", lang_short),
                horizontal=True,
                key="demo_scenario_radio",
            )
            demo_clicked = st.button(f"{t('demo_run_btn', lang_short)} {crop}", use_container_width=True)

    with col_right:
        st.markdown(f"#### 📋 {t('report_heading', lang_short)}")

        if analyze_clicked and uploaded_image is not None:
            with st.spinner(t("running_inf", lang_short)):
                vit_result = classify_leaf_image(uploaded_image, crop)
                advisory = explain_leaf_prediction(
                    selected_crop=crop,
                    raw_label=vit_result.raw_label if vit_result.success else None,
                    confidence=vit_result.confidence if vit_result.success else None,
                    image=uploaded_image,
                    crop_supported_by_vit=vit_result.crop_supported_by_vit,
                    is_demo=False,
                    lang=lang_short,
                )
                file_name = getattr(uploaded_file, "name", "camera_photo")
                file_size = getattr(uploaded_file, "size", 0)
                st.session_state.last_analysis = {
                    "id": f"real_{crop}_{file_name}_{file_size}_{len(st.session_state.scan_history)}",
                    "crop": crop,
                    "vit_result": vit_result,
                    "advisory": advisory,
                    "raw_label": vit_result.raw_label,
                    "confidence": vit_result.confidence,
                    "crop_supported_by_vit": vit_result.crop_supported_by_vit,
                    "is_demo": False,
                }
                _append_scan_history(
                    {
                        "time": datetime.now().strftime("%H:%M:%S"),
                        "crop": crop,
                        "label": format_label_for_display(vit_result.raw_label, lang=lang_short) if vit_result.raw_label else advisory["source"],
                        "confidence": vit_result.confidence,
                        "is_real": vit_result.is_real_prediction,
                        "kind": vit_result.result_kind,
                    }
                )

        if demo_clicked:
            demo_res = create_simulated_demo_result(crop, scenario=demo_scenario)
            demo_adv = explain_leaf_prediction(
                selected_crop=crop,
                raw_label=demo_res.raw_label,
                confidence=demo_res.confidence,
                crop_supported_by_vit=False,
                is_demo=True,
                lang=lang_short,
            )
            st.session_state.last_analysis = {
                "id": f"demo_{crop}_{demo_scenario}_{len(st.session_state.scan_history)}",
                "crop": crop,
                "vit_result": demo_res,
                "advisory": demo_adv,
                "raw_label": demo_res.raw_label,
                "confidence": demo_res.confidence,
                "crop_supported_by_vit": False,
                "is_demo": True,
            }
            _append_scan_history(
                {
                    "time": datetime.now().strftime("%H:%M:%S"),
                    "crop": crop,
                    "label": format_label_for_display(demo_res.raw_label, lang=lang_short),
                    "confidence": demo_res.confidence,
                    "is_real": False,
                    "kind": "DEMO_SIMULATED",
                }
            )

        analysis = st.session_state.last_analysis
        if analysis is None:
            st.markdown(
                f"""
<div class="fs-card fs-card-accent">
<h4>{html.escape(t('ready_title', lang_short))}</h4>
<p>{html.escape(t('ready_body', lang_short))}</p>
</div>
""",
                unsafe_allow_html=True,
            )
        else:
            vit = analysis["vit_result"]
            adv = analysis["advisory"]
            if adv.get("fallback"):
                adv = explain_leaf_prediction(
                    selected_crop=analysis["crop"],
                    raw_label=analysis.get("raw_label"),
                    confidence=analysis.get("confidence"),
                    crop_supported_by_vit=analysis.get("crop_supported_by_vit", True),
                    is_demo=analysis.get("is_demo", False),
                    lang=lang_short,
                )

            with st.container(border=True):
                render_result_verification_banner(vit.result_kind, adv.get("source", ""), lang=lang_short)

                if vit.success:
                    is_demo_res = vit.result_kind == "DEMO_SIMULATED"
                    readable_label = format_label_for_display(vit.raw_label, lang=lang_short) if vit.is_real_prediction else vit.display_label
                    conf = vit.confidence or 0.0

                    st.markdown(f"### {readable_label}")
                    st.caption(
                        f"{t('engine_lbl', lang_short)}: {vit.model_used}  •  "
                        f"{t('class_key_lbl', lang_short)}: `{vit.raw_label}`"
                    )

                    g_col, b_col = st.columns([1, 1.35], gap="medium")
                    with g_col:
                        render_svg_confidence_gauge(conf, is_demo=is_demo_res, lang=lang_short, theme=cur_theme)
                    with b_col:
                        if vit.top_predictions:
                            st.markdown(f"**{t('top_probs', lang_short)}**")
                            formatted_pairs = [
                                (
                                    format_label_for_display(lbl, lang=lang_short) if vit.is_real_prediction else lbl.replace("_", " "),
                                    score,
                                )
                                for lbl, score in vit.top_predictions
                            ]
                            render_probability_bars(formatted_pairs, is_demo=is_demo_res)

                    if vit.is_real_prediction and (conf < CONFIDENCE_WARNING_THRESHOLD or "Invalid" in (vit.raw_label or "")):
                        st.warning(f"⚠️ {t('low_conf_warn', lang_short)}")
                else:
                    if vit.result_kind == "SCOPE_SKIPPED":
                        st.markdown(f"### {t('visual_screening_lbl', lang_short)} ({analysis['crop']})")
                        st.info(vit.error_message)
                    else:
                        st.warning(f"Local Classifier Unavailable: {vit.error_message}")

                st.divider()
                st.markdown(f"#### 💡 {t('rec_sol_heading', lang_short)} ({adv['source']})")
                st.markdown(adv["text"])

            spoken_summary = (
                f"{format_label_for_display(vit.raw_label, lang=lang_short) if vit.raw_label else analysis['crop']}. "
                + adv["text"]
            )
            render_voice_output_controls(spoken_summary, key_prefix=f"leaf_{analysis['id']}")
            render_feedback_widget(f"leaf_{analysis['id']}", t("ctx_leaf_analysis", lang_short))

    st.divider()
    render_custom_solution_widget(crop, widget_ns="leaf")


def render_crop_assistant():
    st.markdown(f"## 💬 {t('chat_heading', lang_short)}")
    st.caption(t("chat_cap", lang_short))

    if gemini_ok:
        st.success(f"🟢 {t('gemini_live_banner', lang_short)}")
    else:
        st.info(f"🟡 {t('gemini_offline_banner', lang_short)}")

    # Build optional recent leaf scan context so chat can answer follow-ups about the user's leaf
    last_scan_summary = None
    last_a = st.session_state.last_analysis
    if last_a is not None:
        raw_lbl = last_a.get("raw_label")
        lbl_disp = format_label_for_display(raw_lbl, lang=lang_short) if raw_lbl else last_a["crop"]
        conf_val = last_a.get("confidence")
        conf_str = f" ({conf_val * 100:.1f}%)" if conf_val is not None else ""
        demo_tag = " [DEMO]" if last_a.get("is_demo") else ""
        last_scan_summary = f"Crop={last_a['crop']}, Result={lbl_disp}{conf_str}{demo_tag}"
        st.caption(f"📎 **{t('scan_context_lbl', lang_short)}** {lbl_disp}{conf_str}{demo_tag}")

    c_crop, c_lang = st.columns([1.2, 1])
    with c_crop:
        crop = st.selectbox(
            t("chat_crop", lang_short),
            SUPPORTED_CROPS,
            format_func=lambda c: f"{CROP_GUIDES[c]['emoji']} {CROP_GUIDES[c]['name_hi']} ({c})" if is_hi else f"{CROP_GUIDES[c]['emoji']} {c}",
            index=SUPPORTED_CROPS.index(st.session_state.selected_crop),
            key="chat_crop_select",
        )
        st.session_state.selected_crop = crop
    with c_lang:
        st.info(f"🔊 {st.session_state.voice_lang}")

    with st.expander(t("voice_exp", lang_short), expanded=False):
        if not gemini_ok:
            st.info(t("voice_no_key", lang_short))
        recorded_audio = st.audio_input(t("voice_rec_lbl", lang_short))
        if recorded_audio is not None:
            if st.button(t("voice_send_btn", lang_short), type="primary"):
                audio_bytes = recorded_audio.getvalue()
                mime_type = getattr(recorded_audio, "type", None) or "audio/wav"
                st.session_state.chat_history.append({"role": "user", "content": f"🎙️ [{crop}]"})
                with st.spinner("..."):
                    reply = ask_crop_assistant_with_audio(
                        audio_bytes=audio_bytes,
                        mime_type=mime_type,
                        selected_crop=crop,
                        language_hint=get_lang_name(),
                        lang=lang_short,
                        chat_history=st.session_state.chat_history,
                    )
                st.session_state.chat_history.append(
                    {
                        "role": "assistant",
                        "content": reply["text"],
                        "source": reply["source"],
                        "error": reply.get("error"),
                    }
                )
                st.rerun()

    st.markdown(f"**{t('quick_prompts_lbl', lang_short)}**")
    q_cols = st.columns(3)
    crop_hi = CROP_GUIDES[crop]["name_hi"]
    quick_prompts = (
        [
            f"{crop_hi} में पत्ती झुलसा या धब्बे का सही समाधान क्या है?",
            f"{crop_hi} की पत्तियाँ पीली पड़ रही हैं, क्या उपाय करें?",
            f"{crop_hi} में कौनसी कीटनाशक दवा कितने ml मिलाकर डालें?",
        ]
        if is_hi else
        [
            f"What is the right solution for leaf blast or spots in {crop}?",
            f"Leaves are turning yellow in {crop}, what should I do?",
            f"What dosage of pesticide should I spray on {crop}?",
        ]
    )
    triggered_prompt = None
    for idx, q_text in enumerate(quick_prompts):
        with q_cols[idx]:
            if st.button(q_text, use_container_width=True, key=f"quick_{idx}"):
                triggered_prompt = q_text

    if st.session_state.chat_history:
        if st.button(t("clear_chat", lang_short)):
            st.session_state.chat_history = []
            st.rerun()

    st.divider()

    for idx, msg in enumerate(st.session_state.chat_history):
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])
            if msg["role"] == "assistant":
                if msg.get("error"):
                    st.caption(f"⚠️ {t('fallback_notice', lang_short)}: {msg['error']}")
                if msg.get("source"):
                    st.caption(f"{t('source_lbl', lang_short)}: {msg['source']}")
                if idx == len(st.session_state.chat_history) - 1:
                    render_voice_output_controls(msg["content"], key_prefix=f"chat_{idx}")
                render_feedback_widget(f"chat_{idx}", t("ctx_response", lang_short))

    # Interactive follow-up chips after assistant replies
    if st.session_state.chat_history and st.session_state.chat_history[-1]["role"] == "assistant":
        st.caption(t("followup_lbl", lang_short))
        f_cols = st.columns(3)
        for f_idx, f_key in enumerate(["followup_1", "followup_2", "followup_3"]):
            f_txt = t(f_key, lang_short)
            with f_cols[f_idx]:
                if st.button(f_txt, key=f"fup_{f_idx}_{len(st.session_state.chat_history)}", use_container_width=True):
                    triggered_prompt = f_txt

    chat_ph = f"{crop_hi} {t('chat_placeholder', lang_short)}" if is_hi else f"{t('chat_placeholder', lang_short)} {crop}..."
    user_input = st.chat_input(chat_ph)
    final_prompt = triggered_prompt or user_input

    if final_prompt:
        st.session_state.chat_history.append({"role": "user", "content": final_prompt})
        with st.chat_message("user"):
            st.markdown(final_prompt)
        with st.chat_message("assistant"):
            gen, meta = stream_crop_assistant(
                user_question=final_prompt,
                selected_crop=crop,
                chat_history=st.session_state.chat_history,
                language_hint=get_lang_name(),
                lang=lang_short,
                last_scan_summary=last_scan_summary,
            )
            full_text = st.write_stream(gen)
        st.session_state.chat_history.append(
            {
                "role": "assistant",
                "content": str(full_text),
                "source": meta["source"],
                "error": meta.get("error"),
            }
        )
        st.rerun()


def render_crop_guide():
    st.markdown(f"## 📖 {t('guide_heading', lang_short)}")
    st.caption(t("guide_cap", lang_short))

    filter_keys = ["All", "Fungal", "Bacterial", "Viral", "Oomycete"]
    filter_i18n = {
        "All": "filter_all",
        "Fungal": "filter_fungal",
        "Bacterial": "filter_bacterial",
        "Viral": "filter_viral",
        "Oomycete": "filter_oomycete",
    }

    f1, f2 = st.columns([2, 1])
    with f1:
        search_q = st.text_input(t("guide_search", lang_short), placeholder=t("guide_search_ph", lang_short))
    with f2:
        type_filter = st.selectbox(
            t("guide_filter", lang_short),
            filter_keys,
            format_func=lambda k: t(filter_i18n[k], lang_short),
        )

    if search_q.strip() or type_filter != "All":
        matches = search_crop_diseases(search_q)
        if type_filter != "All":
            matches = [m for m in matches if type_filter.lower() in m.get("type", "").lower()]
        st.subheader(f"{'खोज परिणाम' if is_hi else 'Filtered Entries'} ({len(matches)})")
        for idx, item in enumerate(matches):
            title = item.get("name_hi", item["name"]) if is_hi else item["name"]
            signs = item.get("visual_signs_hi", item["visual_signs"]) if is_hi else item["visual_signs"]
            steps = item.get("solution_hi", item["preventive_steps"]) if is_hi else item["preventive_steps"]
            look_txt = item.get("look_alike_hi", item.get("look_alike", "")) if is_hi else item.get("look_alike", "")
            crop_disp = CROP_GUIDES[item["crop"]]["name_hi"] if is_hi else item["crop"]
            with st.expander(f"{item['emoji']} {crop_disp} — {title}", expanded=(idx < 2)):
                st.markdown(f"**{t('signs_lbl', lang_short)}** {signs}")
                st.markdown(f"**{t('lookalike_lbl', lang_short)}** {look_txt}")
                st.markdown(f"**{t('safe_sol_lbl', lang_short)}**")
                for s in steps:
                    st.markdown(f"- {s}")
                with st.popover(t("guide_listen_card", lang_short)):
                    render_voice_output_controls(f"{title}. {signs} " + " ".join(steps), key_prefix=f"search_{idx}", compact=True)
        st.divider()

    selected_tab_crop = st.radio(
        t("guide_crop_sel", lang_short),
        SUPPORTED_CROPS,
        format_func=lambda c: f"{CROP_GUIDES[c]['emoji']} {CROP_GUIDES[c]['name_hi']}" if is_hi else f"{CROP_GUIDES[c]['emoji']} {c}",
        horizontal=True,
        index=SUPPORTED_CROPS.index(st.session_state.selected_crop),
    )
    st.session_state.selected_crop = selected_tab_crop

    guide = CROP_GUIDES[selected_tab_crop]
    crop_title = guide["name_hi"] if is_hi else selected_tab_crop
    season_txt = guide["season_hi"] if is_hi else guide["season"]
    overview_txt = guide["overview_hi"] if is_hi else guide["overview"]
    scout_txt = guide["scouting_tip_hi"] if is_hi else guide["scouting_tip"]

    st.markdown(
        f"""
<div class="fs-card fs-card-accent fs-scroll-reveal">
<h4>{guide['emoji']} {html.escape(crop_title)} • {html.escape(season_txt)}</h4>
<p>{html.escape(overview_txt)}<br><br><strong>{html.escape(t('action_tip', lang_short))}</strong> {html.escape(scout_txt)}</p>
</div>
""",
        unsafe_allow_html=True,
    )

    # Single crop-summary audio player at the top
    crop_summary_speech = (
        f"{crop_title}. {overview_txt} {scout_txt} "
        + " ".join(
            f"{i.get('name_hi', i['name']) if is_hi else i['name']}: "
            f"{(i.get('solution_hi', i['preventive_steps']) if is_hi else i['preventive_steps'])[0]}"
            for i in guide["common_leaf_issues"]
        )
    )
    with st.popover(t("guide_listen_crop", lang_short)):
        render_voice_output_controls(crop_summary_speech, key_prefix=f"guide_summary_{selected_tab_crop}", compact=True)

    st.write("")
    cols = st.columns(2, gap="medium")
    for idx, issue in enumerate(guide["common_leaf_issues"]):
        sev = issue.get("severity", "Moderate")
        sev_cls = "fs-sev-high" if "High" in sev else "fs-sev-mod"
        issue_title = issue.get("name_hi", issue["name"]) if is_hi else issue["name"]
        signs = issue.get("visual_signs_hi", issue["visual_signs"]) if is_hi else issue["visual_signs"]
        steps = issue.get("solution_hi", issue["preventive_steps"]) if is_hi else issue["preventive_steps"]
        look_txt = issue.get("look_alike_hi", issue.get("look_alike", "")) if is_hi else issue.get("look_alike", "")

        with cols[idx % 2]:
            steps_html = "".join(f"<li>{html.escape(s)}</li>" for s in steps)
            st.markdown(
                f"""
<div class="fs-disease-card fs-scroll-reveal">
<div style="display:flex;justify-content:space-between;align-items:center;gap:8px;margin-bottom:6px;">
<strong style="font-size:1.02rem;color:var(--fs-text);">🍃 {html.escape(issue_title)}</strong>
<span class="fs-sev-pill {sev_cls}">{html.escape(sev)}</span>
</div>
<div style="font-size:0.8rem;font-weight:600;color:var(--fs-text-muted);margin-bottom:6px;">{html.escape(issue.get('type', ''))}</div>
<div style="font-size:0.9rem;color:var(--fs-text-body);margin-bottom:6px;"><strong>{html.escape(t('signs_lbl', lang_short))}</strong> {html.escape(signs)}</div>
<div class="fs-lookalike"><strong>{html.escape(t('lookalike_lbl', lang_short))}</strong> {html.escape(look_txt)}</div>
<div style="font-size:0.88rem;color:var(--fs-text-body);"><strong>{html.escape(t('safe_sol_lbl', lang_short))}</strong><ul style="margin:4px 0 0 18px;padding:0;">{steps_html}</ul></div>
</div>
""",
                unsafe_allow_html=True,
            )
            with st.popover(t("guide_listen_card", lang_short)):
                render_voice_output_controls(
                    f"{crop_title}, {issue_title}. {signs} " + " ".join(steps),
                    key_prefix=f"guide_{selected_tab_crop}_{idx}",
                    compact=True,
                )

    render_disclaimer_box(MEDICAL_AGRI_DISCLAIMER, lang=lang_short)


def render_about():
    st.markdown(f"## 🧭 {t('about_heading', lang_short)}")

    st.markdown(
        f"""
<div class="fs-card fs-card-accent fs-scroll-reveal">
<h4>{html.escape(t('about_vision_title', lang_short))}</h4>
<p>{html.escape(t('about_vision_body', lang_short))}</p>
</div>
""",
        unsafe_allow_html=True,
    )

    st.subheader(t("about_pipeline", lang_short))
    render_architecture_pipeline(lang=lang_short)

    st.subheader(t("about_stack", lang_short))
    if is_hi:
        st.table(
            [
                {"परत (Layer)": "UI व थीम सिस्टम", "तकनीक": "Streamlit + Light/Dark CSS (`ui_styles.py`)", "भूमिका": "रिस्पॉन्सिव इंटरफ़ेस, लाइट/डार्क मोड, SVG गेज व स्क्रॉल एनिमेशन"},
                {"परत (Layer)": "द्विभाषी प्रणाली", "तकनीक": "केंद्रीकृत `i18n.py` शब्दकोश", "भूमिका": "English और हिन्दी (देवनागरी) में संपूर्ण UI और समाधान"},
                {"परत (Layer)": "अंतर्निर्मित Vision ML", "तकनीक": f"PyTorch + Hugging Face ViT (`{HF_LEAF_MODEL_ID}`)", "भूमिका": "धान, गेहूँ, मक्का व आलू की पत्तियों का वास्तविक वर्गीकरण"},
                {"परत (Layer)": "कस्टम समाधान इंजन", "तकनीक": "ऑफलाइन कृषि ज्ञान कोष (`crop_knowledge.py`)", "भूमिका": "तुरंत करने योग्य और जैविक उपाय व सुरक्षित सीमाएं"},
                {"परत (Layer)": "वॉयस इंजन (TTS)", "तकनीक": "`edge-tts` + `pyttsx3` + Browser Speech", "भूमिका": "MD5 कैश्ड प्राकृतिक हिन्दी/English ऑडियो प्लेबैक"},
            ]
        )
    else:
        st.table(
            [
                {"Layer": "UI & Theme System", "Technology": "Streamlit + Light/Dark CSS (`ui_styles.py`)", "Role": "High-contrast Light/Dark themes, SVG gauges & scroll animations"},
                {"Layer": "Bilingual Engine", "Technology": "Centralized `i18n.py` Dictionary", "Role": "Full English & Devanagari Hindi localization across all views"},
                {"Layer": "Built-in Vision ML", "Technology": f"PyTorch + Hugging Face ViT (`{HF_LEAF_MODEL_ID}`)", "Role": "Real local leaf classification for Rice, Wheat, Corn & Potato"},
                {"Layer": "Custom Solution Engine", "Technology": "Bilingual Knowledge Base (`crop_knowledge.py`)", "Role": "Actionable immediate & organic steps with safety guardrails"},
                {"Layer": "Voice Output (TTS)", "Technology": "`edge-tts` + `pyttsx3` + Browser Speech", "Role": "MD5-cached natural Hindi & English playback (capped at 10 items)"},
                {"Layer": "Optional Cloud AI", "Technology": "Google Gemini SDK (`google-genai`)", "Role": "Optional multimodal advisory, chat & voice transcription"},
            ]
        )

    st.subheader(t("about_viva", lang_short))
    st.markdown(t("about_viva_md", lang_short))

    st.subheader(t("about_limits", lang_short))
    st.markdown(t("about_limits_md", lang_short))

    render_disclaimer_box(MEDICAL_AGRI_DISCLAIMER, lang=lang_short)


active = st.session_state.active_page
if active == "Farmer Dashboard":
    render_dashboard()
elif active == "Leaf Disease Check":
    render_leaf_check()
elif active == "Crop Assistant & Voice":
    render_crop_assistant()
elif active == "Crop Disease Guide":
    render_crop_guide()
elif active == "About & Architecture":
    render_about()
