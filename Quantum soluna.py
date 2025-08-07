import tkinter as tk
from tkinter import messagebox, filedialog
import os
import webbrowser
import datetime
import subprocess

# Global Settings
APP_NAME = "Quantum Soluna OS"
COLOR_DARK = "#1e1e1e"
COLOR_LIGHT = "#f0f0f0"

# Theme Control
is_dark = True

def toggle_theme():
    global is_dark
    is_dark = not is_dark
    update_theme()

def update_theme():
    bg = COLOR_DARK if is_dark else COLOR_LIGHT
    fg = COLOR_LIGHT if is_dark else COLOR_DARK
    root.configure(bg=bg)
    for widget in root.winfo_children():
        try:
            widget.configure(bg=bg, fg=fg)
        except:
            pass
    menu.configure(bg=bg)

def open_app(path):
    try:
        if path.endswith('.py'):
            subprocess.Popen(['python', path])
        elif path.startswith("http"):
            webbrowser.open(path)
        else:
            os.system(path)
    except Exception as e:
        messagebox.showerror("Error", str(e))

def add_app():
    path = filedialog.askopenfilename(title="Select App", filetypes=[("Python/App Files", "*.py;*.exe;*.bat")])
    if path:
        btn = tk.Button(menu, text=os.path.basename(path), command=lambda p=path: open_app(p))
        btn.pack(pady=5)

def show_time():
    now = datetime.datetime.now()
    time_label.config(text=now.strftime("%H:%M:%S"))
    root.after(1000, show_time)

# Voice assistant stub
def voice_command():
    messagebox.showinfo("Soluna", "Voice control coming soon...")

# GUI
root = tk.Tk()
root.title(APP_NAME)
root.geometry("1000x600")

# Menu (like Start Menu)
menu = tk.Frame(root, bg=COLOR_DARK, width=300)
menu.pack(side="left", fill="y")

# Header
header = tk.Label(menu, text="Quantum Soluna", font=("Arial", 20, "bold"), bg=COLOR_DARK, fg=COLOR_LIGHT)
header.pack(pady=20)

# App Buttons
btn_browser = tk.Button(menu, text="Open Google", command=lambda: open_app("https://www.google.com"))
btn_browser.pack(pady=5)

btn_terminal = tk.Button(menu, text="Voice Assistant", command=voice_command)
btn_terminal.pack(pady=5)

btn_add = tk.Button(menu, text="➕ Add App", command=add_app)
btn_add.pack(pady=20)

btn_theme = tk.Button(menu, text="🌙 Toggle Theme", command=toggle_theme)
btn_theme.pack(pady=5)

# Main area
main = tk.Frame(root, bg=COLOR_LIGHT)
main.pack(expand=True, fill="both")

# Clock
time_label = tk.Label(main, font=("Arial", 18), bg=COLOR_LIGHT)
time_label.pack(pady=10)
show_time()

# Theme Init
update_theme()

root.mainloop()
