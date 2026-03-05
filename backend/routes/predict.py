from fastapi import APIRouter, UploadFile, File
import torch
import shutil
import os

from model.model_loader import model, device
from utils.preprocessing import preprocess_image

router = APIRouter()

CLASS_NAMES = [
    "No DR",
    "Mild",
    "Moderate",
    "Severe",
    "Proliferative DR"
]

@router.post("/predict")
async def predict(file: UploadFile = File(...)):

    # Create uploads folder if not exists
    os.makedirs("backend/uploads", exist_ok=True)

    # Save uploaded image
    file_path = f"backend/uploads/{file.filename}"
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    # Preprocess
    image = preprocess_image(file_path).to(device)

    # Inference
    with torch.no_grad():
        output = model(image)
        probs = torch.softmax(output, dim=1)
        pred_class = probs.argmax(dim=1).item()
        confidence = probs.max().item()

    return {
        "class_id": pred_class,
        "stage": CLASS_NAMES[pred_class],
        "confidence": round(confidence, 4)
    }
