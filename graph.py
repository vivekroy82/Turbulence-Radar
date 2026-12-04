import pandas as pd
import matplotlib.pyplot as plt

# CSV padho
df = pd.read_csv('turbulence_timeseries.csv')

# Timestamp ko time me convert karo
df['Timestamp'] = pd.to_datetime(df['Timestamp'], format='%H:%M:%S')

# Graph banao
plt.figure(figsize=(10, 5))
plt.plot(df['Timestamp'], df['Wind_Shear_knots'], marker='o', linestyle='-', color='orange')

# 7 aur 12 ki line - danger level
plt.axhline(y=7, color='yellow', linestyle='--', label='Moderate: 7 knots')
plt.axhline(y=12, color='red', linestyle='--', label='High: 12 knots')

plt.title('Live Wind Shear - Turbulence Radar')
plt.xlabel('Time')
plt.ylabel('Wind Shear (knots)')
plt.legend()
plt.grid(True)
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()