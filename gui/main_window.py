import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
from gui.add_visitors import AddVisitorWindow
from gui.view_visitors import ViewVisitorsWindow

class MainWindow:
    def __init__(self, root):
        self.root = root
        self.root.title("Visitor Management System")
        self.root.geometry("600x400")
        self.root.resizable(False, False)
        self.root.configure(bg="#f5f6fa")

        # app title
        title_label = tk.Label(
            self.root,
            text="Visitor Management System",
            font=("Helvetica", 18, "bold"),
            bg="#2f3640",
            fg="white",
            pady=15,
            padx= 10,
        )
        title_label.pack(fill="x")

        # buttons frame
        btn_frame = tk.Frame(self.root, bg="#f5f6fa")
        btn_frame.pack(pady=50)

        # buttons
        add_btn = tk.Button(
            btn_frame,
            text="➕ Add Visitor",
            font=("Helvetica", 12),
            bg="#44bd32",
            fg="white",
            width=20,
            command=self.open_add_visitor
        )
        add_btn.grid(row=0, column=0, padx=20, pady=15)

        view_btn = tk.Button(
            btn_frame,
            text="👁️ View Visitors",
            font=("Helvetica", 12),
            bg="#273c75",
            fg="white",
            width=20,
            command=self.open_view_visitors
        )
        view_btn.grid(row=1, column=0, padx=20, pady=15)

        exit_btn = tk.Button(
            btn_frame,
            text="🚪 Exit",
            font=("Helvetica", 12),
            bg="#e84118",
            fg="white",
            width=20,
            command=self.root.quit
        )
        exit_btn.grid(row=2, column=0, padx=20, pady=15)

        # Footer
        footer = tk.Label(
            self.root,
            text="© 2025 Visitor Management System",
            bg="#f5f6fa",
            fg="#718093",
            font=("Helvetica", 10)
        )
        footer.pack(side="bottom", pady=10)

    # ----------------- window actions ----------------- #
    def open_add_visitor(self):
        add_window = tk.Toplevel(self.root)
        AddVisitorWindow(add_window)

    def open_view_visitors(self):
        ViewVisitorsWindow(self.root)
 

        