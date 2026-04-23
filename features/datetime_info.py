# datetime_info.py

from datetime import datetime


def get_time():
    now = datetime.now()
    return now.strftime("%I:%M %p")   # Example: 07:45 PM


def get_date():
    now = datetime.now()
    return now.strftime("%A, %d %B %Y")  
    # Example: Thursday, 23 April 2026


