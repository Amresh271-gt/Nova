from voice import speak
from dateandtime import get_time
from speech import listen
import webbrowser

WAKE_WORD = "nova" 

def instruction():
    while True:
        user_input = listen()



        if any(phrase in user_input for phrase in ["time", "date", "what's the time", "current time"]):
             get_time()
   

        elif "your developer" in user_input:
            msg = "I am developed by Mr. Amresh Kumar Yadav. Do you want to know more about him? If yes, say 'More'."
            print(msg)
            speak(msg)

        elif "bye" in user_input or "stop" in user_input:
            print("Goodbye.. I hope we interact again soon..")
            speak("Goodbye.. I hope we interact again soon..")
            break  

        elif "youtube" in user_input:
            print("Opening YouTube...")
            speak("Opening YouTube...")
            webbrowser.open("https://www.youtube.com/")
            break

        elif "play song" in user_input or "play music" in user_input:
            print("I can't play songs directly. Opening Spotify on the web....")
            speak("I can't play songs directly. Opening Spotify on the web.")
            webbrowser.open("https://open.spotify.com/")
            break

        elif user_input.strip() == "":
            empty="Try to speak somthing...."
            print(empty)
            speak(empty)
            continue  

        else:
            print("Sorry, I didn't understand. Please try again..")
            speak("Sorry, I didn't understand. Please try again..")
