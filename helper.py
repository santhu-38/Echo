import pyttsx3
import pyautogui
import psutil
import pyjokes
import speech_recognition as sr
import json
import requests
import os
import time
from difflib import get_close_matches


engine = pyttsx3.init()
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[0].id)
# g = geocoder.ip('me')
g = None
data = json.load(open('data.json'))

def speak(audio) -> None:
        engine.say(audio)
        engine.runAndWait()

def screenshot():
    img = pyautogui.screenshot()

    folder = r'C:\Users\pitha\OneDrive\Pictures\Screenshots'

    if not os.path.exists(folder):
        os.makedirs(folder)

    filename = f"screenshot_{int(time.time())}.png"
    file_path = os.path.join(folder, filename)

    img.save(file_path)
    print(f"Saved at {file_path}")

import psutil

def cpu() -> None:
    print("DEBUG: Entered CPU function")

    usage = psutil.cpu_percent(interval=None)
    print("DEBUG: CPU usage fetched:", usage)

    speak(f"CPU usage is {usage} percent")

    battery = psutil.sensors_battery()
    print("DEBUG: Battery:", battery)

    if battery is not None:
        percent = battery.percent
        plugged = battery.power_plugged

        speak(f"Battery is at {percent} percent")

        if plugged:
            speak("Charger is connected")
        else:
            speak("Running on battery")

    else:
        speak("Battery information is not available")
def joke() -> None:
    for i in range(5):
        speak(pyjokes.get_jokes()[i])

def takeCommand() -> str:
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print('Listening...')
        r.pause_threshold = 1
        r.energy_threshold = 494
        r.adjust_for_ambient_noise(source, duration=1.5)
        audio = r.listen(source)

    try:
        print('Recognizing..')
        query = r.recognize_google(audio, language='en-in')
        print(f'User said: {query}\n')

    except Exception as e:

        print('Say that again please...')
        return 'None'
    return query

import requests

import requests
import os

def weather(query):
    import webbrowser
    import urllib.parse

    speak("Opening weather report")

    if "weather in" in query:
        location = query.split("weather in", 1)[1].strip()
        search_query = f"weather in {location}"
    else:
        search_query = "weather near me"

    url = f"https://www.google.com/search?q={urllib.parse.quote(search_query)}"
    webbrowser.open(url)
def translate(word):
    word = word.lower()
    if word in data:
        speak(data[word])
    elif len(get_close_matches(word, data.keys())) > 0:
        x = get_close_matches(word, data.keys())[0]
        speak('Did you mean ' + x +
              ' instead,  respond with Yes or No.')
        ans = takeCommand().lower()
        if 'yes' in ans:
            speak(data[x])
        elif 'no' in ans:
            speak("Word doesn't exist. Please make sure you spelled it correctly.")
        else:
            speak("We didn't understand your entry.")

    else:
        speak("Word doesn't exist. Please double check it.")
