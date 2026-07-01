from gtts import gTTS
import os
text = open('file.txt','r').read()

language = "en"
output = gTTS(text=text,lang=language, slow='false')
output.save('fileoutput.mp3')
os.system("start fileoutput.mp3")