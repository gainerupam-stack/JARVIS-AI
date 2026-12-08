import speech_recognition as sr
import webbrowser
import pyttsx3

recogniser = sr.Recognizer()
engine = pyttsx3.init()

def speak(text):
    engine.say(text)
    engine.runAndWait()

# speak("Hello! I am your voice assistant. How can I help you today?")
engine.setProperty('rate', 190)

engine.say("Hi, how are you ?")
engine.runAndWait()