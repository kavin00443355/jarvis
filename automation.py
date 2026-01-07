import os
import subprocess
import pyautogui
from os_detect import get_os

def open_chrome():
    if get_os() == "Windows":
        os.system("start chrome")
    else:
        subprocess.call(["xdg-open", "https://www.google.com"])

def open_file_manager():
    if get_os() == "Windows":
        os.system("explorer")
    else:
        subprocess.call(["xdg-open", "."])

def take_screenshot():
    screenshot = pyautogui.screenshot()
    screenshot.save("screenshot.png")

def shutdown_system():
    if get_os() == "Windows":
        os.system("shutdown /s /t 5")
    else:
        os.system("shutdown now")
