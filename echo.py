import datetime
import speech_recognition as sr

from core.speak import speak
from core.wake_word import listen_for_wake_word
from engine.executor import Executor

from features.auth import authenticate_user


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

def voice_authenticate(speak, takeCommand):
    speak("Please say the password")

    for _ in range(3):
        user_input = takeCommand().lower()

        if "My name is Santhosh" in user_input:
            speak("Access granted")
            return True
        else:  
            speak("Incorrect password")

    speak("Access denied")
    return False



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

from features.auth import authenticate_user
from core.speak import speak
from core.listen import listen

if __name__ == "__main__":
    if authenticate_user(speak, takeCommand):
        wakeUpECHO()
    else:
        print("Exiting Echo...")