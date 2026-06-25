import tkinter as tk
from tkinter import filedialog, messagebox
import subprocess
import os

def build_exe():
    file_path = filedialog.askopenfilename(
        title="Select Python File",
        filetypes=[("Python Files", "*.py")]
    )

    if not file_path:
        return

    try:
        subprocess.run(
            ["pyinstaller", "--onefile", file_path],
            check=True
        )

        messagebox.showinfo(
            "Success",
            "EXE created successfully!\nCheck the dist folder."
        )

    except Exception as e:
        messagebox.showerror("Error", str(e))

root = tk.Tk()
root.title("Simple EXE Builder")
root.geometry("300x150")

btn = tk.Button(
    root,
    text="Select Python File and Build EXE",
    command=build_exe,
    height=3
)

btn.pack(expand=True, padx=20, pady=20)

root.mainloop()