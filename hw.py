from tkinter import*
import random

options=[("Heads", 1), ("Tails", 0)]

def flip_coin():
    result=random.choice(options)
    if result[1]==0:
        Result_label.config(text="It's Heads!")
    else:
        Result_label.config(text="It's Tails!")

wndw=Tk()
wndw.title("Coin Toss")

Title_label=Label(wndw, text="Heads or Tails?", font=("Arial", 25, "bold"))
Title_label.pack(pady=10)

Flip_button=Button(wndw, text="Flip Coin", width=15, bd=0, fg="black", bg="grey", command=flip_coin)
Flip_button.pack(pady=10)

Result_label=Label(wndw, text="", font=("Arial", 20, "bold"), fg="Green")
Result_label.pack(pady=10)

wndw.mainloop()