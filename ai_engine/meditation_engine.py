# meditation_engine.py — FINAL VERSION (supports duration + script + ambience)

import os
import uuid
from gtts import gTTS
from pydub import AudioSegment
from pydub.playback import play

# FFmpeg paths (your environment)
AudioSegment.ffmpeg = r"C:\ffmpeg-7.1.1-full_build\bin\ffmpeg.exe"
AudioSegment.ffprobe = r"C:\ffmpeg-7.1.1-full_build\bin\ffprobe.exe"


def generate_meditation_audio(
        language="en",
        ambience="forest",
        duration_sec=30,
        script_text=None
):
    """
    Generate guided meditation audio with ambient nature sounds.
    Parameters:
        language: 'en' or 'hi'
        ambience: 'forest', 'rain', 'river', 'wind'
        duration_sec: meditation total duration in seconds
        script_text: custom meditation script (optional)
    """

    # -------------------------------
    # 1. Default meditation text
    # -------------------------------
    default_en = """
Close your eyes…
Take a deep breath in… and slowly exhale.
Relax your shoulders… soften your mind.
Let go of any tension…
Feel peaceful… calm… present.
"""

    default_hi = """
अपनी आँखें बंद करें…
गहरी सांस लें… और धीरे-धीरे छोड़ें।
अपने कंधों को ढीला छोड़ें… मन को शांत करें।
तनाव को जाने दें…
शांत… स्थिर… प्रसन्न महसूस करें।
"""

    if script_text is None:
        script_text = default_hi if language == "hi" else default_en

    # -------------------------------
    # 2. Generate TTS voice
    # -------------------------------
    temp_voice = f"voice_{uuid.uuid4()}.mp3"
    tts_lang = "hi" if language == "hi" else "en"

    gTTS(text=script_text, lang=tts_lang).save(temp_voice)

    voice = AudioSegment.from_mp3(temp_voice)

    # Extend voice to match duration
    target_ms = duration_sec * 1000
    if len(voice) < target_ms:
        repeat_times = target_ms // len(voice) + 1
        voice = voice * repeat_times

    voice = voice[:target_ms]  # cut exact duration

    # -------------------------------
    # 3. Ambient Sound Layer
    # -------------------------------
    ambient_files = {
        "forest": "sounds/forest.mp3",
        "rain": "sounds/rain.mp3",
        "river": "sounds/river.mp3",
        "wind": "sounds/wind.mp3"
    }

    ambience_file = ambient_files.get(ambience, ambient_files["forest"])

    if os.path.exists(ambience_file):
        ambient = AudioSegment.from_mp3(ambience_file) - 20  # reduce volume
        repeat_times = target_ms // len(ambient) + 1
        ambient = ambient * repeat_times
        ambient = ambient[:target_ms]

        final_audio = voice.overlay(ambient)
    else:
        final_audio = voice

    # -------------------------------
    # 4. Play meditation audio
    # -------------------------------
    play(final_audio)

    # -------------------------------
    # 5. Cleanup
    # -------------------------------
    os.remove(temp_voice)

    return {
        "status": "ok",
        "message": f"Meditation ({duration_sec}s) with {ambience} ambience started.",
        "language": language
    }
