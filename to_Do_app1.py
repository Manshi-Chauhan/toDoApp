import tkinter as tk
from tkinter import messagebox

# Task Class
class Task:
    def __init__(self, description):
        self.description = description
        self.completed = False

    def mark_completed(self):
        self.completed = True


# Main App Class
class ToDoApp:
    def __init__(self, root):
        self.root = root
        self.root.title("To-Do List App")

        self.tasks = []

        # Entry box
        self.task_entry = tk.Entry(root, width=40)
        self.task_entry.pack(pady=10)

        # Add Button
        self.add_btn = tk.Button(root, text="Add Task", command=self.add_task)
        self.add_btn.pack(pady=5)

        # Listbox
        self.listbox = tk.Listbox(root, width=50, height=10)
        self.listbox.pack(pady=10)

        # Complete Button
        self.complete_btn = tk.Button(root, text="Mark Completed", command=self.complete_task)
        self.complete_btn.pack(pady=5)

        # Delete Button
        self.delete_btn = tk.Button(root, text="Delete Task", command=self.delete_task)
        self.delete_btn.pack(pady=5)

    def add_task(self):
        text = self.task_entry.get()
        if text == "":
            messagebox.showwarning("Warning", "Task cannot be empty!")
            return
        
        task = Task(text)
        self.tasks.append(task)
        self.update_listbox()
        self.task_entry.delete(0, tk.END)

    def update_listbox(self):
        self.listbox.delete(0, tk.END)
        for i, task in enumerate(self.tasks):
            status = "✔" if task.completed else "❌"
            self.listbox.insert(tk.END, f"{i+1}. {task.description} [{status}]")

    def complete_task(self):
        try:
            index = self.listbox.curselection()[0]
            self.tasks[index].mark_completed()
            self.update_listbox()
        except:
            messagebox.showwarning("Warning", "Select a task first!")

    def delete_task(self):
        try:
            index = self.listbox.curselection()[0]
            del self.tasks[index]
            self.update_listbox()
        except:
            messagebox.showwarning("Warning", "Select a task first!")


# Run App
root = tk.Tk()
app = ToDoApp(root)
root.mainloop()