"""
Bilingual Voice Assistance module for FarmSense AI (Hindi & English).

Provides:
1. Clean markdown-to-speech text sanitization (preserving Devanagari Hindi & English).
2. Neural MP3 speech synthesis via `edge-tts` (`hi-IN-SwaraNeural` for Hindi,
   `en-IN-NeerjaNeural` for English) for clear `st.audio` playback.
3. Offline `.wav` fallback via `pyttsx3` (English SAPI5 when offline).
4. Browser Web Speech API interactive Play/Stop widget with explicit voice matching.
"""

import asyncio
import html
import importlib.util
import io
import json
import os
import re
import tempfile
from typing import Optional, Tuple
import streamlit as st
import streamlit.components.v1 as components


def clean_text_for_speech(text: str, max_chars: int = 1500) -> str:
    """Strip markdown formatting and symbols while preserving English and Devanagari Hindi text."""
    if not text:
        return ""
    cleaned = re.sub(r"```[\s\S]*?```", " ", text)
    cleaned = re.sub(r"`([^`]*)`", r"\1", cleaned)
    cleaned = re.sub(r"\[([^\]]+)\]\([^\)]+\)", r"\1", cleaned)
    cleaned = re.sub(r"[#*_~>|•●]", " ", cleaned)
    cleaned = re.sub(r"\s+", " ", cleaned).strip()
    if len(cleaned) > max_chars:
        cleaned = cleaned[:max_chars].rsplit(" ", 1)[0] + "."
    return cleaned


def check_voice_capabilities() -> Tuple[bool, str]:
    has_edge = importlib.util.find_spec("edge_tts") is not None
    has_pyttsx3 = importlib.util.find_spec("pyttsx3") is not None

    if has_edge and has_pyttsx3:
        return True, "Hindi + English Neural Voice (`edge-tts`) & Offline WAV"
    if has_edge:
        return True, "Hindi + English Neural Voice (`edge-tts`)"
    if has_pyttsx3:
        return True, "Offline English WAV (`pyttsx3`) + Browser Speech"
    return False, "Browser Web Speech only"


def check_offline_tts_availability() -> Tuple[bool, str]:
    return check_voice_capabilities()


async def _edge_tts_bytes(text: str, voice_name: str) -> bytes:
    import edge_tts

    communicate = edge_tts.Communicate(text, voice_name)
    buf = io.BytesIO()
    async for chunk in communicate.stream():
        if chunk["type"] == "audio":
            buf.write(chunk["data"])
    return buf.getvalue()


def synthesize_speech_audio(text: str, lang_code: str = "en-IN") -> Tuple[Optional[bytes], str, Optional[str]]:
    """
    Generate natural speech audio bytes for Hindi (`hi-IN`) or English (`en-IN`).
    Returns: (audio_bytes, mime_format, error_message)
    """
    speech_text = clean_text_for_speech(text)
    if not speech_text:
        return None, "audio/mp3", "No text available to read aloud."

    is_hindi = lang_code.lower().startswith("hi")
    voice_name = "hi-IN-SwaraNeural" if is_hindi else "en-IN-NeerjaNeural"

    # 1. Primary: Neural TTS via edge-tts (supports natural Hindi and Indian English)
    try:
        import edge_tts  # noqa: F401

        try:
            mp3_bytes = asyncio.run(_edge_tts_bytes(speech_text, voice_name))
        except RuntimeError:
            loop = asyncio.new_event_loop()
            try:
                mp3_bytes = loop.run_until_complete(_edge_tts_bytes(speech_text, voice_name))
            finally:
                loop.close()

        if mp3_bytes and len(mp3_bytes) > 100:
            return mp3_bytes, "audio/mp3", None
    except Exception as edge_err:
        if is_hindi:
            return None, "audio/mp3", (
                f"Hindi neural audio requires an active internet connection ({edge_err}). "
                "You can also try the 'Read Aloud (Browser)' button."
            )

    # 2. Offline English Fallback via pyttsx3
    if not is_hindi:
        wav_bytes, wav_err = synthesize_offline_wav(speech_text)
        if wav_bytes:
            return wav_bytes, "audio/wav", None
        return None, "audio/wav", wav_err

    return None, "audio/mp3", "Hindi voice audio could not be generated."


def synthesize_offline_wav(text: str, rate: int = 165) -> Tuple[Optional[bytes], Optional[str]]:
    """Generate offline WAV audio bytes via pyttsx3 (English host SAPI5)."""
    speech_text = clean_text_for_speech(text)
    if not speech_text:
        return None, "No text available to read aloud."

    try:
        import pyttsx3
    except ImportError:
        return None, "The `pyttsx3` library is not installed."

    com_initialized = False
    tmp_path = None
    try:
        try:
            import pythoncom
            pythoncom.CoInitialize()
            com_initialized = True
        except Exception:
            pass

        with tempfile.NamedTemporaryFile(suffix=".wav", delete=False) as tmp:
            tmp_path = tmp.name

        engine = pyttsx3.init()
        engine.setProperty("rate", rate)
        engine.save_to_file(speech_text, tmp_path)
        engine.runAndWait()
        engine.stop()

        if os.path.exists(tmp_path) and os.path.getsize(tmp_path) > 44:
            with open(tmp_path, "rb") as f:
                return f.read(), None
        return None, "Host TTS engine did not produce audio output."
    except Exception as exc:
        return None, f"Offline audio generation unavailable: {exc}"
    finally:
        if tmp_path and os.path.exists(tmp_path):
            try:
                os.remove(tmp_path)
            except Exception:
                pass
        if com_initialized:
            try:
                import pythoncom
                pythoncom.CoUninitialize()
            except Exception:
                pass


def render_browser_tts_button(text: str, widget_id: str, lang: str = "en-IN", theme: str = "light"):
    """Render a colorful animated Browser Web Speech API Play / Stop control."""
    speech_text = clean_text_for_speech(text)
    if not speech_text:
        return

    safe_json_text = json.dumps(speech_text)
    safe_lang = json.dumps(lang)
    safe_id = html.escape(re.sub(r"[^a-zA-Z0-9_-]", "_", widget_id))
    btn_label = "🔊 हिन्दी में सुनें" if lang.startswith("hi") else "🔊 Read Aloud"
    stop_label = "⏹ रोकें" if lang.startswith("hi") else "⏹ Stop"
    is_dark = theme == "dark"
    stop_bg = "#13281C" if is_dark else "#ECFDF5"
    stop_fg = "#ECFDF5" if is_dark else "#065F46"
    stop_bd = "#34D399" if is_dark else "#A7F3D0"
    status_fg = "#A7F3D0" if is_dark else "#1B5E20"

    component_html = f"""<!doctype html>
    <html>
    <head>
      <meta charset="utf-8" />
      <style>
        html, body {{
          margin: 0;
          padding: 0;
          background: transparent !important;
          overflow: hidden;
        }}
      </style>
    </head>
    <body>
    <div style="display:flex;align-items:center;gap:8px;font-family:Inter,sans-serif;padding:2px 0;background:transparent;">
      <button id="play_{safe_id}" type="button"
        style="background:linear-gradient(135deg,#059669,#10B981);color:#fff;border:none;border-radius:10px;padding:7px 14px;font-size:13px;font-weight:700;cursor:pointer;box-shadow:0 3px 10px rgba(16,185,129,0.28);transition:transform 0.15s ease;">
        {btn_label}
      </button>
      <button id="stop_{safe_id}" type="button"
        style="background:{stop_bg};color:{stop_fg};border:1px solid {stop_bd};border-radius:10px;padding:7px 11px;font-size:13px;font-weight:600;cursor:pointer;">
        {stop_label}
      </button>
      <span id="status_{safe_id}" style="font-size:12px;color:{status_fg};font-weight:600;"></span>
    </div>
    <script>
      (function() {{
        const text = {safe_json_text};
        const targetLang = {safe_lang};
        const playBtn = document.getElementById("play_{safe_id}");
        const stopBtn = document.getElementById("stop_{safe_id}");
        const statusEl = document.getElementById("status_{safe_id}");

        if (!("speechSynthesis" in window)) {{
          playBtn.disabled = true;
          playBtn.style.opacity = "0.5";
          statusEl.textContent = "Use Audio Player button";
          return;
        }}

        playBtn.addEventListener("click", function() {{
          window.speechSynthesis.cancel();
          const utter = new SpeechSynthesisUtterance(text);
          utter.lang = targetLang;
          utter.rate = 0.95;
          const voices = window.speechSynthesis.getVoices() || [];
          const langPrefix = targetLang.split("-")[0].toLowerCase();
          const matched = voices.find(v => (v.lang || "").toLowerCase() === targetLang.toLowerCase())
                       || voices.find(v => (v.lang || "").toLowerCase().startsWith(langPrefix));
          if (matched) utter.voice = matched;
          utter.onstart = function() {{ statusEl.textContent = langPrefix === "hi" ? "बोल रहा है..." : "Speaking..."; }};
          utter.onend = function() {{ statusEl.textContent = langPrefix === "hi" ? "पूर्ण" : "Done"; }};
          utter.onerror = function() {{ statusEl.textContent = "Use Audio Player →"; }};
          window.speechSynthesis.speak(utter);
        }});

        stopBtn.addEventListener("click", function() {{
          window.speechSynthesis.cancel();
          statusEl.textContent = "";
        }});
      }})();
    </script>
    </body>
    </html>"""
    components.html(component_html, height=48)
