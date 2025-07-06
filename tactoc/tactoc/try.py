from tkinter import*
from tkinter import messagebox
import random
import pygame
pygame.mixer.init()


def update_after_computer():
    global x_o,  flag
    x_o = True
    

    checkforwin()
    flag += 1

def computer_move():
    pygame.mixer.Sound("C:\\Users\\HP OMEN\\Downloads\\tactoc\\790532__weak_hero__mouse-click.wav").play()
    buttons = [btn1, btn2, btn3, btn4, btn5, btn6, btn7, btn8, btn9]
    empty_buttons = [btn for btn in buttons if btn["text"] == ""]

    # All possible winning combos
    combos = [
        (btn1, btn2, btn3),
        (btn4, btn5, btn6),
        (btn7, btn8, btn9),
        (btn1, btn5, btn9),
        (btn3, btn5, btn7),
        (btn1, btn4, btn7),
        (btn2, btn5, btn8),
        (btn3, btn6, btn9)
    ]

    # Step 1: Can computer win?
    for combo in combos:
        texts = [btn["text"] for btn in combo]
        if texts.count("O") == 2 and texts.count("") == 1:
            empty = combo[texts.index("")]
            empty["text"] = "O"
            empty["bg"] = "black"
            update_after_computer()
            return

    # Step 2: Can computer block player X?
    for combo in combos:
        texts = [btn["text"] for btn in combo]
        if texts.count("X") == 2 and texts.count("") == 1:
            empty = combo[texts.index("")]
            empty["text"] = "O"
            empty["bg"] = "black"
            update_after_computer()
            return

    # Step 3: Just pick random
    if empty_buttons:
        chosen_button = random.choice(empty_buttons)  # Pick a random one
        chosen_button["text"] = "O"  # Set it to "O"
        chosen_button["bg"] = "black"
        update_after_computer()
def ButtonClick1(button):
    global x_o, flag
    button["bg"] = "black"
    pygame.mixer.Sound("C:\\Users\\HP OMEN\\Downloads\\tactoc\\790532__weak_hero__mouse-click.wav").play()
    if button["text"] == "" and x_o:
        button["text"] = "X"
        x_o = False
        checkforwin()
        flag += 1
        window.after(500, computer_move)  # Let computer play after 0.5 sec

def ButtonClick(button):
    global x_o,flag
    
    if button["text"]=="" and x_o:
        pygame.mixer.Sound("C:\\Users\\HP OMEN\\Downloads\\tactoc\\790532__weak_hero__mouse-click.wav").play()
        button["text"]="X"
        button['fg']='red'
        button["bg"] = "black"
        x_o=False
        xo=False
        flag+=1
        checkforwin()
        
    elif button["text"]=="" and not x_o:
        pygame.mixer.Sound("C:\\Users\\HP OMEN\\Downloads\\tactoc\\790532__weak_hero__mouse-click.wav").play()
        button["text"]="O"
        button['fg']='blue'
        button["bg"] = "black"
        x_o=True
        xo=True
        flag+=1
        checkforwin()
        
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


def checkforwin():
    global button1, button2, button3, button4, button5, button6, button7, button8, button9, flag,x,y,w,z,btn1, btn2, btn3, btn4, btn5, btn6, btn7, btn8, btn9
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
            x=x+1
            nm1["text"]=player1+": "+str(x)
            z=z+1
            nm3['text']=nm+": "+str(z)
            reset_game("Player X won!")   
            return
        elif all(btn["text"] == "O" for btn in combo):
            y=y+1
            nm2["text"]=player2+": "+str(y)
            w=w+1
            cmp['text']=cpnm+": "+str(w)
            reset_game("Player O won!")
            return
    winning_combinations1 = [
        (btn1, btn2, btn3),
        (btn4, btn5, btn6),
        (btn7, btn8, btn9),
        (btn1, btn5, btn9),
        (btn3, btn5, btn7),
        (btn1, btn4, btn7),
        (btn2, btn5, btn8),
        (btn3, btn6, btn9)
    ]
    for combo in winning_combinations1:
        if all(btn["text"] == "X" for btn in combo):
            x=x+1
            nm1["text"]=player1+": "+str(x)
            z=z+1
            nm3['text']=nm+": "+str(z)
            reset_game("Player X won!")
            return
        elif all(btn["text"] == "O" for btn in combo):
            y=y+1
            nm2["text"]=player2+": "+str(y)
            w=w+1
            cmp['text']=cpnm+": "+str(w)
            reset_game("Player O won!")
            return
    
    
    if flag == 9:
        reset_game("Game Tied")

def reset_game(message):
    global x_o, flag , y , number_round ,yy,x,ent
    x_o = True
    flag = 0
    yy=yy+1

    # Update round label text
    b = "Rounds " + str(yy+1)+ " of " + str(number_round)
    round_label.config(text=b)
    def back():
        global yy, x, y
        yy = 0
        x = 0
        y = 0
        nm1['text'] = ""
        nm2['text'] = ""
        nm3['text'] = ""
        cmp['text'] = 'computer'
        form2.pack_forget()
        selct.pack(pady=100)
        entry1.delete(0, END)
        entry2.delete(0, END)
        entryb2.delete(0, END)
        retry_button.pack_forget()
        winner_label.pack_forget()
        result.pack_forget()
    
    if str(number_round) == str(yy):
       if ent:
        if x > y:
            form2.pack_forget()
            winner_label = Label(window, text=f"{player1} wins the game!", fg="green", background='black', font=(" Geometric	", 30, "bold"))
            winner_label.pack(pady=100)
            result1= str(x)+" : "+str(y)
            result = Label(window, text=result1, fg="white", background='black', font=(" Geometric	", 30, "bold"))
            result.pack()
            #pygame.mixer.Sound("C:\\Users\\HP OMEN\\Downloads\\tactoc\\747349__luhninja__victory-success-win-sound-guitar-dry.wav").play()
            reset_game("")
            retry_button = Button(window, text="Play Again", command= back, fg="green", background='blue', font=(" Geometric	", 20, "bold"))
            retry_button.pack(pady=20)
        elif y > x:
            form2.pack_forget()
            winner_label = Label(window, text=f"{player2} wins the game!", fg="blue", background='black', font=(" Geometric	", 30, "bold"))
            winner_label.pack(pady=100)
            result1= str(x)+" : "+str(y)
            result = Label(window, text=result1, fg="white", background='black', font=(" Geometric	", 30, "bold"))
            result.pack()
            #pygame.mixer.Sound("C:\\Users\\HP OMEN\\Downloads\\tactoc\\747349__luhninja__victory-success-win-sound-guitar-dry.wav").play()
            reset_game("")
            retry_button = Button(window, text="Play Again", command= back, fg="green", background='blue', font=(" Geometric	", 20, "bold"))
            retry_button.pack(pady=20)
        elif y== x:
            form2.pack_forget()
            winner_label = Label(window, text="It's a tie!", fg="yellow", background='black', font=(" Geometric	", 30, "bold"))
            winner_label.pack(pady=100)
            result1= str(x)+" : "+str(y)
            result = Label(window, text=result1, fg="white", background='black', font=(" Geometric	", 30, "bold"))
            result.pack()
            reset_game("")
            retry_button = Button(window, text="Play Again", command=back, fg="green", background='blue', font=(" Geometric	", 20, "bold"))
            retry_button.pack(pady=20)
    else:
      buttons = [button1, button2, button3, button4, button5, button6, button7, button8, button9]
      for btn in buttons:
        btn["text"] = ""
        btn["bg"] = "gray"
      if message != "":
        messagebox.showinfo("Tic Tac Toe", message)
      buttons = [btn1, btn2, btn3, btn4, btn5, btn6, btn7, btn8, btn9]
      for btn in buttons:
        btn["text"] = ""
        btn["bg"] = "gray"
    
def human():

    selct.pack_forget()  
    selecet_frame.pack()

def next():
    global player1,x
    name23=entry1.get()
    if name23 !="":
        player1=name23
        nm1['text']=name23+": "+str(x)
        start_mode.pack_forget()
        start2_mode.pack(pady=100)
    else:
        messagebox.showwarning(message="Please submit you name!")


def next2():
    global player2,y,ent
    ent=True
    name24=entry2.get()
    if name24 !="":
        player2=name24
        nm2['text']=name24+": "+str(y)
        start2_mode.pack_forget()
        form2.pack()
        # Update round label text
        b = "Rounds " + str(yy+1)+ " of " + str(number_round)
        round_label.config(text=b)
    else:
        messagebox.showwarning(message="Please submit you name!")

def compNext():
    global z,w,nm,cpnm, ent
    cul=entryb2.get()
    z,w=0,0
    if cul!="":
        nm=cul
        nm3['text']=cul+': '+str(z)
        cmp['text']='computer: '+str(w)
        start_mode1.pack_forget()
        computer.pack()
        board.pack()
        ent=False
        
        back1Next.pack()
def comp1next():
    selct.pack_forget()  
    start_mode1.pack()
def compBack():
    start_mode1.pack_forget()
    entryb2.delete(0, END)
    selct.pack()
def compBackgame():
    global z,w, nm, cpnm
    computer.pack_forget()
    board.pack_forget()
    back1Next.pack_forget()
    z,w=0,0
    reset_game( '')
    entryb2.delete(0, END)
    selct.pack()
def select_number():
    global number_round
    selected_index = number_listbox.curselection()
    if selected_index:
        number_round = number_listbox.get(selected_index)
        selecet_frame.pack_forget()
        start_mode.pack(pady=100)
    print("Selected number of rounds:", number_round)
    
window = Tk()
#window.geometry("400x500")
window.geometry("600x700")
window.resizable(False, False)

window.title("Tic Tac Toe")
window.config(background="black")
player1="...."
player2="...."
x_o = True
flag = 0
x=0
y=0
z=0
w=0
nm=""
cpnm='computer'


selct=Frame(window,background="black")
Text12=Label(selct,text="SELECT one!",fg="green",background="black",font=(" Geometric	",35,"bold"))
Text12.pack()
btn23=Frame(selct,background='black')
Button(btn23,text="Computer VS Human",fg="white",background="black",font=(" Geometric	",15,"bold"),command=comp1next).grid(row=1,column=1,padx=20)
Button(btn23,text="Human VS Human",fg="white",background="black",font=(" Geometric	",15,"bold"),command=human).grid(row=1,column=2,padx=20)
btn23.pack(pady=30)
image1=PhotoImage(file='download.png')
Label(selct,image=image1).pack()

selct.pack()




start_mode=Frame(window,background='black')
Label(start_mode,text="Player 1 enter your name",fg="green",background='black',font=(" Geometric	",25,"bold")).pack()
entry1=Entry(start_mode,fg="green",background='gray',border=2,font=(" Geometric	",25,"bold"))
entry1.pack(pady=20)
Button(start_mode,text="Next",command=next,fg="green",background='blue',font=(" Geometric	",25,"bold")).pack(pady=20)



start2_mode=Frame(window,background='black')
Label(start2_mode,text="Player 2 enter your name",fg="green",background='black',font=(" Geometric	",25,"bold")).pack()
entry2=Entry(start2_mode,fg="green",background='gray',border=2,font=(" Geometric	",25,"bold"))
entry2.pack(pady=20)
Button(start2_mode,text="Next",command=next2,fg="green",background='blue',font=(" Geometric	",25,"bold")).pack(pady=20)


form2=Frame(window,background='black')
form= Frame(form2,background='black')


form23=Frame(form2,background='black')
yy=0
yy = 0
b="Rounds"+" "+str(yy+1)
round_label = Label(form2, text=b, fg="green", background='black', font=(" Geometric	", 25, "bold"))
round_label.pack()
nm1=Label(form23,text="",fg="white",background='red',font=(" Geometric	",25,"bold"))
nm2=Label(form23,text="",fg="white",background='blue',font=(" Geometric	",25,"bold"))
nm1.grid(row=1,column=1,padx=80,pady=30)
nm2.grid(row=1,column=2,padx=80,pady=30)
form23.pack()



button1 = Button(form, text="", font=("arial", 60, "bold"),
                 bg="gray", fg="white", width=3, command=lambda: ButtonClick(button1))
button1.grid(row=0, column=0)
button2 = Button(form, text="", font=("arial", 60, "bold"),
                 bg="gray", fg="white", width=3, command=lambda: ButtonClick(button2))
button2.grid(row=0, column=1)
button3 = Button(form, text="", font=("arial", 60, "bold"),
                 bg="gray", fg="white", width=3, command=lambda: ButtonClick(button3))
button3.grid(row=0, column=2)

button4 = Button(form, text="", font=("arial", 60, "bold"),
                 bg="gray", fg="white", width=3, command=lambda: ButtonClick(button4))
button4.grid(row=1, column=0)
button5 = Button(form, text="", font=("arial", 60, "bold"),
                 bg="gray", fg="white", width=3, command=lambda: ButtonClick(button5))
button5.grid(row=1, column=1)
button6 = Button(form, text="", font=("arial", 60, "bold"),
                 bg="gray", fg="white", width=3, command=lambda: ButtonClick(button6))
button6.grid(row=1, column=2)

button7 = Button(form, text="", font=("arial", 60, "bold"),
                 bg="gray", fg="white", width=3, command=lambda: ButtonClick(button7))
button7.grid(row=2, column=0)
button8 = Button(form, text="", font=("arial", 60, "bold"),
                 bg="gray", fg="white", width=3, command=lambda: ButtonClick(button8))
button8.grid(row=2, column=1)
button9 = Button(form, text="", font=("arial", 60, "bold"),
                 bg="gray", fg="white", width=3, command=lambda: ButtonClick(button9))
button9.grid(row=2, column=2)
form.pack()


start_mode1=Frame(window,background='black')
Label(start_mode1,text="Player 1 enter your name",fg="green",background='black',font=(" Geometric	",25,"bold")).pack()
entryb2=Entry(start_mode1,fg="green",background='gray',border=2,font=(" Geometric	",25,"bold"))
entryb2.pack(pady=20) 
goNextBack=Frame(start_mode1,background='black')
btn10=Button(goNextBack,text="Next",fg="green",background='blue',font=(" Geometric	",25,"bold"),command=compNext)
btn11=Button(goNextBack,text="Back",fg="green",background='blue',font=(" Geometric	",25,"bold"),command=compBack)
btn11.grid(row=0,column=0,padx=20)
btn10.grid(row=0,column=1,padx=20)
goNextBack.pack()





computer=Frame(window,background='black')
back1Next=Frame(window,background='black')
back1=Button(back1Next,text="Back",fg="green",background='blue',font=(" Geometric	",25,"bold"),command=compBackgame)
back1.grid(row=0,column=0)

nm3=Label(computer,text='',fg="white",background='red',font=(" Geometric	",25,"bold"))
cmp=Label(computer,text='computer',fg="white",background='blue',font=(" Geometric	",25,"bold"))
nm3.grid(row=1,column=1,pady=30,padx=80)
cmp.grid(row=1,column=2,padx=80,pady=30)
board=Frame(window)
btn1 = Button(board, text="", font=("arial", 60, "bold"),
                 bg="gray", fg="white", width=3, command=lambda: ButtonClick1(btn1))
btn1.grid(row=0, column=0)
btn2 = Button(board, text="", font=("arial", 60, "bold"),
                 bg="gray", fg="white", width=3, command=lambda: ButtonClick1(btn2))
btn2.grid(row=0, column=1)
btn3 = Button(board, text="", font=("arial", 60, "bold"),
                 bg="gray", fg="white", width=3, command=lambda: ButtonClick1(btn3))
btn3.grid(row=0, column=2)

btn4 = Button(board, text="", font=("arial", 60, "bold"),
                 bg="gray", fg="white", width=3, command=lambda: ButtonClick1(btn4))
btn4.grid(row=1, column=0)
btn5 = Button(board, text="", font=("arial", 60, "bold"),
                 bg="gray", fg="white", width=3, command=lambda: ButtonClick1(btn5))
btn5.grid(row=1, column=1)
btn6 = Button(board, text="", font=("arial", 60, "bold"),
                 bg="gray", fg="white", width=3, command=lambda: ButtonClick1(btn6))
btn6.grid(row=1, column=2)

btn7 = Button(board, text="", font=("arial", 60, "bold"),
                 bg="gray", fg="white", width=3, command=lambda: ButtonClick1(btn7))
btn7.grid(row=2, column=0)
btn8 = Button(board, text="", font=("arial", 60, "bold"),
                 bg="gray", fg="white", width=3, command=lambda: ButtonClick1(btn8))
btn8.grid(row=2, column=1)
btn9 = Button(board, text="", font=("arial", 60, "bold"),
                 bg="gray", fg="white", width=3, command=lambda: ButtonClick1(btn9))
btn9.grid(row=2, column=2)

selecet_frame=Frame(window,background='black')
number_round = ""
message_12=Label(selecet_frame, text="Select the number of rounds", fg="green", background='black', font=(" Geometric	", 30, "bold"))
message_12.pack(pady=20)
numbers = [str(i) for i in range(1, 11)]
number_listbox = Listbox(selecet_frame, listvariable=StringVar(value=numbers), height=10, selectmode='single', background='gray', fg='white', font=(" Geometric	", 20, "bold"))
number_listbox.pack(pady=10)
button_round = Button(selecet_frame, text="Next", command=lambda: select_number(), fg="green", background='blue', font=(" Geometric	", 25, "bold"))
button_round.pack(pady=10)
window.mainloop()
