import os
import cv2
import streamlit as st

UPLOAD_FOLDER = "uploads"

# Create upload folder if it doesn't exist
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

def get_video_info(video_path):
    cap = cv2.VideoCapture(video_path)

    fps = cap.get(cv2.CAP_PROP_FPS)
    total_frames = cap.get(cv2.CAP_PROP_FRAME_COUNT)

    width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))

    duration = total_frames / fps if fps > 0 else 0

    cap.release()

    return duration, fps, width, height


def upload_videos():
    st.header("📤 Upload Videos")

    uploaded_files = st.file_uploader(
        "Choose one or more videos",
        type=["mp4", "mov", "avi", "mkv", "webm", "mpeg"],
        accept_multiple_files=True
    )

    if uploaded_files:

        for file in uploaded_files:

            save_path = os.path.join(UPLOAD_FOLDER, file.name)

            with open(save_path, "wb") as f:
                f.write(file.read())

            st.success(f"{file.name} uploaded successfully!")

            st.video(save_path)

            duration, fps, width, height = get_video_info(save_path)

            col1, col2, col3 = st.columns(3)

            col1.metric("Duration", f"{duration:.2f} sec")
            col2.metric("FPS", f"{fps:.2f}")
            col3.metric("Resolution", f"{width} x {height}")
