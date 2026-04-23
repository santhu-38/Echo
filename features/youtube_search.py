# youtube_search.py

import webbrowser
import urllib.parse


def search_youtube(query):
    if not query:
        return False

    # Encode query for URL
    search_query = urllib.parse.quote(query)

    # YouTube search URL
    url = f"https://www.youtube.com/results?search_query={search_query}"

    webbrowser.open(url)
    return True


def play_on_youtube(query):
    if not query:
        return False

    # Direct play (first result)
    search_query = urllib.parse.quote(query)
    url = f"https://www.youtube.com/results?search_query={search_query}"

    webbrowser.open(url)
    return True


