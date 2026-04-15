import requests
import json
import pyttsx3
engine = pyttsx3.init()
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[0].id)


def speak(audio):
    engine.say(audio)
    engine.runAndWait()
import requests

def speak_news():
    api_key = "e56893ff80224804b6b9f5d693a5dc09"

    url = f"https://newsapi.org/v2/top-headlines?country=in&apiKey={api_key}"

    response = requests.get(url)
    data = response.json()

    print(data)  # 🔥 DEBUG (important)

    if data.get("status") != "ok":
        speak("Sorry, I couldn't fetch the news.")
        return

    articles = data.get("articles")

    if not articles:
        speak("No news found right now.")
        return

    speak("Here are the top news headlines")

    for i, article in enumerate(articles[:5], 1):
        title = article.get("title")
        if title:
            print(f"{i}. {title}")
            speak(title)
def getNewsUrl():
    return 'http://newsapi.org/v2/top-headlines?sources=the-times-of-india&apiKey=yourapikey'

if __name__ == '__main__':
    speak_news()
