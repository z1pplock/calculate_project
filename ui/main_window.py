#!/usr/bin/env python3
import tkinter as tk
from tkinter import messagebox
import math
import re

from config import ConfigManager
from localization import Localization
from themes import CalculatorTheme
from memory import CalculatorMemory
from history_manager import HistoryManager
from utils.helpers import truncate_result

from ui.display import Display
from ui.buttons import ButtonFactory
from ui.history_window import HistoryWindow
from ui.settings_window import SettingsWindow
from ui.graph_window import GraphWindow


class MainWindow:
    """Главное окно - КОМПАКТНАЯ ВЕРСИЯ"""
    
    WINDOW_SIZE = "350x420"
    
    def __init__(self, root):
        self.root = root
        
        self.config_manager = ConfigManager()
        self.theme = CalculatorTheme(self.config_manager.get("theme", "dark"))
        self.localization = Localization(self.config_manager.get("language", "ru"))
        self.memory = CalculatorMemory()
        self.history_manager = HistoryManager(self.config_manager.DATA_DIR)
        
        self.sound_enabled = self.config_manager.get("sound", False)
        self.current_mode = self.config_manager.get("mode", "scientific")
        
        self.history_window = None
        self.settings_window = None
        self.graph_window = None
        
        self.menu_buttons = {}
        self.mem_buttons = {}
        self.display = None
        
        self.setup_window()
        self.build_ui()
        self.setup_bindings()
    
    def setup_window(self):
        self.root.geometry(self.WINDOW_SIZE)
        self.root.resizable(False, False)
        self.update_title()
    
    def update_title(self):
        self.root.title(self.localization.get("title"))
    
    def build_ui(self):
        self.root.configure(bg=self.theme.get("bg"))
        
        for i in range(4):
            self.root.grid_columnconfigure(i, weight=1, uniform="col")
        
        self._build_menu()
        self._build_display()
        self._build_memory_buttons()
        
        if self.current_mode == "scientific":
            self._build_scientific_compact()
            self._build_main_compact()
        elif self.current_mode == "basic":
            self._build_main_compact()
        else:
            self._build_programmer_compact()
    
    def _build_menu(self):
        menu_bar = tk.Frame(self.root, bg=self.theme.get("bg"))
        menu_bar.grid(row=0, column=0, columnspan=4, sticky="ew", pady=2, padx=5)
        
        tk.Button(
            menu_bar,
            text=self.localization.get("history"),
            bg=self.theme.get("btn_menu"),
            fg="white",
            font=("Arial", 9),
            relief="flat",
            padx=5,
            command=self.show_history
        ).pack(side="left", padx=1)
        
        tk.Button(
            menu_bar,
            text=self.localization.get("settings"),
            bg=self.theme.get("btn_extra"),
            fg="white",
            font=("Arial", 9),
            relief="flat",
            padx=5,
            command=self.show_settings
        ).pack(side="left", padx=1)
        
        tk.Button(
            menu_bar,
            text="🌙",
            bg=self.theme.get("btn_op"),
            fg="white",
            font=("Arial", 9),
            relief="flat",
            width=3,
            command=self.toggle_theme
        ).pack(side="right", padx=1)
        
        lang_flag = self.localization.FLAGS.get(self.localization.current_lang, "🌍")
        tk.Button(
            menu_bar,
            text=lang_flag,
            bg=self.theme.get("btn_op"),
            fg="white",
            font=("Arial", 9),
            relief="flat",
            width=3,
            command=self.toggle_language_menu
        ).pack(side="right", padx=1)
    
    def _build_display(self):
        self.display = Display(self.root, self.theme)
        self.display.grid(row=1, column=0, columnspan=4, padx=5, pady=3, sticky="nsew")
    
    def _build_memory_buttons(self):
        mem_frame = tk.Frame(self.root, bg=self.theme.get("bg"))
        mem_frame.grid(row=2, column=0, columnspan=4, pady=2, padx=5, sticky="ew")
        
        for i in range(4):
            mem_frame.grid_columnconfigure(i, weight=1, uniform="mem")
        
        buttons = [("MC", self.memory_clear), ("MR", self.memory_recall), 
                   ("M+", self.memory_add), ("M-", self.memory_subtract)]
        
        for col, (text, cmd) in enumerate(buttons):
            tk.Button(
                mem_frame,
                text=text,
                height=1,
                font=("Arial", 9, "bold"),
                bg=self.theme.get("btn_op"),
                fg=self.theme.get("text"),
                relief="flat",
                command=cmd
            ).grid(row=0, column=col, sticky="nsew", padx=1)
    
    def _build_scientific_compact(self):
        sci_frame = tk.Frame(self.root, bg=self.theme.get("bg"))
        sci_frame.grid(row=3, column=0, columnspan=4, pady=2, padx=5, sticky="ew")
        
        for i in range(4):
            sci_frame.grid_columnconfigure(i, weight=1, uniform="sci")
        
        funcs1 = [("sin", "sin("), ("cos", "cos("), ("tan", "tan("), ("√", "sqrt(")]
        funcs2 = [("x²", "**2"), ("xʸ", "**"), ("π", str(math.pi)), ("e", str(math.e))]
        
        for i, (text, val) in enumerate(funcs1):
            self._make_sci_button(sci_frame, text, val, 0, i)
        
        for i, (text, val) in enumerate(funcs2):
            self._make_sci_button(sci_frame, text, val, 1, i)
    
    def _make_sci_button(self, parent, text, value, row, col):
        btn = tk.Button(
            parent,
            text=text,
            height=1,
            font=("Segoe UI", 10),
            bg=self.theme.get("btn_extra"),
            fg="white",
            relief="flat",
            command=lambda v=value: self.insert_symbol(v)
        )
        btn.grid(row=row, column=col, sticky="nsew", padx=1, pady=1)
        btn.bind('<Enter>', lambda e, b=btn: b.config(bg=self.theme.get("hover")))
        btn.bind('<Leave>', lambda e, b=btn: b.config(bg=self.theme.get("btn_extra")))
    
    def _build_main_compact(self):
        btn_frame = tk.Frame(self.root, bg=self.theme.get("bg"))
        btn_frame.grid(row=4, column=0, columnspan=4, pady=2, padx=5, sticky="nsew")
        
        for i in range(4):
            btn_frame.grid_columnconfigure(i, weight=1, uniform="btn")
        
        layout = [
            [('C', 'clear', self.clear), ('⌫', 'clear', self.backspace), 
             ('÷', 'op', None), ('×', 'op', None)],
            [('7', 'num', None), ('8', 'num', None), ('9', 'num', None), 
             ('-', 'op', None)],
            [('4', 'num', None), ('5', 'num', None), ('6', 'num', None), 
             ('+', 'op', None)],
            [('1', 'num', None), ('2', 'num', None), ('3', 'num', None), 
             ('=', 'eq', self.calculate)],
            [('0', 'num', None), ('.', 'num', None), 
             ('Ans', 'extra', self.insert_answer), ('±', 'extra', self.negate)]
        ]
        
        colors = {
            'C': self.theme.get("btn_clear"),
            '⌫': self.theme.get("btn_clear"),
            '=': self.theme.get("btn_eq"),
            'Ans': self.theme.get("btn_extra"),
            '±': self.theme.get("btn_extra")
        }
        
        for row_idx, row in enumerate(layout):
            for col_idx, (text, btn_type, cmd) in enumerate(row):
                display_text = self.localization.get(text) if text in ['C', '⌫', 'Ans', '±'] else text
                bg = colors.get(text, self.theme.get("btn_num"))
                fg = "white" if text in ['C', '⌫', '=', 'Ans', '±'] else self.theme.get("text")
                
                if cmd:
                    command = cmd
                else:
                    command = lambda t=display_text: self.on_button_click(t)
                
                btn = tk.Button(
                    btn_frame,
                    text=display_text,
                    height=1,
                    font=("Segoe UI", 12, "bold"),
                    bg=bg,
                    fg=fg,
                    activebackground=self.theme.get("hover"),
                    relief="flat",
                    command=command
                )
                btn.grid(row=row_idx, column=col_idx, sticky="nsew", padx=1, pady=1)
                
                btn.bind('<Enter>', lambda e, b=btn, c=bg: b.config(bg=self.theme.get("hover")))
                btn.bind('<Leave>', lambda e, b=btn, c=bg: b.config(bg=c))
    
    def _build_programmer_compact(self):
        prog_frame = tk.Frame(self.root, bg=self.theme.get("bg"))
        prog_frame.grid(row=3, column=0, columnspan=4, pady=2, padx=5, sticky="ew")
        
        self.num_system = tk.StringVar(value="dec")
        
        for sys, label in [("dec", "DEC"), ("hex", "HEX"), ("bin", "BIN")]:
            tk.Radiobutton(
                prog_frame,
                text=label,
                variable=self.num_system,
                value=sys,
                command=self.on_num_system_change,
                bg=self.theme.get("bg"),
                fg=self.theme.get("text"),
                selectcolor=self.theme.get("btn_extra"),
                font=("Arial", 9, "bold")
            ).pack(side="left", padx=5)
        
        self._build_main_compact()
    
    def on_button_click(self, text):
        replacements = {'÷': '/', '×': '*', '^': '**',
                       self.localization.get("C"): 'C',
                       self.localization.get("⌫"): '⌫',
                       self.localization.get("Ans"): 'Ans',
                       self.localization.get("±"): '±'}
        symbol = replacements.get(text, text)
        
        if symbol in ['C', 'Clear']:
            self.clear()
        elif symbol == '⌫':
            self.backspace()
        elif symbol == 'Ans':
            self.insert_answer()
        elif symbol == '±':
            self.negate()
        else:
            self.insert_symbol(symbol)
    
    def on_key_press(self, event):
        key = event.char
        
        if key == '\r':
            self.calculate()
        elif key == '\x08':
            self.display.backspace()
        elif key == '\x1b':
            self.display.clear()
        elif key.isdigit() or key in '+-*/.()^':
            self.insert_symbol(key)
        elif key == '=':
            self.calculate()
    
    def insert_symbol(self, symbol):
        self.display.append(symbol)
    
    def insert_answer(self):
        last = self.history_manager.get_last_result()
        if last:
            self.display.set_text("0")
            self.insert_symbol(last)
    
    def insert_pinned_value(self, value):
        self.display.set_text("0")
        self.insert_symbol(value)
    
    def clear(self):
        self.display.clear()
    
    def backspace(self):
        self.display.backspace()
    
    def negate(self):
        self.display.negate()
    
    def calculate(self):
        expression = self.display.get_text()
        expr = expression.replace('^', '**')
        
        safe_dict = {
            'sin': math.sin, 'cos': math.cos, 'tan': math.tan,
            'sqrt': math.sqrt, 'log10': math.log10, 'log': math.log,
            'factorial': math.factorial, 'abs': abs,
            'pi': math.pi, 'e': math.e
        }
        
        try:
            result = eval(expr, {"__builtins__": {}}, safe_dict)
            
            if isinstance(result, float):
                if result.is_integer():
                    result = int(result)
                else:
                    result = round(result, 10)
            
            result_str = truncate_result(str(result), 12)
            
            self.display.set_previous(f"{expression} =")
            self.display.set_text(result_str)
            self.history_manager.add(expression, result_str)
            
        except ZeroDivisionError:
            self.display.set_text(self.localization.get("error_div_zero"))
        except Exception:
            self.display.set_text(self.localization.get("error"))
    
    def on_num_system_change(self):
        system = self.num_system.get()
        current = self.display.get_text()
        
        try:
            if system == "dec":
                if current.startswith("0x"):
                    val = int(current, 16)
                elif current.startswith("0b"):
                    val = int(current, 2)
                else:
                    val = int(float(current))
                self.display.set_text(str(val))
            elif system == "hex":
                val = int(float(current))
                self.display.set_text(hex(val))
            elif system == "bin":
                val = int(float(current))
                self.display.set_text(bin(val))
        except:
            pass
    
    def memory_store(self):
        self.memory.store(self.display.get_text())
    
    def memory_recall(self):
        self.display.set_text(str(self.memory.recall()))
    
    def memory_clear(self):
        self.memory.clear()
    
    def memory_add(self):
        self.memory.add(self.display.get_text())
    
    def memory_subtract(self):
        self.memory.subtract(self.display.get_text())
    
    def show_history(self):
        if self.history_window and hasattr(self.history_window, 'window') and self.history_window.window.winfo_exists():
            self.history_window.window.lift()
            return
        
        self.history_window = HistoryWindow(
            self.root, self.theme, self.localization,
            self.history_manager, self.insert_from_history, self.pin_from_history
        )
    
    def insert_from_history(self, item):
        try:
            expression = item.split('=')[0].strip()
            self.display.set_text("0")
            for char in expression:
                self.display.append(char)
        except:
            pass
    
    def pin_from_history(self, item):
        self.history_manager.pin(item)
    
    def show_settings(self):
        if self.settings_window and hasattr(self.settings_window, 'window') and self.settings_window.window.winfo_exists():
            self.settings_window.window.lift()
            return
        
        self.settings_window = SettingsWindow(
            self.root, self.theme, self.localization,
            self.config_manager, self.history_manager,
            self.toggle_sound, self.change_language,
            self.insert_pinned_value
        )
    
    def show_graph(self):
        if self.graph_window and hasattr(self.graph_window, 'dialog') and self.graph_window.dialog.winfo_exists():
            self.graph_window.dialog.lift()
            return
        
        self.graph_window = GraphWindow(self.root, self.theme, self.localization)
    
    def toggle_mode(self):
        modes = ["basic", "scientific", "programmer"]
        current_idx = modes.index(self.current_mode)
        self.current_mode = modes[(current_idx + 1) % len(modes)]
        self.config_manager.set("mode", self.current_mode)
        self.rebuild_ui()
    
    def toggle_theme(self):
        new_theme = self.theme.toggle()
        self.config_manager.set("theme", new_theme)
        self.rebuild_ui()
    
    def toggle_language_menu(self):
        menu = tk.Toplevel(self.root)
        menu.title(self.localization.get("languages"))
        menu.geometry("200x300")
        menu.configure(bg=self.theme.get("bg"))
        menu.resizable(False, False)
        
        tk.Label(
            menu,
            text=self.localization.get("languages"),
            bg=self.theme.get("bg"),
            fg=self.theme.get("text"),
            font=("Arial", 14, "bold")
        ).pack(pady=10)
        
        langs = self.localization.get_available_languages()
        for code, name in langs.items():
            is_current = code == self.localization.current_lang
            btn = tk.Button(
                menu,
                text=name + (" ✓" if is_current else ""),
                bg=self.theme.get("btn_menu") if is_current else self.theme.get("btn_op"),
                fg="white",
                font=("Arial", 11),
                relief="flat",
                width=15,
                command=lambda c=code: [self.change_language(c), menu.destroy()]
            )
            btn.pack(pady=3)
    
    def change_language(self, lang_code):
        self.localization.set_language(lang_code)
        self.config_manager.set("language", lang_code)
        self.rebuild_ui()
    
    def toggle_sound(self):
        self.sound_enabled = not self.sound_enabled
        self.config_manager.set("sound", self.sound_enabled)
    
    def rebuild_ui(self):
        for widget in self.root.winfo_children():
            widget.destroy()
        self.build_ui()
    
    def setup_bindings(self):
        self.root.bind('<Key>', self.on_key_press)
        self.root.bind('<Return>', lambda e: self.calculate())
        self.root.bind('<Escape>', lambda e: self.display.clear())
        self.root.bind('<BackSpace>', lambda e: self.display.backspace())