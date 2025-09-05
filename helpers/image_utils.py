# helpers/image_utils.py
import base64
from PIL import Image
from io import BytesIO

def encode_image(image_file):
    """Convert image file into base64 string."""
    image = Image.open(image_file)
    buffered = BytesIO()
    image.save(buffered, format="JPEG")
    return base64.b64encode(buffered.getvalue()).decode("utf-8")


def analyze_image(image_path):
    """
    Stub: Analyze image and detect if it contains a human model or just plain asset.
    TODO: Replace with proper vision model.
    """
    # Very simple heuristic: filename keywords
    filename = str(image_path).lower()
    if any(word in filename for word in ["tshirt", "shoe", "bag", "watch"]):
        return {"has_model": False, "detected_category": "product"}
    return {"has_model": True, "detected_category": "unknown"}
