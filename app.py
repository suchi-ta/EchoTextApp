import streamlit as st
import speech_recognition as sr
from gtts import gTTS
import tempfile
import os

st.header("🎙️ EchoText App")
st.subheader(" Voice to Text ", divider=True)


tab1, tab2 = st.tabs(["🗣️ Speech to Text", "💬 Text to Speech"])

with tab1:
    st.header("Upload an audio file (WAV/MP3)")
    audio_file = st.file_uploader("Upload Audio", type=["wav", "mp3"])
    
    if audio_file:
        temp_audio = tempfile.NamedTemporaryFile(delete=False, suffix=".wav")
        temp_audio.write(audio_file.read())
        temp_audio.close()

        recognizer = sr.Recognizer()
        with sr.AudioFile(temp_audio.name) as source:
            audio_data = recognizer.record(source)
            try:
                st.subheader("📝 Transcribed Text")
                st.success(recognizer.recognize_google(audio_data))
            except sr.UnknownValueError:
                st.error("Could not understand audio.")
            except sr.RequestError as e:
                st.error(f"API error: {e}")
        
        os.unlink(temp_audio.name)

with tab2:
    st.header("Enter text to synthesize")
    user_text = st.text_area("Text to Speak", "Hello, welcome to EchoText App!")

    if st.button("Convert to Audio"):
        tts = gTTS(text=user_text, lang='en')
        with tempfile.NamedTemporaryFile(delete=False, suffix=".mp3") as tts_fp:
            tts.save(tts_fp.name)
            st.audio(tts_fp.name, format="audio/mp3")
