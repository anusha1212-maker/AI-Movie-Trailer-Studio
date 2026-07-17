import streamlit as st
from config import APP_NAME, VERSION

st.set_page_config(
    page_title=APP_NAME,
    page_icon="🎬",
    layout="wide"
)

st.title("🎬 AI Movie Trailer Studio")

st.write(f"Version: {VERSION}")

st.markdown("---")

st.header("Welcome")

st.write("""
Create Hollywood-style movie trailers using AI.

Features:

- Upload Videos
- Trim Videos
- Add Images
- AI Narration
- Background Music
- Video Effects
- Export Trailer
""")

st.success("Project setup completed successfully!")
