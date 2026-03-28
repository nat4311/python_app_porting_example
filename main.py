import tkinter as tk
from tkinter import ttk
from tkinter import filedialog
from tkinter import messagebox
import time
import os
from pathlib import Path

selected_files = []

def set_status_label(text):
    global root, label
    label.config(text=text)
    root.update()

def refresh_file_list():
    # Clear current UI list
    for widget in file_frame.winfo_children():
        widget.destroy()

    # Rebuild list
    for file in selected_files:
        row = tk.Frame(file_frame)
        row.pack(fill="x", pady=2)

        label = tk.Label(row, text=os.path.basename(file), anchor="w")
        label.pack(side="left", fill="x", expand=True)

        delete_btn = tk.Button(row, text="Delete",
                               command=lambda f=file: delete_file(f))
        delete_btn.pack(side="right")

def delete_file(file):
    global selected_files
    selected_files = [f for f in selected_files if f != file]
    refresh_file_list()

def select_files():
    global selected_files

    files = filedialog.askopenfilenames(
        initialdir="/home/nhsu/coding/python/whisper_transcription",
        title="select mp3s to transcribe",
        filetypes=[("mp3 files", "*.mp3")]
    )

    for file in files:
        if file not in selected_files:
            selected_files.append(file)
    selected_files.sort()

    refresh_file_list()

def transcribe():
    set_status_label("transcribing...")
    time.sleep(1)
    set_status_label("transcriptions done")

if __name__ == "__main__":
    root = tk.Tk()
    root.title("mp3 transcriber")
    root.geometry("800x800")

    top_frame = tk.Frame(root)
    top_frame.pack(side="top", fill="x", padx=10, pady=5)
    button1 = tk.Button(top_frame, text="Select mp3s to transcribe", command=select_files)
    # button1.pack(side="left", padx=5)
    button1.grid(row=0, column=0, padx=5)
    button2 = tk.Button(top_frame, text="Transcribe selected files", command=transcribe)
    # button2.pack(side="left", padx=5)
    button2.grid(row=0, column=1, padx=5)
    label = tk.Label(top_frame, text="Status: idle")
    label.grid(row=1, column=0, columnspan=2)
    # label.pack(side="left", padx=5, pady=(5, 0))
    separator = ttk.Separator(top_frame, orient="horizontal")
    separator.grid(row=2, column=0, columnspan=2, sticky="ew", pady=(5, 10))

    file_frame = tk.Frame(root)
    file_frame.pack(side="left", anchor="nw", expand=False, padx=10, pady=10)


    # Start the GUI loop
    root.mainloop()
