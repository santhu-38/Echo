def extract_app_name(query):
    query = query.lower()

    words_to_remove = ["open", "launch", "start", "please", "can you"]

    for word in words_to_remove:
        query = query.replace(word, "")

    return query.strip()


def normalize_app_name(app_name):
    app_name = app_name.strip()

    aliases = {
        "vs code": "code",
        "visual studio code": "code",
        "chrome": "chrome",
        "notepad": "notepad",
        "calculator": "calc",
    }

    return aliases.get(app_name, app_name)


# 🔧 YOUR MAIN FUNCTION
import subprocess
import webbrowser

def open_application(query):
    app_name = extract_app_name(query)
    app_name = normalize_app_name(app_name)

    print("Trying to open:", app_name)

    try:
        subprocess.Popen(f'start {app_name}', shell=True)
        print("Opened locally:", app_name)
        return True
    except:
        pass

    url = f"https://www.google.com/search?q={app_name}"
    webbrowser.open(url)
    print("Opened in browser:", url)