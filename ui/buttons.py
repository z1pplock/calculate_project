import tkinter as tk


class ButtonFactory:
    """Фабрика компактных кнопок"""
    
    def __init__(self, parent, theme, command_callback):
        self.parent = parent
        self.theme = theme
        self.command_callback = command_callback
    
    def create(self, text, row, col, btn_type="num", command=None, colspan=1, width=None, height=None):
        colors = {
            "num": self.theme.get("btn_num"),
            "op": self.theme.get("btn_op"),
            "eq": self.theme.get("btn_eq"),
            "clear": self.theme.get("btn_clear"),
            "extra": self.theme.get("btn_extra")
        }
        
        bg_color = colors.get(btn_type, self.theme.get("btn_num"))
        fg_color = "white" if btn_type != "num" else self.theme.get("text")
        
        btn_width = width if width else (8 if colspan > 1 else 4)
        btn_height = height if height else 1
        
        def click_handler():
            if command:
                command()
            else:
                self.command_callback(text)
        
        btn = tk.Button(
            self.parent,
            text=text,
            width=btn_width,
            height=btn_height,
            font=("Segoe UI", 12, "bold"),
            bg=bg_color,
            fg=fg_color,
            activebackground=self.theme.get("hover"),
            relief="flat",
            bd=1,
            command=click_handler
        )
        
        btn.grid(row=row, column=col, columnspan=colspan, padx=1, pady=1, sticky="nsew")
        
        btn.bind('<Enter>', lambda e, b=btn: b.config(bg=self.theme.get("hover")))
        btn.bind('<Leave>', lambda e, b=btn: b.config(bg=bg_color))
        
        return btn