import subprocess
import webbrowser

# 🔥 ADD THIS HERE
def extract_app_name(query):
    query = query.lower()

    words_to_remove = ["open", "launch", "start", "please", "can you"]

    for word in words_to_remove:
        query = query.replace(word, "")

    return query.strip()


# 🔧 YOUR MAIN FUNCTION
def open_application(query):
    app_name = extract_app_name(query)

    print("Trying to open:", app_name)

    # Try local app
    try:
        subprocess.Popen(app_name)
        print("Opened locally:", app_name)
        return True
    except:
        pass

    # Fallback → browser
    url = f"https://www.google.com/search?q={app_name}"
    webbrowser.open(url)
    print("Opened in browser:", url)