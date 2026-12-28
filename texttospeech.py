from tkinter import *
from gtts import gTTS
import os

screen=Tk()
screen.geometry("900x900")

def covert():
    spee=gTTS(text=texten.get(),lang="en",slow=False)
    spee.save("speech.wav")
    os.system("speech.wav")


text1=Label(screen,text="Text: ")
text1.place(x=300,y=400)

texten=Entry(screen)
texten.place(x=350,y=470)

textbu=Button(screen,text="Convert",command=covert)
textbu.place(x=350,y=550)

mainloop()