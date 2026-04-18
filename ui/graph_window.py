import tkinter as tk
from tkinter import messagebox

try:
    import matplotlib.pyplot as plt
    import numpy as np
    HAS_MATPLOTLIB = True
except ImportError:
    HAS_MATPLOTLIB = False
    plt = None
    np = None


class GraphWindow:
    """Окно построения графиков"""
    
    def __init__(self, parent, theme, localization):
        self.dialog = tk.Toplevel(parent)
        self.dialog.title(localization.get("graph"))
        self.dialog.geometry("450x200")
        self.dialog.configure(bg=theme.get("bg"))
        self.dialog.resizable(False, False)
        
        self.theme = theme
        self.localization = localization
        
        self.build_ui()
    
    def build_ui(self):
        tk.Label(
            self.dialog,
            text=self.localization.get("enter_function"),
            bg=self.theme.get("bg"),
            fg=self.theme.get("text"),
            font=("Arial", 12)
        ).pack(pady=10)
        
        self.entry = tk.Entry(
            self.dialog,
            font=("Consolas", 14),
            bg=self.theme.get("display_bg"),
            fg=self.theme.get("display_fg"),
            insertbackground=self.theme.get("display_fg"),
            width=30
        )
        self.entry.pack(pady=5, padx=20)
        self.entry.insert(0, "sin(x)")
        
        btn_frame = tk.Frame(self.dialog, bg=self.theme.get("bg"))
        btn_frame.pack(pady=15)
        
        tk.Button(
            btn_frame,
            text=self.localization.get("build_graph"),
            command=self.build,
            bg=self.theme.get("btn_eq"),
            fg="white",
            font=("Arial", 12, "bold"),
            relief="flat",
            width=15
        ).pack(side="left", padx=5)
        
        examples_frame = tk.Frame(self.dialog, bg=self.theme.get("bg"))
        examples_frame.pack(pady=5)
        
        examples = ["sin(x)", "cos(x)", "x**2", "x**3", "sqrt(x)"]
        tk.Label(
            examples_frame,
            text="Примеры:",
            bg=self.theme.get("bg"),
            fg="#8b949e",
            font=("Arial", 10)
        ).pack(side="left")
        
        for ex in examples:
            tk.Button(
                examples_frame,
                text=ex,
                bg=self.theme.get("btn_op"),
                fg="white",
                font=("Arial", 9),
                relief="flat",
                command=lambda e=ex: self.set_example(e)
            ).pack(side="left", padx=2)
    
    def set_example(self, example):
        self.entry.delete(0, tk.END)
        self.entry.insert(0, example)
    
    def build(self):
        if not HAS_MATPLOTLIB:
            messagebox.showerror(
                "Error", 
                "Matplotlib не установлен.\nУстановите: pip install matplotlib numpy"
            )
            return
        
        func_str = self.entry.get()
        self.dialog.destroy()
        self.plot_graph(func_str)
    
    def plot_graph(self, func_str):
        try:
            replacements = {
                'sin': 'np.sin',
                'cos': 'np.cos',
                'tan': 'np.tan',
                'sqrt': 'np.sqrt',
                'log': 'np.log',
                'exp': 'np.exp',
                'abs': 'np.abs',
                'pi': 'np.pi',
                'e': 'np.e',
                '^': '**'
            }
            
            func_code = func_str
            for old, new in replacements.items():
                func_code = func_code.replace(old, new)
            
            x = np.linspace(-10, 10, 1000)
            y = eval(func_code)
            
            plt.figure(figsize=(10, 6))
            plt.plot(x, y, 'g-', linewidth=2)
            plt.grid(True, alpha=0.3)
            plt.title(f'y = {func_str}')
            plt.xlabel('x')
            plt.ylabel('y')
            plt.axhline(y=0, color='k', linewidth=0.5)
            plt.axvline(x=0, color='k', linewidth=0.5)
            plt.tight_layout()
            plt.show()
            
        except Exception as e:
            messagebox.showerror("Error", str(e))
    
    def destroy(self):
        if self.dialog:
            self.dialog.destroy()