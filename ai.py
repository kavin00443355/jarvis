def ai_response(command):
    if "your name" in command:
        return "I am Jarvis, your personal assistant"
    elif "who created you" in command:
        return "I was created by my developer using Python"
    elif "time" in command:
        from datetime import datetime
        return datetime.now().strftime("The time is %H:%M")
    else:
        return "Sorry, I don't understand yet"
