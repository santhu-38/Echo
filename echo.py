# import wikipedia
# import webbrowser
# import datetime
# import os
# import sys
# import smtplib
# from dictionary import translate
# from helper import *
# from youtube import youtube
# from sys import platform
# import getpass
# import speech_recognition as sr
# from dotenv import load_dotenv
# import subprocess
# import os

# from core.speak import speak   
# from core.listen import listen 

# from features.weather import get_weather
# from features.system_info import get_system_info
# from features.screenshot import take_screenshot
# from features.play_music import play_random_telugu_music
# from features.jokes import get_joke
# from features.remember import remember_data, recall_data
# from features.datetime_info import get_time, get_date
# from features.open_app import open_application


# from core.speak import speak
# from engine.executor import Executor
# from echo import takeCommand   # wherever your function is

# from engine.executor import Executor
# bot = Executor(speak, takeCommand) 


# from core.wake_word import listen_for_wake_word


# from engine.executor import Executor



# from core.speak import speak

# speak("Testing voice output")


# # initialize executor
# executor = Executor(speak, takeCommand)


# def process_command():
#     speak("Yes?")
#     query = takeCommand().lower()

#     if not query:
#         return

#     executor.execute_query(query)

# from core import wake_word

# recognizer = sr.Recognizer()

# import speech_recognition as sr

# def takeCommand():
#     r = sr.Recognizer()

#     with sr.Microphone() as source:
#         print("Listening...")
#         r.pause_threshold = 1
#         r.energy_threshold = 300  # adjust if needed

#         audio = r.listen(source)

#     try:
#         print("Recognizing...")
#         query = r.recognize_google(audio, language='en-IN')
#         print("User said:", query)
#         return query

#     except sr.UnknownValueError:
#         print("Could not understand audio")
#         return None

#     except sr.RequestError:
#         print("Internet issue")
#         return None

# def listen():
#     with sr.Microphone() as source:
#         print("Listening...")
#         recognizer.adjust_for_ambient_noise(source)
#         audio = recognizer.listen(source)

#     try:
#         print("Recognizing...")
#         query = recognizer.recognize_google(audio)
#         print("You:", query)
#         return query.lower()
#     except Exception:
#         speak("Sorry, I didn't catch that.")
#         return ""




# def run_assistant():
#     speak("Hello Sir, I am Echo. How can I help you?")

#     while True:
#         query = listen()

#         if query == "":
#             continue

#         if "exit" in query or "stop" in query:
#             speak("Goodbye!")
#             break
#         response = ask_gemini(query)

#         speak(response)


# recognizer = sr.Recognizer()


# class Echo:
#     import sys
# import webbrowser

# class Echo:
#     def __init__(self):
#         try:
#             if sys.platform == "win32":
#                 self.chrome_path = "C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe"
#             elif sys.platform == "darwin":
#                 self.chrome_path = "open -a /Applications/Google\\ Chrome.app"
#             elif sys.platform.startswith("linux"):
#                 self.chrome_path = "/usr/bin/google-chrome"
#             else:
#                 self.chrome_path = None

#             if self.chrome_path:
#                 webbrowser.register(
#                     'chrome', None, webbrowser.BackgroundBrowser(self.chrome_path)
#                 )

#         except Exception as e:
#             print("Browser setup failed:", e)
        

# def wakeUpECHO():
#     hour = int(datetime.datetime.now().hour)
#     if hour >= 0 and hour < 12:
#         speak("Good Morning Sir , I am Echo. How can I help you?")
#     elif hour >= 12 and hour < 18:
#         speak("Good Afternoon Sir , I am Echo. How can I help you?")
#     else:
#         speak("Good Evening Sir , I am Echo. How can I help you?")

#     print("Echo is ready...")

#     while True:
#         wake_word.listen_for_wake_word(takeCommand)

#         speak("Yes sir!!")

#         # 🔥 Stay active for multiple commands
#         while True:
#             query = takeCommand()

#             if not query:
#                 continue

#             query = query.lower().strip()

#             if "stop" in query or "sleep" in query:
#                 speak("Going back to sleep")
#                 break

#             bot.execute_query(query)

# if __name__ == "__main__":
#     wakeUpECHO()



import datetime
import speech_recognition as sr

from core.speak import speak
from core.wake_word import listen_for_wake_word
from engine.executor import Executor

# ---------------- TAKE COMMAND ----------------
def takeCommand():
    r = sr.Recognizer()

    with sr.Microphone() as source:
        print("Listening...")
        r.adjust_for_ambient_noise(source, duration=1)
        audio = r.listen(source)

    try:
        print("Recognizing...")
        query = r.recognize_google(audio, language='en-IN')
        print("User said:", query)
        return query
    except:
        return None


# ---------------- INIT BOT ----------------
bot = Executor(speak, takeCommand)


# ---------------- MAIN LOOP ----------------
def wakeUpECHO():
    hour = int(datetime.datetime.now().hour)

    if hour < 12:
        speak("Good Morning Sir, I am Echo.")
    elif hour < 18:
        speak("Good Afternoon Sir, I am Echo.")
    else:
        speak("Good Evening Sir, I am Echo.")

    print("Echo is ready...")

    while True:
        listen_for_wake_word(takeCommand)

        speak("Yes sir")

        while True:
            query = takeCommand()

            if not query:
                continue

            query = query.lower()

            if "stop" in query or "sleep" in query:
                speak("Going back to sleep")
                break

            bot.execute_query(query)


if __name__ == "__main__":
    wakeUpECHO()