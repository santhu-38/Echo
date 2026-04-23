# jokes.py

import random


def get_joke():
    jokes = [
        "Why don’t programmers like nature? Too many bugs.",
        "Why did the computer go to the doctor? Because it caught a virus.",
        "Why do Java developers wear glasses? Because they don’t see sharp.",
        "I just got fired from the keyboard factory. They said I wasn’t putting in enough shifts.",
        "Why was the computer cold? It forgot to close Windows.",
        "Why did the developer go broke? Because he used up all his cache.",
        "Why don’t robots panic? Because they have nerves of steel.",
        "I told my computer I needed a break, and it said no problem it froze.",
        "Why did the laptop break up with the charger? It felt no connection.",
        "Why do programmers hate stairs? Because they prefer loops."
    ]

    return random.choice(jokes)


