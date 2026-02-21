#!/usr/bin/env python3
import tkinter as tk
from gui import PayrollApp

def main():
    root = tk.Tk()
    app = PayrollApp(root)
    root.mainloop()

if __name__ == '__main__':
    main()


