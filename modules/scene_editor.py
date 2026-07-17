import streamlit as st
import os
from moviepy.video.io.VideoFileClip import VideoFileClip

UPLOAD_FOLDER = "uploads"

def scene_editor():

    st.header("✂ Scene Selection")

    videos = []

    if os.path.exists(UPLOAD_FOLDER):
        videos = [
            file for file in os.listdir(UPLOAD_FOLDER)
            if file.endswith((".mp4", ".mov", ".avi", ".mkv", ".webm", ".mpeg"))
        ]

    if len(videos) == 0:
        st.warning("No uploaded videos found.")
        return

    selected_video = st.selectbox(
        "Select Video",
        videos
    )

    video_path = os.path.join(UPLOAD_FOLDER, selected_video)

    clip = VideoFileClip(video_path)

    st.video(video_path)

    st.write(f"Duration : {clip.duration:.2f} seconds")

    start = st.slider(
        "Start Time",
        0.0,
        float(clip.duration),
        0.0
    )

    end = st.slider(
        "End Time",
        0.0,
        float(clip.duration),
        float(clip.duration)
    )

    if start >= end:
        st.error("End time must be greater than start time.")
        return

    st.success(f"Selected Clip : {start:.2f}s → {end:.2f}s")
