from gtts import gTTS
import os
mytext = input("enter something: ")
langauge = "en"
output = gTTS(text=mytext, lang=langauge, slow=False)
output.save("output.mp3")
os.system("start output.mp3")

# 'hi' langcode for hindi

# audio from file

