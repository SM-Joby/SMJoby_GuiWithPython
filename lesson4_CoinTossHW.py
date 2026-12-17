from tkinter import*
import random

options = [("heads", 0),("tails", 1)]

def pick():
    u = random.choice(options)
    if u[1] == 1 :
        win.config(text = "its tails")
    elif u[1] == 0:
        win.config(text = "its heads")
   

window = Tk()
window.geometry("700x700")
window.title("ROCK PAPER SCISSORS")
window.config(background = "grey")


title = Label(window, text = "COIN TOSS", bg = "light Blue")
title.place(x = 300, y = 100)
coin = Button(window, text = "FLIP COIN", command = pick, width = 20, height = 15, bg = "yellow")
coin.place(x =300, y = 180)
win = Label(window, text = " ", bg = "pink")
win.place (x = 300, y =460 )

window.mainloop()


