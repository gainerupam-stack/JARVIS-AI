import speech_recognition as sr
import webbrowser
import pyttsx3

recogniser = sr.Recognizer()
engine = pyttsx3.init()

def speak(text):
    engine.setProperty('rate', 200)
    engine.say(text)
    engine.runAndWait()

if __name__ == "__main__":

    speak()
    

    speak("Hi, how are you ?")
    

    speech = ""


# while "exit" not in speech.lower():
#     pass