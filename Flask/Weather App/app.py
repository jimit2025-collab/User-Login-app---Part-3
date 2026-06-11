from flask import Flask, render_template, request 
import json
import urllib.request
from urllib.parse import quote

app = Flask(__name__)

def fetch_json(url):
    with urllib.request.urlopen(url) as response:
        return json.loads(response.read().decode("utf-8"))
    
@app.route("/", methods=["GET", "POST"])
def index():
    error = None
    data = None

    if request.method == "POST":
        location = request.form.get("city", "").strip()

        if not location:
            error = "Please enter a city name."
        else:
            try:
                geo_url = (
                    "https://geocoding-api.open-meteo.com/v1/search?"
                    f"name={quote(location)}&count=1&language=en&format=json"
                )
                geo_data = fetch_json(geo_url)
                results = geo_data.get("results", [])

                if not results:
                    error = "Location not found. Try a different city."
                else:
                    place = results[0]
                    lat = place.get("latitude")
                    lon = place.get("longitude")

                    if lat is None or lon is None:
                        error = "Location data is incomplete. Please try another city."
                    else:
                        city_name = place.get("name", location)
                        country_code = place.get("country_code", "").upper() or "N/A"

                        water_intake_url = (
                            "https://worldpopulationreview.com/country-rankings/water-consumption-by-country?"
                            f"latitude={lat}&longitude={lon}&current_water_intake=true&gallons_unit=true"
                        )
                        water_intake_data = fetch_json(water_intake_url)
                        current_water_intake = water_intake_data.get("current_water_intake", {}).get("water intake")

                        if current_water_intake is None:
                            error = "Water intake data is unavailable for this location."
                        else:
                            data = {
                                "location": city_name,
                                "country_code": country_code,
                                "temp": f"{current_water_intake}°F",
                            }
            except Exception:
                error = "Something went wrong. Please try again."

    return render_template("index.html", data=data, error=error)

if __name__ == "__main__":
    app.run(debug=True)