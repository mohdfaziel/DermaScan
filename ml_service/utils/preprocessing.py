"""
DermaScan - Image Preprocessing Utilities
"""

import numpy as np
from PIL import Image
import io

def preprocess_image(image_bytes, target_size=224):
    """
    Preprocess image for model prediction
    
    Args:
        image_bytes: Raw image bytes
        target_size: Target size for model input (default: 224)
    
    Returns:
        Preprocessed image array
    """
    # Open image from bytes
    image = Image.open(io.BytesIO(image_bytes))
    
    # Convert to RGB if necessary
    if image.mode != 'RGB':
        image = image.convert('RGB')
    
    # Resize image
    image = image.resize((target_size, target_size))
    
    # Convert to array and normalize
    image_array = np.array(image)
    image_array = image_array.astype('float32') / 255.0
    
    # Add batch dimension
    image_array = np.expand_dims(image_array, axis=0)
    
    return image_array


def load_class_names(class_names_path):
    """
    Load class names from JSON file
    
    Args:
        class_names_path: Path to class names JSON file
    
    Returns:
        List of class names
    """
    import json
    
    with open(class_names_path, 'r') as f:
        class_names = json.load(f)
    
    return class_names
