"""
Image-based crop leaf disease detection module.

Supports:
1. Built-in Real Model: Hugging Face Vision Transformer (`wambugu71/crop_leaf_diseases_vit`)
   for Rice, Wheat, Corn, and Potato.
2. Optional Custom Local Model: Teachable Machine Keras export (`model/model.h5` + `model/labels.txt`)
   if placed by the user (e.g., for Cotton or Soybean).
3. Explicit Demo Simulation Mode: Clearly tagged `DEMO_SIMULATED` so real ML predictions and
   demo/mock outputs are never confused.
"""

from dataclasses import dataclass
import importlib.util
from typing import List, Optional, Tuple
from PIL import Image
import streamlit as st

from config import (
    CUSTOM_LABELS_PATH,
    CUSTOM_MODEL_PATH,
    HF_LEAF_MODEL_ID,
    LOCAL_VIT_SUPPORTED_CROPS,
)


@dataclass
class PredictionResult:
    success: bool
    # One of: "REAL_VIT", "REAL_KERAS", "DEMO_SIMULATED", "SCOPE_SKIPPED", "UNAVAILABLE"
    result_kind: str
    model_used: str
    is_real_prediction: bool
    raw_label: Optional[str] = None
    display_label: Optional[str] = None
    confidence: Optional[float] = None
    top_predictions: Optional[List[Tuple[str, float]]] = None
    crop_supported_by_vit: bool = True
    error_message: Optional[str] = None


@st.cache_resource(show_spinner=False)
def load_vit_model():
    try:
        import torch  # noqa: F401
        from transformers import AutoImageProcessor, AutoModelForImageClassification

        processor = AutoImageProcessor.from_pretrained(HF_LEAF_MODEL_ID)
        model = AutoModelForImageClassification.from_pretrained(HF_LEAF_MODEL_ID)
        model.eval()
        return processor, model, None
    except ImportError as exc:
        return None, None, f"Required ML libraries (`torch` / `transformers`) are not installed: {exc}"
    except Exception as exc:
        return None, None, (
            f"Could not load Vision Transformer ({HF_LEAF_MODEL_ID}). "
            f"Internet is needed for the first-time download. Details: {exc}"
        )


@st.cache_resource(show_spinner=False)
def load_custom_keras_model():
    if not (CUSTOM_MODEL_PATH.exists() and CUSTOM_LABELS_PATH.exists()):
        return None, [], "No custom model files in model/."
    try:
        import tensorflow as tf  # optional dependency for Teachable Machine exports

        model = tf.keras.models.load_model(CUSTOM_MODEL_PATH, compile=False)
        labels = [
            line.strip().split(" ", 1)[-1]
            for line in CUSTOM_LABELS_PATH.read_text(encoding="utf-8").splitlines()
            if line.strip()
        ]
        return model, labels, None
    except ImportError:
        return None, [], "Custom `model.h5` found, but `tensorflow` is not installed in this environment."
    except Exception as exc:
        return None, [], f"Failed to load custom Keras model: {exc}"


def check_local_model_availability() -> Tuple[bool, str]:
    if importlib.util.find_spec("torch") is not None and importlib.util.find_spec("transformers") is not None:
        return True, f"Ready (`{HF_LEAF_MODEL_ID}`)"
    return False, "ML libraries not installed"


def check_custom_keras_availability() -> Tuple[bool, str]:
    if not (CUSTOM_MODEL_PATH.exists() and CUSTOM_LABELS_PATH.exists()):
        return False, "Not installed (optional for Cotton/Soybean)"
    if importlib.util.find_spec("tensorflow") is not None:
        return True, "Custom `model/model.h5` ready"
    return False, "`model/model.h5` present (install `tensorflow` to run)"


def _run_keras_inference(image: Image.Image) -> Optional[PredictionResult]:
    model, labels, err = load_custom_keras_model()
    if err or model is None or not labels:
        return None
    try:
        import numpy as np

        x = image.convert("RGB").resize((224, 224))
        arr = np.asarray(x, dtype=np.float32)
        arr = (arr / 127.5) - 1.0
        probs = model.predict(np.expand_dims(arr, 0), verbose=0)[0]
        pairs = [
            (labels[i] if i < len(labels) else f"Class_{i}", float(probs[i]))
            for i in range(len(probs))
        ]
        pairs.sort(key=lambda item: item[1], reverse=True)
        best_label, best_conf = pairs[0]
        return PredictionResult(
            success=True,
            result_kind="REAL_KERAS",
            model_used="Custom Teachable Machine Keras (`model/model.h5`)",
            is_real_prediction=True,
            raw_label=best_label,
            display_label=best_label.replace("_", " "),
            confidence=best_conf,
            top_predictions=pairs[:3],
            crop_supported_by_vit=True,
        )
    except Exception as exc:
        return PredictionResult(
            success=False,
            result_kind="UNAVAILABLE",
            model_used="Custom Keras Classifier",
            is_real_prediction=False,
            crop_supported_by_vit=True,
            error_message=f"Custom Keras inference failed: {exc}",
        )


def classify_leaf_image(image: Image.Image, selected_crop: str) -> PredictionResult:
    """
    Run genuine local ML inference when a compatible trained model exists.
    Never invents or fabricates predictions.
    """
    # 1. If a custom Teachable Machine Keras model is installed and user picked Cotton/Soybean (or custom),
    # prefer it for crops outside the built-in ViT scope.
    if selected_crop not in LOCAL_VIT_SUPPORTED_CROPS:
        keras_res = _run_keras_inference(image)
        if keras_res is not None:
            return keras_res

        return PredictionResult(
            success=False,
            result_kind="SCOPE_SKIPPED",
            model_used="Built-in ViT Scope Guard",
            is_real_prediction=False,
            crop_supported_by_vit=False,
            error_message=(
                f"The built-in Vision Transformer (`{HF_LEAF_MODEL_ID}`) is trained only on "
                f"Rice, Wheat, Corn, and Potato — it is **not trained on {selected_crop}**. "
                "To keep predictions honest, FarmSense AI will never force a Rice/Wheat/Corn/Potato "
                f"label onto a {selected_crop} leaf."
            ),
        )

    # 2. Run built-in Hugging Face Vision Transformer on Rice, Wheat, Corn, Potato
    processor, model, load_error = load_vit_model()
    if load_error or processor is None or model is None:
        return PredictionResult(
            success=False,
            result_kind="UNAVAILABLE",
            model_used="Hugging Face ViT",
            is_real_prediction=False,
            crop_supported_by_vit=True,
            error_message=load_error or "Local Vision Transformer could not be initialized.",
        )

    try:
        import torch

        rgb_image = image.convert("RGB")
        inputs = processor(images=rgb_image, return_tensors="pt")
        with torch.no_grad():
            outputs = model(**inputs)
            probs = torch.nn.functional.softmax(outputs.logits, dim=-1)[0]

        top_k = min(3, len(probs))
        top_probs, top_indices = torch.topk(probs, k=top_k)

        id2label = model.config.id2label
        top_predictions: List[Tuple[str, float]] = []
        for score, idx in zip(top_probs.tolist(), top_indices.tolist()):
            label = id2label.get(idx, str(idx))
            top_predictions.append((label, float(score)))

        best_label, best_conf = top_predictions[0]
        return PredictionResult(
            success=True,
            result_kind="REAL_VIT",
            model_used=f"Hugging Face ViT ({HF_LEAF_MODEL_ID})",
            is_real_prediction=True,
            raw_label=best_label,
            display_label=best_label.replace("___", " — ").replace("_", " "),
            confidence=best_conf,
            top_predictions=top_predictions,
            crop_supported_by_vit=True,
        )
    except Exception as exc:
        return PredictionResult(
            success=False,
            result_kind="UNAVAILABLE",
            model_used="Hugging Face ViT",
            is_real_prediction=False,
            crop_supported_by_vit=True,
            error_message=f"Image inference failed: {exc}",
        )


def create_simulated_demo_result(selected_crop: str, scenario: str = "Suspected Disease") -> PredictionResult:
    """
    Explicitly marked DEMO / MOCK result for classroom or viva walkthroughs when
    demonstrating UI flow without an installed model (e.g., Cotton or Soybean).
    """
    demo_map = {
        "Rice": ("Rice___Leaf_Blast", "Rice — Leaf Blast (Demo Mock)", [("Rice___Leaf_Blast", 0.84), ("Rice___Brown_Spot", 0.11), ("Rice___Healthy", 0.05)]),
        "Wheat": ("Wheat___Yellow_Rust", "Wheat — Yellow Rust (Demo Mock)", [("Wheat___Yellow_Rust", 0.81), ("Wheat___Brown_Rust", 0.14), ("Wheat___Healthy", 0.05)]),
        "Corn": ("Corn___Gray_Leaf_Spot", "Corn — Gray Leaf Spot (Demo Mock)", [("Corn___Gray_Leaf_Spot", 0.79), ("Corn___Common_Rust", 0.15), ("Corn___Healthy", 0.06)]),
        "Potato": ("Potato___Early_Blight", "Potato — Early Blight (Demo Mock)", [("Potato___Early_Blight", 0.82), ("Potato___Late_Blight", 0.12), ("Potato___Healthy", 0.06)]),
        "Cotton": ("Cotton___Bacterial_Blight", "Cotton — Bacterial Blight (Demo Mock)", [("Cotton___Bacterial_Blight", 0.78), ("Cotton___Alternaria_Spot", 0.15), ("Cotton___Healthy", 0.07)]),
        "Soybean": ("Soybean___Rust", "Soybean — Rust (Demo Mock)", [("Soybean___Rust", 0.80), ("Soybean___Frogeye_Spot", 0.13), ("Soybean___Healthy", 0.07)]),
    }
    if scenario == "Healthy Sample":
        raw = f"{selected_crop}___Healthy"
        disp = f"{selected_crop} — Healthy (Demo Mock)"
        top3 = [(raw, 0.91), (f"{selected_crop}___Leaf_Spot", 0.06), ("Invalid", 0.03)]
        conf = 0.91
    else:
        raw, disp, top3 = demo_map.get(selected_crop, demo_map["Cotton"])
        conf = top3[0][1]

    return PredictionResult(
        success=True,
        result_kind="DEMO_SIMULATED",
        model_used="SIMULATED DEMO MODE (Mock Output — Not a Real Classifier)",
        is_real_prediction=False,
        raw_label=raw,
        display_label=disp,
        confidence=conf,
        top_predictions=top3,
        crop_supported_by_vit=False,
    )
