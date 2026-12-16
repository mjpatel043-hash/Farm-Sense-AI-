<div align="center">

# 🌿 FarmSense AI

### Bilingual Crop Disease Screening, Custom Farmer Solutions & Voice-Enabled Agricultural Assistant

[![Live Demo](https://img.shields.io/badge/Live%20Demo-Streamlit%20Cloud-10B981?style=for-the-badge&logo=streamlit&logoColor=white)](https://farmsence.streamlit.app/)
[![GitHub Repo](https://img.shields.io/badge/GitHub-Farm--Sense--AI---0F2417?style=for-the-badge&logo=github)](https://github.com/mjpatel043-hash/Farm-Sense-AI-)
[![Python](https://img.shields.io/badge/Python-3.11%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![PyTorch](https://img.shields.io/badge/PyTorch-ViT%20Inference-EE4C2C?style=for-the-badge&logo=pytorch&logoColor=white)](https://pytorch.org/)
[![License: Educational](https://img.shields.io/badge/Status-Live%20%26%20Tested-22C55E?style=for-the-badge)](#-testing--verification)

**[🚀 Launch Live Web App](https://farmsence.streamlit.app/) • [📦 View Repository](https://github.com/mjpatel043-hash/Farm-Sense-AI-) • [⚡ Quick Start](#-installation--local-setup) • [🏗️ Architecture](#️-system-architecture)**

</div>

---

## 📌 What Is FarmSense AI?

**FarmSense AI** is a full-stack, bilingual (**English & हिन्दी**) AI agricultural decision-support web application built with **Streamlit**, **PyTorch**, **Hugging Face Vision Transformers**, **Google Gemini**, and **Neural Text-to-Speech**.

It empowers small and marginal farmers, agriculture students, and extension workers to screen crop leaf photos early, distinguish real diseases from look-alike nutrient deficiencies, receive immediate step-by-step cultural solutions, and listen to advice aloud in natural Hindi or English—while maintaining strict safety guardrails and transparent AI boundaries.

---

## ❗ Problem Statement

Small and marginal farmers face four major barriers when crop leaves begin showing spots, rust, blight, or yellowing:

1. **Delayed Specialist Access:** Plant pathologists and Krishi Vigyan Kendra (KVK) experts are not always reachable in the first critical 24–48 hours of disease onset.
2. **Language & Literacy Barriers:** Most agricultural diagnostics and ML prototypes are English-only and text-heavy, excluding farmers who prefer **Hindi** and **spoken audio guidance**.
3. **Unsafe & Unverified Advice:** Generic online searches often suggest hazardous pesticide mixing recipes or unverified chemical dosages.
4. **Dishonest AI Prototypes:** Many student/demo classifiers force invalid labels onto unsupported crops or disguise hardcoded mock predictions as real AI outputs.

**FarmSense AI solves all four** through real local Vision Transformer inference, an honest crop-scope guard, an explicit Demo Sandbox, bilingual Hindi/English solutions + neural voice playback, and hard-coded chemical-dosage safety blocks.

---

## ⚙️ How It Works

1. **Input Capture:** The user selects an active crop (`Rice`, `Wheat`, `Corn`, `Potato`, `Cotton`, or `Soybean`) and uploads a leaf photo (`JPG/PNG`), captures one via live camera, types/picks a field symptom, or asks a question by text/voice.
2. **Honest Scope Routing:**
   - **Rice, Wheat, Corn & Potato** route to the local pretrained **Hugging Face Vision Transformer (`wambugu71/crop_leaf_diseases_vit`)** for real softmax classification and `Invalid` image filtering.
   - **Cotton & Soybean** route to a user-provided **Teachable Machine Keras model** (`model/model.h5`) if installed, or transparently fall back to **Gemini Vision Advisory** / **Offline Knowledge Base** without ever fabricating a fake classifier label.
   - **Demo Simulation Mode** is isolated in its own sandbox and permanently stamped with an amber **`DEMO MOCK`** banner.
3. **Actionable Bilingual Solution Engine:** Results are paired with **Immediate 24–48h Field Actions** (e.g., stopping excess urea, adjusting water depth, nutrient checks) and **Safe Organic / IPM Steps** in English or Devanagari Hindi.
4. **Streaming AI & Voice Playback:** Interactive follow-up questions stream live via Google Gemini (`thinking_budget=0` + 12s HTTP timeout) with automatic offline fallback, and any advice can be heard via **Hindi (`hi-IN-SwaraNeural`) / English (`en-IN-NeerjaNeural`)** neural speech or offline `.wav` synthesis.

---

## ✨ Key Features

| Capability | Details |
| :--- | :--- |
| **🔬 Real ML Leaf Detection** | Local PyTorch + Hugging Face ViT (`wambugu71/crop_leaf_diseases_vit`) across 13 classes (Rice, Wheat, Corn, Potato + `Invalid` check), with SVG radial confidence gauges & top-class probability bars. |
| **🛡️ Real vs. Advisory vs. Demo Isolation** | Unmistakable color-coded verification banners (**Green:** `REAL MODEL`, **Blue:** `ADVISORY`, **Amber:** `DEMO MOCK`, **Slate:** `OFFLINE GUIDE`). |
| **🎯 Custom Symptom-to-Solution Advisor** | Interactive symptom matcher for **Rice** (*Leaf Blast, Brown Spot, Bacterial Blight, Sheath Blight, Leaf Folder*) and all 6 crops, returning immediate & organic solutions in English or Hindi. |
| **🌐 Full Bilingual UI (`English` & `हिन्दी`)** | Centralized `i18n.py` translation layer covering navigation, KPIs, leaf scan reports, look-alike confusion warnings, assistant prompts, and architecture docs. |
| **🔊 Neural Voice Assistance** | Natural Hindi & Indian English speech via `edge-tts` (bounded 10-item MD5 cache), offline Windows `pyttsx3` `.wav` fallback, Browser Web Speech API, and microphone recording (`st.audio_input`). |
| **💬 Scan-Aware Streaming Chat** | Multi-turn Gemini chat (`gemini-3.5-flash-lite` / `gemini-3.8-flash`) linked to your latest leaf scan, featuring follow-up suggestion chips, inline session API key setup, and chemical-dosage safety blocks. |
| **🎨 Modern Light/Dark UI** | Custom CSS design system (`ui_styles.py`) with high-contrast Light/Dark themes, animated gradient hero, colorful icon badges, scroll-driven reveal animations, and collapsed diagnostics sidebar. |
| **⚡ Fast Cold-Start Engineering** | Uses `importlib.util.find_spec` for `1.79 ms` startup diagnostics instead of eager `torch`/`transformers` imports, keeping cold initial page load around `~1.5s`. |

---

## 🛠️ Technologies Used

- **Frontend & Design System:** `Streamlit >= 1.40`, custom CSS variables (`Light` / `Dark`), inline SVG gauges & botanical art, `st.popover`, `st.container(border=True)`
- **Computer Vision & ML:** `PyTorch`, `Hugging Face Transformers` (`wambugu71/crop_leaf_diseases_vit`), `Pillow`, `NumPy`, optional `TensorFlow/Keras` (`model/model.h5`)
- **Generative AI:** `google-genai >= 1.10.0` (`gemini-3.5-flash-lite`, `gemini-3.8-flash`, `ThinkingConfig(thinking_budget=0)`, `HttpOptions(timeout=12000)`, token streaming, multimodal image & audio)
- **Voice & Audio:** `edge-tts` (`hi-IN-SwaraNeural`, `en-IN-NeerjaNeural`), `pyttsx3` (offline `.wav` fallback), Browser Web Speech API
- **Localization & Reliability:** Custom `i18n.py` (`en` / `hi`), offline agricultural dictionary (`crop_knowledge.py`), `@st.cache_resource`, `hashlib.md5` bounded cache
- **Testing:** `unittest` + `streamlit.testing.v1.AppTest`

---

## 🌍 Real-World Applications & Benefits

### Real-World Applications
- **On-Field Rapid Screening:** Farmers and agricultural volunteers can upload or capture leaf photos during field walks for fast preliminary triage.
- **Last-Mile Voice & Hindi Accessibility:** Spoken Hindi audio allows low-literacy or non-English-speaking farmers to hear actionable steps hands-free.
- **Look-Alike Nutrient vs. Disease Education:** Helps farmers differentiate fungal/bacterial spots from potassium, zinc, or nitrogen stress before buying unnecessary sprays.
- **Academic & KVK Extension Demonstrations:** Ready-to-present college capstone and extension training tool demonstrating responsible, safety-bounded agricultural AI.

### Engineering & Farmer Benefits
- **Works With or Without Cloud Keys:** Local ViT classification, custom Rice solutions, disease atlas, and offline fallback operate independently of cloud API availability.
- **Zero Unsafe Chemical Prescriptions:** Refuses to generate pesticide tank-mix ratios or ml/liter dosage instructions, reducing crop burn, soil harm, and health risks.
- **Transparent Confidence & Limitations:** Educates users that softmax confidence is not diagnostic accuracy and encourages confirmation with local **Krishi Vigyan Kendra (KVK)** officers.

---

## 🏗️ System Architecture

```mermaid
flowchart TB
    UI["Farmer Browser — Streamlit UI (Light/Dark + English/Hindi)"]
    UI --> NAV{"Active Module"}

    NAV -->|"Leaf Disease Check"| IMG["Pillow RGB Validation & Thumbnailing"]
    IMG -->|"Rice, Wheat, Corn, Potato"| VIT["Hugging Face ViT (REAL MODEL)"]
    IMG -->|"Cotton / Soybean + model.h5"| KER["Custom Keras Classifier (REAL MODEL)"]
    IMG -->|"Cotton / Soybean (no model)"| VIS["Gemini Vision / Offline Guide (ADVISORY)"]
    NAV -->|"Demo Sandbox"| DEMO["Simulated Demo Output (DEMO MOCK)"]

    VIT & KER & VIS & DEMO --> ADV["Bilingual Action Plan & Safety Guardrails"]
    NAV -->|"Crop Assistant & Voice"| CHAT["Scan-Aware Streaming Gemini AI / Offline Fallback"]
    NAV -->|"Disease Atlas"| GUIDE["Searchable 6-Crop Knowledge Base"]

    ADV & CHAT & GUIDE --> TTS["MD5-Cached Voice Engine (edge-tts Hindi/EN + pyttsx3)"]
```

### Repository Structure

```text
Farm-Sense-AI-/
├── app.py                  # Main Streamlit app, navigation, Light/Dark & i18n orchestration
├── config.py               # Model IDs, supported crops, disclaimers & safety system rules
├── crop_knowledge.py       # Bilingual disease atlas, Rice solution engine & dosage guardrails
├── gemini_service.py       # Cached Gemini client, 12s timeout, streaming chat, vision & audio
├── i18n.py                 # Centralized English & Devanagari Hindi UI dictionary
├── leaf_classifier.py      # Real ViT inference, optional Keras loader & Demo Mock isolation
├── ui_styles.py            # Light/Dark CSS variable tokens, SVG gauges & scroll animations
├── voice_assistant.py      # edge-tts Hindi/EN neural TTS, pyttsx3 .wav & Web Speech widget
├── tests/
│   └── test_farmsense.py   # Unit + Streamlit AppTest verification suite (8 automated tests)
├── model/
│   └── README.txt          # Instructions for optional Teachable Machine Keras model
├── .streamlit/
│   └── config.toml         # Streamlit base theme & headless server configuration
├── requirements.txt        # Python dependencies
├── run_app.bat             # One-click Windows launcher (auto-creates .venv & D:/local cache)
├── run_app.ps1             # PowerShell launcher
├── .env.example            # Template for optional GEMINI_API_KEY
└── .gitignore              # Excludes .env, .venv, .cache, and local artifacts
```

---

## 🖼️ Application Showcase (Live App)

> **Try it live right now:** **[https://farmsence.streamlit.app/](https://farmsence.streamlit.app/)** *(no static image screenshots are bundled in the repo; all 5 views below are live in the deployed app)*

1. **Farmer Dashboard (`Farmer Dashboard` / `किसान डैशबोर्ड`):** Animated gradient hero, 4 KPI cards, quick-launch tiles, weekly scouting protocol, severity-tagged leaf watch cards, collapsible **Custom Symptom-to-Solution Advisor**, and recent scan timeline.
2. **Leaf Disease Check (`Leaf Disease Check` / `पत्ती रोग जांच`):** Upload or live-camera input, honest crop-scope indicator, color-coded verdict badge, SVG radial confidence gauge, top-class probability bars, bilingual solution, voice playback, and Demo Simulation Sandbox.
3. **Crop Assistant & Voice (`Crop Assistant & Voice` / `कृषि व वॉयस सहायक`):** Inline Gemini API key setup/test, scan-linked chat context, streaming replies, voice audio recorder, safety-guarded quick prompts, and 1-click follow-up chips.
4. **Crop Disease Guide (`Crop Disease Guide` / `रोग एवं समाधान गाइड`):** Keyword search, pathogen-type filter (`Fungal`, `Bacterial`, `Viral`, `Oomycete`), 2-column disease cards with look-alike comparisons, and compact `🔊 Listen` popovers.
5. **About & Architecture (`About & Architecture` / `प्रोजेक्ट विवरण`):** Interactive 4-stage pipeline, tech stack summary, 3-minute viva demo flow, and transparent limitations.

---

## 🚀 Installation & Local Setup

### Option 1: One-Click Windows Launcher
```bat
:: Double-click run_app.bat in the project folder, or run:
run_app.bat
```
This automatically creates `.venv`, installs dependencies, isolates Hugging Face caches inside `.cache/`, and launches `http://localhost:8501`.

### Option 2: Manual Cross-Platform Setup
```bash
# 1. Clone the repository
git clone https://github.com/mjpatel043-hash/Farm-Sense-AI-.git
cd Farm-Sense-AI-

# 2. Create and activate a virtual environment
python -m venv .venv
# Windows (PowerShell):
.\.venv\Scripts\Activate.ps1
# macOS / Linux:
source .venv/bin/activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. (Optional) Enable live Gemini streaming chat, Cotton/Soybean Vision & Voice STT
cp .env.example .env
# Edit .env and add: GEMINI_API_KEY=your_google_ai_studio_key

# 5. Launch the app
streamlit run app.py
```

---

## 📖 Usage Instructions

1. **Switch Language & Theme Anytime:** Use **`🌐 हिन्दी / English`** and **`🌙 Dark / ☀️ Light`** in the top-right bar.
2. **Screen a Leaf Photo:** Go to **Leaf Disease Check**, pick your crop (`Rice`, `Wheat`, `Corn`, `Potato`, `Cotton`, or `Soybean`), upload a single-leaf daylight photo, and click **Analyze Leaf & Get Solution**.
3. **Get Custom Solutions Without a Photo:** Expand the **Custom Symptom-to-Solution Advisor** on the Dashboard (or bottom of Leaf Check), select a Rice symptom or type your own problem in English/Hindi, and listen via the audio player.
4. **Chat or Speak to Crop Assistant:** Open **Crop Assistant & Voice**. If deploying on Streamlit Cloud without `Secrets`, expand **🔑 Connect & Test Gemini API Key** to test a key in-session, or type/record a question directly.
5. **Optional Custom Cotton/Soybean Classifier:** Export a Keras model from Google Teachable Machine (`model.h5` + `labels.txt`), place both inside `model/`, and install `tensorflow`.

---

## 🧪 Testing & Verification

Run the automated test suite covering `i18n` parity, Rice bilingual solutions, dosage guardrails, real ViT inference, Demo isolation, Hindi speech sanitization, and Streamlit `AppTest` navigation:

```bash
python -m unittest discover -s tests -v
```

---

## ☁️ Cloud Deployment (Streamlit Community Cloud)

1. Sign in at **[share.streamlit.io](https://share.streamlit.io)** with GitHub.
2. Select repository **`mjpatel043-hash/Farm-Sense-AI-`**, branch **`main`**, and main file **`app.py`**.
3. Under **Advanced settings**, choose Python **3.11 / 3.12** and add your key in **Secrets**:
   ```toml
   GEMINI_API_KEY = "your_api_key_here"
   ```
4. Click **Deploy**.

---

## 🔭 Future Scope

- **Dedicated Field-Trained Models:** Fine-tune lightweight vision models (MobileNetV3 / ViT) on verified field imagery for **Cotton, Soybean, Pulses, and Vegetables**.
- **More Regional Indian Languages:** Expand UI, disease guides, and neural voice output to **Gujarati, Marathi, Punjabi, Telugu, and Tamil**.
- **Hyperlocal Weather & KVK Directory:** Integrate district-level humidity/rain disease-risk alerts and one-click nearest **Krishi Vigyan Kendra (KVK)** contact lookup.
- **Offline-First Mobile / PWA Experience:** Package as a low-bandwidth Progressive Web App with quantized on-device TFLite/ONNX inference for zero-connectivity villages.

---

> **Agricultural Disclaimer:** FarmSense AI is an educational decision-support prototype and **not** a certified agricultural diagnostic system. Always verify crop diagnosis and treatment decisions with your nearest **Krishi Vigyan Kendra (KVK)** or licensed agricultural extension officer.
