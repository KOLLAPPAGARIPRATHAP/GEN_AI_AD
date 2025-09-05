# __init__.py
import os
from pathlib import Path

# Base storage directory
BASE_STORAGE = Path("genai_ad_creator/storage")

# Subdirectories
UPLOADS_DIR = BASE_STORAGE / "uploads"
STORIES_DIR = BASE_STORAGE / "stories"
VIDEOS_DIR = BASE_STORAGE / "videos"
FINAL_ADS_DIR = BASE_STORAGE / "final_ads"

def init_storage():
    """Create all storage folders if not exist."""
    for folder in [UPLOADS_DIR, STORIES_DIR, VIDEOS_DIR, FINAL_ADS_DIR]:
        folder.mkdir(parents=True, exist_ok=True)

# Initialize on import
init_storage()
