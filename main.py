#!/usr/bin/env python3
import sys
import os

# Добавляем текущую папку в путь для импортов
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import tkinter as tk
from ui.main_window import MainWindow


def main():
    root = tk.Tk()
    app = MainWindow(root)
    try:
        root.mainloop()
    except KeyboardInterrupt:
        print("Program stopped")


if __name__ == "__main__":
    main()