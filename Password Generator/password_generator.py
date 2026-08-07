import tkinter as tk
from tkinter import messagebox
import random
import string
import pyperclip

root = tk.Tk()
root.title("Password Generator")
root.geometry("500x500")
root.configure(bg="#F5F7FA")
root.resizable(False, False) 
title = tk.Label(
    root,
    text="Password Generator",
    font=("Arial", 22, "bold"),
    bg="#F5F7FA",
    fg="#2C3E50"
)
title.pack(pady=20)

tk.Label(
    root,
    text="Password Length",
    font=("Arial", 12),
    bg="#F5F7FA",
).pack()

length_entry = tk.Entry(
    root,
    font=("Arial", 12),
    width=10,
    justify="center"
)
length_entry.pack(pady=10)

uppercase_var = tk.BooleanVar(value=True)
lowercase_var = tk.BooleanVar(value=True)
numbers_var = tk.BooleanVar(value=True)
symbols_var = tk.BooleanVar(value=True)

tk.Checkbutton(
    root,
    text="Special Characters",
    variable=symbols_var,
    bg="#F5F7FA"
).pack(anchor="w", padx=120)

password_entry = tk.Entry(
    root,
    font=("Arial", 14),
    width=30,
    justify="center"
)
password_entry.pack(pady=20)

strength_label = tk.Label(
    root,
    text="Strength: -",
    font=("Arial", 12, "bold"),
    bg="#F5F7FA",
    fg="#2C3E50"
)

strength_label.pack(pady=5)

def generate_password():
    try:
        length = int(length_entry.get())

        if length <= 0:
            messagebox.showerror(
                "Error",
                "Enter a valid password length."
            )
            return

        characters = ""

        if uppercase_var.get():
            characters += string.ascii_uppercase

        if lowercase_var.get():
            characters += string.ascii_lowercase

        if numbers_var.get():
            characters += string.digits

        if symbols_var.get():
            characters += string.punctuation

        if characters == "":
            messagebox.showerror(
                "Error",
                "Select at least one character type."
            )
            return

        password = "".join(random.choice(characters) for _ in range(length))

        password_entry.delete(0, tk.END)
        password_entry.insert(0, password)

        
        if length < 8:
            strength_label.config(
                text="Strength: Weak",
                fg="red"
            )

        elif length < 12:
            strength_label.config(
                text="Strength: Medium",
                fg="orange"
            )

        else:
            strength_label.config(
                text="Strength: Strong",
                fg="green"
            )

    except ValueError:
        messagebox.showerror(
            "Error",
            "Please enter a valid number."
        )


    

def copy_password():
    password = password_entry.get()

    if password == "":
        messagebox.showwarning(
            "Warning",
            "Generate a password first."
        )
        return

    pyperclip.copy(password)
    messagebox.showinfo(
        "Success",
        "Password copied to clipboard!"
    )

def clear_fields():
    length_entry.delete(0, tk.END)
    password_entry.delete(0, tk.END)


btn_generate = tk.Button(
    root,
    text="Generate Password",
    font=("Arial",12,"bold"),
    bg="#3498DB",
    fg="white",
    width=22,
    command=generate_password
)
btn_generate.pack(pady=10)

btn_copy = tk.Button(
    root,
    text="Copy Password",
    font=("Arial",12,"bold"),
    bg="#27AE60",
    fg="white",
    width=22,
    command=copy_password
)
btn_copy.pack(pady=10)

btn_clear = tk.Button(
    root,
    text="Clear",
    font=("Arial",12,"bold"),
    bg="#E74C3C",
    fg="white",
    width=22,
    command=clear_fields
)
btn_clear.pack(pady=10)

root.mainloop()