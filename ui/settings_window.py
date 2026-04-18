import tkinter as tk
from tkinter import messagebox


class SettingsWindow:
    def __init__(self, parent, theme, localization, config_manager, history_manager, 
                 on_sound_toggle, on_language_change, on_insert_value=None):
        self.window = tk.Toplevel(parent)
        self.window.title(localization.get("settings"))
        self.window.geometry("380x450")
        self.window.configure(bg=theme.get("bg"))
        self.window.resizable(False, False)
        
        self.theme = theme
        self.localization = localization
        self.config_manager = config_manager
        self.history_manager = history_manager
        self.on_sound_toggle = on_sound_toggle
        self.on_language_change = on_language_change
        self.on_insert_value = on_insert_value
        
        self.build_ui()
    
    def build_ui(self):
        # Закрепленные результаты
        tk.Label(
            self.window,
            text=self.localization.get("pinned_results"),
            bg=self.theme.get("bg"),
            fg=self.theme.get("text"),
            font=("Arial", 12, "bold")
        ).pack(pady=5)
        
        # Скролл для закрепленных
        pinned_canvas = tk.Canvas(self.window, bg=self.theme.get("bg"), highlightthickness=0, height=80)
        pinned_scroll = tk.Scrollbar(self.window, orient="vertical", command=pinned_canvas.yview)
        pinned_frame = tk.Frame(pinned_canvas, bg=self.theme.get("bg"))
        
        pinned_frame.bind("<Configure>", lambda e: pinned_canvas.configure(scrollregion=pinned_canvas.bbox("all")))
        pinned_canvas.create_window((0, 0), window=pinned_frame, anchor="nw", width=360)
        pinned_canvas.configure(yscrollcommand=pinned_scroll.set)
        
        pinned_canvas.pack(fill="x", padx=10, pady=2)
        pinned_scroll.pack(side="right", fill="y")
        
        pinned = self.history_manager.get_pinned()
        if pinned:
            for i, item in enumerate(pinned):
                self.create_pinned_item(pinned_frame, item, i)
        else:
            tk.Label(
                pinned_frame,
                text="(empty)",
                bg=self.theme.get("bg"),
                fg="#8b949e",
                font=("Arial", 10)
            ).pack()
        
        # Разделитель
        tk.Frame(self.window, bg=self.theme.get("btn_op"), height=1).pack(fill="x", padx=10, pady=5)
        
        # === ЯЗЫКИ ===
        tk.Label(
            self.window,
            text=self.localization.get("languages"),
            bg=self.theme.get("bg"),
            fg=self.theme.get("text"),
            font=("Arial", 12, "bold")
        ).pack(pady=5)
        
        # Контейнер для языков со скроллом
        lang_container = tk.Frame(self.window, bg=self.theme.get("bg"))
        lang_container.pack(fill="x", padx=10, pady=2)
        
        # Canvas для скролла языков
        lang_canvas = tk.Canvas(
            lang_container, 
            bg=self.theme.get("bg"), 
            highlightthickness=0, 
            height=150
        )
        
        # Скроллбар
        lang_scroll = tk.Scrollbar(
            lang_container, 
            orient="vertical", 
            command=lang_canvas.yview
        )
        
        # Фрейм с языками внутри canvas
        lang_frame = tk.Frame(lang_canvas, bg=self.theme.get("bg"))
        
        # Привязка скролла к canvas
        lang_frame.bind(
            "<Configure>", 
            lambda e: lang_canvas.configure(scrollregion=lang_canvas.bbox("all"))
        )
        
        # Создаем окно в canvas
        lang_canvas.create_window((0, 0), window=lang_frame, anchor="nw", width=340)
        lang_canvas.configure(yscrollcommand=lang_scroll.set)
        
        # Располагаем canvas и скролл
        lang_canvas.pack(side="left", fill="both", expand=True)
        lang_scroll.pack(side="right", fill="y")
        
        # Привязываем колесико мыши и тачпад
        def on_mousewheel(event):
            lang_canvas.yview_scroll(int(-1*(event.delta/120)), "units")
        
        def on_touchpad_scroll(event):
            if event.num == 4:  # Вверх
                lang_canvas.yview_scroll(-1, "units")
            elif event.num == 5:  # Вниз
                lang_canvas.yview_scroll(1, "units")
        
        # Windows/macOS
        lang_canvas.bind_all("<MouseWheel>", on_mousewheel)
        # Linux
        lang_canvas.bind_all("<Button-4>", on_touchpad_scroll)
        lang_canvas.bind_all("<Button-5>", on_touchpad_scroll)
        
        # Заполняем языки
        from localization import Localization
        langs = Localization().get_available_languages()
        
        current_lang = self.config_manager.get("language", "ru")
        
        # Равномерная сетка 2x3 для 6 языков
        for i, (code, name) in enumerate(langs.items()):
            row = i // 2
            col = i % 2
            
            is_current = code == current_lang
            
            btn = tk.Button(
                lang_frame,
                text=name + (" ✓" if is_current else ""),
                bg=self.theme.get("btn_menu") if is_current else self.theme.get("btn_op"),
                fg="white",
                font=("Arial", 10),
                relief="flat",
                height=2,
                command=lambda c=code: self.change_language(c)
            )
            btn.grid(row=row, column=col, padx=5, pady=3, sticky="nsew")
        
        # Растягиваем колонки равномерно
        lang_frame.grid_columnconfigure(0, weight=1, uniform="lang")
        lang_frame.grid_columnconfigure(1, weight=1, uniform="lang")
        
        # Разделитель
        tk.Frame(self.window, bg=self.theme.get("btn_op"), height=1).pack(fill="x", padx=10, pady=5)
        
        # Звук
        sound_text = self.localization.get("sound_on") if self.config_manager.get("sound") else self.localization.get("sound_off")
        tk.Button(
            self.window,
            text=sound_text,
            command=self.toggle_sound,
            bg=self.theme.get("btn_op"),
            fg="white",
            font=("Arial", 11),
            relief="flat",
            width=20
        ).pack(pady=5)
        
        # Сохранить историю
        tk.Button(
            self.window,
            text=self.localization.get("save_history"),
            command=self.save_history,
            bg=self.theme.get("btn_eq"),
            fg="white",
            font=("Arial", 11),
            relief="flat",
            width=20
        ).pack(pady=5)
    
    def create_pinned_item(self, parent, value, index):
        frame = tk.Frame(parent, bg=self.theme.get("bg"))
        frame.pack(fill="x", pady=1)
        
        btn = tk.Button(
            frame,
            text=value,
            bg=self.theme.get("btn_extra"),
            fg="white",
            font=("Consolas", 11),
            relief="flat",
            command=lambda: self.insert_pinned(value)
        )
        btn.pack(side="left", fill="x", expand=True)
        
        del_btn = tk.Button(
            frame,
            text="✕",
            bg=self.theme.get("btn_clear"),
            fg="white",
            font=("Arial", 9),
            relief="flat",
            width=3,
            command=lambda: self.delete_pinned(index)
        )
        del_btn.pack(side="right", padx=(2, 0))
    
    def insert_pinned(self, value):
        """Вставка закрепленного значения в дисплей"""
        if self.on_insert_value:
            self.on_insert_value(value)
        self.window.destroy()
    
    def delete_pinned(self, index):
        self.history_manager.unpin(index)
        self.window.destroy()
        SettingsWindow(self.window.master, self.theme, self.localization,
                      self.config_manager, self.history_manager,
                      self.on_sound_toggle, self.on_language_change,
                      self.on_insert_value)
    
    def toggle_sound(self):
        self.on_sound_toggle()
        self.window.destroy()
    
    def change_language(self, lang_code):
        self.on_language_change(lang_code)
        self.window.destroy()
    
    def save_history(self):
        import os
        import time
        
        if not self.history_manager.get_all():
            messagebox.showinfo("Info", self.localization.get("no_history"))
            return
        
        filename = f"calc_history_{int(time.time())}.txt"
        try:
            with open(filename, 'w', encoding='utf-8') as f:
                f.write("=== Calculator History ===\n\n")
                for item in self.history_manager.get_all():
                    f.write(item + "\n")
            messagebox.showinfo("Success", self.localization.get("history_saved").format(filename))
        except Exception as e:
            messagebox.showerror("Error", str(e))
    
    def destroy(self):
        if self.window:
            self.window.destroy()