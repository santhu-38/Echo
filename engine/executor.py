# executor.py

import webbrowser

import datetime
from features.weather import get_weather
from features.system_info import get_system_info
from features.system_info import shutdown, restart, sleep, lock, cancel_shutdown
from features.jokes import get_joke
from features.screenshot import take_screenshot
from features.youtube_search import search_youtube 
from features.play_music import play_random_telugu_music
from features.datetime_info import get_time, get_date
from features.remember import remember_data, recall_data
from features.open_app import open_application

from features.ollamma_chat import ask_ollama


import datetime

def get_time():
    return datetime.datetime.now().strftime("%I:%M %p")

def get_date():
    return datetime.datetime.now().strftime("%A, %d %B %Y")


def is_question(query):
    question_words = [
        "what", "who", "where", "when", "why", "how",
        "is", "are", "do", "does", "did", "can", "could",
        "tell me", "explain"
    ]

    return any(query.startswith(word) for word in question_words)


class Executor:
    def __init__(self, speak, takeCommand):
        self.speak = speak
        self.takeCommand = takeCommand

    def execute_query(self, query):
        print("EXECUTE_QUERY RUNNING")
        print("QUERY:", query)

        query = query.lower().strip()

        # ---------------- WEATHER ----------------
        if "weather" in query:

            if "in" in query:
                city = query.split("in")[-1].strip()
            else:
                self.speak("Which city?")
                city = self.takeCommand()

            data = get_weather(city)

            if data:
                self.speak(
                    f"{data['city']} temperature is {data['temperature']} degree Celsius, "
                    f"feels like {data['feels_like']}, "
                    f"humidity {data['humidity']} percent, "
                    f"with {data['description']}"
                )
            else:
                self.speak("Sorry, I couldn't fetch weather details")

        # ---------------- SYSTEM INFO ----------------
        elif "system info" in query or "cpu" in query or "battery" in query:

            info = get_system_info()

            self.speak(f"Processor is {info['processor']}")
            self.speak(f"{info['total_cores']} cores available")
            self.speak(f"CPU usage is {info['cpu_usage']} percent")

            if "current_freq" in info:
                self.speak(f"Current frequency is {int(info['current_freq'])} megahertz")

            self.speak(f"RAM usage is {info['ram_usage']} percent")

            if info["battery_percent"] is not None:
                self.speak(f"Battery is at {info['battery_percent']} percent")

                if info["plugged"]:
                    self.speak("Charger is connected")
                else:
                    self.speak("Running on battery")
            else:
                self.speak("Battery information is not available")

        # ---------------- SYSTEM TASKS ----------------
        elif 'shutdown' in query:
            shutdown(self.speak)

        elif 'restart' in query:
            restart(self.speak)

        elif 'sleep' in query:
            sleep(self.speak)

        elif 'lock' in query:
            lock(self.speak)

        elif 'cancel shutdown' in query:
            cancel_shutdown(self.speak)

        # ---------------- JOKES ----------------
        elif "joke" in query or "make me laugh" in query:
            self.speak("Here's a joke for you")
            joke = get_joke()
            self.speak(joke)

        # ---------------- SCREENSHOT ----------------
        elif "take screenshot" in query:
            self.speak("Taking screenshot")
            take_screenshot()
            self.speak("Screenshot saved")
        elif "open" in query:
            open_application(query)

        # ---------------- YOUTUBE ----------------
        elif "youtube" in query:
            search = query.replace("search youtube for", "").replace("youtube", "").strip()

            if search == "":
                self.speak("What should I search on YouTube?")
                search = self.takeCommand()

            self.speak(f"Searching YouTube for {search}")
            search_youtube(search)

        elif "play" in query:
            search = query.replace("play", "").strip()

            if search == "":
                self.speak("What should I play?")
                search = self.takeCommand()

            self.speak(f"Playing {search} on YouTube")
            play_random_telugu_music(search)

        # ---------------- TIME & DATE ----------------
        elif "time" in query:
            time_now = get_time()
            print("TIME DEBUG:", time_now)   # 👈 ADD THIS
            self.speak(f"The time is {time_now}")

        elif "date" in query:
            self.speak(f"Today is {get_date()}")

        # ---------------- MUSIC ----------------
        elif "play music" in query:
            self.speak("Playing Telugu music on YouTube")
            play_random_telugu_music()

        # ---------------- MEMORY ----------------
        elif "remember" in query:
            remember_data(self.speak, self.takeCommand)

        elif "recall" in query or "what do you remember" in query:
            recall_data(self.speak)

        # ---------------- OPEN APP ----------------
        elif query.startswith("open "):
            response = open_app_or_web(query)
            self.speak(response)

        # ---------------- LOCATION ----------------
        elif "location" in query:
            self.speak("What location?")
            place = self.takeCommand()

            if not place:
                self.speak("I didn't catch that")
                return

            self.speak(f"Showing location for {place}")
            webbrowser.open(f"https://www.google.com/maps/place/{place}")

        # ---------------- GOOGLE / AI ----------------
        elif is_question(query):
            response = ask_ollama(query)
            self.speak(response)

        else:
            response = ask_ollama(query)
            print("Assistant:", response)
            self.speak(response)