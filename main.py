import webbrowser
import pyttsx3
from listener import listen
from client import ask_ai

engine = pyttsx3.init()
engine.setProperty('rate', 190)

def speak(text):
    engine.say(text)
    engine.runAndWait()


if __name__ == "__main__":

    pass