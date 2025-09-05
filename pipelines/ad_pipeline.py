#pipelines/ad_pipeline.py
from story_pipeline import generate_stories_from_images
from video_pipeline import generate_videos_from_stories

def run_full_pipeline(image_paths):
    """
    Orchestrates full pipeline:
    1. Images -> Stories
    2. Stories -> Videos
    3. Videos -> Final Advertisement
    """
    print("[PIPELINE] Starting Story Generation...")
    stories = generate_stories_from_images(image_paths)

    print("[PIPELINE] Starting Video Generation...")
    final_video = generate_videos_from_stories(stories)

    print("[PIPELINE] Completed. Final Ad Ready!")
    return final_video
