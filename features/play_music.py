import webbrowser
import random
import urllib.parse

def play_random_telugu_music(song = None):
        
    if not song or song.strip() == "":
        urls = [
            "https://www.youtube.com/results?search_query=telugu+songs+playlist",
            "https://www.youtube.com/results?search_query=latest+telugu+songs",
            "https://www.youtube.com/results?search_query=telugu+melody+songs",
            "https://www.youtube.com/results?search_query=telugu+mass+songs"
        ]

        webbrowser.open(random.choice(urls))
        return True
    query = urllib.parse.quote(song + " song")
    url = f"https://www.youtube.com/results?search_query={query}"
    webbrowser.open(url)
    return True



# # music.py

# import webbrowser
# import urllib.parse


# def play_music(song):
#     if not song:
#         return False

#     # Encode song name
#     query = urllib.parse.quote(song + " song")

#     # YouTube search URL
#     url = f"https://www.youtube.com/results?search_query={query}"

#     webbrowser.open(url)
#     return True


# import webbrowser
# webbrowser.open("https://music.youtube.com")