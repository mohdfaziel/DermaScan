"""
DermaScan - ML Service API
FastAPI service for skin disease prediction (EfficientNetB0)
"""

from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.middleware.cors import CORSMiddleware
import tensorflow as tf
import numpy as np
import os
import json
from tensorflow.keras.applications.efficientnet import preprocess_input
from tensorflow.keras.preprocessing import image
from io import BytesIO
from PIL import Image

# ============================================================
# CONFIGURATION
# ============================================================
# IMPORTANT: Update to your latest saved model
MODEL_PATH = os.getenv("MODEL_PATH", "./models/efficientnet_model_2025-11-25_16-50-20.h5")

CLASS_NAMES_PATH = "./models/class_names.json"
IMAGE_SIZE = 224

# ============================================================
# FASTAPI INITIALIZATION
# ============================================================
app = FastAPI(
    title="DermaScan ML Service",
    description="AI-powered skin disease prediction API",
    version="2.0.0"
)

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
    allow_credentials=True
)

# Global model + classes
model = None
class_names = None

# ============================================================
# IMAGE PREPROCESSING
# ============================================================
def preprocess_image(file_bytes, target_size):
    """Load image → Resize → Convert → Preprocess for EfficientNet."""
    try:
        img = Image.open(BytesIO(file_bytes)).convert("RGB")
        img = img.resize((target_size, target_size))
        img_array = image.img_to_array(img)
        img_array = preprocess_input(img_array)
        return np.expand_dims(img_array, axis=0)
    except Exception as e:
        raise Exception(f"Image preprocessing failed: {str(e)}")

# ============================================================
# STARTUP: LOAD MODEL + LABELS
# ============================================================
@app.on_event("startup")
async def startup_event():
    global model, class_names

    print("\n🚀 Initializing DermaScan ML Service...")

    # Load model
    if not os.path.exists(MODEL_PATH):
        raise Exception(f"❌ Model not found: {MODEL_PATH}")

    print(f"📦 Loading model from {MODEL_PATH} ...")
    model = tf.keras.models.load_model(MODEL_PATH)
    print("✓ Model loaded successfully")

    # Load class names
    if os.path.exists(CLASS_NAMES_PATH):
        with open(CLASS_NAMES_PATH, 'r') as f:
            class_names = json.load(f)
        print(f"✓ Loaded {len(class_names)} class names")
    else:
        print("⚠ No class_names.json found")
        class_names = None

    print("✅ DermaScan ML Service Ready\n")

# ============================================================
# ROUTES
# ============================================================
@app.get("/")
async def root():
    return {
        "app": "DermaScan ML Service",
        "status": "running",
        "predict_endpoint": "/predict-image"
    }


@app.get("/health")
async def health():
    return {
        "model_loaded": model is not None,
        "num_classes": len(class_names) if class_names else 0
    }

# ============================================================
# PREDICTION ROUTE
# ============================================================
@app.post("/predict-image")
async def predict_image(file: UploadFile = File(...)):
    """Predict skin disease from an uploaded image."""

    if model is None:
        raise HTTPException(503, "Model not loaded")

    if not file.content_type.startswith("image/"):
        raise HTTPException(400, "Invalid file format")

    try:
        img_bytes = await file.read()
        processed = preprocess_image(img_bytes, IMAGE_SIZE)

        preds = model.predict(processed, verbose=0)
        pred_index = np.argmax(preds[0])
        confidence = float(preds[0][pred_index]) * 100

        # Label mapping
        pred_class = class_names[pred_index] if class_names else f"Class {pred_index}"

        # TOP-3 PREDICTIONS
        top3_idx = preds[0].argsort()[-3:][::-1]
        top3 = [
            {
                "class": class_names[i] if class_names else f"Class {i}",
                "confidence": round(float(preds[0][i]) * 100, 2)
            }
            for i in top3_idx
        ]

        return {
            "success": True,
            "predicted_class": pred_class,
            "confidence": round(confidence, 2),
            "top_3_predictions": top3
        }

    except Exception as e:
        raise HTTPException(500, f"Prediction failed: {str(e)}")

# ============================================================
# DEV MODE RUN
# ============================================================
if __name__ == "__main__":
    import uvicorn

    print(f"\n🚀 Starting DermaScan ML API on http://localhost:8000\n")

    uvicorn.run(app, host="0.0.0.0", port=8000)
