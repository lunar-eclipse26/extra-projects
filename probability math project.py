from tkinter import *
import random
window=Tk()
window.title("Probability work")
window.geometry("400x400")
label=Label(window,text="which one are you doing?")
label.pack()
name_entry=Entry(window)
name_entry.pack()
rolled=Label(window,text="you rolled: ")
rolled.pack()
def job_picker():
    name=name_entry.get()
    options=["plant a tree","clean up","watch a documentary","do nothing"]
    rolled_option=random.choice(options)
    rolled.config(text=name+" rolled: "+rolled_option)
roll_button=Button(window,text="roll!",command=job_picker)
roll_button.pack()
window.mainloop()