# system_tasks.py

import os
import ctypes

import psutil
import platform

def get_system_info():
    info = {}

    # 🔹 CPU Info
    info["processor"] = platform.processor()
    info["physical_cores"] = psutil.cpu_count(logical=False)
    info["total_cores"] = psutil.cpu_count(logical=True)
    info["cpu_usage"] = psutil.cpu_percent(interval=1)

    freq = psutil.cpu_freq()
    if freq:
        info["max_freq"] = freq.max
        info["current_freq"] = freq.current

    # 🔹 RAM Info
    ram = psutil.virtual_memory()
    info["total_ram"] = round(ram.total / (1024 ** 3), 2)   # GB
    info["used_ram"] = round(ram.used / (1024 ** 3), 2)
    info["ram_usage"] = ram.percent

    # 🔹 Battery Info
    battery = psutil.sensors_battery()
    if battery:
        info["battery_percent"] = battery.percent
        info["plugged"] = battery.power_plugged
    else:
        info["battery_percent"] = None
        info["plugged"] = None

    return info
def shutdown(speak):
    speak("Shutting down the system")
    os.system("shutdown /s /t 5")   # shutdown in 5 seconds


def restart(speak):
    speak("Restarting the system")
    os.system("shutdown /r /t 5")


def sleep(speak):
    speak("Putting system to sleep")
    ctypes.windll.powrprof.SetSuspendState(0, 1, 0)


def lock(speak):
    speak("Locking the system")
    ctypes.windll.user32.LockWorkStation()


def cancel_shutdown(speak):
    speak("Cancelling shutdown")
    os.system("shutdown /a")





