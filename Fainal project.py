import tkinter as tk
from tkinter import messagebox


root = tk.Tk()
root.title("To-Do List App")
root.geometry("400x450")


def add_task():
    task = entry.get()
    if task !="":
        listbox.insert(tk.END,task)
        entry.delete(0, tk.END)
    else:
        messagebox.showwarning("warning", "Please enter a task.")

def delete_task():
    try:
        selected = listbox.curselection()
        listbox.delete(selected)
    except:
        massegebox.showwarning("Warning", "Please select a task to delete.")


def clear_tasks():
    listbox.delete(0, tk.END)


task_entry=tk.Entry(root, width=30, font=("Arial", 14)) 
task_entry.pack(pady=10)


add_btn = tk.Button(root, text="Add Task",width=20,command=add_task)
add_btn.pack(pady=5)


delete_btn = tk.Button(root, text="Delete Selected Task", width=20, command=delete_task)
delete_btn.pack(pady=5)

clear_btn = tk.Button(root, text="Clear All Task", width=20, command=clear_tasks)
clear_btn.pack(pady=5)


task_listbox = tk.Listbox(root, width=35, height=10, font=("Arial",12))
task_listbox.pack(pady=15)



root.mainloop()


