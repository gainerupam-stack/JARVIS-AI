import webbrowser
import pyttsx3
from listener import listen
from client import ask_ai

def speak(text):
    engine = pyttsx3.init()
    engine.setProperty('rate', 190)

    print("Speaking:", text)

    engine.say(text)
    engine.runAndWait()
    engine.stop()


if __name__ == "__main__":

    speak("Welcome Sir. Happy to have you back.")

    is_active = False

    while True:

        user_input = listen()

        if not user_input:
            continue

        command = user_input.lower().strip()

        if not is_active:

            print("Waiting for activation...")
            print("Recognized command:", command)

            if "jarvis" in command:
                is_active = True
                print("Jarvis activated successfully!")

                speak("All systems operational. How may I assist you?")

            continue

        if command in ["exit", "quit", "shutdown", "shut down"]:
            speak("Shutting down. Have a pleasant day.")
            break

        answer = ask_ai(user_input)

        print("Jarvis:", answer)

        speak(answer)