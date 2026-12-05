import customtkinter as ctk
import db

def add_new_task():
    title = title_entry.get()
    if not title: 
        return 
    db.add_task(db.db_path, title)
    title_entry.delete(0, ctk.END)
    refresh_tasks()

def delete_and_refresh(task_id):
    db.delete_task(db.db_path, task_id)
    refresh_tasks()

def toggle_and_refresh(task_id):
    db.toggle_task(db.db_path, task_id)

def refresh_tasks():
    tasks = db.get_tasks(db.db_path)
    for widget in tasks_frame.winfo_children(): 
        widget.destroy()
    for task in tasks:
        task_id = task[0]
        title = task[1]

        task_frame = ctk.CTkFrame(tasks_frame, fg_color="transparent")
        task_frame.pack(fill="x", pady=2)
        
        is_done = task[2]
 
        display_title = title if len(title) <= 30 else title[:30] + "..."
        
        checkbox = ctk.CTkCheckBox(
        task_frame, 
        text=display_title, 
        command=lambda id=task[0]: toggle_and_refresh(id),
        )

        if is_done == 1:
            checkbox.select()
        
        checkbox.pack(side="left", padx=(5, 0))
        
        del_btn = ctk.CTkButton(task_frame, text="X", width=30, fg_color="red", command=lambda id=task[0]: delete_and_refresh(id))
        del_btn.pack(side="right", padx=5)

ctk.set_appearance_mode("System")
ctk.set_default_color_theme("blue")

app = ctk.CTk()
app.title("To-Do List")
app.geometry("400x500")

title_entry = ctk.CTkEntry(app, placeholder_text="Enter a new task")
title_entry.pack(pady=10, padx=20, fill="x")

add_btn = ctk.CTkButton(app, text="Add tasks", command=add_new_task)
add_btn.pack(pady=5)

tasks_frame = ctk.CTkScrollableFrame(app)
tasks_frame.pack(pady=10, padx=20, fill="both", expand=True)


refresh_tasks()
app.mainloop()