import requests
import customtkinter as ctk
from tkinter import messagebox

# Set the appearance and color theme
ctk.set_appearance_mode("Dark")  # Modes: "System" (standard), "Dark", "Light"
ctk.set_default_color_theme("blue")  # Themes: "blue" (standard), "green", "dark-blue"

class WeatherApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("WeatherSphere Pro")
        self.geometry("500x600")

        # --- API Configuration ---
        self.api_key = "d61de9f5c15563aa2d337136e3dfe8bc"
        self.base_url = "http://api.openweathermap.org/data/2.5/weather"

        # --- UI Grid Configuration ---
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(4, weight=1)

        # Header Label
        self.header = ctk.CTkLabel(self, text="WeatherSphere", font=ctk.CTkFont(size=28, weight="bold"))
        self.header.grid(row=0, column=0, padx=20, pady=(30, 10))

        # Search Entry
        self.city_entry = ctk.CTkEntry(self, placeholder_text="Enter City Name (e.g. Mumbai)", 
                                       width=300, height=45, corner_radius=10)
        self.city_entry.grid(row=1, column=0, padx=20, pady=10)

        # Search Button
        self.search_btn = ctk.CTkButton(self, text="Get Forecast", command=self.fetch_weather,
                                        width=150, height=40, corner_radius=10, font=ctk.CTkFont(size=15, weight="bold"))
        self.search_btn.grid(row=2, column=0, padx=20, pady=15)

        # --- Results Display Card ---
        self.result_card = ctk.CTkFrame(self, corner_radius=20, fg_color="#1e293b")
        self.result_card.grid(row=3, column=0, padx=40, pady=20, sticky="nsew")
        self.result_card.grid_columnconfigure(0, weight=1)

        self.city_display = ctk.CTkLabel(self.result_card, text="City Name", font=ctk.CTkFont(size=22, weight="bold"), text_color="#38bdf8")
        self.city_display.pack(pady=(20, 0))

        self.temp_display = ctk.CTkLabel(self.result_card, text="--°C", font=ctk.CTkFont(size=60, weight="bold"))
        self.temp_display.pack(pady=10)

        self.desc_display = ctk.CTkLabel(self.result_card, text="Condition", font=ctk.CTkFont(size=18, slant="italic"))
        self.desc_display.pack(pady=5)

        # Bottom Stats Bar
        self.stats_frame = ctk.CTkFrame(self.result_card, fg_color="transparent")
        self.stats_frame.pack(pady=20, fill="x")
        
        self.humidity_label = ctk.CTkLabel(self.stats_frame, text="Humidity: --%", font=ctk.CTkFont(size=13))
        self.humidity_label.pack(side="left", expand=True)

        self.wind_label = ctk.CTkLabel(self.stats_frame, text="Wind: -- m/s", font=ctk.CTkFont(size=13))
        self.wind_label.pack(side="left", expand=True)

    def fetch_weather(self):
        city = self.city_entry.get()
        if not city:
            messagebox.showwarning("Input Error", "Please enter a city name.")
            return

        params = {'q': city, 'appid': self.api_key, 'units': 'metric'}

        try:
            response = requests.get(self.base_url, params=params)
            response.raise_for_status()
            data = response.json()

            # Update UI
            self.city_display.configure(text=data['name'].upper())
            self.temp_display.configure(text=f"{round(data['main']['temp'])}°C")
            self.desc_display.configure(text=data['weather'][0]['description'].capitalize())
            self.humidity_label.configure(text=f"Humidity: {data['main']['humidity']}%")
            self.wind_label.configure(text=f"Wind: {data['wind']['speed']} m/s")

        except requests.exceptions.HTTPError as err:
            if err.response.status_code == 401:
                messagebox.showerror("Auth Error", "API Key is invalid or still activating. Please wait 30 mins.")
            else:
                messagebox.showerror("Error", "City not found. Check spelling.")
        except Exception as e:
            messagebox.showerror("Connection Error", f"Could not connect: {e}")

if __name__ == "__main__":
    app = WeatherApp()
    app.mainloop()