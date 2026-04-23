def listen_for_wake_word(takeCommand):
    print("Waiting for wake word...")

    while True:
        query = takeCommand()

        if not query:
            continue

        if "hey echo" in query.lower() or "echo" in query.lower() or "hey echo are you there" in query.lower() or "hey ko" in query.lower():
            print("Wake word detected!")
            return True