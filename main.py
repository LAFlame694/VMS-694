import tkinter as tk
from database.database import init_db
from gui.main_window import MainWindow

def main():
    # initialize the database
    init_db()

    # launch the main application window
    root = tk.Tk()
    app = MainWindow(root)
    root.mainloop()

if __name__ == "__main__":
    main()