# app.py
import streamlit as st
from helpers.AudioTranscriptionHelper import AudioTranscriptionHelper
from helpers.SummarizationHelper import SummarizationHelper
import os

st.set_page_config(page_title="AI Audio Suite", layout="wide")
st.markdown("""
<style>
    .block-container {
        padding-top: 2rem;
        padding-bottom: 2rem;
    }
    .stButton > button {
        width: 100%;
        font-weight: bold;
    }
    .stTextArea textarea {
        font-family: 'Courier New', Courier, monospace;
        font-size: 14px;
    }
</style>
""", unsafe_allow_html=True)

st.title("🧠🎧 AI Audio Intelligence Dashboard")
st.markdown("Upload your audio, transcribe it, format speaker turns, and summarize it using local LLMs like Phi-3.")

# Layout with 3 columns
left_col, right_col = st.columns([1, 2])

with left_col:
    uploaded_file = st.file_uploader("🎙️ Upload Audio", type=["mp3", "wav", "m4a"])
    model_name = st.selectbox("🧠 Choose LLM Model", ["phi3:latest", "mistral:latest", "llama3:latest"], index=0)

    if uploaded_file:
        temp_audio_path = f"temp_audio.{uploaded_file.name.split('.')[-1]}"
        with open(temp_audio_path, "wb") as f:
            f.write(uploaded_file.read())

        st.audio(temp_audio_path)

        if st.button("📝 Transcribe & Summarize"):
            with st.spinner("Transcribing audio..."):
                transcriber = AudioTranscriptionHelper()
                transcript = transcriber.transcribe(temp_audio_path)

            with st.spinner("Formatting transcript..."):
                from helpers.formatter import format_transcript  # optional module
                formatted = format_transcript(transcript)

            with st.spinner("Summarizing with LLM..."):
                summarizer = SummarizationHelper(model_name=model_name)
                summary = summarizer.summarize(transcript)

            st.session_state["transcript"] = transcript
            st.session_state["formatted"] = formatted
            st.session_state["summary"] = summary

with right_col:
    if "transcript" in st.session_state:
        st.subheader("📝 Full Transcript")
        st.text_area("Transcript", st.session_state["transcript"], height=200)

        st.subheader("👥 Formatted Dialog")
        st.text_area("Formatted Transcript", st.session_state["formatted"], height=200)

        st.subheader("📌 Summary")
        st.text_area("Summary", st.session_state["summary"], height=200)