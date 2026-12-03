from tkinter import*

window = Tk()
window.geometry("600x600")
window.title("Euros to dollars")
window.config(background = "grey")

heading = Label(window, text = "Euros to Dollars")
heading.place(x = 260,y = 150)

def change ():
    e = euro_space.get()
    if e.isdigit(): # make e a float due to decimal points
        decimal_e = float(e)
        todollar = decimal_e*1.11
        dollar_space.config(text = str(todollar) )


money = Label(window, text = "€ -> $")
money.place(x = 260, y = 100)

euro = Label(window, text = "source currency amount (€)")
euro.place (x = 75, y = 225)

euro_space = Entry(window, width = 10)
euro_space.place (x = 375, y = 225)

dollar = Label(window, text = "target currency amount ($)")
dollar.place(x = 75, y = 375)

dollar_space = Label(window, text = "____")
dollar_space.place(x =375, y = 375)

convert = Button(window, text = "CONVERT", bd = 5, command = change)
convert.place(x = 260, y = 450)

window.mainloop()