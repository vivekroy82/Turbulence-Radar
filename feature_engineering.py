import pandas as pd
import numpy as np

# -------------------------------------------------
# Load Weather Data
# -------------------------------------------------

df = pd.read_csv("weather_data.csv")

print("Weather data loaded")
print(df.head())

# -------------------------------------------------
# Fix Timestamp
# -------------------------------------------------

df["Timestamp"] = pd.to_datetime(
    df["Timestamp"],
    format="mixed",
    errors="coerce"
)

df = df.dropna(subset=["Timestamp"])

# -------------------------------------------------
# Pivot Data
# -------------------------------------------------

wind = df.pivot(index="Timestamp",
                columns="Airport",
                values="Wind_Speed")

gust = df.pivot(index="Timestamp",
                columns="Airport",
                values="Wind_Gust")

temp = df.pivot(index="Timestamp",
                columns="Airport",
                values="Temperature")

pressure = df.pivot(index="Timestamp",
                    columns="Airport",
                    values="Pressure")

humidity = df.pivot(index="Timestamp",
                    columns="Airport",
                    values="Humidity")

# -------------------------------------------------
# Create Feature DataFrame
# -------------------------------------------------

features = pd.DataFrame(index=wind.index)

# --------------------------
# Wind
# --------------------------

features["Delhi_Wind"] = wind["VIDP"]
features["Mumbai_Wind"] = wind["VABB"]
features["Kolkata_Wind"] = wind["VECC"]

# --------------------------
# Gust
# --------------------------

features["Delhi_Gust"] = gust["VIDP"]
features["Mumbai_Gust"] = gust["VABB"]
features["Kolkata_Gust"] = gust["VECC"]

# --------------------------
# Temperature
# --------------------------

features["Delhi_Temp"] = temp["VIDP"]
features["Mumbai_Temp"] = temp["VABB"]
features["Kolkata_Temp"] = temp["VECC"]

# --------------------------
# Pressure
# --------------------------

features["Delhi_Pressure"] = pressure["VIDP"]
features["Mumbai_Pressure"] = pressure["VABB"]
features["Kolkata_Pressure"] = pressure["VECC"]

# --------------------------
# Humidity
# --------------------------

features["Delhi_Humidity"] = humidity["VIDP"]
features["Mumbai_Humidity"] = humidity["VABB"]
features["Kolkata_Humidity"] = humidity["VECC"]

# -------------------------------------------------
# Feature Engineering
# -------------------------------------------------

# Wind Difference
features["Wind_DM"] = abs(features["Delhi_Wind"] - features["Mumbai_Wind"])
features["Wind_DK"] = abs(features["Delhi_Wind"] - features["Kolkata_Wind"])
features["Wind_MK"] = abs(features["Mumbai_Wind"] - features["Kolkata_Wind"])

# Gust Difference
features["Gust_DM"] = abs(features["Delhi_Gust"] - features["Mumbai_Gust"])
features["Gust_DK"] = abs(features["Delhi_Gust"] - features["Kolkata_Gust"])
features["Gust_MK"] = abs(features["Mumbai_Gust"] - features["Kolkata_Gust"])

# Temperature Difference
features["Temp_DM"] = abs(features["Delhi_Temp"] - features["Mumbai_Temp"])
features["Temp_DK"] = abs(features["Delhi_Temp"] - features["Kolkata_Temp"])
features["Temp_MK"] = abs(features["Mumbai_Temp"] - features["Kolkata_Temp"])

# Pressure Difference
features["Pressure_DM"] = abs(features["Delhi_Pressure"] - features["Mumbai_Pressure"])
features["Pressure_DK"] = abs(features["Delhi_Pressure"] - features["Kolkata_Pressure"])
features["Pressure_MK"] = abs(features["Mumbai_Pressure"] - features["Kolkata_Pressure"])

# Humidity Difference
features["Humidity_DM"] = abs(features["Delhi_Humidity"] - features["Mumbai_Humidity"])
features["Humidity_DK"] = abs(features["Delhi_Humidity"] - features["Kolkata_Humidity"])
features["Humidity_MK"] = abs(features["Mumbai_Humidity"] - features["Kolkata_Humidity"])

# -------------------------------------------------
# Average Features
# -------------------------------------------------

features["Avg_Wind"] = wind.mean(axis=1)
features["Avg_Gust"] = gust.mean(axis=1)
features["Avg_Temp"] = temp.mean(axis=1)
features["Avg_Pressure"] = pressure.mean(axis=1)
features["Avg_Humidity"] = humidity.mean(axis=1)

# -------------------------------------------------
# Maximum Features
# -------------------------------------------------

features["Max_Wind"] = wind.max(axis=1)
features["Max_Gust"] = gust.max(axis=1)

# -------------------------------------------------
# Turbulence Index (TRI)
# -------------------------------------------------

features["TRI"] = (
    0.35 * features["Wind_DM"] +
    0.25 * features["Max_Gust"] +
    0.15 * features["Pressure_DM"] +
    0.15 * features["Temp_DM"] +
    0.10 * features["Humidity_DM"]
)

# -------------------------------------------------
# Data-driven Labels
# -------------------------------------------------

q1 = features["TRI"].quantile(0.33)
q2 = features["TRI"].quantile(0.66)

print("\nTRI Thresholds")
print("Low <", q1)
print("Moderate <", q2)

def create_label(tri):
    if tri <= q1:
        return 0
    elif tri <= q2:
        return 1
    else:
        return 2

features["Label"] = features["TRI"].apply(create_label)

print("\nLabel Distribution")
print(features["Label"].value_counts())

# -------------------------------------------------
# Save Dataset
# -------------------------------------------------

features.reset_index(inplace=True)

features.to_csv("training_dataset.csv", index=False)

print("\nTraining dataset saved successfully!")
print("Shape:", features.shape)

print("\nColumns:")
print(features.columns.tolist())