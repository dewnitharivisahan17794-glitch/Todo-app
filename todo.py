import tkinter as tk
from tkinter import ttk

todo = tk.Tk()
title = todo.title("TODO")
size = todo.geometry(f'700x500')
icon = todo.iconbitmap(r'C:\Users\USER\OneDrive\Documents\GitHub\Todo app\todo.ico')
resize = todo.resizable('False','False')
tasks = []
task = tk.StringVar()
def add_tasks(event):
    task = entry1.get()
    entry1.delete(0,tk.END)
    if task:
        with open('textfile.txt', 'a') as file:
            file.write(f'\n{task}')
        listbox.insert(tk.END, task)
        tasks.append(task)

def delete_task():
    task = listbox.get(tk.ANCHOR)
    listbox.delete(tk.ANCHOR)
    tasks.remove(task)
    with open ('textfile.txt', 'w') as file:
        for task in tasks:
            file.write(f'\n{task}')


def open_task():
    with open('textfile.txt', 'r') as file:
        T = file.readlines()
        for task in T:
            if task != '\n':
                listbox.insert(tk.END, task)
                tasks.append(f'\n{task}')



lable1 = ttk.Label(todo, text="ALL TASKS", font='arial 20 bold', foreground='Red')
lable1.pack()
entry1 = ttk.Entry(todo, width=8, textvariable=task, font='arial 13 italic')
entry1.pack(fill='x', padx=10, pady=20)

frame1 =ttk.Frame(todo, width=400, height=300)
frame1.pack()

listbox = tk.Listbox(frame1, width= 75, height=17, font='arial 13')
listbox.pack()
open_task()
entry1.bind('<Return>', add_tasks)
s = ttk.Style()
s.configure('TButton', font=('arial', 12))

button1 = ttk.Button(todo, text='Delete', style='TButton', command=delete_task)
button1.pack(pady=10)
todo.mainloop()