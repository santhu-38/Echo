# screenshot.py

import os
import time
import pyautogui


def take_screenshot():
    # Capture screenshot
    img = pyautogui.screenshot()

    # Folder path
    folder = r'C:\Users\pitha\OneDrive\Pictures\Screenshots'

    # Create folder if not exists
    if not os.path.exists(folder):
        os.makedirs(folder)

    # Generate unique filename
    filename = f"screenshot_{int(time.time())}.png"
    file_path = os.path.join(folder, filename)

    # Save screenshot
    img.save(file_path)

    print(f"Saved at {file_path}")





