import pyttsx3
engine = pyttsx3.init()
a=input("enter what you want to here: ")
engine.say(a)
engine.runAndWait()