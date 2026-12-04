# from flask import Flask, render_template
# import pandas as pd
# import json

# app = Flask(__name__)


# @app.route("/")
# def dashboard():

#     # Default values

#     prediction = "No Data"

#     low = 0

#     moderate = 0

#     high = 0

#     timestamp = "-"

#     airports = []

#     try:
#         # -------------------------
#         # Prediction Data
#         # -------------------------
#         pred = pd.read_csv("prediction_history.csv")
#         latest = pred.iloc[-1]

#         prediction = latest["Prediction"]
#         low = latest["Low_Probability"]
#         moderate = latest["Moderate_Probability"]
#         high = latest["High_Probability"]
#         timestamp = latest["Timestamp"]

#         # -------------------------
#         # Weather Data
#         # -------------------------
#         weather = pd.read_csv("weather_data.csv")
#         graph_data = {}

#         # Latest data for each airport
#         for airport_name in ["VIDP", "VABB", "VECC"]:

#           airport_df = weather[weather["Airport"] == airport_name].tail(10)
#         graph_data[airport_name] = {

#         "time": airport_df["Timestamp"].tolist(),

#         "wind": airport_df["Wind_Speed"].tolist()

#     }
#         if not airport_df.empty:

#          latest_airport = airport_df.iloc[-1]
#     airports.append({
#     "name": airport_name,
#     "wind": round(latest_airport["Wind_Speed"],2),
#     "gust": round(latest_airport["Wind_Gust"],2),
#     "temp": round(latest_airport["Temperature"],1),
#     "pressure": int(latest_airport["Pressure"]),
#     "humidity": int(latest_airport["Humidity"]),
#     "direction": int(latest_airport["Wind_Direction"])
#     })

#     except Exception as e:
#         print("Error:", e)

# return render_template (
    
#         "dashboard.html",
#         prediction=prediction,
#         low=low,
#         moderate=moderate,
#         high=high,
#         timestamp=timestamp,
#         airports=airports,
#         graph_data=json.dumps(graph_data)
#     )


# if __name__ == "__main__":
#     app.run(debug=True, host="127.0.0.1", port=5001)

from flask import Flask, render_template
import pandas as pd
import json
import folium

app = Flask(__name__)


@app.route("/")
def dashboard():

    # ----------------------------
    # Default values
    # ----------------------------
    prediction = "No Data"
    low = 0
    moderate = 0
    high = 0
    timestamp = "-"

    airports = []
    graph_data = {}

    total_records = 0
    average_wind = 0

    try:

        # ----------------------------
        # Prediction History
        # ----------------------------
        pred = pd.read_csv("prediction_history.csv")

        if not pred.empty:
            latest = pred.iloc[-1]

            prediction = latest["Prediction"]
            low = float(latest["Low_Probability"])
            moderate = float(latest["Moderate_Probability"])
            high = float(latest["High_Probability"])
            timestamp = latest["Timestamp"]

        # ----------------------------
        # Weather Data
        # ----------------------------
        weather = pd.read_csv("weather_data.csv")

        total_records = len(weather)
        average_wind = round(weather["Wind_Speed"].mean(), 2)

        for airport_name in ["VIDP", "VABB", "VECC"]:

            airport_df = weather[weather["Airport"] == airport_name]

            if airport_df.empty:
                continue

            latest_airport = airport_df.iloc[-1]

            wind = round(latest_airport["Wind_Speed"], 2)

            # ----------------------------
            # Airport Status
            # ----------------------------
            if wind < 10:
                status = "SAFE"
                color = "green"
                turbulence = "LOW"

            elif wind < 18:
                status = "CAUTION"
                color = "orange"
                turbulence = "MODERATE"

            else:
                status = "DANGER"
                color = "red"
                turbulence = "HIGH"

            # ----------------------------
            # Flight Category
            # ----------------------------
            if latest_airport["Humidity"] < 75:
                flight = "VFR"
            else:
                flight = "IFR"

            airports.append({
                "name": airport_name,
                "wind": wind,
                "gust": round(latest_airport["Wind_Gust"], 2),
                "temp": round(latest_airport["Temperature"], 1),
                "pressure": int(latest_airport["Pressure"]),
                "humidity": int(latest_airport["Humidity"]),
                "direction": int(latest_airport["Wind_Direction"]),
                "status": status,
                "color": color,
                "flight": flight,
                "turbulence": turbulence
            })

            graph_data[airport_name] = {
                "time": pd.to_datetime(
                    airport_df["Timestamp"]
                ).dt.strftime("%H:%M").tail(20).tolist(),

                "wind": airport_df["Wind_Speed"].tail(20).astype(float).tolist()
            }

    except Exception as e:
        print("ERROR:", e)

    # ----------------------------
    # INDIA MAP
    # ----------------------------

    airport_locations = {
        "VIDP": [28.5562, 77.1000],   # Delhi
        "VABB": [19.0896, 72.8656],   # Mumbai
        "VECC": [22.6547, 88.4467]    # Kolkata
    }

    india_map = folium.Map(
        location=[22.5, 79],
        zoom_start=5,
        tiles="CartoDB dark_matter"
    )

    for airport in airports:

        lat, lon = airport_locations[airport["name"]]

        folium.CircleMarker(
            location=[lat, lon],
            radius=10,
            color=airport["color"],
            fill=True,
            fill_color=airport["color"],
            fill_opacity=1,
            popup=f"""
<b>{airport['name']}</b><br>
Wind : {airport['wind']} kn<br>
Status : {airport['status']}<br>
Turbulence : {airport['turbulence']}
"""
        ).add_to(india_map)

    # Flight Routes
    folium.PolyLine(
        [airport_locations["VIDP"], airport_locations["VABB"]],
        color="cyan",
        weight=3
    ).add_to(india_map)
    

    folium.PolyLine(
        [airport_locations["VIDP"], airport_locations["VECC"]],
        color="yellow",
        weight=3
    ).add_to(india_map)

    folium.PolyLine(
        [airport_locations["VABB"], airport_locations["VECC"]],
        color="red",
        weight=3
    ).add_to(india_map)

    # ----------------------------
    # AIRCRAFT MARKERS
    # ----------------------------

    folium.Marker(
        location=[
    (28.5562 + 19.0896) / 2,
    (77.1000 + 72.8656) / 2],
        popup="✈ Flight AI-201",
        icon=folium.Icon(
            color="blue",
            icon="plane",
            prefix="fa"
        )
    ).add_to(india_map)

    folium.Marker(
        location=[
    (28.5562 + 22.6547) / 2,
    (77.1000 + 88.4467) / 2],
        popup="✈ Flight UK-955",
        icon=folium.Icon(
            color="green",
            icon="plane",
            prefix="fa"
        )
    ).add_to(india_map)

    folium.Marker(
        location=[
    (19.0896 + 22.6547) / 2,
    (72.8656 + 88.4467) / 2],
        popup="✈ Flight 6E-502",
        icon=folium.Icon(
            color="red",
            icon="plane",
            prefix="fa"
        )
    ).add_to(india_map)

    map_html = india_map._repr_html_()

    return render_template(
        "dashboard.html",
        prediction=prediction,
        low=low,
        moderate=moderate,
        high=high,
        timestamp=timestamp,
        airports=airports,
        graph_data=json.dumps(graph_data),
        records=total_records,
        average_wind=average_wind,
        map_html=map_html
    )


if __name__ == "__main__":
    app.run(debug=True, host="127.0.0.1", port=5001)