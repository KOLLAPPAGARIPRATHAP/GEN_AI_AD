from moviepy.editor import ImageClip, concatenate_videoclips, AudioFileClip
import os

def generate_videos_from_stories(stories, output_dir="storage/videos", duration=5, music_path=None):
    os.makedirs(output_dir, exist_ok=True)
    video_paths = []

    for idx, story in enumerate(stories):
        image_path = story["image"]
        text = story["text"]

        # Create ImageClip (each image as short video)
        clip = ImageClip(image_path).set_duration(duration)  # Fix: must set duration

        # Optional: add text overlay
        txt_clip = (ImageClip(image_path)
                    .set_duration(duration)
                    .set_opacity(0)
                    .set_position(("center", "bottom")))

        final_clip = clip  # if you want text, composite with TextClip

        # Save video
        video_path = os.path.join(output_dir, f"video_{idx+1}.mp4")
        final_clip.write_videofile(video_path, fps=24)
        video_paths.append(video_path)

    # Merge all small videos
    final_output = os.path.join(output_dir, "final_ad.mp4")
    final_clip = concatenate_videoclips([ImageClip(v).set_duration(duration) for v in video_paths])

    # Add background music
    if music_path:
        audio = AudioFileClip(music_path).volumex(0.3)
        final_clip = final_clip.set_audio(audio)

    final_clip.write_videofile(final_output, fps=24)

    return final_output
