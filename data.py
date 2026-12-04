#first attempt failed due to API key issues, so commenting out the code below.

# import requests
# import pandas as pd
# import time 
# from datetime import datetime

# API_KEY = "kOU4B-7taYXDLDWwbGRZpktIioTMlbfZ6rL2DK52TuM" 
# BASE_METAR = "https://avwx.rest/api/metar/" #for weather
# BASE_AIRPORT = "https://avwx.rest/api/airport/" #for height
# CSV_FILE = "turbulence_timeseries.csv"
# headers = {"Authorization": f"Token {API_KEY}"}

# def get_airport_info(airport_code):
#     url = f"{BASE_AIRPORT}{airport_code}"
#     response = requests.get(url, headers=headers)
#     print(f"Status Code {airport_code}: {response.status_code}")
#     data = {}

#     if response.status_code == 200:
#         data = response.json()
#         elevation = data.get('elevation', {}).get('value', 0)
#         return elevation
#     else:
#         print(f"Error {airport_code}: {response.text[:100]}")
#         return 0

# airports = ["VIDP", "VABB", "VECC"] # Delhi, Mumbai, Kolkata
# all_data = []

# for airport in airports:
#     elevation = get_airport_info(airport)
#     response = requests.get(f"{BASE_METAR}{airport}", headers=headers)
#     data = {}
#     wind_speed = 0
#     temp = 0
#     if response.status_code == 200:
#         data = response.json()
#     wind_speed = data.get('wind_speed', {}).get('value', 0) # wind_data nahi
#     temp = data.get('temperature', {}).get('value', 0)
#     if temp == 0:
#             temp = data.get('temp', {}).get('value', 0)
#          # 2. Weather ke liye - /metar lagana hai
#     metar_url = f"{BASE_METAR}{airport}/metar"
#     response = requests.get(metar_url, headers=headers)
        
# all_data.append({
#             'Airport': airport, 
#             'Wind_Speed': wind_speed,
#             'Temperature': temp,
#             'Elevation': get_airport_info(airport),
#             'Timestamp': datetime.now().strftime("%Y-%m-%d %H:%M:%S")
#         })

# print(f"{airport} → Wind: {wind_speed} | Temp: {temp}°C | Height: {elevation}ft")

# print(f"DEBUG: {airport} ka data add hua: {all_data[-1]}")

# # Test kar
# delhi_height = get_airport_info("VIDP")
# print(f"Delhi Airport Height: {delhi_height} feet")

# # Sab data ko 1 CSV mein save
# df = pd.DataFrame(all_data)
# df.to_csv("wind_data_3airports.csv", index=False)
# print("File save: wind_data_3airports.csv")

# print(all_data)  # <- data dikh raha hai?
# df = pd.DataFrame(all_data)
# df.to_csv(CSV_FILE, index=False)

# if len(df) > 0 and 'VIDP' in df['Airport'].values:
#     delhi_height = df[df['Airport'] == 'VIDP']['Elevation'].values[0]
#     print(f"\nDelhi Airport Height: {delhi_height} feet")
# else:
#     print(f"\nData nahi mila. CSV mein {len(df)} rows hain.")

# import pandas as pd

# # CSV padho
# df = pd.read_csv("wind_data_3airports.csv")

# # Delhi aur Mumbai ka wind speed nikalo
# delhi_wind = df[df['Airport'] == 'VIDP']['Wind_Speed'].values[0]
# mumbai_wind = df[df['Airport'] == 'VABB']['Wind_Speed'].values[0]

# # Wind Shear nikalo - yehi turbulence ka main reason
# wind_shear = abs(mumbai_wind - delhi_wind)

# turbulence_score = wind_shear + (30 - temp) * 0.5
# # 30°C se jitna thanda, score utna zyada = danger zyada

# print(f"\n--- Turbulence Radar Report ---")
# print(f"Delhi Wind: {delhi_wind} knots")
# print(f"Mumbai Wind: {mumbai_wind} knots")
# print(f"Wind Shear: {wind_shear} knots")

# # Alert logic
# if wind_shear > 15:
#     print("🚨 ALERT: High Turbulence Risk! Pilots be careful")
# elif wind_shear > 10:
#     print("⚠️ WARNING: Moderate Turbulence Possible")
# else:
#     print("✅ Safe: Low Turbulence Risk")






#second attempt failed due to API key issues, so commenting out the code below.
# import requests
# import pandas as pd
# from datetime import datetime
# import time
# import csv

# API_KEY = "6WqUdsOgRfLVyu3a4050JBy8yok9UtO4kpWEKwOdb1M"
# BASE_METAR = "https://avwx.rest/api/metar/"
# BASE_STATION = "https://avwx.rest/api/STATION/"
# CSV_FILE = "turbulence_timeseries.csv"
# airports = ["VIDP", "VABB", "VECC"]
# headers = {"Authorization": f"BEARER {API_KEY}"}

# def get_airport_info(airport_code):
#     url = f"https://avwx.rest/api/station/{airport_code}/metar"  # <-- airport ki jagah station + /metar
#     response = requests.get(url, headers=headers)
#     print(f"API {airport_code}: {response.status_code}")

#     # Error kya aa raha hai ye dekhne ke liye
#     if response.status_code != 200:
#         print(response.text)  # <-- ye line add ki
#         data = response.json()
#         wind_speed = data.get('wind_speed', {}).get('value', 0)
#         temp = data.get('temperature', {}).get('value', 0)
#         altitude = data.get('altitude', {}).get('feet', 0) # yahi se height milegi
#         return wind_speed, temp, altitude
#     return 0, 0, 0

# all_data = []
# for i, airport in enumerate(airports):
#     if i > 0:
#         time.sleep(1) # rate limit se bachne ke liye

#     elevation = get_airport_info(airport)
#     response = requests.get(f"{BASE_METAR}{airport}", headers=headers)
#     print(f"Weather API {airport}: {response.status_code}")

#     wind_speed = 0
#     temp = 0
#     if response.status_code == 200:
#         data = response.json()
#         wind_speed = data.get('wind_speed', {}).get('value', 0)
#         temp = data.get('temperature', {}).get('value', 0)

#     all_data.append({
#         'Airport': airport,
#         'Wind_Speed': wind_speed,
#         'Temperature': temp,
#         'Elevation': elevation,
#         'Timestamp': datetime.now().strftime('%H:%M:%S')
#     })
#     print(f"{airport} → Wind: {wind_speed} | Temp: {temp}°C | Height: {elevation}ft")

# df = pd.DataFrame(all_data)
# df.to_csv(CSV_FILE, index=False)

# ##
# delhi_wind = df[df['Airport'] == 'VIDP']['Wind_Speed'].values[0]
# mumbai_wind = df[df['Airport'] == 'VABB']['Wind_Speed'].values[0]

# # Wind Shear nikalo - yehi turbulence ka main reason
# wind_shear = abs(mumbai_wind - delhi_wind)

# turbulence_score = wind_shear + (30 - temp) * 0.5
# # 30°C se jitna thanda, score utna zyada = danger zyada

# print(f"\n--- Turbulence Radar Report ---")
# print(f"Delhi Wind: {delhi_wind} knots")
# print(f"Mumbai Wind: {mumbai_wind} knots")
# print(f"Wind Shear: {wind_shear} knots")
# # Alert logic
# if wind_shear > 15:
#     print("🚨 ALERT: High Turbulence Risk! Pilots be careful")
# elif wind_shear > 10:
#     print("⚠️ WARNING: Moderate Turbulence Possible")
# else:
#     print("✅ Safe: Low Turbulence Risk")

# ##

# if len(df) > 0 and 'VIDP' in df['Airport'].values:
#     delhi_height = df[df['Airport'] == 'VIDP']['Elevation'].iloc[0]
#     print(f"\nDelhi Airport Height: {delhi_height} feet ✅ Day 4 Done")



# import requests
# import csv
# import time
# from datetime import datetime

# API_KEY ="b8c3ea88c1a78c499e32d0bf3830ddca" # OpenWeather ki key
# airports = {
#     "VIDP": "Delhi,IN",
#     "VABB": "Mumbai,IN", 
#     "VECC": "Kolkata,IN"
# }
# CSV_FILE = "turbulence_timeseries.csv"

# def get_airport_info(code, city):
#     url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
#     response = requests.get(url)
#     print(f"API {city}: {response.status_code}")
    
#     if response.status_code == 200:
#         data = response.json()
#         wind = data.get('wind', {}).get('speed', 0) * 1.94384 # m/s to knots
#         temp = data.get('main', {}).get('temp', 0)
#         height = data.get('coord', {}).get('lat', 0) # lat ko height maan le abhi, ya 0 rakh de
#         return round(wind,1), round(temp,1), height
#     return 0, 0, 0

# with open(CSV_FILE, 'w', newline='') as f:
#     writer = csv.writer(f)
#     writer.writerow(['Airport', 'Wind_Speed', 'Temperature', 'Elevation', 'Timestamp'])

# print("Data collection shuru... Total 50 entries leni hain")


# for i in range(50): 
#     all_data = []
#     for code, city in airports.items():
#         wind, temp, height = get_airport_info(code, city) # dhyan: yaha 2 argument bhej rahe
#         timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
#         all_data.append([code, wind, temp, height, timestamp])
#         time.sleep(1)
# # 3. CSV me add karo
#     with open(CSV_FILE, 'a', newline='') as f:
#         writer = csv.writer(f)
#         writer.writerows(all_data)
    
#     print(f"Entry {i+1}/50 done at {timestamp}")
    
#     if i < 49: # last entry ke baad wait mat kar
#         time.sleep(300) # 10 min ruk

# print("✅ 50 entries complete. Day 5 shuru kar sakte")

# print("\n--- Turbulence Radar Report ---")
# wind_shear = abs(all_data[1][1] - all_data[0][1])
# print(f"Wind Shear: {wind_shear} knots")
# print("✅ Safe: Low Turbulence Risk" if wind_shear < 10 else "⚠️ Warning")







import requests
import csv
import pandas as pd
import time
from datetime import datetime
import os
from dotenv import load_dotenv
load_dotenv()


API_KEY = os.getenv("OPENWEATHER_API_KEY")
airports = {
    "VIDP": "Delhi,IN",
    "VABB": "Mumbai,IN", 
    "VECC": "Kolkata,IN"
}
# CSV_FILE = "/Users/vivekroy/Desktop/Turbulence_Radar/weather_data.csv"
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
CSV_FILE = BASE_DIR / "weather_data.csv"
TOTAL_CYCLES = 200
WAIT_TIME = 600

def get_weather(city):
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
    response = requests.get(url, timeout=10)  # timeout add kiya

    if response.status_code != 200:
     print(f"Error fetching {city}: {response.status_code}")
     return None
    
    data = response.json()

    wind_speed = data["wind"].get("speed", 0) * 1.94384
    wind_gust = data["wind"].get("gust", 0) * 1.94384
    wind_direction = data["wind"].get("deg", 0)
    temperature = data["main"].get("temp", 0)
    pressure = data["main"].get("pressure", 0)
    humidity = data["main"].get("humidity", 0)
    
    return {

        "wind_speed": round(wind_speed, 2),
        "wind_gust": round(wind_gust, 2),
        "wind_direction": wind_direction,
        "temperature": temperature,
        "pressure": pressure,
        "humidity": humidity

    }


import os
if not os.path.exists(CSV_FILE):
    with open(CSV_FILE, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([
            "Timestamp",
            "Airport",
            "Wind_Speed",
            "Wind_Gust",
            "Wind_Direction",
            "Temperature",
            "Pressure",
            "Humidity"
        ])

print("Data collection shuru... Total 100 entries leni hain")
existing = pd.read_csv(CSV_FILE)
completed_cycles = len(existing) // 3
print(f"\nAlready collected : {completed_cycles} cycles")
if completed_cycles >= TOTAL_CYCLES:
    print("Dataset already completed.")
    exit()

for cycle in range(completed_cycles, TOTAL_CYCLES):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    rows = []
    print(f"\nCycle {cycle+1}/{TOTAL_CYCLES}")
    for airport, city in airports.items():
        weather = get_weather(city)
        if weather is None:
            continue
        rows.append([
            timestamp,
            airport,
            weather["wind_speed"],
            weather["wind_gust"],
            weather["wind_direction"],
            weather["temperature"],
            weather["pressure"],
            weather["humidity"]
        ])

        print(f"{airport} collected")
        time.sleep(1)

    # with open(CSV_FILE, "a", newline="") as f:

    #     csv.writer(f).writerows(rows)

    # print(f"Cycle {cycle+1}/100 complete")

    # if cycle < 99:

    #     time.sleep(600)

    if len(rows) == 3:

        with open(CSV_FILE, "a", newline="") as f:

            writer = csv.writer(f)

            writer.writerows(rows)

        print("Saved Successfully")

    else:

        print("Skipped this cycle (Incomplete data)")

    if cycle < TOTAL_CYCLES - 1:

        print(f"Waiting {WAIT_TIME} seconds...\n")

        time.sleep(WAIT_TIME)

print("\nDataset Collection Completed Successfully!")











    



