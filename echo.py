import pyttsx3
import wikipedia
import webbrowser
import datetime
import os
import sys
import smtplib
from news import speak_news, getNewsUrl
from OCR import OCR
from dictionary import translate
from helper import *
from youtube import youtube
from sys import platform
import getpass
# dcsdugv
# openai api key = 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
import os
import openai
import pyttsx3
import speech_recognition as sr
from dotenv import load_dotenv

# Load API key
load_dotenv()
openai.api_key = os.getenv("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")

# Initialize text-to-speech
engine = pyttsx3.init()
engine.setProperty('rate', 170)

def speak(text):
    print("Assistant:", text)
    engine.say(text)
    engine.runAndWait()

# Initialize speech recognizer
recognizer = sr.Recognizer()

def listen():
    with sr.Microphone() as source:
        print("Listening...")
        recognizer.adjust_for_ambient_noise(source)
        audio = recognizer.listen(source)

    try:
        print("Recognizing...")
        query = recognizer.recognize_google(audio)
        print("You:", query)
        return query.lower()
    except Exception:
        speak("Sorry, I didn't catch that.")
        return ""

# Chat with OpenAI
def ask_openai(prompt):
    try:
        response = openai.ChatCompletion.create(
            model="gpt-4.1-mini",
            messages=[
                {"role": "system", "content": "You are a helpful desktop AI assistant named Echo."},
                {"role": "user", "content": prompt}
            ]
        )
        return response.choices[0].message.content.strip()
    except Exception as e:
        return "Error: " + str(e)

# Main loop
def run_assistant():
    speak("Hello Sir, I am Echo. How can I help you?")

    while True:
        query = listen()

        if query == "":
            continue

        if "exit" in query or "stop" in query:
            speak("Goodbye!")
            break

        response = ask_openai(query)
        speak(response)
# aivna


recognizer = sr.Recognizer()
engine = pyttsx3.init()

engine = pyttsx3.init()
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[0].id)


class Echo:
    def __init__(self) -> None:
        if platform == "linux" or platform == "linux2":
            self.chrome_path = '/usr/bin/google-chrome'

        elif platform == "darwin":
            self.chrome_path = 'open -a /Applications/Google\\ Chrome.app'

        elif platform == "win32":
            self.chrome_path = 'C:\\Program Files (x86)\\Google\\Chrome\\Application\\chrome.exe'
        else:
            print('Unsupported OS')
            exit(1)

        webbrowser.register(
            'chrome', None, webbrowser.BackgroundBrowser(self.chrome_path)
        )

    def wishMe(self) -> None:
        hour = int(datetime.datetime.now().hour)
        if hour >= 0 and hour < 12:
            speak("Good Morning Sir")
        elif hour >= 12 and hour < 18:
            speak("Good Afternoon Sir")
        else:
            speak("Good Evening Sir")

        speak("I am Echo. How can I help you?")

    def sendEmail(self, to, content) -> None:
        server = smtplib.SMTP('smtp.gmail.com', 587)
        server.ehlo()
        server.starttls()
        server.login('email', 'password')
        server.sendmail('email', to, content)
        server.close()

    def execute_query(self, query):

        if 'wikipedia' in query:
            speak('Searching Wikipedia')
            query = query.replace('wikipedia', '')
            results = wikipedia.summary(query, sentences=2)
            speak(results)

        elif 'open youtube' in query:
            webbrowser.open_new_tab('https://youtube.com')

        elif 'open google' in query:
            webbrowser.open_new_tab('https://google.com')

        elif 'open amazon' in query:
            webbrowser.open_new_tab('https://amazon.com')

        elif 'cpu' in query:
            cpu()

        elif 'joke' in query:
            joke()

        elif 'screenshot' in query:
            speak("Taking screenshot")
            screenshot()

        elif 'search youtube' in query:
            speak('What do you want to search?')
            search = takeCommand()
            if search != "None":
                youtube(search)

        elif 'time' in query:
            strTime = datetime.datetime.now().strftime("%H:%M:%S")
            speak(f"The time is {strTime}")

        elif 'search' in query:
            speak('What do you want to search for?')
            search = takeCommand()
            if search != "None":
                url = 'https://google.com/search?q=' + search
                webbrowser.get('chrome').open_new_tab(url)

        elif 'location' in query:
            speak('What location?')
            location = takeCommand()
            if location != "None":
                url = 'https://google.com/maps/place/' + location
                webbrowser.get('chrome').open_new_tab(url)

        elif 'play music' in query:
            os.startfile("C:\\Users\\YourName\\Music\\song.mp3")  # CHANGE THIS

        elif 'news' in query:
            speak_news()

        elif 'dictionary' in query:
            speak('What word?')
            word = takeCommand()
            if word != "None":
                translate(word)

        elif 'remember that' in query:
            speak("What should I remember?")
            data = takeCommand()
            with open('data.txt', 'w') as f:
                f.write(data)
            speak("Got it")

        elif 'do you remember' in query:
            with open('data.txt', 'r') as f:
                speak(f.read())

        elif 'sleep' in query:
            speak("Goodbye Sir")
            sys.exit()

        else:
            speak("Sorry, I didn't understand")


# ✅ FIXED LOOP
def wakeUpECHO():
    bot = Echo()
    bot.wishMe()

    while True:
        print("\nListening...")

        query = takeCommand()

        # ✅ handle mic failure
        if query is None or query == "None":
            continue

        print("User said:", query)

        query = query.lower()
        bot.execute_query(query)


# ✅ START HERE (NO FACE RECOGNITION)
if __name__ == "__main__":
    wakeUpECHO()
    # recognizer = cv2.face.LBPHFaceRecognizer_create() # Local Binary Patterns Histograms
    # recognizer.read('./Face-Recognition/trainer/trainer.yml')   #load trained model
    # cascadePath = "./Face-Recognition/haarcascade_frontalface_default.xml"
    # faceCascade = cv2.CascadeClassifier(cascadePath) #initializing haar cascade for object detection approach

    # font = cv2.FONT_HERSHEY_SIMPLEX #denotes the font type


    # id = 2 #number of persons you want to Recognize


    # names = ['','Gaurav']  #names, leave first empty bcz counter starts from 0


    # cam = cv2.VideoCapture(0, cv2.CAP_DSHOW) #cv2.CAP_DSHOW to remove warning
    # cam.set(3, 640) # set video FrameWidht
    # cam.set(4, 480) # set video FrameHeight

    # # Define min window size to be recognized as a face
    # minW = 0.1*cam.get(3)
    # minH = 0.1*cam.get(4)

    # # flag = True

    # while True:

    #     ret, img =cam.read() #read the frames using the above created object

    #     converted_image = cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)  #The function converts an input image from one color space to another

    #     faces = faceCascade.detectMultiScale( 
    #         converted_image,
    #         scaleFactor = 1.2,
    #         minNeighbors = 5,
    #         minSize = (int(minW), int(minH)),
    #     )

    #     for(x,y,w,h) in faces:

    #         cv2.rectangle(img, (x,y), (x+w,y+h), (0,255,0), 2) #used to draw a rectangle on any image

    #         id, accuracy = recognizer.predict(converted_image[y:y+h,x:x+w]) #to predict on every single image

    #         # Check if accuracy is less them 100 ==> "0" is perfect match 
    #         if (accuracy < 100):
                
    #             # Do a bit of cleanup
    #             speak("Optical Face Recognition Done. Welcome")
    #             cam.release()
    #             cv2.destroyAllWindows()
    #             wakeUpJARVIS()
    #         else:
    #             speak("Optical Face Recognition Failed")
    #             break;


    
=======
import pyttsx3
import wikipedia
import webbrowser
import datetime
import os
import sys
import smtplib
from news import speak_news, getNewsUrl
from OCR import OCR
from dictionary import translate
from helper import *
from youtube import youtube
from sys import platform
import getpass
# dcsdugv
import os
import openai
import pyttsx3
import speech_recognition as sr
from dotenv import load_dotenv

# Load API key
load_dotenv()
openai.api_key = os.getenv("OPENAI_API_KEY")

# Initialize text-to-speech
engine = pyttsx3.init()
engine.setProperty('rate', 170)

def speak(text):
    print("Assistant:", text)
    engine.say(text)
    engine.runAndWait()

# Initialize speech recognizer
recognizer = sr.Recognizer()

def listen():
    with sr.Microphone() as source:
        print("Listening...")
        recognizer.adjust_for_ambient_noise(source)
        audio = recognizer.listen(source)

    try:
        print("Recognizing...")
        query = recognizer.recognize_google(audio)
        print("You:", query)
        return query.lower()
    except Exception:
        speak("Sorry, I didn't catch that.")
        return ""

# Chat with OpenAI
def ask_openai(prompt):
    try:
        response = openai.ChatCompletion.create(
            model="gpt-4.1-mini",
            messages=[
                {"role": "system", "content": "You are a helpful desktop AI assistant named Echo."},
                {"role": "user", "content": prompt}
            ]
        )
        return response.choices[0].message.content.strip()
    except Exception as e:
        return "Error: " + str(e)

# Main loop
def run_assistant():
    speak("Hello Sir, I am Echo. How can I help you?")

    while True:
        query = listen()

        if query == "":
            continue

        if "exit" in query or "stop" in query:
            speak("Goodbye!")
            break

        response = ask_openai(query)
        speak(response)
# aivna


recognizer = sr.Recognizer()
engine = pyttsx3.init()

# Wikipedia search function
# def search_wikipedia(query):
#     try:
#         speak("Searching for " + query)
#         result = wikipedia.summary(query, sentences=2)
#         speak(result)
#     except wikipedia.exceptions.DisambiguationError:
#         speak("There are multiple results. Please be more specific.")
#     except wikipedia.exceptions.PageError:
#         speak("Sorry, I couldn't find anything.")
#     except Exception as e:
#         speak("Something went wrong.")

# Main loop
# def run_assistant():
#     speak("Hello, I am your assistant. How can I help you?")

#     while True:
#         command = listen()

#         if command == "":
#             continue

#         # EXIT
#         if "exit" in command or "stop" in command:
#             speak("Goodbye!")
#             break
        

#         # SEARCH COMMAND
#         elif "search" in command:
#             query = command.replace("search", "").strip()
#             search_wikipedia(query)

#         # DIRECT QUESTIONS (without 'search')
#         elif ("who is" in command or 
#               "what is" in command or 
#               "age of" in command or 
#               "tell me about" in command):
#             search_wikipedia(command)

#         else:
#             speak("I didn't understand that command.")

engine = pyttsx3.init()
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[0].id)

# 🔥 Smart App Opening System
import subprocess

# Common aliases (you can expand later)
APP_ALIASES = {
    "vs code": "code",
    "vscode": "code",
    "visual studio code": "code",
    "chrome": "chrome",
    "google chrome": "chrome",
    "notepad": "notepad",
    "cmd": "cmd",
    "command prompt": "cmd",
    "powershell": "powershell",
    "file explorer": "explorer",
    "explorer": "explorer"
}

def open_application(app_name):
    app_name = app_name.lower().strip()

    # ✅ Apply alias mapping
    app_name = APP_ALIASES.get(app_name, app_name)

    # ✅ Try Windows direct open
    try:
        subprocess.Popen(f'start {app_name}', shell=True)
        speak(f"Opening {app_name}")
        return True
    except:
        pass

    # ✅ Fallback: Search Start Menu
    start_menu = r"C:\ProgramData\Microsoft\Windows\Start Menu\Programs"

    for root, dirs, files in os.walk(start_menu):
        for file in files:
            if app_name in file.lower():
                os.startfile(os.path.join(root, file))
                speak(f"Opening {file}")
                return True

    return False

class Echo:
    def __init__(self) -> None:
        if platform == "linux" or platform == "linux2":
            self.chrome_path = '/usr/bin/google-chrome'

        elif platform == "darwin":
            self.chrome_path = 'open -a /Applications/Google\\ Chrome.app'

        elif platform == "win32":
            self.chrome_path = 'C:\\Program Files (x86)\\Google\\Chrome\\Application\\chrome.exe'
        else:
            print('Unsupported OS')
            exit(1)

        webbrowser.register(
            'chrome', None, webbrowser.BackgroundBrowser(self.chrome_path)
        )

    def wishMe(self) -> None:
        hour = int(datetime.datetime.now().hour)
        if hour >= 0 and hour < 12:
            speak("Good Morning Sir")
        elif hour >= 12 and hour < 18:
            speak("Good Afternoon Sir")
        else:
            speak("Good Evening Sir")

        speak("I am Echo. How can I help you?")

    def sendEmail(self, to, content) -> None:
        server = smtplib.SMTP('smtp.gmail.com', 587)
        server.ehlo()
        server.starttls()
        server.login('email', 'password')
        server.sendmail('email', to, content)
        server.close()

    def execute_query(self, query):

        if 'wikipedia' in query:
            speak('Searching Wikipedia')
            query = query.replace('wikipedia', '')
            results = wikipedia.summary(query, sentences=2)
            speak(results)

        elif 'open youtube' in query:
            webbrowser.open_new_tab('https://youtube.com')

        elif 'open google' in query:
            webbrowser.open_new_tab('https://google.com')

        elif 'open amazon' in query:
            webbrowser.open_new_tab('https://amazon.com')
        elif query.startswith("open"):
            app_name = query.replace("open", "").strip()

            if app_name:
                success = open_application(app_name)
            if not success:
                speak("I couldn't find that application")
            else:
                speak("Please tell me which application to open")
        elif 'cpu' in query:
            cpu()

        elif 'joke' in query:
            joke()

        elif 'screenshot' in query:
            speak("Taking screenshot")
            screenshot()

        elif 'search youtube' in query:
            speak('What do you want to search?')
            search = takeCommand()
            if search != "None":
                youtube(search)

        elif 'time' in query:
            strTime = datetime.datetime.now().strftime("%H:%M:%S")
            speak(f"The time is {strTime}")

        elif 'search' in query:
            speak('What do you want to search for?')
            search = takeCommand()
            if search != "None":
                url = 'https://google.com/search?q=' + search
                webbrowser.get('chrome').open_new_tab(url)

        elif 'location' in query:
            speak('What location?')
            location = takeCommand()
            if location != "None":
                url = 'https://google.com/maps/place/' + location
                webbrowser.get('chrome').open_new_tab(url)

        elif 'play music' in query:
            os.startfile("C:\\Users\\YourName\\Music\\song.mp3")  # CHANGE THIS

        elif 'news' in query:
            speak_news()

        elif 'dictionary' in query:
            speak('What word?')
            word = takeCommand()
            if word != "None":
                translate(word)

        elif 'remember that' in query:
            speak("What should I remember?")
            data = takeCommand()
            with open('data.txt', 'w') as f:
                f.write(data)
            speak("Got it")

        elif 'do you remember' in query:
            with open('data.txt', 'r') as f:
                speak(f.read())

        elif 'sleep' in query:
            speak("Goodbye Sir")
            sys.exit()

        else:
            speak("Sorry, I didn't understand")


# ✅ FIXED LOOP
def wakeUpECHO():
    bot = Echo()
    bot.wishMe()

    while True:
        print("\nListening...")

        query = takeCommand()

        # ✅ handle mic failure
        if query is None or query == "None":
            continue

        print("User said:", query)

        query = query.lower()
        bot.execute_query(query)


# ✅ START HERE (NO FACE RECOGNITION)
if __name__ == "__main__":
    wakeUpECHO()
    # recognizer = cv2.face.LBPHFaceRecognizer_create() # Local Binary Patterns Histograms
    # recognizer.read('./Face-Recognition/trainer/trainer.yml')   #load trained model
    # cascadePath = "./Face-Recognition/haarcascade_frontalface_default.xml"
    # faceCascade = cv2.CascadeClassifier(cascadePath) #initializing haar cascade for object detection approach

    # font = cv2.FONT_HERSHEY_SIMPLEX #denotes the font type


    # id = 2 #number of persons you want to Recognize


    # names = ['','Gaurav']  #names, leave first empty bcz counter starts from 0


    # cam = cv2.VideoCapture(0, cv2.CAP_DSHOW) #cv2.CAP_DSHOW to remove warning
    # cam.set(3, 640) # set video FrameWidht
    # cam.set(4, 480) # set video FrameHeight

    # # Define min window size to be recognized as a face
    # minW = 0.1*cam.get(3)
    # minH = 0.1*cam.get(4)

    # # flag = True

    # while True:

    #     ret, img =cam.read() #read the frames using the above created object

    #     converted_image = cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)  #The function converts an input image from one color space to another

    #     faces = faceCascade.detectMultiScale( 
    #         converted_image,
    #         scaleFactor = 1.2,
    #         minNeighbors = 5,
    #         minSize = (int(minW), int(minH)),
    #     )

    #     for(x,y,w,h) in faces:

    #         cv2.rectangle(img, (x,y), (x+w,y+h), (0,255,0), 2) #used to draw a rectangle on any image

    #         id, accuracy = recognizer.predict(converted_image[y:y+h,x:x+w]) #to predict on every single image

    #         # Check if accuracy is less them 100 ==> "0" is perfect match 
    #         if (accuracy < 100):
                
    #             # Do a bit of cleanup
    #             speak("Optical Face Recognition Done. Welcome")
    #             cam.release()
    #             cv2.destroyAllWindows()
    #             wakeUpJARVIS()
    #         else:
    #             speak("Optical Face Recognition Failed")
    #             break;


    
>>>>>>> 1115836 (fixed opening applications issue)
