import pyttsx3
def speak(text):
    engine = pyttsx3.init()
    engine.setProperty('rate', 200)
    voices = engine.getProperty('voices')
    engine.setProperty('voice', voices[2].id)  # You can change index for male/female(0 to 2)
    engine.say(text)
    engine.runAndWait()
   