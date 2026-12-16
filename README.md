# 🌿 FarmSense AI

[![Live App](https://img.shields.io/badge/Live%20Demo-Streamlit%20Cloud-10B981?style=for-the-badge&logo=streamlit&logoColor=white)](https://farmsence.streamlit.app/)
[![GitHub Repo](https://img.shields.io/badge/GitHub-Farm--Sense--AI---0F2417?style=for-the-badge&logo=github)](https://github.com/mjpatel043-hash/Farm-Sense-AI-)

**Live Deployment:** **https://farmsence.streamlit.app/**  
**GitHub Repository:** **https://github.com/mjpatel043-hash/Farm-Sense-AI-**

**Bilingual (English & हिन्दी) Crop Leaf Disease Screening, Custom Farmer Solutions, and Voice-Enabled Agricultural Assistant**

FarmSense AI is an accessible, safety-first web application designed to help small and marginal farmers screen crop leaf photos early, understand look-alike symptoms, get immediate practical solutions, and listen to guidance aloud in **Hindi** or **English**.

---

## ✨ Key Features

- **Real Image-Based Disease Detection:**
  - Built-in **Hugging Face Vision Transformer (`wambugu71/crop_leaf_diseases_vit`)** via PyTorch for **Rice, Wheat, Corn, and Potato** (including `Invalid` image detection).
  - Optional drop-in support for custom **Teachable Machine Keras models** (`model/model.h5` + `model/labels.txt`).
- **Strict Real vs. Advisory vs. Demo Transparency:**
  - 🟢 **Verified Real ML Prediction:** Actual local neural network probabilities with an SVG radial confidence gauge and top-class breakdown bars.
  - 🔵 **AI Visual Advisory:** Optional Google Gemini multimodal screening for **Cotton & Soybean** (explicitly labeled not a trained classifier).
  - 🟠 **Simulated Demo Sandbox:** Clearly badged mock walkthrough mode for classroom/viva presentations without confusing demo data for real predictions.
- **Custom Symptom-to-Solution Advisor (Rice & Major Crops):**
  - Tailored immediate actions (24–48 hours), safe organic/nutrient care, and preventive steps for **Rice Leaf Blast, Brown Spot, Bacterial Leaf Blight, Sheath Blight, Leaf Folder**, plus Wheat, Corn, Potato, Cotton, and Soybean.
- **Bilingual UI & Neural Voice Assistance (`English` & `हिन्दी`):**
  - One-click **`🌐 हिन्दी / English`** toggle across every page, disease card, and solution.
  - Natural neural speech playback via **`edge-tts`** (`hi-IN-SwaraNeural` & `en-IN-NeerjaNeural`) with offline **`pyttsx3`** `.wav` fallback, Browser Web Speech API, and voice audio recording (`st.audio_input`).
- **Farmer-Friendly Dashboard & Searchable Disease Atlas:**
  - Light/Dark mode toggle, weekly scouting protocols, pathogen-type filter, look-alike nutrient confusion checks, and session scan timeline.
- **Agricultural Safety Guardrails:**
  - Strictly blocks dangerous pesticide mixing recipes and unsupported chemical dosage prescriptions, directing farmers to local **Krishi Vigyan Kendra (KVK)** experts.

---

## 🛠️ Technologies Used

| Layer | Technology | Purpose |
| :--- | :--- | :--- |
| **Frontend & UI System** | Streamlit (`>=1.40`), Custom CSS (`ui_styles.py`), SVG | Light/Dark themes, responsive cards, radial gauges, scroll animations |
| **Localization (`i18n`)** | Python dictionary (`i18n.py`) | Complete English & Devanagari Hindi UI translation |
| **Image Preprocessing** | Pillow (PIL), NumPy | Image validation, RGB conversion, thumbnail resizing |
| **Built-in Vision ML** | PyTorch + Hugging Face `transformers` | Local ViT leaf classification (`wambugu71/crop_leaf_diseases_vit`) |
| **Custom Local Model** | TensorFlow / Keras (optional) | Supports user-exported Teachable Machine `model/model.h5` |
| **Generative AI & Voice STT** | Google Gemini SDK (`google-genai`) | Streaming multi-turn Q&A (`thinking_budget=0`), vision screening & audio Q&A |
| **Voice Output (TTS)** | `edge-tts`, `pyttsx3`, Web Speech API | Hindi & English neural speech + offline `.wav` fallback |
| **Offline Reliability** | Curated Knowledge Base (`crop_knowledge.py`) | Instant offline disease solutions and safety guardrails |

---

## 🌍 Real-World Applications & Benefits

### Real-World Applications
- **Early Field Scouting:** Farmers and agri-extension workers can screen leaf spots, rusts, and blights on-site via file upload or live camera.
- **Rural Digital Literacy Bridge:** Bilingual Hindi/English text paired with natural voice readout helps farmers who prefer listening over reading technical English.
- **Agri-Education & KVK Triage:** Helps agricultural students and field advisors distinguish fungal/bacterial spots from look-alike potassium, zinc, or nitrogen deficiencies before visiting a KVK lab.

### Core Benefits
- **Zero Vendor Lock-in & Offline Resilience:** Core ViT classification, disease atlas, custom Rice solutions, and English `.wav` TTS continue working even without a cloud API key.
- **Safe by Design:** Prevents harmful chemical over-application or unsafe tank-mix advice.
- **Transparent AI:** Never fabricates accuracy metrics or forces Rice/Wheat labels onto unsupported crops like Cotton or Soybean.

---

## 🏗️ System Architecture

```mermaid
flowchart LR
    U["Farmer Browser (Streamlit UI)"] --> I["Leaf Photo / Camera / Crop"]
    I --> P["Pillow RGB Preprocessing"]
    P -->|"Rice, Wheat, Corn, Potato"| VIT["Local Hugging Face ViT (REAL MODEL)"]
    P -->|"Cotton / Soybean + model.h5"| KER["Custom Keras Model (REAL MODEL)"]
    P -->|"Cotton / Soybean (no model)"| VIS["Gemini Vision / Offline Guide (ADVISORY)"]
    U -->|"Demo Button"| DEMO["Simulated Demo Sandbox (DEMO MOCK)"]
    VIT & KER & VIS --> SOL["Bilingual Solution & Safety Guardrail"]
    U -->|"Chat / Voice Input"| CHAT["Streaming Gemini AI or Offline Knowledge Base"]
    CHAT & SOL --> TTS["Hindi + English Voice Output (edge-tts / pyttsx3)"]
```

---

## 📁 Project Structure

```text
├── app.py                  # Main Streamlit application & page router
├── config.py               # Central constants, model IDs, disclaimers & safety rules
├── crop_knowledge.py       # Bilingual disease atlas, Rice solution engine & guardrails
├── gemini_service.py       # Cached Gemini client, streaming chat, vision & audio Q&A
├── i18n.py                 # English & Hindi UI translation dictionary
├── leaf_classifier.py      # Real ViT inference, optional Keras & explicit Demo mode
├── ui_styles.py            # Light/Dark CSS variables, SVG gauges & scroll animations
├── voice_assistant.py      # edge-tts Hindi/English neural TTS, pyttsx3 & Web Speech
├── requirements.txt        # Python dependencies
├── run_app.bat / .ps1      # One-click Windows local launchers
├── .env.example            # Template for optional GEMINI_API_KEY
├── .streamlit/config.toml  # Streamlit theme configuration
├── model/README.txt        # Instructions for optional Teachable Machine Keras export
└── tests/test_farmsense.py # Automated unit & Streamlit AppTest suite
```

---

## 🚀 Setup & Run Locally

### Option 1: One-Click Launcher (Windows)
Double-click **`run_app.bat`** (or run `.\run_app.ps1` in PowerShell). It creates/uses `.venv`, keeps Hugging Face caches inside `.cache/`, and launches `http://localhost:8501`.

### Option 2: Manual Setup
```bash
# 1. Clone repository and enter folder
git clone https://github.com/mjpatel043-hash/Farm-Sense-AI-.git
cd Farm-Sense-AI-

# 2. Create and activate virtual environment
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS / Linux:
source .venv/bin/activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. (Optional) Configure Gemini API key for live streaming chat & audio Q&A
cp .env.example .env
# Edit .env and add: GEMINI_API_KEY=your_api_key_here

# 5. Launch application
streamlit run app.py
```

---

## 🧪 Running Tests

```bash
python -m unittest discover -s tests -v
```

---

## ☁️ Deploying to Streamlit Community Cloud (Free)

1. Push this repository to GitHub (never commit `.env` — it is excluded in `.gitignore`).
2. Sign in to [share.streamlit.io](https://share.streamlit.io) and click **New app**.
3. Select your repository, branch `main`, and main file `app.py`.
4. *(Optional)* Add `GEMINI_API_KEY = "your_key"` under **Advanced settings → Secrets**.
5. Click **Deploy**.

---

## 🔭 Future Scope

- Train and benchmark dedicated field-image models for **Cotton, Soybean, Pulses, and Vegetables**.
- Add additional regional Indian languages (**Gujarati, Marathi, Punjabi, Telugu, Tamil**) with offline regional voice packs.
- Integrate district-level live weather alerts and nearby **Krishi Vigyan Kendra (KVK)** directory lookup.
- Package as a lightweight Progressive Web App (PWA) or mobile client for low-bandwidth rural networks.

---

> **Disclaimer:** FarmSense AI is an educational decision-support prototype and not a certified agronomic diagnostic tool. Always verify field diagnosis and chemical treatments with your nearest **Krishi Vigyan Kendra (KVK)** or agricultural extension officer.
