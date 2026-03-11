import tkinter as tk
from tkinter import messagebox
import matplotlib.pyplot as plt
import random

# Function to generate and show weather graph
def show_weather():
    city = city_entry.get()

    if city == "":
        messagebox.showerror("Error", "Please enter city name")
        return

    # Dummy weather data (7 days temperature)
    days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
    temperature = [random.randint(20, 35) for i in range(7)]

    # Plot graph
    plt.figure()
    plt.plot(days, temperature, marker='o')
    plt.title(f"Weekly Temperature for {city}")
    plt.xlabel("Days")
    plt.ylabel("Temperature (°C)")
    plt.grid(True)

    plt.show()


# Create GUI window
root = tk.Tk()
root.title("Basic Weather App")
root.geometry("300x200")

# Title
title_label = tk.Label(root, text="Weather App", font=("Arial", 16))
title_label.pack(pady=10)

# City input
city_label = tk.Label(root, text="Enter City Name")
city_label.pack()

city_entry = tk.Entry(root)
city_entry.pack(pady=5)

# Button
weather_button = tk.Button(root, text="Show Weather", command=show_weather)
weather_button.pack(pady=20)

# Run GUI
root.mainloop()