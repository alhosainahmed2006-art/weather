from tkinter import *
from tkinter import messagebox
import threading
import requests


Api = "YOUR_API_KEY_HERE"


def fetch_weather_data():
    city = location_entry.get().strip()


    if not city:
        messagebox.showwarning("Warning", "Please enter a city name!")
        return

    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={Api}&units=metric"

    try:
        response = requests.get(url, timeout=5)
        data = response.json()

        if data.get("cod") == 200:
            temp_val.config(text=f"{data['main']['temp']} °C")
            humidity_val.config(text=f"{data['main']['humidity']} %")
            wind_val.config(text=f"{data['wind']['speed']} m/s")
            pressure_val.config(text=f"{data['main']['pressure']} hPa")
            precip_val.config(text=f"{data.get('rain', {}).get('1h', 0)} mm")
        else:
            reset_values()
            messagebox.showerror("Error", "City not found!")

    except requests.exceptions.RequestException:
        reset_values()
        messagebox.showerror(
            "Connection Error",
            "Failed to connect. Please check your internet connection!",
        )


def reset_values():
    
    temp_val.config(text="-")
    humidity_val.config(text="-")
    wind_val.config(text="-")
    pressure_val.config(text="-")
    precip_val.config(text="-")


def get_weather():
    
    threading.Thread(target=fetch_weather_data, daemon=True).start()



root = Tk()
root.title("the weather")
root.geometry("400x320")  
root.resizable(False, False)  

location_label = Label(root, text="Location:", font=("Arial", 11))
location_label.grid(row=0, column=0, pady=15, padx=(20, 5), sticky="e")

location_entry = Entry(root, font=("Arial", 11), width=15)
location_entry.grid(row=0, column=1, padx=5)

search_button = Button(
    root, text="Search", font=("Arial", 10), command=get_weather, cursor="hand2"
)
search_button.grid(row=0, column=2, padx=(5, 20), sticky="w")



temperature = Label(root, text="Temperature:", font=("Arial", 11, "bold"))
temperature.grid(row=1, column=0, padx=20, pady=8, sticky="w")

humidity = Label(root, text="Humidity:", font=("Arial", 11, "bold"))
humidity.grid(row=2, column=0, padx=20, pady=8, sticky="w")

wind_speed = Label(root, text="Wind speed:", font=("Arial", 11, "bold"))
wind_speed.grid(row=3, column=0, padx=20, pady=8, sticky="w")

pressure = Label(root, text="Pressure:", font=("Arial", 11, "bold"))
pressure.grid(row=4, column=0, padx=20, pady=8, sticky="w")

precipitation = Label(root, text="Precipitation:", font=("Arial", 11, "bold"))
precipitation.grid(row=5, column=0, padx=20, pady=8, sticky="w")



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