#!/usr/bin/env python3
import os
import sys
from pathlib import Path

try:
    import pyttsx3
    PYTTSX3_AVAILABLE = True
except ImportError:
    PYTTSX3_AVAILABLE = False

CHARACTER_VOICES = {
    "rocky": {"voice_id": None, "rate": 150, "volume": 0.9, "language": "hi-in"},
    "monty": {"voice_id": None, "rate": 145, "volume": 0.85, "language": "en-in"},
    "golu": {"voice_id": None, "rate": 155, "volume": 0.9, "language": "hi-in"},
    "bunty": {"voice_id": None, "rate": 148, "volume": 0.88, "language": "hi-en"},
}

def initialize_tts():
    if not PYTTSX3_AVAILABLE:
        print("[WARNING] pyttsx3 not available")
        return None
    engine = pyttsx3.init()
    engine.setProperty('rate', 150)
    engine.setProperty('volume', 0.9)
    return engine

def generate_voice_audio(text, character="bunty", output_path=None):
    engine = initialize_tts()
    if engine is None:
        if output_path:
            with open(output_path, 'w', encoding='utf-8') as f:
                f.write(text)
            return output_path
        return "voice_placeholder.txt"
    char_profile = CHARACTER_VOICES.get(character, CHARACTER_VOICES["bunty"])
    engine.setProperty('rate', char_profile["rate"])
    engine.setProperty('volume', char_profile["volume"])
    if output_path is None:
        output_path = f"voice_{character}.mp3"
    engine.save_to_file(text, output_path)
    engine.runAndWait()
    return output_path

