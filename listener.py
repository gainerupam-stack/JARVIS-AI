import speech_recognition as sr

recognizer = sr.Recognizer()

def listen():
    try:
        with sr.Microphone() as source:

            recognizer.adjust_for_ambient_noise(source, duration=1)

            print("Listening...")

            audio = recognizer.listen(source, timeout=5)

        print("Recognizing...")

        text = recognizer.recognize_google(audio)

        print("You said:", text)

        return text

    except sr.WaitTimeoutError:
        return ""

    except sr.UnknownValueError:
        print("Sorry, I could not understand what you said.")
        return ""

    except sr.RequestError:
        print("Speech recognition service unavailable.")
        return ""