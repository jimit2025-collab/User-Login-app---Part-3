from flask import Flask, render_template, request
import json
import urllib.parse
import urllib.request

app = Flask(__name__)

@app.route('/', methods=["GET", "POST"])
def details():
    if request.method == "GET":
        return render_template("index.html")
    
    location = request.form.get("location", "").strip()
    if not location:
        return render_template("index.html", error="Give the correct location.")
    
    try:
        q = urllib.parse.quote(location)

        # free working endpoint (no key): photon (komoot)
        url = f"https://photon.komoot.io/api/?q={q}&limit=1"
        req = urllib.request.Request(url, headers={"User-Agent":"FlashGeocoder/1.0"})

        source = urllib.request.urlopen(req).read()
        data = json.loads(source)

        features = data.get("features", [])
        if not features:
            return render_template("index.html", error = "Give the correct location.")
        
        # photon returns [longitude, latitude]
        lon, lat = features[0]["geometry"]['coordinates']

        data= {
            "latitude": (lat),
            "longitude": (lon),
        }

        return render_template("index.html", data=data)
    
    except Exception:
        return render_template("index.html", error="Give the correct location.")
    
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)