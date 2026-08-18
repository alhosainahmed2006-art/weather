from tkinter import *
from tkinter import messagebox
import requests

Api= "YOUR_API_KEY_HERE"

def get_weather():
    city = location_entry.get()
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={Api}&units=metric"
    data = requests.get(url).json()

    if data.get("cod") == 200:
        temp_val.config(text=f"{data['main']['temp']} °C")
        humidity_val.config(text=f"{data['main']['humidity']} %")
        wind_val.config(text=f"{data['wind']['speed']} m/s")
        pressure_val.config(text=f"{data['main']['pressure']} hPa")
        precip_val.config(text=f"{data.get('rain', {}).get('1h', 0)} mm")
    else:
        messagebox.showerror("Error", "City not found!")


root = Tk()
root.title("The weather")
root.geometry("600x500")


location_label = Label(root, text="Location:", font=("Arial", 11))
location_label.grid(row=0, column=0, pady=15, padx=10, sticky="e")

location_entry = Entry(root, font=("Arial", 11), width=15)
location_entry.grid(row=0, column=1, padx=5)

search_button= Button(root, text="search", font=("Arial", 10), command=get_weather)
search_button.grid(row=0, column=2, padx=10)

temperature = Label(root, text="Temperature:", font=("Arial", 11, "bold"))
temperature.grid(row=1, column=0, padx=20, pady=10, sticky="w")

humidity = Label(root, text="Humidity:", font=("Arial", 11, "bold"))
humidity.grid(row=2, column=0, padx=20, pady=10, sticky="w")

wind_speed = Label(root, text="Wind speed:", font=("Arial", 11, "bold"))
wind_speed.grid(row=3, column=0, padx=20, pady=10, sticky="w")

pressure = Label(root, text="Pressure:", font=("Arial", 11, "bold"))
pressure.grid(row=4, column=0, padx=20, pady=10, sticky="w")

precipitation = Label(root, text="Precipitation:", font=("Arial", 11, "bold"))
precipitation.grid(row=5, column=0, padx=20, pady=10, sticky="w")


temp_val = Label(root, text="-", font=("Arial", 11))
temp_val.grid(row=1, column=1, sticky="w", padx=10)

humidity_val = Label(root, text="-", font=("Arial", 11))
humidity_val.grid(row=2, column=1, sticky="w", padx=10)

wind_val = Label(root, text="-", font=("Arial", 11))
wind_val.grid(row=3, column=1, sticky="w", padx=10)

pressure_val = Label(root, text="-", font=("Arial", 11))
pressure_val.grid(row=4, column=1, sticky="w", padx=10)

precip_val = Label(root, text="-", font=("Arial", 11))
precip_val.grid(row=5, column=1, sticky="w", padx=10)

root.mainloop()