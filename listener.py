import speech_recognition as sr
from rich import print

recognizer = sr.Recognizer()
recognizer.pause_threshold = 1.0

def listen():
    try:
        with sr.Microphone() as source:
            recognizer.adjust_for_ambient_noise(source, duration=1)
            print("[cyan]Listening...[/cyan]")
            audio = recognizer.listen(source, timeout=5,phrase_time_limit=15)

        print("[cyan]Recognizing...[/cyan]")
        text = recognizer.recognize_google(audio)
        print("[bold yellow]You:[/bold yellow]", text)

        return text

    except sr.WaitTimeoutError:
        return ""

    except sr.UnknownValueError:
        print("Sorry, I could not understand what you said.")
        return ""

    except sr.RequestError:
        print("Speech recognition service unavailable.")
        return ""