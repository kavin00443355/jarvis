import tkinter as tk
from threading import Thread
from voice import listen, speak
from ai import ai_response
from automation import open_chrome, take_screenshot, shutdown_system

# 🎨 GUI Colors
BG = "#0b0f1a"
FG = "#00f7ff"
BTN = "#102030"

def process_command(command, output_box):
    command = command.lower()
    output_box.insert(tk.END, f"\nYOU: {command}\n")

    if "open chrome" in command:
        speak("Opening Chrome")
        open_chrome()
        output_box.insert(tk.END, "JARVIS: Chrome opened\n")

    elif "take screenshot" in command:
        speak("Taking screenshot")
        take_screenshot()
        output_box.insert(tk.END, "JARVIS: Screenshot saved\n")

    elif "shutdown" in command:
        speak("Shutting down system")
        shutdown_system()

    else:
        response = ai_response(command)
        speak(response)
        output_box.insert(tk.END, f"JARVIS: {response}\n")


def voice_command(output_box):
    speak("Listening")
    command = listen()
    process_command(command, output_box)


# 🧠 MAIN WINDOW
root = tk.Tk()
root.title("JARVIS AI")
root.geometry("700x500")
root.configure(bg=BG)

title = tk.Label(root, text="J.A.R.V.I.S", fg=FG, bg=BG, font=("Orbitron", 24))
title.pack(pady=10)

output_box = tk.Text(root, bg="black", fg=FG, font=("Consolas", 11))
output_box.pack(expand=True, fill="both", padx=10, pady=10)

entry = tk.Entry(root, bg=BTN, fg="white", font=("Consolas", 12))
entry.pack(fill="x", padx=10)

def send_text():
    command = entry.get()
    entry.delete(0, tk.END)
    process_command(command, output_box)

btn_frame = tk.Frame(root, bg=BG)
btn_frame.pack(pady=10)

tk.Button(btn_frame, text="SEND", command=send_text, bg=BTN, fg=FG).pack(side="left", padx=5)
tk.Button(
    btn_frame,
    text="🎙 VOICE",
    command=lambda: Thread(target=voice_command, args=(output_box,)).start(),
    bg=BTN,
    fg=FG
).pack(side="left", padx=5)

root.mainloop()
