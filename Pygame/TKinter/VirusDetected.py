# Activity 2

from tkinter import *
from tkinter import messagebox

root = Tk()
root.geometry("200x200")

def msg():
    messagebox.showinfo("Virus Detected", "A virus has been detected on your system. Please take immediate action to remove it.")

button = Button(root, text="Check for Virus", command=msg)
button.place(x=40, y=80)
root.mainloop()