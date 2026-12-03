from tkinter import*

window = Tk()
window.geometry("700x700")
window.title("ROCK PAPER SCISSORS")
window.config(background = "grey")

title = Label(window, text = "ROCK PAPER SCISSORS")
title.place(x = 300, y = 90)

winner = Label(window, text = "")
winner.place (x = 300, y = 125)

choice = Label(window, text = "Your options : ")
choice.place(x = 150,y = 180)

rock = Button(window, text = "ROCK")
rock.place(x = 300, y = 180)

paper = Button(window, text = "PAPER")
paper.place(x = 350, y = 180)

scissors = Button(window, text = "SCISSORS")
scissors.place(x = 400, y = 180)

score = Label(window, text = "Score : ")
score.place(x = 150, y = 300)

comp_choice = Label(window, text = "Computers choice : ")
comp_choice.place(x = 250, y = 300)

your_choice = Label(window, text = "Your choice : ")
your_choice.place(x = 250 , y = 350)

comp_score = Label(window, text = "Computer's score : ")
comp_score.place(x = 450 , y = 300)

your_score = Label(window, text = "Your score : ")
your_score.place(x = 450, y = 350 )

window.mainloop()