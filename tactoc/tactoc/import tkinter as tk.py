import tkinter as tk
from tkinter import messagebox

def select_number():
    selected = number_var.get()
    if selected:
        messagebox.showinfo("Selection", f"You selected: {selected}")
    else:
        messagebox.showwarning("Warning", "Please select a number.")

root = tk.Tk()
root.title("Select a Number")

number_var = tk.StringVar()

numbers = [str(i) for i in range(1, 11)]
number_listbox = tk.Listbox(root, listvariable=tk.StringVar(value=numbers), height=10, selectmode='single')
number_listbox.pack(pady=10)

def on_select(event):
    selection = number_listbox.curselection()
    if selection:
        number_var.set(numbers[selection[0]])

number_listbox.bind('<<ListboxSelect>>', on_select)

select_btn = tk.Button(root, text="Select", command=select_number)
select_btn.pack(pady=10)

root.mainloop()