# config/settings.py
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# ========== API KEYS ==========
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

# ========== MODELS ==========
VISION_MODEL = "llava-v1.5-7b-4096-preview"   # For image → description
TEXT_MODEL = "meta-llama/llama-4-scout-17b-16e-instruct"  # For ad story

# ========== PIPELINE CONFIG ==========
MAX_IMAGES = 5
VIDEO_RES = (1080, 1080)     # Square (for Insta/FB ads)
CLIP_LEN_SEC = 6             # Each ad video length
TRANSITION_MS = 350
MUSIC_ENABLED = True

# ========== STORAGE PATHS ==========
BASE_DIR = os.path.dirname(os.path.dirname(__file__))

STORAGE_DIR = os.path.join(BASE_DIR, "storage")
UPLOADS_DIR = os.path.join(STORAGE_DIR, "uploads")
STORIES_DIR = os.path.join(STORAGE_DIR, "stories")
VIDEOS_DIR = os.path.join(STORAGE_DIR, "videos")
FINAL_ADS_DIR = os.path.join(STORAGE_DIR, "final_ads")

# Ensure folders exist
for folder in [STORAGE_DIR, UPLOADS_DIR, STORIES_DIR, VIDEOS_DIR, FINAL_ADS_DIR]:
    os.makedirs(folder, exist_ok=True)
