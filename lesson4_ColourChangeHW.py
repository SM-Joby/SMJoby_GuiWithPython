from tkinter import*
import random

window = Tk()
window.geometry("200x200")
window.title("COLOUR MAGIC")
window.config(background = "yellow")

def change():
    colours = ["red", "blue", "green", "purple", "orange"]
    c = random.choice(colours)
    window.configure(bg = c)

b1 = Button(window,text = "change colour", command = change)
b1.place(x=250, y=250)

window.mainloop()