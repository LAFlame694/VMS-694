import tkinter as tk
from tkinter import messagebox
from database.database import insert_visitor
import datetime

class AddVisitorWindow:
    def __init__(self, root):
        self.root = root
        self.root.title("Add Visitor")
        self.root.geometry("400x500")
        self.root.configure(bg="#f5f6fa")

        # header
        title = tk.Label(
            self.root,
            text="Add Visitor Details",
            font=("Helvetica", 1, "bold"),
            bg="#2f3640",
            fg="white",
            pady=10,
        )
        title.pack(fill="x")

        # fields frame
        form_frame = tk.Frame(self.root, bg="#f5f6fa", pady=20)
        form_frame.pack(padx=20, pady=10)

        labels = [
            "Full Name:",
            "Phone Number:",
            "ID Number:",
            "Person to Visit:",
            "Reason for Visit:"
        ]
        self.entries = {}

        for i, label_text in enumerate(labels):
            label = tk.Label(form_frame, text=label_text, font=("Helvetica", 12), bg="#f5f6fa")
            label.grid(row=i, column=0, sticky="w", pady=5)

            entry = tk.Entry(form_frame, font=("Helvetica",12))
            entry.grid(row=i, column=1, pady=5)
            self.entries[label_text] = entry

        # save button
        save_btn = tk.Button(
            self.root,
            text="💾 Save Visitor",
            font=("Helvetica", 12, "bold"),
            bg="#44bd32",
            fg="white",
            width=20,
            command=self.save_visitor
        )
        save_btn.pack(pady=20)

    def save_visitor(self):
        # collect form data
        name = self.entries["Full Name:"].get().strip()
        phone = self.entries["Phone Number:"].get().strip()
        id_number = self.entries["ID Number:"].get().strip()
        person_to_visit = self.entries["Person to Visit:"].get().strip()
        reason = self.entries["Reason for Visit:"].get().strip()
        time_in = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        # basic validation
        if not all([name, phone, id_number, person_to_visit, reason]):
            messagebox.showwarning("Missing Info", "Please fill in all fields.")
            return
        
        # insert into database
        insert_visitor(name, phone, id_number, person_to_visit, reason, time_in)

        messagebox.showinfo("Success", f"Visitor {name} added successfully!")
        self.root.destroy()