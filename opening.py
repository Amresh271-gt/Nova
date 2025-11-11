from voice import speak
from query import instruction

def greet():
    x = "Hello Amresh, I'm your own developed assistant. How can I assist you today?"
    print(x)
    speak(x)
    instruction()
