import tkinter as tk
from tkinter import messagebox
import csv
import os
import pandas as pd
import matplotlib.pyplot as plt


root = tk.Tk()
root.title("Advanced BMI Calculator")
root.geometry("550x700")
root.configure(bg="#F5F7FA")
root.resizable(False, False)

title = tk.Label(
    root,
    text="Advanced BMI Calculator",
    font=("Arial",22,"bold"),
    bg="#F5F7FA",
    fg="#2C3E50"
)

title.pack(pady=20)

tk.Label(
    root,
    text="Name",
    font=("Arial",12),
    bg="#F5F7FA"
).pack()

entry_name = tk.Entry(
    root,
    font=("Arial",12),
    width=30
)

entry_name.pack(pady=5)

tk.Label(
    root,
    text="Weight (kg)",
    font=("Arial",12),
    bg="#F5F7FA"
).pack()

entry_weight = tk.Entry(
    root,
    font=("Arial",12),
    width=30
)

entry_weight.pack(pady=5)

tk.Label(
    root,
    text="Height (m)",
    font=("Arial",12),
    bg="#F5F7FA"
).pack()

entry_height = tk.Entry(
    root,
    font=("Arial",12),
    width=30
)

entry_height.pack(pady=5)

result_label = tk.Label(
    root,
    text="Your BMI Result Will Appear Here",
    font=("Arial",13,"bold"),
    bg="#F5F7FA",
    fg="#2C3E50"
)

result_label.pack(pady=20)

def calculate_bmi():

    try:

        name = entry_name.get().strip()

        if name == "":
            messagebox.showerror(
                "Error",
                "Please enter your name."
            )
            return

        weight = float(entry_weight.get())
        height = float(entry_height.get())

        if weight <= 0 or height <= 0:

            messagebox.showerror(
                "Error",
                "Weight and Height must be greater than zero."
            )

            return

        bmi = weight / (height ** 2)

        if bmi < 18.5:
            category = "Underweight"
            color = "blue"

        elif bmi < 25:
            category = "Normal"
            color = "green"

        elif bmi < 30:
            category = "Overweight"
            color = "orange"

        else:
            category = "Obese"
            color = "red"

        result_label.config(
            text=f"Name : {name}\n\nBMI : {bmi:.2f}\n\nCategory : {category}",
            fg=color
        )

        filename = "bmi_records.csv"

        file_exists = os.path.isfile(filename)

        with open(filename,"a",newline="") as file:

            writer = csv.writer(file)

            if not file_exists:

                writer.writerow(
                    [
                        "Name",
                        "Weight",
                        "Height",
                        "BMI",
                        "Category"
                    ]
                )

            writer.writerow(
                [
                    name,
                    weight,
                    height,
                    round(bmi,2),
                    category
                ]
            )

    except ValueError:

        messagebox.showerror(
            "Error",
            "Please enter valid numeric values."
        )

def clear_fields():
    entry_name.delete(0, tk.END)
    entry_weight.delete(0, tk.END)
    entry_height.delete(0, tk.END)

    result_label.config(
        text="Your BMI Result Will Appear Here",
        fg="#2C3E50"
    )

def show_graph():
    try:
        data = pd.read_csv("bmi_records.csv")

        plt.figure(figsize=(8,5))
        plt.bar(data["Name"], data["BMI"])

        plt.title("BMI Records")
        plt.xlabel("Name")
        plt.ylabel("BMI")
        plt.grid(axis="y")

        plt.show()

    except FileNotFoundError:
        messagebox.showerror("Error", "No BMI records found.")

btn_calculate = tk.Button(
    root,
    text="Calculate BMI",
    font=("Arial",12,"bold"),
    bg="#3498DB",
    fg="white",
    width=20,
    command=calculate_bmi
)

btn_calculate.pack(pady=10)

btn_clear = tk.Button(
    root,
    text="Clear",
    font=("Arial",12,"bold"),
    bg="#E74C3C",
    fg="white",
    width=20,
    command=clear_fields
)


btn_clear.pack(pady=10)

btn_graph = tk.Button(
    root,
    text="Show Graph",
    font=("Arial",12,"bold"),
    bg="#27AE60",
    fg="white",
    width=20,
    command=show_graph
)

btn_graph.pack(pady=10)

root.mainloop()