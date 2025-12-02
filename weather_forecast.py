import tkinter as tk
from tkinter import ttk
import pandas as pd
from sklearn.linear_model import LinearRegression
import requests

data = {
    "day": [1, 2, 3, 4, 5, 6, 7],
    "temp": [23, 25, 24, 26, 27, 28, 29]
}

df = pd.DataFrame(data)

X = df[["day"]]        
y = df["temp"]         

model = LinearRegression()
model.fit(X, y)

def predict_temperature(day_number):
    prediction = model.predict([[day_number]])
    return round(float(prediction), 2)

API_KEY = "70bc711896db885fc6be8665d138cdbb"

def get_weather(city):
    try:
        url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
        response = requests.get(url)
        data = response.json()

        if data["cod"] != 200:
            return "City not found!"

        weather = data["weather"][0]["description"].title()
        temp = data["main"]["temp"]

        return f"Current Weather: {weather}\nCurrent Temp: {temp}°C"
    except:
        return "Error fetching weather!"

root = tk.Tk()
root.title("Weather Forecast App")
root.geometry("500x400")
root.configure(bg="#1e1e1e")

style = ttk.Style()
style.theme_use("clam")
style.configure("TButton", font=("Arial", 12, "bold"), padding=8)
style.configure("TLabel", background="#1e1e1e", foreground="white", font=("Arial", 12))

title = tk.Label(root, text="Weather Forecast", font=("Arial", 20, "bold"),
                 bg="#1e1e1e", fg="#00eaff")
title.pack(pady=15)
city_entry = ttk.Entry(root, font=("Arial", 14))
city_entry.pack(pady=10)
city_entry.insert(211, "Enter city name")

output_label = tk.Label(root, text="", font=("Arial", 14),
                        bg="#1e1e1e", fg="white")
output_label.pack(pady=20)

prediction_label = tk.Label(root, text="", font=("Arial", 14),
                            bg="#1e1e1e", fg="#00ffaa")
prediction_label.pack(pady=10)

def show_weather():
    city = city_entry.get()
    result = get_weather(city)
    output_label.config(text=result)


    predicted_temp = predict_temperature(8)  
    prediction_label.config(text=f"AI Predicted Temp (Tomorrow): {predicted_temp}°C")


button = ttk.Button(root, text="Get Forecast", command=show_weather)
button.pack(pady=10)


root.mainloop()