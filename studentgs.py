from tkinter import *
from tkinter import messagebox
from tkinter.filedialog import *


screen=Tk()
screen.geometry("900x1000")

def save():
     value=ne.get()
     value1=re.get()
     value2=int(se.get())
     value3=int(me.get())
     value4=int(ee.get())
     avr=(value2+value3+value4)/3
     clearall()
     eb.delete(0,END)
     eb.insert(END,"Name "+value)
     eb.insert(END,"Role No "+value1)
     eb.insert(END,"Science marks "+str(value2))
     eb.insert(END,"Math marks "+str(value3))
     eb.insert(END,"English marks "+str(value4))
     eb.insert(END,"Average "+str(avr))

def calculate():
    value=ne.get()
    value1=int(se.get())
    value3=int(me.get())
    value2=int(ee.get())
    avr=int(value1+value2+value3)/3
    if avr>80:
         grade="A"
    elif avr>50 and avr<=80:
         grade="B"
    elif avr<50 and avr>10:
         grade="D"
    else:
         grade="F"
    clearall()
    eb.delete(0,END)
    eb.insert(END,"Name "+value)
    eb.insert(END,"Average "+str(avr))
    eb.insert(END,"Grade "+grade)

def clearall():
    ne.delete(0,END)
    re.delete(0,END)
    me.delete(0,END)
    se.delete(0,END)
    ee.delete(0,END)

sgs=Label(screen,text="Student Grading System")
sgs.place(x=40,y=10)

nm=Label(screen,text="Name:")
nm.place(x=30,y=50)

rn=Label(screen,text="Role No:")
rn.place(x=30,y=100)

mm=Label(screen,text="Math marks:")
mm.place(x=30,y=150)

sm=Label(screen,text="Science marks:")
sm.place(x=30,y=200)

em=Label(screen,text="English marks:")
em.place(x=30,y=250)

cb=Button(screen,text="Calculate grade",command=calculate)
cb.place(x=30,y=320)

sb=Button(screen,text="Save student",command=save)
sb.place(x=30,y=370)

ne=Entry(screen)
ne.place(x=120,y=50)

re=Entry(screen)
re.place(x=130,y=100)

me=Entry(screen)
me.place(x=170,y=150)

se=Entry(screen)
se.place(x=190,y=200)

ee=Entry(screen)
ee.place(x=190,y=250)

eb=Listbox(screen,width=50,height=18)
eb.place(x=10,y=425)


mainloop()