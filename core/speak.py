from gtts import gTTS
from playsound import playsound
import os
import uuid

def speak(text):
    print("Assistant:", text)

    filename = f"voice_{uuid.uuid4()}.mp3"

    tts = gTTS(text=text, lang='en')
    tts.save(filename)

    playsound(filename)

    os.remove(filename)