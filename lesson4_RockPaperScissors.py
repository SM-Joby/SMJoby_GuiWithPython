from tkinter import*
import random

options = [("rock", 0),("paper", 1), ("scissors", 2)]

cscore = 0
uscore = 0

def comp_win():
    global cscore, uscore
    cscore = cscore+1
    winner.config(text = "Computer wins")
    comp_score.config(text = "Computer's score :" + str(cscore))
    your_score.config(text = "Your score :" + str(uscore))

def you_win():
    global cscore, uscore
    uscore = uscore+1
    winner.config(text = "You win")
    comp_score.config(text = "Computer's score :" + str(cscore))
    your_score.config(text = "Your score :" + str(uscore))

def tie():
    global cscore, uscore
    winner.config(text = "Tie")
    comp_score.config(text = "Computer's score :" + str(cscore))
    your_score.config(text = "Your score :" + str(uscore))

def you_pick(user_input):
    global cscore, uscore
    print(user_input)
    computer_input = comp_pick()
    print(computer_input)
    your_choice.config(text = "Your choice: " + str(user_input))
    comp_choice.config(text = "Computers choice" + str(computer_input))
    if  user_input == computer_input :
        tie()
    elif user_input[1] == 0 :
        if computer_input[1] == 1 :
            comp_win()
        elif computer_input[1] == 2:
            you_win()
    elif user_input[1] == 1 : 
        if computer_input[1] == 0:
            you_win()
        elif computer_input[1] == 2:
            comp_win()
    elif user_input[1] == 2 :
        if computer_input[1] == 0:
            comp_win()
        elif computer_input[1] == 1:
            you_win()


def comp_pick():#continue later
    return random.choice(options)

    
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

rock = Button(window, text = "ROCK", command = lambda:you_pick(options[0]) )
rock.place(x = 300, y = 180)

paper = Button(window, text = "PAPER", command = lambda:you_pick(options[1]))
paper.place(x = 350, y = 180)

scissors = Button(window, text = "SCISSORS", command = lambda:you_pick(options[2]))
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