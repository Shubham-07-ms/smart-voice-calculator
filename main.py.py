import tkinter as tk
from tkinter import messagebox
import speech_recognition as sr
import pyttsx3

# Initialize speech engine
engine = pyttsx3.init()

# Functions
def button_click(symbol):
    current = entry.get()
    entry.delete(0, tk.END)
    entry.insert(tk.END, current + symbol)

def clear():
    entry.delete(0, tk.END)

def calculate():
    try:
        expression = entry.get()
        result = eval(expression)
        entry.delete(0, tk.END)
        entry.insert(tk.END, str(result))
        history_list.insert(tk.END, f"{expression} = {result}")
        engine.say(f"The result is {result}")
        engine.runAndWait()
    except:
        entry.delete(0, tk.END)
        entry.insert(tk.END, "Error")

def voice_command():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        messagebox.showinfo("Voice Input", "🎙️ Speak your calculation...")
        audio = recognizer.listen(source)
    try:
        query = recognizer.recognize_google(audio).lower()
        query = query.replace("plus", "+").replace("minus", "-")
        query = query.replace("multiply", "*").replace("multiplied by", "*")
        query = query.replace("divide", "/").replace("divided by", "/")
        result = eval(query)
        entry.delete(0, tk.END)
        entry.insert(tk.END, str(result))
        history_list.insert(tk.END, f"{query} = {result}")
        engine.say(f"The result is {result}")
        engine.runAndWait()
    except:
        messagebox.showerror("Error", "❌ Could not process your voice input")

# Hover + Press Animations
def on_enter(e):
    e.widget["background"] = "#00ffcc"
    e.widget["foreground"] = "#292950"

def on_leave(e):
    e.widget["background"] = "#3b3b5c"
    e.widget["foreground"] = "#ffffff"
    e.widget["relief"] = "raised"

def on_press(e):
    e.widget["relief"] = "sunken"
    e.widget["background"] = "#009999"

def on_release(e):
    e.widget["relief"] = "raised"
    e.widget["background"] = "#00ffcc"
    e.widget["foreground"] = "#1e1e2f"

# Main Window
root = tk.Tk()
root.title("🖩 Ultra Stylish Smart Calculator")
root.geometry("750x600")
root.resizable(False, False)
root.config(bg="#121212")

                       # Entry Box

entry = tk.Entry(root, width=20, font=("Arial", 28, "bold"),
                 fg="#00ffcc", bg="#1e1e1e",
                 insertbackground="#00ffcc",
                 borderwidth=6, relief="sunken", justify="right")
entry.grid(row=0, column=0, columnspan=4, padx=15, pady=20)

                   # Custom Button
                   
def create_button(text, row, col, cmd=None, colspan=1):
    btn = tk.Button(root, text=text,
                    command=cmd if cmd else lambda t=text: button_click(t),
                    font=("Arial", 18, "bold"),
                    fg="#ffffff", bg="#3b3b5c",
                    activebackground="#565681",
                    relief="raised", bd=6, padx=10, pady=10,
                    highlightthickness=0)

    btn.grid(row=row, column=col, columnspan=colspan,
             padx=5, pady=5, sticky="nsew")

    # Bind animations
    btn.bind("<Enter>", on_enter)
    btn.bind("<Leave>", on_leave)
    btn.bind("<ButtonPress-1>", on_press)
    btn.bind("<ButtonRelease-1>", on_release)
    return btn

# Buttons Layout
buttons = [
    ("7", 1, 0), ("8", 1, 1), ("9", 1, 2), ("/", 1, 3),
    ("4", 2, 0), ("5", 2, 1), ("6", 2, 2), ("*", 2, 3),
    ("1", 3, 0), ("2", 3, 1), ("3", 3, 2), ("-", 3, 3),
    ("0", 4, 0), (".", 4, 1), ("=", 4, 2), ("+", 4, 3),
]

for (text, row, col) in buttons:
    if text == "=":
        create_button(text, row, col, cmd=calculate)
    else:
        create_button(text, row, col)

create_button("C", 5, 0, cmd=clear, colspan=2)
create_button("🎙️ Voice", 5, 2, cmd=voice_command, colspan=2)

# History Section
history_label = tk.Label(root, text="📜 History",
                         font=("Arial", 16, "bold"),
                         fg="#00ffcc", bg="#121212")
history_label.grid(row=0, column=4, padx=10)

history_list = tk.Listbox(root, width=25, height=20,
                          font=("Arial", 12), bg="#1e1e1e", fg="#ffffff",
                          borderwidth=0, highlightthickness=0,
                          selectbackground="#00ffcc", selectforeground="#1e1e2f")
history_list.grid(row=1, column=4, rowspan=6, padx=10, pady=10)

# Responsive Grid
for i in range(6):
    root.grid_rowconfigure(i, weight=1)
for j in range(4):
    root.grid_columnconfigure(j, weight=1)

root.mainloop()
