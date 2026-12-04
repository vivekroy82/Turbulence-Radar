# import pandas as pd
# import numpy as np
# from sklearn.preprocessing import MinMaxScaler
# from sklearn.model_selection import train_test_split
# from sklearn.ensemble import RandomForestClassifier
# from sklearn.metrics import accuracy_score

# CSV_FILE = "/Users/vivekroy/Desktop/Turbulence_Radar/turbulance_backup.csv"

# # 1. CSV Padho
# df = pd.read_csv(CSV_FILE)
# print("Total rows:", len(df))

# # 2. Wind Shear banate hain
# df['Timestamp'] = pd.to_datetime(df['Timestamp'])
# pivot = df.pivot(index='Timestamp', columns='Airport', values='Wind_Speed')
# pivot['Wind_Shear'] = pivot['VABB'] - pivot['VIDP'] # Mumbai - Delhi
# pivot['Label'] = (pivot['Wind_Shear'] > 10).astype(int) # 1 = Warning, 0 = Safe
# pivot = pivot.dropna()

# print(pivot.tail())

# # 3. Feature banate hain: pichle 5 reading
# data = pivot[['Wind_Shear']].values
# X, y = [], []
# sequence_length = 5

# for i in range(sequence_length, len(data)):
#     X.append(data[i-sequence_length:i, 0])
#     y.append(pivot['Label'].iloc[i])

# X, y = np.array(X), np.array(y)
# X = X.reshape(-1, 1) 

# print("Total samples for training:", len(X)) # <-- ye nayi line
# print("Pivot shape:", pivot.shape) # <-- ye nayi line

# # 5. RandomForest Model - TensorFlow nahi chahiye
# model = RandomForestClassifier(n_estimators=100, random_state=42)

# if len(X) == 0:
#     print("Error: Data nahi bana. CSV me kam se kam 10 entry chahiye")
# else:
#     print("Training shuru...")
#     model.fit(X, y) 
#     print(f"\n✅ Model train ho gaya {len(X)} samples pe")
#     import joblib
#     joblib.dump(model, "turbulence_model.pkl")
#     print("Model save ho gaya: turbulence_model.pkl")


#previous code which run successfully
# import pandas as pd
# import numpy as np
# from sklearn.ensemble import RandomForestClassifier

# CSV_FILE = "/Users/vivekroy/Desktop/Turbulence_Radar/turbulance_backup.csv" # backup wala file

# # 1. CSV Padho
# df = pd.read_csv(CSV_FILE)
# df['Timestamp'] = pd.to_datetime(df['Timestamp'])

# print("Total rows in backup:", len(df))

# # 2. Har 10 min ke slot ke liye 3 airport ka average le lo
# # Isse pivot wali problem khatam
# df_grouped = df.groupby([pd.Grouper(key='Timestamp', freq='10min'), 'Airport'])['Wind_Speed'].mean().reset_index()

# # 3. Ab pivot karo
# pivot = df_grouped.pivot(index='Timestamp', columns='Airport', values='Wind_Speed')
# pivot['Wind_Shear'] = pivot['VABB'] - pivot['VIDP'] # Mumbai - Delhi
# pivot['Label'] = (pivot['Wind_Shear'] > 10).astype(int) # 1 = Warning
# pivot = pivot.dropna()

# print("Pivot shape after fixing:", pivot.shape)

# # 4. Feature banate hain: pichle 5 reading
# data = pivot[['Wind_Shear']].values
# X, y = [], []
# sequence_length = 5

# for i in range(sequence_length, len(data)):
#     X.append(data[i-sequence_length:i, 0])
#     y.append(pivot['Label'].iloc[i])

# X, y = np.array(X), np.array(y)

# if len(X) < 5:
#     print("Backup me data kam hai. Kam se kam 50 row chahiye.")
# else:
#     print("Training shuru...")
#     model = RandomForestClassifier(n_estimators=100, random_state=42)
#     model.fit(X, y) # <-- ye wali line missing thi
    
#     print(f"\n✅ Model train ho gaya {len(X)} samples pe")
    
#     import joblib
#     joblib.dump(model, "turbulence_model.pkl")
#     print("Model save ho gaya: turbulence_model.pkl")


# its second last changes in the code.

# import csv
# import os
# import pandas as pd
# import joblib

# # ----------------------------------------
# # Load Model
# # ----------------------------------------

# model = joblib.load("turbulence_model.pkl")

# print("✅ Model Loaded Successfully")

# # ----------------------------------------
# # Read Weather Data
# # ----------------------------------------
# # Keep only valid airport codes

# df = pd.read_csv("weather_data.csv")

# # Keep only valid airport codes
# valid_airports = ["VIDP", "VABB", "VECC"]
# df = df[df["Airport"].isin(valid_airports)]

# print("Rows after cleaning:", len(df))

# print("\nColumns:")
# print(df.columns.tolist())

# print("\nFirst 5 rows:")
# print(df.head())

# print("\nLast 5 rows:")
# print(df.tail())

# print("\nCSV Info:")
# print(df.info())

# df["Timestamp"] = pd.to_datetime(
#     df["Timestamp"],
#     format="mixed",
#     errors="coerce"
# )

# df = df.dropna(subset=["Timestamp"])

# # ----------------------------------------
# # Keep Latest Timestamp Only
# # ----------------------------------------

# # Count airports per timestamp
# counts = df.groupby("Timestamp")["Airport"].nunique()

# # Keep timestamps where all 3 airports are present
# complete_times = counts[counts == 3].index

# if len(complete_times) == 0:
#     raise Exception("No complete timestamp found.")

# latest_time = complete_times.max()

# latest = df[df["Timestamp"] == latest_time]

# print("\nUsing timestamp:", latest_time)
# print(latest[["Airport", "Wind_Speed"]])
# # ----------------------------------------
# # Pivot
# # ----------------------------------------

# wind = latest.pivot(index="Timestamp",
#                     columns="Airport",
#                     values="Wind_Speed")

# gust = latest.pivot(index="Timestamp",
#                     columns="Airport",
#                     values="Wind_Gust")

# temp = latest.pivot(index="Timestamp",
#                     columns="Airport",
#                     values="Temperature")

# pressure = latest.pivot(index="Timestamp",
#                         columns="Airport",
#                         values="Pressure")

# humidity = latest.pivot(index="Timestamp",
#                         columns="Airport",
#                         values="Humidity")

# # ----------------------------------------
# # Build Feature Vector
# # ----------------------------------------

# features = pd.DataFrame(index=wind.index)

# # Raw Features
# features["Delhi_Wind"] = wind["VIDP"]
# features["Mumbai_Wind"] = wind["VABB"]
# features["Kolkata_Wind"] = wind["VECC"]

# features["Delhi_Gust"] = gust["VIDP"]
# features["Mumbai_Gust"] = gust["VABB"]
# features["Kolkata_Gust"] = gust["VECC"]

# features["Delhi_Temp"] = temp["VIDP"]
# features["Mumbai_Temp"] = temp["VABB"]
# features["Kolkata_Temp"] = temp["VECC"]

# features["Delhi_Pressure"] = pressure["VIDP"]
# features["Mumbai_Pressure"] = pressure["VABB"]
# features["Kolkata_Pressure"] = pressure["VECC"]

# features["Delhi_Humidity"] = humidity["VIDP"]
# features["Mumbai_Humidity"] = humidity["VABB"]
# features["Kolkata_Humidity"] = humidity["VECC"]

# # Engineered Features
# features["Wind_DM"] = abs(features["Delhi_Wind"] - features["Mumbai_Wind"])
# features["Wind_DK"] = abs(features["Delhi_Wind"] - features["Kolkata_Wind"])
# features["Wind_MK"] = abs(features["Mumbai_Wind"] - features["Kolkata_Wind"])

# features["Gust_DM"] = abs(features["Delhi_Gust"] - features["Mumbai_Gust"])
# features["Gust_DK"] = abs(features["Delhi_Gust"] - features["Kolkata_Gust"])
# features["Gust_MK"] = abs(features["Mumbai_Gust"] - features["Kolkata_Gust"])

# features["Temp_DM"] = abs(features["Delhi_Temp"] - features["Mumbai_Temp"])
# features["Temp_DK"] = abs(features["Delhi_Temp"] - features["Kolkata_Temp"])
# features["Temp_MK"] = abs(features["Mumbai_Temp"] - features["Kolkata_Temp"])

# features["Pressure_DM"] = abs(features["Delhi_Pressure"] - features["Mumbai_Pressure"])
# features["Pressure_DK"] = abs(features["Delhi_Pressure"] - features["Kolkata_Pressure"])
# features["Pressure_MK"] = abs(features["Mumbai_Pressure"] - features["Kolkata_Pressure"])

# features["Humidity_DM"] = abs(features["Delhi_Humidity"] - features["Mumbai_Humidity"])
# features["Humidity_DK"] = abs(features["Delhi_Humidity"] - features["Kolkata_Humidity"])
# features["Humidity_MK"] = abs(features["Mumbai_Humidity"] - features["Kolkata_Humidity"])

# features["Avg_Wind"] = wind.mean(axis=1)
# features["Avg_Gust"] = gust.mean(axis=1)
# features["Avg_Temp"] = temp.mean(axis=1)
# features["Avg_Pressure"] = pressure.mean(axis=1)
# features["Avg_Humidity"] = humidity.mean(axis=1)

# features["Max_Wind"] = wind.max(axis=1)
# features["Max_Gust"] = gust.max(axis=1)

# # ----------------------------------------
# # Prediction
# # ----------------------------------------

# prediction = model.predict(features)[0]

# probability = model.predict_proba(features)[0]

# labels = {
#     0: "LOW",
#     1: "MODERATE",
#     2: "HIGH"
# }

# print("\n==============================")
# print("TURBULENCE RADAR")
# print("==============================")

# risk_message = {
#     0: "🟢 LOW RISK - Smooth flight conditions expected.",
#     1: "🟡 MODERATE RISK - Some turbulence may be experienced.",
#     2: "🔴 HIGH RISK - Significant turbulence possible."
# }

# print("\n==============================")
# print("      TURBULENCE RADAR")
# print("==============================")
# print(f"Timestamp : {latest_time}")
# print(f"Prediction: {labels[prediction]}")
# print(risk_message[prediction])

# print("\nProbability")

# print(f"LOW       : {probability[0]*100:.2f}%")
# print(f"MODERATE  : {probability[1]*100:.2f}%")
# print(f"HIGH      : {probability[2]*100:.2f}%")

# # ----------------------------------------
# # Save Prediction History
# # ----------------------------------------

# history_file = "prediction_history.csv"

# file_exists = os.path.isfile(history_file)

# with open(history_file, "a", newline="") as f:

#     writer = csv.writer(f)

#     if not file_exists:
#         writer.writerow([
#             "Timestamp",
#             "Prediction",
#             "Low_Probability",
#             "Moderate_Probability",
#             "High_Probability"
#         ])

#     writer.writerow([
#         str(latest_time),
#         labels[prediction],
#         round(probability[0]*100,2),
#         round(probability[1]*100,2),
#         round(probability[2]*100,2)
#     ])

# print("Prediction Saved")

# print("\n✅ Prediction saved to prediction_history.csv")

import csv
import os
import time
import pandas as pd
import joblib

# ----------------------------------------
# SETTINGS
# ----------------------------------------

WEATHER_FILE = "weather_data.csv"
HISTORY_FILE = "prediction_history.csv"

CHECK_INTERVAL = 5   # Check for new weather data every 5 seconds

VALID_AIRPORTS = ["VIDP", "VABB", "VECC"]

# ----------------------------------------
# Load Model
# ----------------------------------------

model = joblib.load("turbulence_model.pkl")

print("✅ Model Loaded Successfully")
print("🚀 Prediction service started...")
print("⏳ Waiting for new weather data...")
print()


# ----------------------------------------
# Prediction Function
# ----------------------------------------

def make_prediction(latest_time, latest):

    # ----------------------------------------
    # Pivot Weather Data
    # ----------------------------------------

    wind = latest.pivot(
        index="Timestamp",
        columns="Airport",
        values="Wind_Speed"
    )

    gust = latest.pivot(
        index="Timestamp",
        columns="Airport",
        values="Wind_Gust"
    )

    temp = latest.pivot(
        index="Timestamp",
        columns="Airport",
        values="Temperature"
    )

    pressure = latest.pivot(
        index="Timestamp",
        columns="Airport",
        values="Pressure"
    )

    humidity = latest.pivot(
        index="Timestamp",
        columns="Airport",
        values="Humidity"
    )

    # ----------------------------------------
    # Build Feature Vector
    # ----------------------------------------

    features = pd.DataFrame(index=wind.index)

    # Raw Features
    features["Delhi_Wind"] = wind["VIDP"]
    features["Mumbai_Wind"] = wind["VABB"]
    features["Kolkata_Wind"] = wind["VECC"]

    features["Delhi_Gust"] = gust["VIDP"]
    features["Mumbai_Gust"] = gust["VABB"]
    features["Kolkata_Gust"] = gust["VECC"]

    features["Delhi_Temp"] = temp["VIDP"]
    features["Mumbai_Temp"] = temp["VABB"]
    features["Kolkata_Temp"] = temp["VECC"]

    features["Delhi_Pressure"] = pressure["VIDP"]
    features["Mumbai_Pressure"] = pressure["VABB"]
    features["Kolkata_Pressure"] = pressure["VECC"]

    features["Delhi_Humidity"] = humidity["VIDP"]
    features["Mumbai_Humidity"] = humidity["VABB"]
    features["Kolkata_Humidity"] = humidity["VECC"]

    # ----------------------------------------
    # Engineered Features
    # ----------------------------------------

    features["Wind_DM"] = abs(
        features["Delhi_Wind"] -
        features["Mumbai_Wind"]
    )

    features["Wind_DK"] = abs(
        features["Delhi_Wind"] -
        features["Kolkata_Wind"]
    )

    features["Wind_MK"] = abs(
        features["Mumbai_Wind"] -
        features["Kolkata_Wind"]
    )

    features["Gust_DM"] = abs(
        features["Delhi_Gust"] -
        features["Mumbai_Gust"]
    )

    features["Gust_DK"] = abs(
        features["Delhi_Gust"] -
        features["Kolkata_Gust"]
    )

    features["Gust_MK"] = abs(
        features["Mumbai_Gust"] -
        features["Kolkata_Gust"]
    )

    features["Temp_DM"] = abs(
        features["Delhi_Temp"] -
        features["Mumbai_Temp"]
    )

    features["Temp_DK"] = abs(
        features["Delhi_Temp"] -
        features["Kolkata_Temp"]
    )

    features["Temp_MK"] = abs(
        features["Mumbai_Temp"] -
        features["Kolkata_Temp"]
    )

    features["Pressure_DM"] = abs(
        features["Delhi_Pressure"] -
        features["Mumbai_Pressure"]
    )

    features["Pressure_DK"] = abs(
        features["Delhi_Pressure"] -
        features["Kolkata_Pressure"]
    )

    features["Pressure_MK"] = abs(
        features["Mumbai_Pressure"] -
        features["Kolkata_Pressure"]
    )

    features["Humidity_DM"] = abs(
        features["Delhi_Humidity"] -
        features["Mumbai_Humidity"]
    )

    features["Humidity_DK"] = abs(
        features["Delhi_Humidity"] -
        features["Kolkata_Humidity"]
    )

    features["Humidity_MK"] = abs(
        features["Mumbai_Humidity"] -
        features["Kolkata_Humidity"]
    )

    features["Avg_Wind"] = wind.mean(axis=1)
    features["Avg_Gust"] = gust.mean(axis=1)
    features["Avg_Temp"] = temp.mean(axis=1)
    features["Avg_Pressure"] = pressure.mean(axis=1)
    features["Avg_Humidity"] = humidity.mean(axis=1)

    features["Max_Wind"] = wind.max(axis=1)
    features["Max_Gust"] = gust.max(axis=1)

    # ----------------------------------------
    # Prediction
    # ----------------------------------------

    prediction = model.predict(features)[0]

    probability = model.predict_proba(features)[0]

    labels = {
        0: "LOW",
        1: "MODERATE",
        2: "HIGH"
    }

    risk_message = {
        0: "🟢 LOW RISK - Smooth flight conditions expected.",
        1: "🟡 MODERATE RISK - Some turbulence may be experienced.",
        2: "🔴 HIGH RISK - Significant turbulence possible."
    }

    prediction_label = labels[prediction]

    # ----------------------------------------
    # Print Prediction
    # ----------------------------------------

    print("\n==============================")
    print("      TURBULENCE RADAR")
    print("==============================")

    print(f"Timestamp : {latest_time}")
    print(f"Prediction: {prediction_label}")
    print(risk_message[prediction])

    print("\nProbability")

    print(
        f"LOW       : {probability[0] * 100:.2f}%"
    )

    print(
        f"MODERATE  : {probability[1] * 100:.2f}%"
    )

    print(
        f"HIGH      : {probability[2] * 100:.2f}%"
    )

    # ----------------------------------------
    # Save Prediction History
    # ----------------------------------------

    file_exists = os.path.isfile(HISTORY_FILE)

    with open(
        HISTORY_FILE,
        "a",
        newline=""
    ) as f:

        writer = csv.writer(f)

        if not file_exists:

            writer.writerow([
                "Timestamp",
                "Prediction",
                "Low_Probability",
                "Moderate_Probability",
                "High_Probability"
            ])

        writer.writerow([
            str(latest_time),
            prediction_label,
            round(probability[0] * 100, 2),
            round(probability[1] * 100, 2),
            round(probability[2] * 100, 2)
        ])

    print("\n✅ Prediction saved to prediction_history.csv")
    print()


# ========================================
# CONTINUOUS MONITORING LOOP
# ========================================

last_processed_time = None

while True:

    try:

        # ----------------------------------------
        # Check if weather file exists
        # ----------------------------------------

        if not os.path.exists(WEATHER_FILE):

            print("⚠ weather_data.csv not found.")
            time.sleep(CHECK_INTERVAL)
            continue

        # ----------------------------------------
        # Read Weather Data
        # ----------------------------------------

        df = pd.read_csv(WEATHER_FILE)

        if df.empty:

            print("⏳ Weather data is empty.")
            time.sleep(CHECK_INTERVAL)
            continue

        # ----------------------------------------
        # Keep Valid Airports
        # ----------------------------------------

        df = df[
            df["Airport"].isin(VALID_AIRPORTS)
        ].copy()

        # ----------------------------------------
        # Convert Timestamp
        # ----------------------------------------

        df["Timestamp"] = pd.to_datetime(
            df["Timestamp"],
            format="mixed",
            errors="coerce"
        )

        df = df.dropna(
            subset=["Timestamp"]
        )

        if df.empty:

            print("⚠ No valid timestamps found.")
            time.sleep(CHECK_INTERVAL)
            continue

        # ----------------------------------------
        # Find Complete Timestamps
        # ----------------------------------------

        counts = (
            df.groupby("Timestamp")["Airport"]
            .nunique()
        )

        complete_times = counts[
            counts == 3
        ].index

        if len(complete_times) == 0:

            print(
                "⏳ Waiting for all 3 airports..."
            )

            time.sleep(CHECK_INTERVAL)
            continue

        # ----------------------------------------
        # Find Latest Complete Timestamp
        # ----------------------------------------

        latest_time = complete_times.max()

        # ----------------------------------------
        # Check if Already Processed
        # ----------------------------------------

        if (
            last_processed_time is not None
            and latest_time <= last_processed_time
        ):

            time.sleep(CHECK_INTERVAL)
            continue

        # ----------------------------------------
        # Get Latest Complete Data
        # ----------------------------------------

        latest = df[
            df["Timestamp"] == latest_time
        ]

        # Make sure all airports exist
        airports_present = set(
            latest["Airport"]
        )

        if not set(VALID_AIRPORTS).issubset(
            airports_present
        ):

            time.sleep(CHECK_INTERVAL)
            continue

        # ----------------------------------------
        # Make Prediction
        # ----------------------------------------

        make_prediction(
            latest_time,
            latest
        )

        # ----------------------------------------
        # Remember Processed Timestamp
        # ----------------------------------------

        last_processed_time = latest_time

        print(
            f"⏳ Waiting for next weather update..."
        )

        time.sleep(CHECK_INTERVAL)

    except KeyboardInterrupt:

        print("\n")
        print("🛑 Prediction service stopped.")
        print("Goodbye!")

        break

    except Exception as e:

        print(
            f"❌ Prediction error: {e}"
        )

        print(
            "⏳ Retrying..."
        )

        time.sleep(CHECK_INTERVAL)