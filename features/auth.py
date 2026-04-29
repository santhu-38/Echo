# features/auth.py

import hashlib

STORED_HASH = "bde02d45c2684d577de71a95a56766f24b624bea48ee28bc323711ee7c990612"


def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()


def authenticate_user(speak, takeCommand):
    attempts = 3

    speak("Please say the password")

    while attempts > 0:
        print("Listening for password...")
        user_input = takeCommand()

        if user_input is None:
            speak("I didn't catch that")
            continue

        user_input = user_input.lower().strip()

        # 🔑 Convert spoken password to hash
        user_hash = hash_password(user_input)

        if user_hash == STORED_HASH:
            speak("Access granted")
            print("✅ Access Granted")
            return True
        else:
            attempts -= 1
            speak("Incorrect password")
            print(f"❌ Attempts left: {attempts}")

    speak("Access denied")
    return False