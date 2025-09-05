# pipelines/story_pipeline.py
import os
import json
from pathlib import Path

from helpers.image_utils import analyze_image
from helpers.story_generator import generate_ad_copy

OUTPUT_DIR = Path("outputs/stories")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

def generate_stories_from_images(image_paths, output_file="stories.json"):
    """
    Takes 5 image paths -> generates 5 advertising stories -> saves as JSON.
    """
    stories = []

    for idx, img_path in enumerate(image_paths, start=1):
        print(f"[INFO] Analyzing Image {idx}: {img_path}")
        description = analyze_image(img_path)

        print(f"[INFO] Generating Story {idx}...")
        story = generate_ad_copy(description)

        story_data = {
            "image": str(img_path),
            "description": description,
            "story": story
        }
        stories.append(story_data)

    output_path = OUTPUT_DIR / output_file
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(stories, f, indent=4, ensure_ascii=False)

    print(f"[SUCCESS] Stories saved at {output_path}")
    return stories
