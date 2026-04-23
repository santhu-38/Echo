# remember.py

def remember_data(speak, takeCommand):
    speak("What should I remember?")
    data = takeCommand()

    if data and data != "None":
        try:
            with open('data.txt', 'w') as f:
                f.write(data)
            speak("Got it")
        except Exception as e:
            speak("Error saving memory")
            print(e)
    else:
        speak("I didn't catch that")


def recall_data(speak):
    try:
        with open('data.txt', 'r') as f:
            data = f.read()

        if data:
            speak(f"You told me to remember: {data}")
        else:
            speak("You haven't told me anything to remember yet")

    except FileNotFoundError:
        speak("I don't have any memory yet")