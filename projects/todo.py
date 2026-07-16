import tkinter as tk

# Create window
root = tk.Tk()
root.title("To-Do App")
root.geometry("400x500")

# Task list
tasks = []

# Functions
def add_task():
    task = entry.get()

    if task != "":
        listbox.insert(tk.END, task)
        entry.delete(0, tk.END)

def delete_task():
    selected = listbox.curselection()

    if selected:
        listbox.delete(selected)

# Heading
title = tk.Label(root, text="My To-Do List", font=("Arial", 20))
title.pack(pady=10)

# Input box
entry = tk.Entry(root, width=30, font=("Arial", 14))
entry.pack(pady=10)

# Add button
add_button = tk.Button(
    root,
    text="Add Task",
    width=20,
    command=add_task
)
add_button.pack(pady=5)

# Task list display
listbox = tk.Listbox(
    root,
    width=35,
    height=15,
    font=("Arial", 12)
)
listbox.pack(pady=10)

# Delete button
delete_button = tk.Button(
    root,
    text="Delete Task",
    width=20,
    command=delete_task
)
delete_button.pack(pady=5)

# Run app
root.mainloop()