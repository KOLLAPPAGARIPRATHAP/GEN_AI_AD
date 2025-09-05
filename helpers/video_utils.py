# helpers/video_utils.py
import os
import requests
from pathlib import Path
from moviepy.editor import concatenate_videoclips, VideoFileClip
from dotenv import load_dotenv

load_dotenv()
PIKA_API_KEY = os.getenv("PIKA_API_KEY")

def generate_video_for_asset(image_path, ad_copy, output_path="output.mp4"):
    """
    Send image + ad copy prompt to Pika Labs API and download generated video.
    """
    url = "https://api.pika.art/v1/videos"  # Example Pika endpoint

    headers = {"Authorization": f"Bearer {PIKA_API_KEY}"}
    files = {"image": open(image_path, "rb")}
    data = {"prompt": ad_copy, "aspect_ratio": "1:1"}

    response = requests.post(url, headers=headers, files=files, data=data)
    response.raise_for_status()

    video_url = response.json().get("video_url")
    if not video_url:
        raise ValueError("No video_url returned from Pika API")

    # Download video
    r = requests.get(video_url, stream=True)
    with open(output_path, "wb") as f:
        for chunk in r.iter_content(1024):
            f.write(chunk)

    return output_path


def merge_videos(video_paths, output_path="final_ad.mp4"):
    """
    Merge multiple mp4 videos into one.
    """
    clips = [VideoFileClip(v) for v in video_paths]
    final = concatenate_videoclips(clips, method="compose")
    final.write_videofile(output_path, codec="libx264", audio_codec="aac")
    return output_path
