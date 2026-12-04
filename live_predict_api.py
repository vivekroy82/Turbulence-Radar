# import time
# import pandas as pd
# import joblib
# import matplotlib.pyplot as plt
# import matplotlib.animation as animation
# from datetime import datetime
# import requests

# model = joblib.load('turbulence_model.pkl')
# wind_history = []

# # Tumhare data.py se liya hua
# API_KEY = "74ef84fcc3ed9eab0ba68ccc592438a8" # yaha apna key daalna
# airports = {
#     "VIDP": "Delhi,IN",
#     "VABB": "Mumbai,IN", 
#     "VECC": "Kolkata,IN"
# }
# CSV_FILE = "weather_data.csv"

# def get_airport_info(code, city):
#     url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
#     response = requests.get(url)
#     if response.status_code == 200:
#         data = response.json()
#         wind_speed_ms = data['wind']['speed']
#         wind_speed_knots = wind_speed_ms * 1.944 # m/s to knots
#         return wind_speed_knots
#     else:
#         print(f"API fail for {city}")
#         return None

# def get_wind_shear():
#     winds = {}
#     for code, city in airports.items():
#         speed = get_airport_info(code, city)
#         if speed: winds[code] = speed
#         time.sleep(1) # API limit ke liye

#     if len(winds) < 2: return 5 # backup
    
#     vabb = winds.get("VABB", 0)
#     vidp = winds.get("VIDP", 0)
#     vecc = winds.get("VECC", 0)
    
#     wind_shear = abs(vabb - vidp) # VABB aur VIDP ka difference
#     print(f"VABB: {vabb:.1f} | VIDP: {vidp:.1f} | VECC: {vecc:.1f} | Shear: {wind_shear:.2f}")
#     return wind_shear

# fig, ax = plt.subplots()
# def update(i):
#     global wind_history
#     shear = get_wind_shear()
#     wind_history.append(shear)
#     if len(wind_history) > 50: wind_history.pop(0)

#     # CSV me save
#     new_data = pd.DataFrame([{'timestamp': datetime.now(), 'Wind_Shear_knots': shear}])
#     new_data.to_csv(CSV_FILE, mode='a', header=False, index=False)

#     # Prediction
#     if model is not None and len(wind_history) >= 5:
#         features = [wind_history[-5:]]
#         prediction = model.predict(features)[0]
#         status = "HIGH TURBULENCE ⚠️" if prediction == 1 else "SMOOTH ✅"
#         print(f"{datetime.now().strftime('%H:%M:%S')} | AI PREDICTION: {status}")

#     ax.clear()
#     line, = ax.plot(wind_history, label='Wind Shear')
#     ax.plot(wind_history, label='Wind Shear')
#     ax.axhline(y=7, color='y', linestyle='--', label='Medium')
#     ax.axhline(y=12, color='r', linestyle='--', label='High')
#     ax.set_title('Live Turbulence Radar - API Data')
#     ax.legend()
#     return line

# ani = animation.FuncAnimation(fig, update, interval=10000) # 10 sec
# plt.show()