from tkinter import*
import random
import tkinter.messagebox

number = random.randint(1,20)

def ok_button():
    my_name = name.get()
    tkinter.messagebox.showinfo("name", "Hey " + my_name + "I'm thinking of a number between 1-20. Can you guess the number I'm thinking of?" )


window = Tk()
window.title("GUESS THE NUMBER")
window.geometry("700x700")
window.config(bg = "Light Blue")


n = Label(window, text = "What's your name? : ")
n.place(x = 150, y = 260)

name = Entry(window, width = 25)
name.place(x = 150, y = 315)

ok = Button(window, text = "OK", command = ok_button)
ok.place(x = 350, y =315 )

g = Label(window, text = "Take a Guess : ")
g.place(x = 150, y = 400 )

guess = Entry(window, width = 5)
guess.place (x = 275, y = 400)

guessb = Button(window, text = "GUESS")
guessb.place(x = 350, y = 400 )

window.mainloop()
