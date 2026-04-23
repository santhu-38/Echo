from core.wake_word import detect_wake_word
from core.listen import listen
from core.speak import speak
from engine.executor import execute_query

def main():
    speak("Echo is online")

    while True:
        if detect_wake_word():
            speak("Yes")

            while True:
                query = listen()

                if not query:
                    continue

                if "sleep" in query:
                    speak("Going to sleep")
                    break

                execute_query(query)

if __name__ == "__main__":
    main()