# app.py
import os
import uuid
import streamlit as st
from pathlib import Path

# Import your helpers
from config.settings import UPLOADS_DIR, VIDEOS_DIR, FINAL_ADS_DIR, MAX_IMAGES, VIDEO_RES, CLIP_LEN_SEC, VISION_MODEL, TEXT_MODEL
from helpers.image_utils import encode_image, analyze_image
from helpers.model_selector import resolve_asset_mode, needs_human_model
from helpers.story_generator import image_to_text, generate_ad_copy
from helpers.video_utils import generate_video_for_asset, merge_videos
from helpers.groq_client import get_groq_client
from moviepy.editor import ImageClip, TextClip, CompositeVideoClip, concatenate_videoclips

# Ensure dirs exist
for d in [UPLOADS_DIR, VIDEOS_DIR, FINAL_ADS_DIR]:
    os.makedirs(d, exist_ok=True)

st.set_page_config(page_title="GenAI Ad Creator", layout="centered")
st.title("🧠 GenAI Ad Creator")
st.write("Upload up to 5 product images → Generate ad copies → Create videos → Merge into one ad.")

# Upload images
uploaded_files = st.file_uploader(
    "Upload product images (max 5)", type=["png", "jpg", "jpeg", "webp"], accept_multiple_files=True
)

# Mode selection per image
modes = {}
if uploaded_files:
    st.subheader("Asset Modes")
    for idx, f in enumerate(uploaded_files[:MAX_IMAGES], start=1):
        modes[f.name] = st.selectbox(
            f"Image {idx}: {f.name}",
            ["Auto", "Plain asset", "Asset with model"],
            index=0,
        )

style = st.text_input("Ad style (optional)", value="modern")

if st.button("🚀 Generate Final Advertisement") and uploaded_files:
    client = get_groq_client()
    stories = []
    video_paths = []

    with st.spinner("Generating ads... this may take a while ⏳"):
        for idx, file in enumerate(uploaded_files[:MAX_IMAGES], start=1):
            # Save uploaded image
            unique_name = f"{uuid.uuid4().hex}_{file.name}"
            save_path = Path(UPLOADS_DIR) / unique_name
            with open(save_path, "wb") as f:
                f.write(file.getbuffer())

            # Step 1: Analyze image
            analysis = analyze_image(save_path)

            # Step 2: Resolve mode
            user_choice = modes[file.name].lower().replace(" ", "_") if modes[file.name] != "Auto" else ""
            final_mode = resolve_asset_mode(user_choice, analysis)

            # Step 3: Vision model → description
            try:
                b64 = encode_image(save_path)
                image_description = image_to_text(client, VISION_MODEL, b64)
            except Exception as e:
                image_description = f"[Fallback] category={analysis.get('detected_category')} (error: {e})"

            # Step 4: Generate ad copy
            try:
                ad_copy = generate_ad_copy(client, TEXT_MODEL, image_description, style=style)
            except Exception as e:
                ad_copy = f"[Fallback] Introducing {analysis.get('detected_category','Product')} — {image_description[:80]}"

            stories.append({"image": str(save_path), "description": image_description, "story": ad_copy, "mode": final_mode})

            # Step 5: Generate video
            vid_filename = f"ad_{idx}_{uuid.uuid4().hex}.mp4"
            out_vid_path = str(Path(VIDEOS_DIR) / vid_filename)
            try:
                generate_video_for_asset(str(save_path), ad_copy, final_mode, out_vid_path, duration=CLIP_LEN_SEC, resolution=VIDEO_RES)
                video_paths.append(out_vid_path)
            except Exception as e:
                st.error(f"Video generation failed for {file.name}: {e}")

        # Step 6: Merge videos
        if video_paths:
            merged_filename = f"final_ad_{uuid.uuid4().hex}.mp4"
            merged_path = str(Path(FINAL_ADS_DIR) / merged_filename)
            try:
                merge_videos(video_paths, merged_path)
            except Exception as e:
                st.error(f"Merging failed: {e}")
                merged_path = None
        else:
            merged_path = None

    # Show results
    st.success("✅ Generation complete!")
    st.subheader("Individual Videos")
    for vp in video_paths:
        st.video(vp)
        with open(vp, "rb") as f:
            st.download_button("Download", f, file_name=Path(vp).name)

    if merged_path:
        st.subheader("Final Merged Advertisement")
        st.video(merged_path)
        with open(merged_path, "rb") as f:
            st.download_button("Download Final Ad", f, file_name=Path(merged_path).name)
