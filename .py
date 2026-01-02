import tkinter as tk
import requests
from tkinter import messagebox

root = tk.Tk()
root.title("Weather App")
root.geometry("400x300")

title_label = tk.Label(root, text="Weather App", font=("Arial", 16, "bold"))
title_label.pack(pady=20)

input_frame = tk.Frame(root)
input_frame.pack(pady=10)

city_label = tk.Label(input_frame, text="Enter city name:", font=("Arial", 12))
city_label.pack()

city_entry = tk.Entry(input_frame, font=("Arial", 14), width=20, justify="center")
city_entry.pack(pady=5)
city_entry.focus()

def get_weather():
    city = city_entry.get()
    
    if not city:
        messagebox.showerror("Error", "Please enter a city name!")
        return
    
    try:
        url = f"http://wttr.in/{city}?format=j1"
        response = requests.get(url, timeout=10)
        
        if response.status_code == 404:
            messagebox.showerror("Error", f"City '{city}' not found!")
            return
        elif response.status_code != 200:
            messagebox.showerror("Error", "Failed to get weather data. Please try again later.")
            return
            
        data = response.json()
        current = data["current_condition"][0]
        
        temperature = current["temp_C"]
        weather_description = current["weatherDesc"][0]["value"]
        humidity = current["humidity"]
        feels_like = current["FeelsLikeC"]
        wind_speed = current["windspeedKmph"]
        
        weather_info = f"Temperature: {temperature}°C\n"
        weather_info += f"Feels like: {feels_like}°C\n"
        weather_info += f"Weather: {weather_description}\n"
        weather_info += f"Humidity: {humidity}%\n"
        weather_info += f"Wind: {wind_speed} km/h"
        
        messagebox.showinfo(f"Weather in {city.title()}", weather_info)
        
    except requests.exceptions.Timeout:
        messagebox.showerror("Error", "Request timed out. Please check your internet connection.")
    except requests.exceptions.RequestException:
        messagebox.showerror("Error", "No internet connection. Please check your connection and try again.")
    except KeyError as e:
        messagebox.showerror("Error", f"Weather data format error. Please try a different city.")
    except Exception as e:
        messagebox.showerror("Error", f"An error occurred: {str(e)}")

button_frame = tk.Frame(root)
button_frame.pack(pady=20)

button = tk.Button(button_frame, text="🌤️ Get Weather", command=get_weather, font=("Arial", 12), bg="#4CAF50", fg="white", padx=20, pady=10, cursor="hand2")
button.pack()

root.bind('<Return>', lambda event: get_weather())

root.mainloop()

