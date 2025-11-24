import tkinter as tk
from tkinter import filedialog, messagebox, ttk
import threading
import os
import json
import shutil
from convert_script import convert_to_jpeg

class StylishApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Converter")
        self.base_width = 959
        self.base_height = 726
        self.root.geometry(f"{self.base_width}x{self.base_height}")
        
        self.settings_file = "window_settings.json"
        self.theme_file = "theme_settings.json"
        self.is_dark = False
        self.load_settings()
        self.setup_dpi()
        self.setup_styles()
        self.create_widgets()
        self.set_theme()
        
        self.root.bind("<Configure>", self.on_window_resize)
        self.last_geometry = self.root.geometry()

    def setup_dpi(self):
        try:
            from ctypes import windll
            windll.shcore.SetProcessDpiAwareness(1)
        except:
            pass

    def load_settings(self):
        try:
            if os.path.exists(self.settings_file):
                with open(self.settings_file, 'r') as f:
                    settings = json.load(f)
                    self.root.geometry(settings.get('geometry', f"{self.base_width}x{self.base_height}"))
            
            if os.path.exists(self.theme_file):
                with open(self.theme_file, 'r') as f:
                    self.is_dark = json.load(f).get('dark_theme', False)
        except Exception as e:
            print(f"Error loading settings: {e}")

    def save_settings(self):
        try:
            with open(self.settings_file, 'w') as f:
                json.dump({'geometry': self.root.geometry()}, f)
            with open(self.theme_file, 'w') as f:
                json.dump({'dark_theme': self.is_dark}, f)
        except Exception as e:
            print(f"Error saving settings: {e}")

    def on_window_resize(self, event):
        if event.widget == self.root:
            new_geom = self.root.geometry()
            if new_geom != self.last_geometry:
                self.last_geometry = new_geom
                self.save_settings()
                self.update_scaling()

    def get_scaling_factor(self):
        return max(0.8, min(1.5, self.root.winfo_width() / self.base_width))

    def update_scaling(self):
        scale = self.get_scaling_factor()
        
        fonts = {
            "title": ("Segoe UI", int(26 * scale)), 
            "subtitle": ("Segoe UI", int(20 * scale)),
            "label": ("Segoe UI", int(17 * scale)),
            "entry": ("Segoe UI", int(17 * scale)),
            "status": ("Segoe UI", int(13 * scale)),
            "button": ("Segoe UI", int(15 * scale))
        }
        
        self.title_label.config(font=fonts["title"])
        self.subtitle_label.config(font=fonts["subtitle"])
        self.input_label.config(font=fonts["label"])
        self.output_label.config(font=fonts["label"])
        self.input_entry.config(font=fonts["entry"])
        self.output_entry.config(font=fonts["entry"])
        self.status_bar.config(font=fonts["status"])
        
        self.style.configure('TButton', font=fonts["button"])
        self.style.configure('Accent.TButton', font=fonts["button"])
        self.style.configure('Convert.TButton', font=fonts["button"])
        self.style.configure('Theme.TButton', font=fonts["button"])
        
        pad = int(15 * scale)
        self.input_button.config(padding=(pad, pad//2))
        self.output_button.config(padding=(pad, pad//2))
        self.convert_button.config(padding=(pad, pad//2))
        self.theme_button.config(padding=(pad, pad//2))

    def setup_styles(self):
        self.style = ttk.Style()
        
        # Светлая тема по умолчанию
        self.style.theme_use('clam')
        self.style.configure('.', background="#f5f5f5", foreground="#333333")
        self.style.configure('TFrame', background="#f5f5f5")
        self.style.configure('TLabel', background="#f5f5f5", foreground="#333333")
        self.style.configure('TEntry', fieldbackground="#ffffff", foreground="#333333")
        self.style.configure('TButton', background="#e0e0e0", foreground="#333333")
        self.style.configure('Accent.TButton', background="#e0e0e0")
        self.style.configure('Convert.TButton', background="#ffb38a")
        self.style.configure('Theme.TButton', background="#f0f0f0")
        self.style.configure('Status.TLabel', background="#e0e0e0", foreground="#555555")

    def create_widgets(self):
        # Основной контейнер
        self.main_frame = ttk.Frame(self.root)
        self.main_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # Заголовок
        self.header_frame = ttk.Frame(self.main_frame)
        self.header_frame.pack(fill=tk.X, pady=(0, 20))
        
        self.title_label = ttk.Label(self.header_frame, text="Конвертер зображень", 
                                   font=("Segoe UI", 26), style='TLabel')
        self.title_label.pack()
        
        self.subtitle_label = ttk.Label(self.header_frame, text="Конвертуйте зображення у формат JPEG", 
                                      font=("Segoe UI", 20), style='TLabel')
        self.subtitle_label.pack()
        
        # Поле ввода
        self.input_frame = ttk.Frame(self.main_frame)
        self.input_frame.pack(fill=tk.X, pady=(0, 15))
        
        self.input_label = ttk.Label(self.input_frame, text="Вхідна папка:", 
                                   font=("Segoe UI", 17), style='TLabel')
        self.input_label.pack(side=tk.LEFT)
        
        self.input_entry = ttk.Entry(self.input_frame, font=("Segoe UI", 17))
        self.input_entry.pack(side=tk.LEFT, expand=True, fill=tk.X, padx=10)
        
        self.input_button = ttk.Button(self.input_frame, text="Огляд", 
                                     command=self.choose_input, style='Accent.TButton')
        self.input_button.pack(side=tk.RIGHT)
        
        # Поле вывода
        self.output_frame = ttk.Frame(self.main_frame)
        self.output_frame.pack(fill=tk.X, pady=(0, 20))
        
        self.output_label = ttk.Label(self.output_frame, text="Вихідна папка:", 
                                    font=("Segoe UI", 17), style='TLabel')
        self.output_label.pack(side=tk.LEFT)
        
        self.output_entry = ttk.Entry(self.output_frame, font=("Segoe UI", 17))
        self.output_entry.pack(side=tk.LEFT, expand=True, fill=tk.X, padx=10)
        
        self.output_button = ttk.Button(self.output_frame, text="Огляд", 
                                      command=self.choose_output, style='Accent.TButton')
        self.output_button.pack(side=tk.RIGHT)
        
        # Кнопки
        self.button_frame = ttk.Frame(self.main_frame)
        self.button_frame.pack(fill=tk.X, pady=(0, 15))
        
        self.convert_button = ttk.Button(self.button_frame, text="Почати конвертацію", 
                                       command=self.run_conversion, style='Convert.TButton')
        self.convert_button.pack(fill=tk.X, pady=(0, 10))
        
        self.theme_button = ttk.Button(self.button_frame, 
                                     text="Темна тема" if not self.is_dark else "Світла тема", 
                                     command=self.toggle_theme, style='Theme.TButton')
        self.theme_button.pack(fill=tk.X)
        
        # Статус бар
        self.status_bar = ttk.Label(self.main_frame, text="Готовий до роботи", 
                                  relief=tk.SUNKEN, anchor=tk.W, 
                                  font=("Segoe UI", 13), style='Status.TLabel')
        self.status_bar.pack(fill=tk.X, pady=(20, 0))

    def choose_input(self):
        folder = filedialog.askdirectory()
        if folder:
            self.input_entry.delete(0, tk.END)
            self.input_entry.insert(0, folder)
            self.status_bar.config(text=f"Обрано вхідну папку: {folder}")

    def choose_output(self):
        folder = filedialog.askdirectory()
        if folder:
            self.output_entry.delete(0, tk.END)
            self.output_entry.insert(0, folder)
            self.status_bar.config(text=f"Обрано вихідну папку: {folder}")

    def run_conversion(self):
        input_path = self.input_entry.get()
        output_path = self.output_entry.get()
        
        if not input_path:
            messagebox.showerror("Помилка", "Вкажіть вхідну папку")
            return
            
        if not output_path:
            messagebox.showerror("Помилка", "Вкажіть вихідну папку")
            return
            
        # Очистка выходной папки перед конвертацией
        try:
            if os.path.exists(output_path):
                for filename in os.listdir(output_path):
                    file_path = os.path.join(output_path, filename)
                    try:
                        if os.path.isfile(file_path):
                            os.unlink(file_path)
                    except Exception as e:
                        print(f"Не вдалося видалити {file_path}: {e}")
        except Exception as e:
            messagebox.showerror("Помилка", f"Помилка очищення папки: {str(e)}")
            return
            
        self.status_bar.config(text="Конвертація...")
        self.disable_controls()
        
        threading.Thread(target=self.convert_thread, args=(input_path, output_path), daemon=True).start()

    def disable_controls(self):
        for widget in [self.convert_button, self.theme_button, self.input_button, self.output_button]:
            widget.config(state=tk.DISABLED)

    def enable_controls(self):
        for widget in [self.convert_button, self.theme_button, self.input_button, self.output_button]:
            widget.config(state=tk.NORMAL)

    def convert_thread(self, input_path, output_path):
        try:
            convert_to_jpeg(input_path, output_path)
            self.status_bar.config(text="Конвертація завершена!")
            messagebox.showinfo("Успіх", "Конвертація успішна!")
        except Exception as e:
            self.status_bar.config(text=f"Помилка: {str(e)}")
            messagebox.showerror("Помилка", str(e))
        finally:
            self.enable_controls()

    def toggle_theme(self):
        self.is_dark = not self.is_dark
        self.set_theme()
        self.theme_button.config(text="Темна тема" if not self.is_dark else "Світла тема")
        self.save_settings()

    def set_theme(self):
        if self.is_dark:
            # Темная тема
            self.root.config(bg="#2d2d2d")  # Фон всего окна
            self.style.theme_use('alt')
            self.style.configure('.', background="#2d2d2d", foreground="#e0e0e0")
            self.style.configure('TFrame', background="#2d2d2d")
            self.style.configure('TLabel', background="#2d2d2d", foreground="#e0e0e0")
            self.style.configure('TEntry', fieldbackground="#3a3a4a", foreground="#e0e0e0")
            self.style.configure('TButton', background="#444455", foreground="#e0e0e0")
            self.style.configure('Accent.TButton', background="#444455")
            self.style.configure('Convert.TButton', background="#9d4edd")
            self.style.configure('Theme.TButton', background="#3a3a4a")
            self.style.configure('Status.TLabel', background="#3a3a4a", foreground="#b0b0b0")
        else:
            # Светлая тема
            self.root.config(bg="#f5f5f5")  # Фон всего окна
            self.style.theme_use('clam')
            self.style.configure('.', background="#f5f5f5", foreground="#333333")
            self.style.configure('TFrame', background="#f5f5f5")
            self.style.configure('TLabel', background="#f5f5f5", foreground="#333333")
            self.style.configure('TEntry', fieldbackground="#ffffff", foreground="#333333")
            self.style.configure('TButton', background="#e0e0e0", foreground="#333333")
            self.style.configure('Accent.TButton', background="#e0e0e0")
            self.style.configure('Convert.TButton', background="#ffb38a")
            self.style.configure('Theme.TButton', background="#f0f0f0")
            self.style.configure('Status.TLabel', background="#e0e0e0", foreground="#555555")

if __name__ == "__main__":
    root = tk.Tk()
    app = StylishApp(root)
    root.mainloop()