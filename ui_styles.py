"""
Design system, Light/Dark CSS variable tokens, animated colorful icons,
scroll-driven animations, and reusable UI components for FarmSense AI.
"""

import html
from typing import List, Tuple
import streamlit as st


def _build_theme_css(theme: str = "light") -> str:
    is_dark = theme == "dark"
    if is_dark:
        vars_block = """
:root {
    color-scheme: dark;
    --fs-bg: #08120C;
    --fs-bg-grad:
        radial-gradient(950px 450px at 5% -6%, rgba(16, 185, 129, 0.16), transparent 60%),
        radial-gradient(780px 420px at 96% 4%, rgba(56, 189, 248, 0.12), transparent 58%),
        radial-gradient(700px 360px at 50% 95%, rgba(245, 158, 11, 0.08), transparent 60%),
        #08120C;
    --fs-surface: #0F1E15;
    --fs-surface-alt: #14281C;
    --fs-surface-soft: #12291B;
    --fs-header-bg: rgba(8, 18, 12, 0.88);
    --fs-sidebar-bg: linear-gradient(180deg, #0B1911 0%, #0E2216 100%);
    --fs-border: rgba(167, 243, 208, 0.16);
    --fs-border-strong: rgba(52, 211, 153, 0.38);
    --fs-text: #ECFDF5;
    --fs-text-body: #D1FAE5;
    --fs-text-muted: #9CA3AF;
    --fs-heading-accent: #6EE7B7;
    --fs-accent: #10B981;
    --fs-accent-text: #6EE7B7;
    --fs-btn-bg: linear-gradient(135deg, #13281C 0%, #163322 100%);
    --fs-btn-text: #ECFDF5;
    --fs-prob-track: #1C3827;
    --fs-lookalike-bg: #122229;
    --fs-lookalike-text: #CBD5E1;
    --fs-disclaimer-bg: #261C0A;
    --fs-disclaimer-border: #B45309;
    --fs-disclaimer-text: #FDE68A;
    --fs-sol-bg: linear-gradient(135deg, #0F2318 0%, #122D1E 100%);
    --fs-sol-border: #34D399;
    --fs-pill-bg: #13261B;
    --fs-pill-green-bg: #064E3B;
    --fs-pill-green-border: #34D399;
    --fs-pill-green-text: #ECFDF5;
    --fs-pill-blue-bg: #1E3A8A;
    --fs-pill-blue-border: #60A5FA;
    --fs-pill-blue-text: #EFF6FF;
    --fs-pill-amber-bg: #78350F;
    --fs-pill-amber-border: #FBBF24;
    --fs-pill-amber-text: #FEF3C7;
    --fs-pill-violet-bg: #4C1D95;
    --fs-pill-violet-border: #A78BFA;
    --fs-pill-violet-text: #F5F3FF;
    --fs-verdict-real-bg: linear-gradient(90deg, #064E3B, #065F46);
    --fs-verdict-real-border: #34D399;
    --fs-verdict-real-text: #ECFDF5;
    --fs-verdict-adv-bg: linear-gradient(90deg, #1E3A8A, #1D4ED8);
    --fs-verdict-adv-border: #60A5FA;
    --fs-verdict-adv-text: #EFF6FF;
    --fs-verdict-demo-bg: linear-gradient(90deg, #78350F, #92400E);
    --fs-verdict-demo-border: #FBBF24;
    --fs-verdict-demo-text: #FEF3C7;
    --fs-verdict-off-bg: #1E293B;
    --fs-verdict-off-border: #64748B;
    --fs-verdict-off-text: #F1F5F9;
    --fs-sev-high-bg: #7F1D1D;
    --fs-sev-high-border: #F87171;
    --fs-sev-high-text: #FEE2E2;
    --fs-sev-mod-bg: #78350F;
    --fs-sev-mod-border: #FBBF24;
    --fs-sev-mod-text: #FEF3C7;
    --fs-code-bg: #0D1B12;
    --fs-code-text: #A7F3D0;
    --fs-link: #34D399;
    --fs-divider: rgba(167, 243, 208, 0.16);
    --fs-shadow-sm: 0 2px 10px rgba(0, 0, 0, 0.35);
    --fs-shadow-md: 0 12px 30px rgba(0, 0, 0, 0.45);
    --fs-shadow-lg: 0 20px 48px rgba(0, 0, 0, 0.55);
}
"""
    else:
        vars_block = """
:root {
    color-scheme: light;
    --fs-bg: #F4F8F5;
    --fs-bg-grad:
        radial-gradient(950px 450px at 5% -6%, rgba(16, 185, 129, 0.12), transparent 60%),
        radial-gradient(780px 420px at 96% 4%, rgba(59, 130, 246, 0.08), transparent 58%),
        radial-gradient(700px 360px at 50% 95%, rgba(245, 158, 11, 0.06), transparent 60%),
        #F4F8F5;
    --fs-surface: #FFFFFF;
    --fs-surface-alt: #F8FBF9;
    --fs-surface-soft: #ECFDF5;
    --fs-header-bg: rgba(244, 248, 245, 0.85);
    --fs-sidebar-bg: linear-gradient(180deg, #EFF7F0 0%, #E4F2E7 100%);
    --fs-border: rgba(15, 53, 29, 0.12);
    --fs-border-strong: rgba(16, 185, 129, 0.32);
    --fs-text: #0F2417;
    --fs-text-body: #1D3525;
    --fs-text-muted: #4A6352;
    --fs-heading-accent: #0F351D;
    --fs-accent: #10B981;
    --fs-accent-text: #065F46;
    --fs-btn-bg: linear-gradient(135deg, #FFFFFF 0%, #F0FDF4 100%);
    --fs-btn-text: #0F2417;
    --fs-prob-track: #E7EFE8;
    --fs-lookalike-bg: #F8FAFC;
    --fs-lookalike-text: #334155;
    --fs-disclaimer-bg: #FFFBEB;
    --fs-disclaimer-border: #D97706;
    --fs-disclaimer-text: #78350F;
    --fs-sol-bg: linear-gradient(135deg, #FFFFFF 0%, #F0FDF4 100%);
    --fs-sol-border: #86EFAC;
    --fs-pill-bg: #FFFFFF;
    --fs-pill-green-bg: #ECFDF5;
    --fs-pill-green-border: #6EE7B7;
    --fs-pill-green-text: #065F46;
    --fs-pill-blue-bg: #EFF6FF;
    --fs-pill-blue-border: #93C5FD;
    --fs-pill-blue-text: #1E40AF;
    --fs-pill-amber-bg: #FFFBEB;
    --fs-pill-amber-border: #FCD34D;
    --fs-pill-amber-text: #92400E;
    --fs-pill-violet-bg: #F5F3FF;
    --fs-pill-violet-border: #C4B5FD;
    --fs-pill-violet-text: #5B21B6;
    --fs-verdict-real-bg: linear-gradient(90deg, #ECFDF5, #F0FDF4);
    --fs-verdict-real-border: #22C55E;
    --fs-verdict-real-text: #065F46;
    --fs-verdict-adv-bg: linear-gradient(90deg, #EFF6FF, #F5F9FF);
    --fs-verdict-adv-border: #3B82F6;
    --fs-verdict-adv-text: #1E3A8A;
    --fs-verdict-demo-bg: linear-gradient(90deg, #FFFBEB, #FEF3C7);
    --fs-verdict-demo-border: #F59E0B;
    --fs-verdict-demo-text: #92400E;
    --fs-verdict-off-bg: #F8FAFC;
    --fs-verdict-off-border: #94A3B8;
    --fs-verdict-off-text: #334155;
    --fs-sev-high-bg: #FEE2E2;
    --fs-sev-high-border: #FECACA;
    --fs-sev-high-text: #991B1B;
    --fs-sev-mod-bg: #FEF3C7;
    --fs-sev-mod-border: #FDE68A;
    --fs-sev-mod-text: #92400E;
    --fs-code-bg: #EDF5EE;
    --fs-code-text: #065F46;
    --fs-link: #047857;
    --fs-divider: rgba(15, 53, 29, 0.12);
    --fs-shadow-sm: 0 2px 10px rgba(10, 35, 18, 0.05);
    --fs-shadow-md: 0 12px 30px rgba(10, 35, 18, 0.08);
    --fs-shadow-lg: 0 20px 48px rgba(11, 43, 23, 0.18);
}
"""

    return f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@500;600&family=Noto+Sans+Devanagari:wght@500;600;700&family=Plus+Jakarta+Sans:wght@600;700;800&display=swap');

{vars_block}

html {{ scroll-behavior: smooth; }}

html, body, [class*="css"] {{
    font-family: 'Inter', 'Noto Sans Devanagari', -apple-system, BlinkMacSystemFont, sans-serif;
    color: var(--fs-text);
}}

h1, h2, h3, h4, .fs-display {{
    font-family: 'Plus Jakarta Sans', 'Noto Sans Devanagari', 'Inter', sans-serif !important;
    letter-spacing: -0.02em;
    color: var(--fs-text) !important;
}}

code, pre, .fs-mono {{
    font-family: 'JetBrains Mono', monospace !important;
    background-color: var(--fs-code-bg) !important;
    color: var(--fs-code-text) !important;
}}

a {{ color: var(--fs-link) !important; }}
hr {{ border-color: var(--fs-divider) !important; }}

.stApp {{
    background: var(--fs-bg-grad) !important;
    color: var(--fs-text) !important;
}}

/* Theme-aware native Streamlit widget overrides (works cleanly in both Light & Dark regardless of config.toml base) */
.stApp, .stMarkdown, .stMarkdown p, .stMarkdown li, label,
[data-testid="stWidgetLabel"], [data-testid="stWidgetLabel"] p {{
    color: var(--fs-text) !important;
}}

[data-testid="stCaptionContainer"],
[data-testid="stCaptionContainer"] p,
.stCaption {{
    color: var(--fs-text-muted) !important;
}}

div[data-baseweb="select"] > div,
div[data-baseweb="input"] > div,
textarea, input {{
    background-color: var(--fs-surface-alt) !important;
    color: var(--fs-text) !important;
    border-color: var(--fs-border-strong) !important;
}}

div[data-baseweb="select"] span,
div[data-baseweb="select"] input {{
    color: var(--fs-text) !important;
}}

div[data-baseweb="select"] svg {{
    color: var(--fs-text-muted) !important;
    fill: var(--fs-text-muted) !important;
}}

input::placeholder,
textarea::placeholder {{
    color: var(--fs-text-muted) !important;
    opacity: 0.85 !important;
}}

div[data-testid="stExpander"] {{
    background-color: var(--fs-surface) !important;
    border: 1px solid var(--fs-border) !important;
    border-radius: 14px !important;
}}

div[data-testid="stExpander"] summary,
div[data-testid="stExpander"] summary p,
div[data-testid="stExpander"] svg {{
    color: var(--fs-text) !important;
    fill: var(--fs-text) !important;
}}

div[data-testid="stFileUploaderDropzone"] {{
    background-color: var(--fs-surface-alt) !important;
    border: 1px dashed var(--fs-border-strong) !important;
    color: var(--fs-text) !important;
}}

div[data-testid="stFileUploaderDropzone"] span,
div[data-testid="stFileUploaderDropzone"] small,
[data-testid="stFileUploaderFileName"],
[data-testid="stFileUploaderFileData"] {{
    color: var(--fs-text-muted) !important;
}}

div[data-testid="stFileUploaderDropzone"] button {{
    background: var(--fs-btn-bg) !important;
    color: var(--fs-btn-text) !important;
    border: 1px solid var(--fs-border-strong) !important;
}}

div[data-testid="stChatMessage"] {{
    background-color: var(--fs-surface) !important;
    border: 1px solid var(--fs-border) !important;
    border-radius: 14px !important;
    color: var(--fs-text) !important;
}}

[data-testid="stBottom"],
[data-testid="stBottom"] > div {{
    background: var(--fs-bg) !important;
    border-top: 1px solid var(--fs-border) !important;
}}

[data-testid="stChatInput"],
[data-testid="stChatInput"] > div {{
    background-color: var(--fs-surface) !important;
    border: 1px solid var(--fs-border-strong) !important;
    color: var(--fs-text) !important;
}}

[data-testid="stChatInput"] textarea {{
    background-color: var(--fs-surface) !important;
    color: var(--fs-text) !important;
}}

[data-testid="stChatInput"] button {{
    color: var(--fs-accent-text) !important;
}}

[data-testid="stPopoverBody"],
[data-testid="stPopoverBody"] *,
div[data-baseweb="popover"],
div[data-baseweb="menu"],
ul[role="listbox"],
[role="listbox"] li,
[role="option"] {{
    background-color: var(--fs-surface-alt) !important;
    color: var(--fs-text) !important;
    border-color: var(--fs-border-strong) !important;
}}

[role="option"]:hover {{
    background-color: var(--fs-surface-soft) !important;
}}

[data-testid="stAlert"],
[data-testid="stAlert"] p,
[data-testid="stAlert"] div {{
    background-color: var(--fs-surface-alt) !important;
    color: var(--fs-text) !important;
}}

[data-testid="stAlert"] {{
    border: 1px solid var(--fs-border-strong) !important;
}}

[data-testid="stMetricValue"],
[data-testid="stMetricLabel"],
[data-testid="stMetricLabel"] p,
[data-testid="stMetricDelta"] {{
    color: var(--fs-text) !important;
}}

[data-testid="stRadio"] label,
[data-testid="stRadio"] p,
[data-testid="stSelectbox"] label,
[data-testid="stTextInput"] label,
[data-testid="stAudioInput"],
[data-testid="stCameraInput"] {{
    color: var(--fs-text) !important;
}}

[data-testid="stAudioInput"] > div,
[data-testid="stCameraInput"] > div,
[data-testid="stAudio"],
audio {{
    background-color: var(--fs-surface-alt) !important;
    border: 1px solid var(--fs-border) !important;
    border-radius: 14px !important;
    color: var(--fs-text) !important;
}}

[data-testid="stCameraInput"] video {{
    border-radius: 12px !important;
    width: 100% !important;
    background: #0F1F14 !important;
}}

[data-testid="stCameraInput"] button {{
    background: var(--fs-btn-bg) !important;
    color: var(--fs-btn-text) !important;
    border: 1px solid var(--fs-border-strong) !important;
    border-radius: 10px !important;
    font-weight: 700 !important;
}}

iframe {{
    background: transparent !important;
    border: 0 !important;
}}

[data-testid="stRadio"] > div {{
    color: var(--fs-text) !important;
}}

table, th, td, [data-testid="stTable"] {{
    color: var(--fs-text) !important;
    background-color: var(--fs-surface) !important;
    border-color: var(--fs-border) !important;
}}

.block-container {{
    padding-top: 1.3rem !important;
    padding-bottom: 2.8rem !important;
    max-width: 1280px !important;
}}

#MainMenu {{ visibility: hidden; }}
footer {{ visibility: hidden; }}
header[data-testid="stHeader"] {{
    background: var(--fs-header-bg) !important;
    backdrop-filter: blur(12px);
}}

section[data-testid="stSidebar"] {{
    background: var(--fs-sidebar-bg) !important;
    border-right: 1px solid var(--fs-border);
}}

section[data-testid="stSidebar"] h1,
section[data-testid="stSidebar"] h2,
section[data-testid="stSidebar"] h3,
section[data-testid="stSidebar"] p,
section[data-testid="stSidebar"] label {{
    color: var(--fs-text) !important;
}}

section[data-testid="stSidebar"] [data-testid="stCaptionContainer"] p {{
    color: var(--fs-text-muted) !important;
}}

/* Style native st.container(border=True) as elevated cards */
[data-testid="stVerticalBlockBorderWrapper"] {{
    background: var(--fs-surface);
    border: 1px solid var(--fs-border) !important;
    border-radius: 18px !important;
    box-shadow: var(--fs-shadow-sm);
    padding: 0.25rem;
}}

@keyframes fadeSlideUp {{
    from {{ opacity: 0; transform: translateY(14px) scale(0.985); }}
    to {{ opacity: 1; transform: translateY(0) scale(1); }}
}}

@keyframes scrollReveal {{
    from {{ opacity: 0.2; transform: translateY(24px) scale(0.975); }}
    to {{ opacity: 1; transform: translateY(0) scale(1); }}
}}

@keyframes pulseDot {{
    0%, 100% {{ transform: scale(1); opacity: 1; }}
    50% {{ transform: scale(1.4); opacity: 0.6; }}
}}

@keyframes floatSlow {{
    0%, 100% {{ transform: translateY(0px) rotate(0deg); }}
    50% {{ transform: translateY(-7px) rotate(1.5deg); }}
}}

@keyframes gradientShift {{
    0% {{ background-position: 0% 50%; }}
    50% {{ background-position: 100% 50%; }}
    100% {{ background-position: 0% 50%; }}
}}

@keyframes iconWiggle {{
    0%, 100% {{ transform: scale(1) rotate(0deg); }}
    35% {{ transform: scale(1.16) rotate(-6deg); }}
    70% {{ transform: scale(1.12) rotate(5deg); }}
}}

@keyframes shimmerSweep {{
    0% {{ transform: translateX(-120%) skewX(-20deg); }}
    100% {{ transform: translateX(220%) skewX(-20deg); }}
}}

.fs-scroll-reveal {{
    animation: fadeSlideUp 0.45s cubic-bezier(0.22, 1, 0.36, 1) both;
}}

@supports (animation-timeline: view()) {{
    .fs-scroll-reveal {{
        animation: scrollReveal linear both;
        animation-timeline: view();
        animation-range: entry 0% cover 22%;
    }}
}}

/* Animated Colorful Buttons */
.stButton > button, div[data-testid="stPopover"] > button {{
    position: relative !important;
    overflow: hidden !important;
    white-space: nowrap !important;
    border-radius: 12px !important;
    font-weight: 700 !important;
    font-size: 0.87rem !important;
    padding: 0.48rem 0.85rem !important;
    background: var(--fs-btn-bg) !important;
    color: var(--fs-btn-text) !important;
    border: 1.5px solid var(--fs-border-strong) !important;
    box-shadow: var(--fs-shadow-sm) !important;
    transition: transform 0.2s cubic-bezier(0.22, 1, 0.36, 1), box-shadow 0.2s ease, border-color 0.2s ease !important;
}}

.stButton > button p, div[data-testid="stPopover"] > button p {{
    color: inherit !important;
}}

.stButton > button::after {{
    content: "";
    position: absolute;
    top: 0; left: 0; width: 45%; height: 100%;
    background: linear-gradient(90deg, transparent, rgba(255, 255, 255, 0.35), transparent);
    transform: translateX(-130%) skewX(-20deg);
    pointer-events: none;
}}

.stButton > button:hover, div[data-testid="stPopover"] > button:hover {{
    transform: translateY(-2px) !important;
    border-color: var(--fs-accent) !important;
    box-shadow: 0 8px 20px rgba(16, 185, 129, 0.22) !important;
}}

.stButton > button:hover::after {{ animation: shimmerSweep 0.72s ease; }}

.stButton > button:disabled {{
    opacity: 0.55 !important;
    cursor: not-allowed !important;
    transform: none !important;
    box-shadow: none !important;
}}

.stButton > button[kind="primary"] {{
    background: linear-gradient(135deg, #059669 0%, #10B981 50%, #0EA5E9 100%) !important;
    background-size: 180% 180% !important;
    color: #FFFFFF !important;
    border: none !important;
    box-shadow: 0 8px 22px rgba(16, 185, 129, 0.32) !important;
}}

.stButton > button[kind="primary"] p {{
    color: #FFFFFF !important;
}}

.stButton > button[kind="primary"]:hover {{
    background-position: 100% 50% !important;
    box-shadow: 0 12px 28px rgba(14, 165, 233, 0.34) !important;
}}

/* Top Brand Bar */
.fs-topbar {{
    display: flex;
    align-items: center;
    justify-content: space-between;
    flex-wrap: wrap;
    gap: 12px;
    background: var(--fs-surface);
    border: 1px solid var(--fs-border);
    border-radius: 18px;
    padding: 0.75rem 1.2rem;
    margin-bottom: 0.9rem;
    box-shadow: var(--fs-shadow-sm);
}}

.fs-brand-wrap {{ display: flex; align-items: center; gap: 12px; }}

.fs-brand-logo {{
    width: 42px; height: 42px;
    border-radius: 13px;
    background: linear-gradient(135deg, #059669 0%, #10B981 50%, #0EA5E9 100%);
    background-size: 200% 200%;
    animation: gradientShift 6s ease infinite;
    display: flex; align-items: center; justify-content: center;
    box-shadow: 0 6px 16px rgba(16, 185, 129, 0.32);
    flex-shrink: 0;
}}

.fs-brand-title {{
    font-family: 'Plus Jakarta Sans', sans-serif;
    font-weight: 800; font-size: 1.15rem;
    color: var(--fs-text); line-height: 1.15;
}}

.fs-brand-sub {{ font-size: 0.78rem; color: var(--fs-text-muted); font-weight: 500; }}

.fs-status-strip {{ display: flex; flex-wrap: wrap; gap: 8px; align-items: center; }}

.fs-pill {{
    display: inline-flex; align-items: center; gap: 6px;
    padding: 0.3rem 0.74rem;
    border-radius: 999px;
    font-size: 0.75rem; font-weight: 700;
    border: 1px solid var(--fs-border);
    background: var(--fs-pill-bg);
    color: var(--fs-text);
}}

.fs-pill-green {{ background: var(--fs-pill-green-bg); border-color: var(--fs-pill-green-border); color: var(--fs-pill-green-text); }}
.fs-pill-blue {{ background: var(--fs-pill-blue-bg); border-color: var(--fs-pill-blue-border); color: var(--fs-pill-blue-text); }}
.fs-pill-amber {{ background: var(--fs-pill-amber-bg); border-color: var(--fs-pill-amber-border); color: var(--fs-pill-amber-text); }}
.fs-pill-violet {{ background: var(--fs-pill-violet-bg); border-color: var(--fs-pill-violet-border); color: var(--fs-pill-violet-text); }}

.fs-dot {{ width: 8px; height: 8px; border-radius: 50%; display: inline-block; }}
.fs-dot-live {{ background: var(--fs-accent); animation: pulseDot 2s infinite ease-in-out; }}
.fs-dot-amber {{ background: #F59E0B; }}
.fs-dot-blue {{ background: #3B82F6; }}

/* Hero */
.fs-hero {{
    position: relative; overflow: hidden;
    background: linear-gradient(125deg, #062112 0%, #0D4424 38%, #0E6B47 72%, #0C5F6E 100%);
    background-size: 200% 200%;
    animation: gradientShift 12s ease infinite, fadeSlideUp 0.45s ease-out;
    border-radius: 22px;
    padding: 1.9rem 2.2rem;
    color: #FFFFFF;
    margin-bottom: 1.2rem;
    box-shadow: var(--fs-shadow-lg);
    display: flex; align-items: center; justify-content: space-between; gap: 24px;
}}

.fs-hero::before {{
    content: ""; position: absolute; inset: 0;
    background:
        radial-gradient(circle at 84% 18%, rgba(56, 189, 248, 0.25), transparent 42%),
        radial-gradient(circle at 18% 88%, rgba(52, 211, 153, 0.25), transparent 44%);
    pointer-events: none;
}}

.fs-hero-content {{ position: relative; z-index: 1; max-width: 730px; }}
.fs-hero-eyebrow {{
    display: inline-flex; align-items: center; gap: 7px;
    background: rgba(255, 255, 255, 0.14);
    border: 1px solid rgba(255, 255, 255, 0.25);
    border-radius: 999px;
    padding: 0.28rem 0.85rem;
    font-size: 0.75rem; font-weight: 700; color: #A7F3D0;
    margin-bottom: 0.7rem; text-transform: uppercase;
}}
.fs-hero h1 {{ margin: 0 0 0.5rem 0; font-size: 2.05rem; font-weight: 800; line-height: 1.18; color: #FFFFFF !important; }}
.fs-hero p {{ margin: 0; font-size: 1rem; line-height: 1.56; color: rgba(236, 253, 245, 0.92); }}
.fs-hero-art {{ position: relative; z-index: 1; flex-shrink: 0; animation: floatSlow 4.5s ease-in-out infinite; }}

@media (max-width: 1024px) {{
    .stButton > button, div[data-testid="stPopover"] > button {{
        white-space: normal !important;
        line-height: 1.25 !important;
        min-height: 2.5rem !important;
    }}
}}

@media (max-width: 820px) {{
    .fs-hero {{ flex-direction: column; align-items: flex-start; padding: 1.4rem; }}
    .fs-hero h1 {{ font-size: 1.55rem; }}
    .fs-hero-art {{ display: none; }}
}}

/* KPI & Action Badges */
.fs-kpi {{
    background: var(--fs-surface);
    border: 1px solid var(--fs-border);
    border-radius: 18px;
    padding: 1.05rem 1.2rem;
    box-shadow: var(--fs-shadow-sm);
    transition: transform 0.24s cubic-bezier(0.22, 1, 0.36, 1), box-shadow 0.24s ease, border-color 0.24s ease;
    height: 100%;
}}
.fs-kpi:hover {{ transform: translateY(-4px); box-shadow: var(--fs-shadow-md); border-color: var(--fs-border-strong); }}
.fs-kpi:hover .fs-icon-badge {{ animation: iconWiggle 0.55s ease; }}
.fs-kpi-top {{ display: flex; align-items: center; justify-content: space-between; margin-bottom: 0.55rem; }}
.fs-kpi-label {{ font-size: 0.75rem; font-weight: 700; color: var(--fs-text-muted); text-transform: uppercase; letter-spacing: 0.05em; }}
.fs-kpi-value {{ font-family: 'Plus Jakarta Sans', 'Noto Sans Devanagari', sans-serif; font-size: 1.48rem; font-weight: 800; color: var(--fs-text); line-height: 1.2; }}
.fs-kpi-sub {{ margin-top: 0.28rem; font-size: 0.79rem; color: var(--fs-text-muted); }}

.fs-icon-badge {{
    width: 38px; height: 38px; border-radius: 12px;
    display: inline-flex; align-items: center; justify-content: center;
    color: #FFFFFF; font-size: 1.1rem;
    box-shadow: 0 5px 14px rgba(0, 0, 0, 0.16);
    flex-shrink: 0;
}}
.grad-emerald {{ background: linear-gradient(135deg, #059669, #34D399); }}
.grad-sky {{ background: linear-gradient(135deg, #0284C7, #38BDF8); }}
.grad-amber {{ background: linear-gradient(135deg, #D97706, #FBBF24); }}
.grad-violet {{ background: linear-gradient(135deg, #7C3AED, #EC4899); }}

.fs-action-strip {{
    background: var(--fs-surface);
    border: 1px solid var(--fs-border);
    border-radius: 16px;
    padding: 0.82rem 1rem;
    display: flex; align-items: center; gap: 12px;
    box-shadow: var(--fs-shadow-sm);
    margin-bottom: 0.55rem;
    transition: transform 0.22s ease, box-shadow 0.22s ease;
}}
.fs-action-strip:hover {{ transform: translateY(-2px); box-shadow: var(--fs-shadow-md); }}
.fs-action-strip:hover .fs-icon-badge {{ animation: iconWiggle 0.55s ease; }}

/* Cards */
.fs-card {{
    background: var(--fs-surface);
    border: 1px solid var(--fs-border);
    border-radius: 18px;
    padding: 1.2rem 1.3rem;
    box-shadow: var(--fs-shadow-sm);
    margin-bottom: 0.85rem;
}}
.fs-card-accent {{ border-left: 4px solid var(--fs-accent); }}
.fs-card h4 {{ margin: 0 0 0.45rem 0; font-size: 1.04rem; font-weight: 700; color: var(--fs-heading-accent) !important; }}
.fs-card p {{ margin: 0; color: var(--fs-text-body); font-size: 0.92rem; line-height: 1.55; }}

.fs-card-solution {{
    background: var(--fs-sol-bg);
    border: 1.5px solid var(--fs-sol-border);
    border-radius: 18px;
    padding: 1.2rem 1.3rem;
    box-shadow: var(--fs-shadow-sm);
    margin: 0.75rem 0;
}}

.fs-verdict-banner {{
    border-radius: 14px;
    padding: 0.82rem 1.05rem;
    margin-bottom: 0.9rem;
    border: 1.5px solid transparent;
    display: flex; align-items: center; justify-content: space-between; flex-wrap: wrap; gap: 10px;
}}
.fs-verdict-real {{ background: var(--fs-verdict-real-bg); border-color: var(--fs-verdict-real-border); color: var(--fs-verdict-real-text); }}
.fs-verdict-advisory {{ background: var(--fs-verdict-adv-bg); border-color: var(--fs-verdict-adv-border); color: var(--fs-verdict-adv-text); }}
.fs-verdict-demo {{ background: var(--fs-verdict-demo-bg); border-color: var(--fs-verdict-demo-border); color: var(--fs-verdict-demo-text); }}
.fs-verdict-offline {{ background: var(--fs-verdict-off-bg); border-color: var(--fs-verdict-off-border); color: var(--fs-verdict-off-text); }}
.fs-verdict-title {{ font-family: 'Plus Jakarta Sans', 'Noto Sans Devanagari', sans-serif; font-weight: 800; font-size: 0.85rem; text-transform: uppercase; }}
.fs-verdict-sub {{ font-size: 0.8rem; font-weight: 500; opacity: 0.92; }}

/* Probability Bars */
.fs-prob-row {{ margin-bottom: 0.65rem; }}
.fs-prob-meta {{ display: flex; justify-content: space-between; font-size: 0.84rem; font-weight: 600; color: var(--fs-text); margin-bottom: 0.24rem; }}
.fs-prob-track {{ width: 100%; height: 9px; border-radius: 999px; background: var(--fs-prob-track); overflow: hidden; }}
.fs-prob-fill {{ height: 100%; border-radius: 999px; background: linear-gradient(90deg, #059669, #10B981, #0EA5E9); transition: width 0.6s cubic-bezier(0.22, 1, 0.36, 1); }}
.fs-prob-fill-demo {{ background: linear-gradient(90deg, #D97706, #FBBF24); }}

/* Disease Cards */
.fs-disease-card {{
    background: var(--fs-surface);
    border: 1px solid var(--fs-border);
    border-radius: 18px;
    padding: 1.15rem 1.25rem;
    box-shadow: var(--fs-shadow-sm);
    transition: transform 0.22s ease, box-shadow 0.22s ease;
    margin-bottom: 0.75rem;
}}
.fs-disease-card:hover {{ transform: translateY(-2px); box-shadow: var(--fs-shadow-md); }}

.fs-sev-pill {{ display: inline-block; padding: 0.18rem 0.62rem; border-radius: 999px; font-size: 0.73rem; font-weight: 700; text-transform: uppercase; border: 1px solid transparent; }}
.fs-sev-high {{ background: var(--fs-sev-high-bg); border-color: var(--fs-sev-high-border); color: var(--fs-sev-high-text); }}
.fs-sev-mod {{ background: var(--fs-sev-mod-bg); border-color: var(--fs-sev-mod-border); color: var(--fs-sev-mod-text); }}

.fs-lookalike {{
    background: var(--fs-lookalike-bg);
    border-left: 3px solid #0EA5E9;
    padding: 0.55rem 0.8rem;
    border-radius: 0 10px 10px 0;
    font-size: 0.85rem;
    color: var(--fs-lookalike-text);
    margin: 0.55rem 0;
}}

/* Pipeline */
.fs-pipeline {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(190px, 1fr)); gap: 12px; margin: 0.8rem 0 1.2rem 0; }}
.fs-node {{
    background: var(--fs-surface);
    border: 1px solid var(--fs-border);
    border-top: 4px solid var(--fs-accent);
    border-radius: 16px;
    padding: 1rem;
    box-shadow: var(--fs-shadow-sm);
    transition: transform 0.2s ease, box-shadow 0.2s ease;
}}
.fs-node:hover {{ transform: translateY(-3px); box-shadow: var(--fs-shadow-md); }}
.fs-node-step {{ font-size: 0.72rem; font-weight: 700; color: var(--fs-accent-text); text-transform: uppercase; letter-spacing: 0.05em; }}
.fs-node-title {{ font-family: 'Plus Jakarta Sans', 'Noto Sans Devanagari', sans-serif; font-weight: 700; font-size: 0.98rem; margin: 0.22rem 0 0.3rem 0; color: var(--fs-text); }}
.fs-node-desc {{ font-size: 0.82rem; color: var(--fs-text-muted); line-height: 1.45; }}

.fs-log-item {{
    display: flex; align-items: center; justify-content: space-between; gap: 10px;
    padding: 0.65rem 0.88rem;
    border-radius: 12px;
    background: var(--fs-surface-alt);
    border: 1px solid var(--fs-border);
    margin-bottom: 0.5rem;
    font-size: 0.86rem;
    color: var(--fs-text);
}}

.fs-disclaimer {{
    background: var(--fs-disclaimer-bg);
    border: 1px solid var(--fs-disclaimer-border);
    border-left: 4px solid var(--fs-disclaimer-border);
    border-radius: 14px;
    padding: 0.85rem 1.05rem;
    font-size: 0.85rem;
    color: var(--fs-disclaimer-text);
    line-height: 1.5;
    margin: 0.75rem 0;
}}
</style>
"""


def inject_theme(theme: str = "light"):
    st.markdown(_build_theme_css(theme), unsafe_allow_html=True)


def render_top_brand_bar(
    title: str,
    subtitle: str,
    vit_ok: bool,
    gemini_ok: bool,
    tts_ok: bool,
    active_crop: str,
    lang: str = "en",
    vit_pill_label: str = "ViT Model Active",
    vit_unavail_label: str = "ViT Unavailable",
    gem_label: str = "Gemini Connected",
    offline_label: str = "Offline Solutions Active",
    voice_label: str = "Hindi + EN Voice",
    browser_speech_label: str = "Browser Speech",
):
    vit_pill = (
        f'<span class="fs-pill fs-pill-green"><span class="fs-dot fs-dot-live"></span>{html.escape(vit_pill_label)}</span>'
        if vit_ok
        else f'<span class="fs-pill fs-pill-amber"><span class="fs-dot fs-dot-amber"></span>{html.escape(vit_unavail_label)}</span>'
    )
    gem_pill = (
        f'<span class="fs-pill fs-pill-blue"><span class="fs-dot fs-dot-blue"></span>{html.escape(gem_label)}</span>'
        if gemini_ok
        else f'<span class="fs-pill fs-pill-violet"><span class="fs-dot fs-dot-amber"></span>{html.escape(offline_label)}</span>'
    )
    tts_pill = (
        f'<span class="fs-pill fs-pill-green">🔊 {html.escape(voice_label)}</span>'
        if tts_ok
        else f'<span class="fs-pill">🔊 {html.escape(browser_speech_label)}</span>'
    )
    crop_pill = f'<span class="fs-pill fs-pill-green">🌱 {html.escape(active_crop)}</span>'

    markup = f"""
<div class="fs-topbar">
<div class="fs-brand-wrap">
<div class="fs-brand-logo">
<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="#FFFFFF" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">
<path d="M11 20A7 7 0 0 1 9.8 6.1C15.5 5 17 4.48 19 2c1 2 2 4.18 2 8 0 5.5-4.78 10-10 10Z"/>
<path d="M2 21c0-3 1.85-5.36 5.08-6C9.5 14.52 12 13 13 12"/>
</svg>
</div>
<div>
<div class="fs-brand-title">{html.escape(title)}</div>
<div class="fs-brand-sub">{html.escape(subtitle)}</div>
</div>
</div>
<div class="fs-status-strip">
{crop_pill}{vit_pill}{gem_pill}{tts_pill}
</div>
</div>
"""
    st.markdown(markup, unsafe_allow_html=True)


def render_hero_banner(eyebrow: str, heading: str, body: str):
    hero_svg = """
<svg width="176" height="134" viewBox="0 0 176 134" fill="none" xmlns="http://www.w3.org/2000/svg">
<rect x="8" y="8" width="160" height="118" rx="22" fill="rgba(255,255,255,0.09)" stroke="rgba(255,255,255,0.25)"/>
<path d="M88 100C60 100 44 82 44 56C44 37 64 28 118 24C122 58 112 100 88 100Z" fill="rgba(52,211,153,0.32)" stroke="#6EE7B7" stroke-width="2.4"/>
<path d="M48 102C59 79 78 60 108 35" stroke="#ECFDF5" stroke-width="2.4" stroke-linecap="round"/>
<path d="M72 66L88 64M62 79L81 78M85 51L100 49" stroke="#A7F3D0" stroke-width="1.8" stroke-linecap="round"/>
<circle cx="134" cy="95" r="15" fill="rgba(14,165,233,0.45)" stroke="#7DD3FC" stroke-width="2"/>
<path d="M128 95L132 99L141 90" stroke="#FFFFFF" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/>
</svg>
"""
    markup = f"""
<div class="fs-hero">
<div class="fs-hero-content">
<div class="fs-hero-eyebrow">✨ {html.escape(eyebrow)}</div>
<h1>{html.escape(heading)}</h1>
<p>{html.escape(body)}</p>
</div>
<div class="fs-hero-art">{hero_svg}</div>
</div>
"""
    st.markdown(markup, unsafe_allow_html=True)


def render_kpi_card(label: str, value: str, sub: str, icon: str, grad_cls: str = "grad-emerald"):
    markup = f"""
<div class="fs-kpi fs-scroll-reveal">
<div class="fs-kpi-top">
<span class="fs-kpi-label">{html.escape(label)}</span>
<span class="fs-icon-badge {grad_cls}">{html.escape(icon)}</span>
</div>
<div class="fs-kpi-value">{html.escape(value)}</div>
<div class="fs-kpi-sub">{html.escape(sub)}</div>
</div>
"""
    st.markdown(markup, unsafe_allow_html=True)


def render_action_header_tile(title: str, subtitle: str, icon: str, grad_cls: str):
    markup = f"""
<div class="fs-action-strip fs-scroll-reveal">
<span class="fs-icon-badge {grad_cls}">{html.escape(icon)}</span>
<div>
<div style="font-family:'Plus Jakarta Sans','Noto Sans Devanagari',sans-serif;font-weight:700;font-size:0.94rem;color:var(--fs-text);">{html.escape(title)}</div>
<div style="font-size:0.78rem;color:var(--fs-text-muted);">{html.escape(subtitle)}</div>
</div>
</div>
"""
    st.markdown(markup, unsafe_allow_html=True)


def render_result_verification_banner(result_kind: str, advisory_source: str = "", lang: str = "en"):
    is_hi = lang == "hi"
    if result_kind in ("REAL_VIT", "REAL_KERAS"):
        cls = "fs-verdict-real"
        title = "सत्यापित वास्तविक AI मॉडल परिणाम" if is_hi else "Verified Real ML Model Prediction"
        sub = "प्रशिक्षित न्यूरल मॉडल द्वारा पत्ती की वास्तविक जांच" if is_hi else "Computed locally via trained neural image classifier"
        badge = "REAL MODEL"
    elif result_kind == "DEMO_SIMULATED":
        cls = "fs-verdict-demo"
        title = "सिमुलेटेड डेमो परिणाम — केवल प्रदर्शन" if is_hi else "Simulated Demo Output — Mock Result"
        sub = "केवल UI प्रदर्शन के लिए • वास्तविक पत्ती फोटो से गणना नहीं" if is_hi else "For UI/viva walkthrough only • Not computed from a leaf photo"
        badge = "DEMO MOCK"
    elif "Gemini Vision" in advisory_source:
        cls = "fs-verdict-advisory"
        title = "AI विज़ुअल सलाह — केवल मार्गदर्शन" if is_hi else "AI Visual Screening — Advisory Only"
        sub = "मल्टीमॉडल AI निरीक्षण • प्रमाणित रोग वर्गीकरण नहीं" if is_hi else "Multimodal LLM observation • Not a trained crop classifier"
        badge = "ADVISORY"
    else:
        cls = "fs-verdict-offline"
        title = "ऑफलाइन कृषि लक्षण व समाधान मार्गदर्शिका" if is_hi else "Offline Agricultural Solution Guide"
        sub = "सुरक्षित सांस्कृतिक उपाय • स्थानीय मॉडल इस फसल के लिए उपलब्ध नहीं" if is_hi else "Safe cultural checklist • Built-in ViT covers Rice/Wheat/Corn/Potato"
        badge = "OFFLINE GUIDE"

    markup = f"""
<div class="fs-verdict-banner {cls}">
<div>
<div class="fs-verdict-title">{html.escape(title)}</div>
<div class="fs-verdict-sub">{html.escape(sub)}</div>
</div>
<span class="fs-pill">{html.escape(badge)}</span>
</div>
"""
    st.markdown(markup, unsafe_allow_html=True)


def render_svg_confidence_gauge(confidence: float, is_demo: bool = False, lang: str = "en", theme: str = "light"):
    pct = max(0.0, min(1.0, confidence)) * 100.0
    radius = 44
    circumference = 2 * 3.14159265 * radius
    dash_offset = circumference * (1.0 - max(0.0, min(1.0, confidence)))
    stroke_color = "#F59E0B" if is_demo else ("#10B981" if pct >= 55 else "#EAB308")

    label = ("डेमो स्कोर" if is_demo else "मॉडल विश्वास स्कोर") if lang == "hi" else ("Demo Score" if is_demo else "Model Confidence")
    sub = (
        "मॉडल द्वारा अनुमानित संभावना। अंतिम पुष्टि KVK से करें।"
        if lang == "hi" else
        "SoftMax probability across supported classes.<br>Confirm field treatment with local KVK."
    )

    markup = f"""
<div style="display:flex;align-items:center;gap:16px;padding:0.4rem 0;">
<svg width="108" height="108" viewBox="0 0 108 108">
<circle cx="54" cy="54" r="{radius}" fill="none" stroke="var(--fs-prob-track)" stroke-width="10"/>
<circle cx="54" cy="54" r="{radius}" fill="none" stroke="{stroke_color}" stroke-width="10"
stroke-linecap="round" stroke-dasharray="{circumference:.2f}" stroke-dashoffset="{dash_offset:.2f}"
transform="rotate(-90 54 54)"/>
<text x="54" y="52" text-anchor="middle" font-family="Plus Jakarta Sans, sans-serif" font-size="20" font-weight="800" fill="var(--fs-text)">{pct:.1f}%</text>
<text x="54" y="69" text-anchor="middle" font-family="Inter, sans-serif" font-size="10" font-weight="600" fill="var(--fs-text-muted)">SCORE</text>
</svg>
<div>
<div style="font-family:'Plus Jakarta Sans','Noto Sans Devanagari',sans-serif;font-weight:700;font-size:1rem;color:var(--fs-text);">{html.escape(label)}</div>
<div style="font-size:0.82rem;color:var(--fs-text-muted);line-height:1.45;">{sub}</div>
</div>
</div>
"""
    st.markdown(markup, unsafe_allow_html=True)


def render_probability_bars(top_predictions: List[Tuple[str, float]], is_demo: bool = False):
    fill_cls = "fs-prob-fill fs-prob-fill-demo" if is_demo else "fs-prob-fill"
    rows = []
    for label, score in top_predictions:
        pct = max(0.0, min(100.0, score * 100.0))
        rows.append(
            f'<div class="fs-prob-row">'
            f'<div class="fs-prob-meta"><span>{html.escape(label)}</span><span>{pct:.1f}%</span></div>'
            f'<div class="fs-prob-track"><div class="{fill_cls}" style="width:{pct:.1f}%;"></div></div>'
            f'</div>'
        )
    st.markdown("".join(rows), unsafe_allow_html=True)


def render_architecture_pipeline(lang: str = "en"):
    if lang == "hi":
        nodes = [
            ("चरण 01 • इनपुट", "पत्ती फोटो व फसल", "Pillow द्वारा JPG/PNG या कैमरा फोटो की RGB जांच और आकार सुधार।"),
            ("चरण 02 • रूटिंग", "ईमानदार मॉडल जांच", "धान, गेहूँ, मक्का, आलू के लिए Hugging Face ViT; कपास/सोयाबीन के लिए Keras या सलाह।"),
            ("चरण 03 • समाधान", "द्विभाषी कार्य योजना", "हिन्दी व English में तुरंत एवं जैविक उपाय, खतरनाक दवा मात्रा ब्लॉक।"),
            ("चरण 04 • वॉयस", "हिन्दी + English आवाज़", "edge-tts न्यूरल ऑडियो, ऑफलाइन pyttsx3 व ब्राउज़र स्पीच सहायता।"),
        ]
    else:
        nodes = [
            ("Stage 01 • Input", "Leaf Photo & Crop", "JPG/PNG upload or live camera validated & normalized to RGB via Pillow."),
            ("Stage 02 • Routing", "Honest Scope Check", "Rice, Wheat, Corn, Potato route to Hugging Face ViT; Cotton/Soybean check Keras or Vision Advisory."),
            ("Stage 03 • Solution", "Bilingual Action Plan", "Immediate & organic solutions in Hindi & English, blocking unsafe chemical dosages."),
            ("Stage 04 • Voice", "Hindi + EN Neural TTS", "Natural edge-tts Hindi/English playback + offline pyttsx3 & browser speech."),
        ]

    cards = "".join(
        f'<div class="fs-node fs-scroll-reveal">'
        f'<div class="fs-node-step">{html.escape(step)}</div>'
        f'<div class="fs-node-title">{html.escape(title)}</div>'
        f'<div class="fs-node-desc">{html.escape(desc)}</div>'
        f'</div>'
        for step, title, desc in nodes
    )
    st.markdown(f'<div class="fs-pipeline">{cards}</div>', unsafe_allow_html=True)


def render_disclaimer_box(text: str, lang: str = "en"):
    if lang == "hi":
        markup = """
<div class="fs-disclaimer fs-scroll-reveal">
<strong>महत्वपूर्ण कृषि सूचना:</strong> FarmSense AI एक शैक्षिक सहायता प्रोटोटाइप है। AI द्वारा दिखाए गए परिणाम <strong>अंतिम कृषि निदान नहीं हैं</strong>। किसी भी रासायनिक छिड़काव से पहले अपने नजदीकी <strong>कृषि विज्ञान केंद्र (KVK)</strong> या कृषि अधिकारी से पुष्टि अवश्य करें।
</div>
"""
        st.markdown(markup, unsafe_allow_html=True)
        return

    clean = text.replace("**Important Agricultural Disclaimer:**", "").strip()
    markup = f"""
<div class="fs-disclaimer fs-scroll-reveal">
<strong>Important Agricultural Disclaimer:</strong> {html.escape(clean).replace("Krishi Vigyan Kendra (KVK)", "<strong>Krishi Vigyan Kendra (KVK)</strong>").replace("not definitive agricultural diagnoses", "<strong>not definitive agricultural diagnoses</strong>")}
</div>
"""
    st.markdown(markup, unsafe_allow_html=True)
