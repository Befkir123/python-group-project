from tkinter import*
from tkinter import messagebox
def ButtonClick(button):
    global x_o,flag,xo
    button["bg"] = "#2ec4b6"
    if button["text"]=="" and x_o:
        button["text"]="X"
        x_o=False
        xo=False
        if xo:
          label["text"]="Player X is you turn."
        else:
          label["text"]="Player O is you turn."
        checkforwin()
        flag+=1
    elif button["text"]=="" and not x_o:
        button["text"]="O"
        x_o=True
        xo=True
        if xo:
          label["text"]="Player X is you turn."
        else:
          label["text"]="Player O is you turn."
        checkforwin()
        flag+=1
"""
1 2 3
4 5 6
7 8 9
1 5 9
3 5 7
1 4 7
2 5 8
3 6 9
"""
def text(txt):
    if xo:
        txt["text"]="Player X is you turn."
    else:
         txt["text"]="Player O is you turn."

def checkforwin():
    global button1, button2, button3, button4, button5, button6, button7, button8, button9, flag
    winning_combinations = [
        (button1, button2, button3),
        (button4, button5, button6),
        (button7, button8, button9),
        (button1, button5, button9),
        (button3, button5, button7),
        (button1, button4, button7),
        (button2, button5, button8),
        (button3, button6, button9)
    ]
    
    for combo in winning_combinations:
        if all(btn["text"] == "X" for btn in combo):
            reset_game("Player X won!")
            return
        elif all(btn["text"] == "O" for btn in combo):
            reset_game("Player O won!")
            return
    
    if flag == 8:
        reset_game("Game Tied")

def reset_game(message):
    global x_o, flag
    x_o = True
    flag = 0
    label["text"] = "Player X's turn"
    buttons = [button1, button2, button3, button4, button5, button6, button7, button8, button9]
    for btn in buttons:
        btn["text"] = ""
        btn["bg"] = "#ffb5a7"
    messagebox.showinfo("Tic Tac Toe", message)
        

window = Tk()
form= Frame(window)
window.title("Tic Tac Toe")
xo = True
x_o = True
flag = 0
label=Label(window,text="Player X is your turn",  font=("Arial", 16, "bold"),  # Font style: (Font name, Size, Weight)
             fg="white",                  # Text color (foreground)
             bg="blue",                    # Background color
             padx=10, pady=5,              # Padding inside label
             borderwidth=5,                # Border thickness
              relief="groove",              # Border style (ridge, sunken, raised, etc.)
              width=35
              )
label.pack()
button1 = Button(form, text="", font=("arial", 60, "bold"),
                 bg="#ffb5a7", fg="white", width=3, command=lambda: ButtonClick(button1))
button1.grid(row=0, column=0)
button2 = Button(form, text="", font=("arial", 60, "bold"),
                 bg="#ffb5a7", fg="white", width=3, command=lambda: ButtonClick(button2))
button2.grid(row=0, column=1)
button3 = Button(form, text="", font=("arial", 60, "bold"),
                 bg="#ffb5a7", fg="white", width=3, command=lambda: ButtonClick(button3))
button3.grid(row=0, column=2)

button4 = Button(form, text="", font=("arial", 60, "bold"),
                 bg="#ffb5a7", fg="white", width=3, command=lambda: ButtonClick(button4))
button4.grid(row=1, column=0)
button5 = Button(form, text="", font=("arial", 60, "bold"),
                 bg="#ffb5a7", fg="white", width=3, command=lambda: ButtonClick(button5))
button5.grid(row=1, column=1)
button6 = Button(form, text="", font=("arial", 60, "bold"),
                 bg="#ffb5a7", fg="white", width=3, command=lambda: ButtonClick(button6))
button6.grid(row=1, column=2)

button7 = Button(form, text="", font=("arial", 60, "bold"),
                 bg="#ffb5a7", fg="white", width=3, command=lambda: ButtonClick(button7))
button7.grid(row=2, column=0)
button8 = Button(form, text="", font=("arial", 60, "bold"),
                 bg="#ffb5a7", fg="white", width=3, command=lambda: ButtonClick(button8))
button8.grid(row=2, column=1)
button9 = Button(form, text="", font=("arial", 60, "bold"),
                 bg="#ffb5a7", fg="white", width=3, command=lambda: ButtonClick(button9))
button9.grid(row=2, column=2)
form.pack(pady=(20, 10))
window.mainloop()