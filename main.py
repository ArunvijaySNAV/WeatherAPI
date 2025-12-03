from flask import Flask, render_template
import pandas as pd

app = Flask(__name__)

stations = pd.read_csv("E:\WeatherAPI\data_small\stations.txt", skiprows=17)
stations = stations[['STAID', 'STANAME                                 ']]
stations = stations.to_html()


@app.route("/")
def home():
    return render_template("home.html", data=stations)


@app.route("/api/v1/<stationID>/<Date>")
def Details_parse(stationID, Date):
    FILENAME = "E:\WeatherAPI\data_small\TG_STAID"+f"{str(stationID).zfill(6)}.txt"
    df = pd.read_csv(FILENAME, skiprows=20, parse_dates=['    DATE'])
    temperature = df.loc[df['    DATE'] == Date]['   TG'].squeeze() / 10
    return {"data": Date,
            "station": stationID,
            "temperature":temperature}

if __name__ == "__main__":
    app.run(debug=True)