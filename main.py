from voice import speak, listen
from automation import open_chrome, open_file_manager, take_screenshot, shutdown_system
from ai import ai_response

speak("Hello, I am Jarvis. How can I help you?")

while True:
    command = listen()
    print("You said:", command)

    if "open chrome" in command:
        speak("Opening Chrome")
        open_chrome()

    elif "open file manager" in command:
        speak("Opening file manager")
        open_file_manager()

    elif "take screenshot" in command:
        speak("Taking screenshot")
        take_screenshot()

    elif "shutdown" in command:
        speak("Shutting down system")
        shutdown_system()

    elif "exit" in command or "stop" in command:
        speak("Goodbye")
        break

    else:
        response = ai_response(command)
        speak(response)
