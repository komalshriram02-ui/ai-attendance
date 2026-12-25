import librosa
import numpy as np
import streamlit as st
from resemblyzer import VoiceEncoder, preprocess_wav


@st.cache_resource
def load_encoder():
    return VoiceEncoder("cpu")


def get_voice_embedding(audio_file):
    audio_file.seek(0)
    wav, _ = librosa.load(audio_file, sr=16000)
    wav = preprocess_wav(wav)
    if len(wav) < 16000 * 2:
        return None
    return load_encoder().embed_utterance(wav).tolist()


def voice_similarity(known, new):
    return float(np.dot(known, new))