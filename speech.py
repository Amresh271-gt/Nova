import speech_recognition as sr
from voice import speak

def listen():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        r.pause_threshold = 1  # Optional: improves pause detection
        audio = r.listen(source)
    try:
        command = r.recognize_google(audio)
        print("You said:", command)
        return command.lower()
    except sr.UnknownValueError:
        print("Sorry, I could not understand.")
        speak("Sorry, I could not understand.")
        return ""
    except sr.RequestError:
        print("API unavailable.")
        speak("Sorry, the service is currently unavailable.")
        return ""
