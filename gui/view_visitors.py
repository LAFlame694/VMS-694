import tkinter as tk
from tkinter import messagebox, ttk
from database.database import fetch_visitors, delete_visitor, update_time_out
from datetime import datetime

class ViewVisitorsWindow:
    def __init__(self, main_window):
        self.main_window = main_window
        
        # Create new window properly
        self.root = tk.Toplevel()
        self.root.title("View Visitors")
        self.root.geometry("1500x700")
        self.root.configure(bg="#f5f6fa")

        # HIDE MAIN WINDOW
        self.main_window.withdraw()

        # Restore main window on close
        self.root.protocol("WM_DELETE_WINDOW", self.on_close)

        # ----------------- Title ----------------- #
        title_label = tk.Label(
            self.root,
            text="Visitor Records",
            font=("Helvetica", 16, "bold"),
            bg="#2f3640",
            fg="white",
            pady=10,
        )
        title_label.pack(fill="x")

        # ----------------- Table Frame ----------------- #
        table_frame = tk.Frame(self.root, bg="#f5f6fa")
        table_frame.pack(padx=20, pady=20, fill="both", expand=True)

        # Scrollbars
        scroll_y = ttk.Scrollbar(table_frame, orient="vertical")
        scroll_x = ttk.Scrollbar(table_frame, orient="horizontal")

        # Table setup
        self.visitor_table = ttk.Treeview(
            table_frame,
            columns=(
                "id", "name", "id_number", "phone",
                "person_to_visit", "reason", "time_in", "time_out"
            ),
            yscrollcommand=scroll_y.set,
            xscrollcommand=scroll_x.set,
            show="headings"
        )

        scroll_y.pack(side="right", fill="y")
        scroll_x.pack(side="bottom", fill="x")
        scroll_y.config(command=self.visitor_table.yview)
        scroll_x.config(command=self.visitor_table.xview)

        headings = [
            ("id", "ID", 50),
            ("name", "Full Name", 150),
            ("id_number", "ID Number", 100),
            ("phone", "Phone Number", 100),
            ("person_to_visit", "Person to Visit", 150),
            ("reason", "Reason for Visit", 150),
            ("time_in", "Time In", 150),
            ("time_out", "Time Out", 150)
        ]

        for col, text, width in headings:
            self.visitor_table.heading(col, text=text)
            self.visitor_table.column(col, width=width, anchor="center")

        self.visitor_table.pack(fill="both", expand=True)

        # ---------- Table Styles ---------- #
        style = ttk.Style()
        style.configure("Treeview", font=("Helvetica", 11))
        style.configure("Treeview.Heading", font=("Helvetica", 12, "bold"))

        # Row color tags
        self.visitor_table.tag_configure("checked_out", background="#dcdde1", font=("Helvetica", 10, "italic"))
        self.visitor_table.tag_configure("active", background="#ffffff", font=("Helvetica", 11, "normal"))

        # ----------------- Buttons ----------------- #
        btn_frame = tk.Frame(self.root, bg="#f5f6fa")
        btn_frame.pack(pady=10)

        refresh_btn = tk.Button(
            btn_frame, text="🔄 Refresh", bg="#273c75", fg="white",
            font=("Helvetica", 12), width=12, command=self.load_data
        )
        refresh_btn.grid(row=0, column=0, padx=10)

        self.timeout_btn = tk.Button(
            btn_frame, text="⏰ Update Time Out", bg="#44bd32", fg="white",
            font=("Helvetica", 12), width=16, command=self.set_time_out
        )
        self.timeout_btn.grid(row=0, column=1, padx=10)

        delete_btn = tk.Button(
            btn_frame, text="🗑️ Delete", bg="#e84118", fg="white",
            font=("Helvetica", 11), width=12, command=self.delete_visitor
        )
        delete_btn.grid(row=0, column=2, padx=10)

        # Load data
        self.load_data()

        # Bind selection event
        self.visitor_table.bind("<<TreeviewSelect>>", self.on_select)

    # ------------ Load data ------------ #
    def load_data(self):
        for item in self.visitor_table.get_children():
            self.visitor_table.delete(item)

        visitors = fetch_visitors()

        for row in visitors:
            tag = "checked_out" if row[-1] and str(row[-1]).strip() != "" else "active"
            self.visitor_table.insert("", "end", values=row, tags=(tag,))

        self.timeout_btn.config(state="disabled")

    # ------------ When selecting a visitor ------------ #
    def on_select(self, event):
        selected = self.visitor_table.focus()
        if not selected:
            self.timeout_btn.config(state="disabled")
            return

        visitor_data = self.visitor_table.item(selected, "values")
        print("DEBUG selected values:", visitor_data)

        if not visitor_data:
            self.timeout_btn.config(state="disabled")
            return

        time_out = visitor_data[-1]

        # Allow clicking only if no time_out recorded
        if time_out in (None, "", "None", "null", "NULL") or str(time_out).strip().lower() == "none":
            self.timeout_btn.config(state="normal")
        else:
            self.timeout_btn.config(state="disabled")

    # ------------ Delete visitor ------------ #
    def delete_visitor(self):
        selected = self.visitor_table.focus()
        if not selected:
            messagebox.showwarning("Warning", "Please select a visitor to delete.")
            return

        visitors_data = self.visitor_table.item(selected, 'values')
        visitor_id = visitors_data[0]

        confirm = messagebox.askyesno("Confirm Delete", "Are you sure you want to delete this visitor?")
        if confirm:
            delete_visitor(visitor_id)
            self.load_data()
            messagebox.showinfo("Deleted", "Visitor deleted successfully.")
    
    # ---------- Set Time Out ----------
    def set_time_out(self):
        selected = self.visitor_table.focus()
        if not selected:
            messagebox.showwarning("Warning", "Please select a visitor to update.")
            return

        visitor_data = self.visitor_table.item(selected, "values")
        visitor_id = visitor_data[0]
        time_out = visitor_data[-1]

        if time_out not in (None, "", "None", "null", "NULL") and str(time_out).strip().lower() != "none":
            messagebox.showinfo("Info", "This visitor already has a recorded Time Out.")
            return

        now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        update_time_out(visitor_id, now)
        self.load_data()
        messagebox.showinfo("Updated", "Time out set successfully.")

    # ---------- CLOSE WINDOW ----------
    def on_close(self):
        """Restore the main window and close this one."""
        self.main_window.deiconify()
        self.root.destroy()
