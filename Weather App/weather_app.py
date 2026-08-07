import tkinter as tk
from tkinter import messagebox
import requests

API_KEY = "e8f51c942d1fd52daf43f9337f753069"


def get_weather():
    city = city_entry.get().strip()

    if city == "":
        messagebox.showerror("Error", "Please enter a city name.")
        return

    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

    try:
        response = requests.get(url)
        data = response.json()

        if str(data["cod"]) != "200":
            messagebox.showerror("Error", "City not found!")
            return

        city_name = data["name"]
        temperature = data["main"]["temp"]
        humidity = data["main"]["humidity"]
        weather = data["weather"][0]["description"].title()
        wind = data["wind"]["speed"]

        result_label.config(
            text=f"City: {city_name}\n\n"
                 f"Temperature: {temperature} °C\n"
                 f"Humidity: {humidity}%\n"
                 f"Weather: {weather}\n"
                 f"Wind Speed: {wind} m/s"
        )

    except Exception as e:
        messagebox.showerror("Error", str(e))


# ---------------- WINDOW ----------------
root = tk.Tk()
root.title("Weather App")
root.geometry("500x500")
root.configure(bg="#EAF6FF")
root.resizable(False, False)

# ---------------- TITLE ----------------
title = tk.Label(
    root,
    text="Weather App",
    font=("Arial", 22, "bold"),
    bg="#EAF6FF",
    fg="#1B4F72"
)
title.pack(pady=20)

# ---------------- CITY LABEL ----------------
city_label = tk.Label(
    root,
    text="Enter City Name",
    font=("Arial", 12),
    bg="#EAF6FF"
)
city_label.pack()

# ---------------- CITY ENTRY ----------------
city_entry = tk.Entry(
    root,
    font=("Arial", 12),
    width=30
)
city_entry.pack(pady=10)

# ---------------- BUTTON ----------------
weather_button = tk.Button(
    root,
    text="Get Weather",
    font=("Arial", 12, "bold"),
    bg="#3498DB",
    fg="white",
    width=20,
    command=get_weather
)
weather_button.pack(pady=10)

# ---------------- RESULT ----------------
result_label = tk.Label(
    root,
    text="Weather information will appear here",
    font=("Arial", 12),
    bg="#EAF6FF",
    justify="left"
)
result_label.pack(pady=20)

# ---------------- RUN ----------------
root.mainloop()