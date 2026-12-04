# import random
# import time
# import csv
# import joblib # model load karne ke liye
# from datetime import datetime

# # 1. Model load karo
# try:
#     model = joblib.load('turbulence_model.pkl')
#     print("✅ AI Model Loaded: turbulence_model.pkl")
# except:
#     print("⚠️ Model nahi mila. Rule-based chalega")
#     model = None

# def get_wind_shear():
#     vabb = random.randint(10, 25)
#     vidp = random.randint(10, 25) 
#     vecc = random.randint(10, 25)
#     print(f"VABB: {vabb} | VIDP: {vidp} | VECC: {vecc}")
#     wind_shear = abs(vabb - vidp)
#     return wind_shear

# wind_history = []
# file_name = 'turbulence_timeseries.csv'

# print("\nLive AI Radar Started... Ctrl+C to stop\n")

# while True:
#     try:
#         shear = get_wind_shear()
#         timestamp = datetime.now().strftime("%H:%M:%S")
#         wind_history.append(shear)
        
#         # CSV me save
#         with open(file_name, 'a', newline='') as csvfile:
#             writer = csv.writer(csvfile)
#             if csvfile.tell() == 0:
#                 writer.writerow(['Timestamp', 'Wind_Shear_knots'])
#             writer.writerow([timestamp, shear])
        
#         # 2. Prediction - Pehle ML model, nahi to rule
#         if model is not None and len(wind_history) >= 5:
#             # Model ko last 5 readings chahiye honge. Format check karna
#             features = [wind_history[-5:]] # last 5 readings bhej rahe
#             prediction = model.predict(features)[0]
            
#             if prediction == 1:
#                 print(f"{timestamp} | Shear: {shear:.2f} | 🤖 AI PREDICTION: HIGH TURBULENCE ⚠️")
#             else:
#                 print(f"{timestamp} | Shear: {shear:.2f} | 🤖 AI PREDICTION: SMOOTH ✅")
                
#         elif len(wind_history) >= 5:
#             avg_shear = sum(wind_history[-5:]) / 5
#             if avg_shear > 12: print(f"{timestamp} | Shear: {shear:.2f} | ⚠️ HIGH TURBULENCE RISK!")
#             elif avg_shear > 7: print(f"{timestamp} | Shear: {shear:.2f} | 🟡 MODERATE TURBULENCE")
#             else: print(f"{timestamp} | Shear: {shear:.2f} | ✅ SMOOTH FLIGHT")
#         else:
#             print(f"{timestamp} | Shear: {shear:.2f} | Collecting data...")
        
#         print("-" * 45)
#         time.sleep(5)
        
#     except KeyboardInterrupt:
#         print("\nRadar Stopped.data saved in turbulence_timeseries.csv")
#         break