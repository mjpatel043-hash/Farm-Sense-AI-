"""
Central configuration constants for FarmSense AI.
"""

import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
CACHE_DIR = BASE_DIR / ".cache"
HF_CACHE_DIR = CACHE_DIR / "huggingface"
CUSTOM_MODEL_DIR = BASE_DIR / "model"
CUSTOM_MODEL_PATH = CUSTOM_MODEL_DIR / "model.h5"
CUSTOM_LABELS_PATH = CUSTOM_MODEL_DIR / "labels.txt"

# Keep Hugging Face model cache inside the project folder on D: when not already overridden.
os.environ.setdefault("HF_HOME", str(HF_CACHE_DIR))
os.environ.setdefault("HF_HUB_DISABLE_SYMLINKS_WARNING", "1")

APP_TITLE = "FarmSense AI"
APP_SUBTITLE = "Crop Leaf Disease Screening, Farmer Dashboard & Safe Advisory"
APP_VERSION = "2.0.0 (College Demo Edition)"

# Crops supported in the UI (4 covered by built-in ViT + 2 primary starter crops)
SUPPORTED_CROPS = ["Rice", "Wheat", "Corn", "Potato", "Cotton", "Soybean"]

# Built-in Hugging Face Vision Transformer model & the crops it is actually trained on
HF_LEAF_MODEL_ID = "wambugu71/crop_leaf_diseases_vit"
LOCAL_VIT_SUPPORTED_CROPS = ["Rice", "Wheat", "Corn", "Potato"]

# Valid Google Gemini models tried in order when GEMINI_API_KEY is available
GEMINI_MODEL_CANDIDATES = [
    "gemini-3.5-flash-lite",
    "gemini-3.8-flash",
    "gemini-2.5-flash",
]

CONFIDENCE_WARNING_THRESHOLD = 0.55

MEDICAL_AGRI_DISCLAIMER = (
    "**Important Agricultural Disclaimer:** FarmSense AI is an educational decision-support prototype. "
    "AI predictions and visual screenings are **not definitive agricultural diagnoses**. "
    "Field lighting, leaf age, and nutrient deficiencies can look similar to plant diseases. "
    "Always verify with your nearest **Krishi Vigyan Kendra (KVK)** or local Agricultural Extension Officer "
    "before purchasing or applying any chemical treatment."
)

SAFETY_SYSTEM_RULES = """
You are FarmSense AI, a friendly, practical agricultural assistant helping small and marginal farmers.
Follow these strict rules in every response:
1. Use simple, clear language with short bullet points that are easy to understand and read aloud.
2. NEVER provide dangerous pesticide mixing instructions, tank-mix recipes, banned chemicals, or exact chemical dosage (ml/liter or g/acre) prescriptions.
3. Focus on safe agricultural practices: field scouting, sanitation, resistant varieties, drainage, crop rotation, spacing, and Integrated Pest Management (IPM).
4. If chemical management may be needed, advise the farmer to consult a certified local Krishi Vigyan Kendra (KVK) or agricultural extension officer for region-approved products and safe label dosages.
5. Be honest about uncertainty; never claim guaranteed diagnosis from a single photo or invent live weather/market data.
"""
