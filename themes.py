class CalculatorTheme:
    """Класс для управления темами оформления"""
    
    THEMES = {
        "dark": {
            "bg": "#0d1117",
            "display_bg": "#161b22",
            "display_fg": "#00ff88",
            "btn_num": "#21262d",
            "btn_op": "#30363d",
            "btn_eq": "#238636",
            "btn_clear": "#da3633",
            "btn_extra": "#8957e5",
            "btn_menu": "#1f6feb",
            "text": "#c9d1d9",
            "hover": "#484f58"
        },
        "light": {
            "bg": "#f0f0f0",
            "display_bg": "#ffffff",
            "display_fg": "#2ea043",
            "btn_num": "#e0e0e0",
            "btn_op": "#d0d0d0",
            "btn_eq": "#2ea043",
            "btn_clear": "#cf222e",
            "btn_extra": "#8250df",
            "btn_menu": "#0969da",
            "text": "#24292f",
            "hover": "#b0b0b0"
        }
    }
    
    def __init__(self, theme_name="dark"):
        self.current = self.THEMES.get(theme_name, self.THEMES["dark"])
        self.current_name = theme_name
    
    def get(self, key):
        return self.current.get(key)
    
    def toggle(self):
        """Переключение между темами"""
        new_name = "light" if self.current_name == "dark" else "dark"
        self.current = self.THEMES[new_name]
        self.current_name = new_name
        return new_name