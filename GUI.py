import tkinter as tk
from tkinter import filedialog, scrolledtext
import subprocess

chrome_path = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
edge_path = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"

window = tk.Tk()
window.title("Auto URL Launcher")
window.geometry("500x400")


label = tk.Label(window, text="Select your URL file:", font=("Arial", 12))
label.pack(pady=10)


file_label = tk.Label(window, text="No file selected", fg="gray")
file_label.pack()


selected_file =""

console = scrolledtext.ScrolledText(window, width=60, height=10)
console.pack(pady=10)

def log(message):
    console.insert(tk.END, message + "\n")
    console.see(tk.END)

def choose_file():
    global selected_file
    selected_file = filedialog.askopenfilename(
        title="Select URL Text File",
        filetypes=[("Text Files", "*.txt")]
    )
    if selected_file:
        file_label.config(text=selected_file, fg="black")
        log(f"Selected file: {selected_file}")
def log_url():
    if not selected_file:
        log("No file selected")
    try:
        with open(selected_file, "r") as f:
            lines = f.read().splitlines()
            log ("---url loading-----")
            for line in lines:
                log(line)
    except Exception as e:
        log(f"Error loading file: {e}")
def open_url_auto():
    with open(selected_file, "r") as f:
        lines = f.read().splitlines()
    for line in lines:
        if not line.strip():
            continue
        if line.startswith("chrome"):
            url = line.replace("chrome:", "").strip()
            subprocess.Popen([chrome_path, url])
            print(f"opening {url}")
        elif line.startswith("edge"):
            url = line.replace("edge:", "").strip()
            subprocess.Popen([edge_path, url])
            print(f"opening {url}")
        else:
            print(f"unknown format: {line}")
# ---- Choose File Button ----
choose_button = tk.Button(window, text="Choose URL File", command=choose_file)
choose_button.pack(pady=10)

load_button = tk.Button(window, text="Load & Show URLs", command=log_url)
load_button.pack(pady=10)

open_button = tk.Button(window, text="Open URLs in Browser", command=open_url_auto)
open_button.pack(pady=10)


window.mainloop()
