import tkinter as tk
from tkinter import ttk


class HistoryWindow:
    """Окно истории вычислений"""
    
    def __init__(self, parent, theme, localization, history_manager, on_insert, on_pin):
        self.window = tk.Toplevel(parent)
        self.window.title(localization.get("history"))
        self.window.geometry("400x500")
        self.window.configure(bg=theme.get("bg"))
        
        self.theme = theme
        self.localization = localization
        self.history_manager = history_manager
        self.on_insert = on_insert
        self.on_pin = on_pin
        
        self.build_ui()
    
    def build_ui(self):
        # Canvas для скролла
        canvas = tk.Canvas(self.window, bg=self.theme.get("bg"), highlightthickness=0)
        scrollbar = ttk.Scrollbar(self.window, orient="vertical", command=canvas.yview)
        scrollable_frame = tk.Frame(canvas, bg=self.theme.get("bg"))
        
        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )
        
        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw", width=380)
        canvas.configure(yscrollcommand=scrollbar.set)
        
        canvas.pack(side="left", fill="both", expand=True, padx=10, pady=10)
        scrollbar.pack(side="right", fill="y")
        
        # Подсказка
        tk.Label(
            scrollable_frame,
            text=self.localization.get("click_to_insert"),
            bg=self.theme.get("bg"),
            fg="#8b949e",
            font=("Arial", 10)
        ).pack(pady=(0, 10))
        
        # История
        for item in reversed(self.history_manager.get_all()):
            self.create_history_item(scrollable_frame, item)
        
        # Кнопки управления
        btn_frame = tk.Frame(self.window, bg=self.theme.get("bg"))
        btn_frame.pack(fill="x", padx=10, pady=5)
        
        tk.Button(
            btn_frame,
            text=self.localization.get("clear_history"),
            command=self.clear_history,
            bg=self.theme.get("btn_clear"),
            fg="white",
            font=("Arial", 10),
            relief="flat"
        ).pack(side="left", padx=2)
    
    def create_history_item(self, parent, item):
        """Создание элемента истории"""
        frame = tk.Frame(parent, bg=self.theme.get("bg"))
        frame.pack(fill="x", pady=2)
        
        btn = tk.Button(
            frame,
            text=item,
            bg=self.theme.get("display_bg"),
            fg=self.theme.get("display_fg"),
            font=("Consolas", 11),
            relief="flat",
            anchor="w",
            padx=5,
            command=lambda: self.insert_item(item)
        )
        btn.pack(side="left", fill="x", expand=True)
        
        pin_btn = tk.Button(
            frame,
            text="📌",
            bg=self.theme.get("btn_extra"),
            fg="white",
            font=("Arial", 10),
            relief="flat",
            width=3,
            command=lambda: self.pin_item(item)
        )
        pin_btn.pack(side="right", padx=(2, 0))
    
    def insert_item(self, item):
        """Вставка из истории"""
        self.on_insert(item)
        self.window.destroy()
    
    def pin_item(self, item):
        """Закрепление результата"""
        self.on_pin(item)
    
    def clear_history(self):
        """Очистка истории"""
        self.history_manager.clear()
        self.window.destroy()
    
    def destroy(self):
        if self.window:
            self.window.destroy()