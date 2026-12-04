#old runnable code
# import pandas as pd
# import matplotlib.pyplot as plt
# import matplotlib.animation as animation
# from datetime import datetime

# file_name = 'turbulence_timeseries.csv'

# fig, ax = plt.subplots(figsize=(10, 5))

# def animate(i):
#     try:
#         df = pd.read_csv(file_name)
#         df['Timestamp'] = pd.to_datetime(df['Timestamp'], format='%H:%M:%S')
        
#         ax.clear()
#         ax.plot(df['Timestamp'], df['Wind_Shear_knots'], marker='o', color='orange', label='Wind Shear')
        
#         # Danger lines
#         ax.axhline(y=7, color='yellow', linestyle='--', label='Moderate: 7')
#         ax.axhline(y=12, color='red', linestyle='--', label='High: 12')
        
#         ax.set_title('Live AI Turbulence Radar')
#         ax.set_xlabel('Time')
#         ax.set_ylabel('Wind Shear (knots)')
#         ax.legend()
#         ax.grid(True)
#         plt.xticks(rotation=45)
#         plt.tight_layout()
#     except:
#         pass
    
# ani = animation.FuncAnimation(fig, animate, interval=5000) # har 5 sec me refresh
# plt.show()

import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

FILE = "prediction_history.csv"

plt.style.use("ggplot")

fig, ax = plt.subplots(figsize=(10,5))

def update(frame):
    ax.clear()

    try:
        df = pd.read_csv(FILE)

        if df.empty:
            return

        df["Timestamp"] = pd.to_datetime(df["Timestamp"])

        ax.plot(df["Timestamp"], df["Low_Probability"],
                marker="o", label="Low")

        ax.plot(df["Timestamp"], df["Moderate_Probability"],
                marker="o", label="Moderate")

        ax.plot(df["Timestamp"], df["High_Probability"],
                marker="o", label="High")

        ax.set_title("Live Turbulence Prediction")
        ax.set_ylabel("Probability (%)")
        ax.set_xlabel("Time")
        ax.legend()
        ax.grid(True)

        plt.xticks(rotation=30)

    except Exception as e:
        print(e)

ani = FuncAnimation(
    fig,
    update,
    interval=5000,      # refresh every 5 seconds
    cache_frame_data=False
)

plt.tight_layout()
plt.show()