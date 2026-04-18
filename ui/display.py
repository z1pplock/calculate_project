import tkinter as tk


class Display:
    """Компактный дисплей"""
    
    MAX_LENGTH = 15
    
    def __init__(self, parent, theme):
        self.theme = theme
        
        # Основной фрейм
        self.frame = tk.Frame(parent, bg=theme.get("display_bg"), bd=1, relief="sunken")
        
        # Предыдущее выражение - маленькое
        self.prev_label = tk.Label(
            self.frame,
            text="",
            font=("Arial", 9),
            bg=theme.get("display_bg"),
            fg="#8b949e"
        )
        self.prev_label.pack(anchor="e", padx=5, pady=(2, 0))
        
        # Главный дисплей - компактный
        self.main_label = tk.Label(
            self.frame,
            text="0",
            font=("Segoe UI", 24, "bold"),
            bg=theme.get("display_bg"),
            fg=theme.get("display_fg"),
            width=10,
            anchor="e"
        )
        self.main_label.pack(anchor="e", padx=5, pady=(0, 2))
        
        self.current_expression = ""
    
    def grid(self, **kwargs):
        self.frame.grid(**kwargs)
    
    def get_text(self):
        return self.main_label.cget("text")
    
    def set_text(self, text):
        self.main_label.config(text=str(text))
    
    def set_previous(self, text):
        self.prev_label.config(text=text)
    
    def clear(self):
        self.main_label.config(text="0")
        self.prev_label.config(text="")
        self.current_expression = ""
    
    def append(self, symbol):
        text = self.get_text()
        
        if "Error" in text:
            text = ""
        
        if text == "0" and symbol not in ['.', '+', '-', '*', '/', '^']:
            text = ""
        
        if len(text) >= self.MAX_LENGTH:
            return False
        
        operators = ['+', '-', '*', '/', '.', '^']
        if symbol in operators and text and text[-1] in operators:
            text = text[:-1]
        
        new_text = text + symbol
        self.set_text(new_text)
        return True
    
    def backspace(self):
        text = self.get_text()
        
        if "Error" in text:
            self.set_text("0")
            return
        
        if len(text) > 1:
            self.set_text(text[:-1])
        else:
            self.set_text("0")
    
    def negate(self):
        try:
            val = float(self.get_text())
            self.set_text(str(-val))
        except ValueError:
            pass