from PIL import Image
import torch
from transformers import CLIPProcessor, CLIPModel
import numpy as np

# --- Configuration ---
# Using a smaller, stable CLIP model for local testing. 
# For better accuracy, you might use larger models (e.g., openai/clip-vit-large-patch14) if VRAM allows.
MODEL_NAME = "openai/clip-vit-base-patch32"

def load_and_process_model(model_name: str = MODEL_NAME):
    """Loads the entire CLIP model and its associated processor."""
    if not model_name:
        model_name = MODEL_NAME
        
    print(f"Loading CLIP Model: {model_name}...")
    # 1. Load the model architecture weights
    model = CLIPModel.from_pretrained(model_name)
    # 2. Load the preprocessor (handles resizing, normalization, etc.)
    processor = CLIPProcessor.from_pretrained(model_name)
    print("Model and Processor loaded successfully.")
    return processor, model

def get_image_embedding(processor, model: CLIPModel, image_path: str) -> list[float]:
    """Embeds a local image file using the Image Encoder part of CLIP."""
    print("\n--- Embedding Image ---")
    # 1. Load the image
    try:
        image = Image.open(image_path).convert("RGB")
    except FileNotFoundError:
        raise FileNotFoundError(f"Image not found at path: {image_path}")

    # 2. Preprocess and Move to Device (GPU if available)
    inputs = processor(images=image, return_tensors="pt").to(model.device)
    
    # 3. Get the Image Encoder output
    with torch.no_grad():
        image_features = model.get_image_features(**inputs)

    # 4. Extract and convert to list
    embedding = image_features[0].cpu().numpy()
    return embedding.tolist()


def get_text_embedding(processor, model: CLIPModel, text: str) -> list[float]:
    """Embeds a text string using the Text Encoder part of CLIP."""
    print("\n--- Embedding Text ---")
    # 1. Process the text input
    inputs = processor(text=text, return_tensors="pt").to(model.device)
    
    # 2. Get the Text Encoder output
    with torch.no_grad():
        text_features = model.get
