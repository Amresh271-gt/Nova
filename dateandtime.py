import datetime 
from voice import speak

def get_time():
    now = datetime.datetime.now()
    time_str = now.strftime('%d/%m/%Y  %I:%M %p')
    print("Time:", time_str)
    speak(f"The date and time is: {time_str}")
    return time_str
