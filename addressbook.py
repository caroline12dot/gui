from tkinter import *
from tkinter import messagebox
from tkinter.filedialog import *
import os

screen=Tk()
screen.geometry("900x900")

dict1={}

def clearall():
    eb1.delete(0,END)
    eb2.delete(0,END)
    eb3.delete(0,END)
    eb4.delete(0,END)
    eb5.delete(0,END)

def add():
    key=eb1.get()
    if key=="":
        messagebox.showerror("Error","Name cannot be empty")
    else:
        if key not in dict1.keys():
            eba.insert(END,key)
        dict1[key]=(eb2.get(),eb3.get(),eb4.get(),eb5.get())
        clearall()

def display1(event):
    newwindow=Toplevel(screen)
    index=eba.curselection()
    contact=""
    if index:
        key=eba.get(index)
        contact="Name: "+key+"\n"
        detail=dict1[key]
        contact+="Address: "+detail[0]+"\n"
        contact+="Mobile: "+detail[1]+"\n"
        contact+="Email: "+detail[2]+"\n"
        contact+="Birthday: "+detail[3]+"\n"
    l=Label(newwindow)
    l.place(x=10,y=10)
    l.configure(text=contact)

def edit1():
    clearall()
    index=eba.curselection()
    if index:
        eb1.insert(0,eba.get(index))
        detail=dict1[eb1.get()]
        eb2.insert(0,detail[0])
        eb3.insert(0,detail[1])
        eb4.insert(0,detail[2])
        eb5.insert(0,detail[3])
    else:
        messagebox.showerror("Error","Select a name")

def delete1():
    index=eba.curselection()
    if index:
        del dict1[eba.get(index)]
        eba.delete(index)
        clearall()
    else:
        messagebox.showerror("Error","Select a name")

def reset():
    clearall()
    eba.delete(0,END)
    dict1.clear()

def save():
    f=asksaveasfile(defaultextension=".txt")
    if f :
        print(dict1,file=f)
        reset()
    else:
        messagebox.showerror("Error","Address book not saved")

def open():
    global dict1
    reset()
    f=askopenfile(title="Open file")
    if f:
        dict1=eval(f.read())
        for i in dict1.keys():
            eba.insert(END,i)
        ab.configure(text=os.path.basename(f.name))
    else:
        messagebox.showerror("Error","Address book not opened")


ab=Label(screen,text="My Address Book")
ab.place(x=115,y=30)

editb=Button(screen,text="Edit",command=edit1)
editb.place(x=30,y=750)

db=Button(screen,text="Delete",command=delete1)
db.place(x=190,y=750)

sb=Button(screen,text="Save",width=20,command=save)
sb.place(x=325,y=850)

ob=Button(screen,text="Open",command=open)
ob.place(x=525,y=30)

nb=Label(screen,text="Name:")
nb.place(x=445,y=120)

ab2=Label(screen,text="Address:")
ab2.place(x=445,y=240)

mb=Label(screen,text="Mobile:")
mb.place(x=445,y=360)

eb=Label(screen,text="Email:")
eb.place(x=445,y=480)

bb=Label(screen,text="Birthday:")
bb.place(x=445,y=600)

ub=Button(screen,text="Update/Add",command=add)
ub.place(x=555,y=720)

eb1=Entry(screen)
eb1.place(x=555,y=120)

eb2=Entry(screen)
eb2.place(x=555,y=240)

eb3=Entry(screen)
eb3.place(x=555,y=360)

eb4=Entry(screen)
eb4.place(x=555,y=480)

eb5=Entry(screen)
eb5.place(x=555,y=600)

eba=Listbox(screen,width=30,height=19)
eba.place(x=25,y=95)
eba.bind("<<ListboxSelect>>",display1)

mainloop()