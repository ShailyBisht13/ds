# voice_output.py — FIXED DICTIONARY ERROR

import os
from gtts import gTTS
from pydub import AudioSegment
from pydub.playback import play
import uuid

# FFmpeg Paths
AudioSegment.ffmpeg = r"C:\ffmpeg-7.1.1-full_build\bin\ffmpeg.exe"
AudioSegment.ffprobe = r"C:\ffmpeg-7.1.1-full_build\bin\ffprobe.exe"

def speak(text, lang="en"):
    try:
        # 🔥 Convert ANY object (dict, list, int) into a string
        if isinstance(text, (dict, list)):
            text = str(text)

        # 🔥 Avoid NoneType errors
        if text is None:
            text = "I cannot speak empty text."

        text = text.strip()

        filename = f"voice_{uuid.uuid4()}.mp3"
        tts = gTTS(text=text, lang=lang)
        tts.save(filename)

        sound = AudioSegment.from_mp3(filename)
        play(sound)

        os.remove(filename)

    except Exception as e:
        print("Voice Output Error:", e)
