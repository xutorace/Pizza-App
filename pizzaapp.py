from tkinter import *
from tkinter.ttk import *

screen = Tk()
screen.geometry("700x400")
screen.title("Pizza App")

p = StringVar()
q = StringVar()
size = StringVar()

welcome = Label(screen, text="Welcome to Pizza Hut", font=("Arial", 14))
welcome.place(x=315, y=65)

fav = Label(screen, text="Select Your Fav Pizza:", font=("Arial", 10))
fav.place(x=55, y=120)

combo = Combobox(screen, textvariable=p, width=20)
combo["values"] = ["Veg Extravaganza", "Margherita Pizza", "Veg Pizza", "Non-Veg Pizza"]
combo.place(x=323, y=115)

quantity_label = Label(screen, text="Enter Quantity:", font=("Arial", 10))
quantity_label.place(x=75, y=155)

quantity = Combobox(screen, textvariable=q, width=20)
quantity["values"] = ["1", "2", "3", "4", "5", "6", "7", "8", "9", "10"]
quantity.place(x=323, y=150)

small = Radiobutton(screen, text="S", variable=size, value="Small")
small.place(x=655, y=115)

medium = Radiobutton(screen, text="M", variable=size, value="Medium")
medium.place(x=655, y=150)

large = Radiobutton(screen, text="L", variable=size, value="Large")
large.place(x=655, y=185)

def order():
    result.config(text="You ordered " + q.get() + " " + p.get() + " " + size.get() + " Size Pizza(s)")

button = Button(screen, text="Order", command=order)
button.place(x=365, y=225)

result = Label(screen, text="", font=("Arial", 10))
result.place(x=240, y=270)

mainloop()  