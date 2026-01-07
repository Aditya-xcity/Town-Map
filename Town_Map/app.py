# Question: Flask app to display an interactive map with city descriptions
# Name - ADITYA BHARDWAJ
# Section - D2
# Roll No - 08
# Course – B TECH
# Branch – CSE

from flask import Flask, render_template
import json
import os

app = Flask(__name__)

@app.route("/")
def index():
    base_path = os.path.dirname(__file__)

    with open(os.path.join(base_path, "static", "data", "map_data.json"), "r") as f:
        map_data = json.load(f)

    with open(os.path.join(base_path, "static", "data", "city_descriptions.json"), "r") as f:
        descriptions = json.load(f)

    return render_template(
        "index.html",
        towns=map_data.get("towns", []),
        minor_places=map_data.get("minor_places", []),
        descriptions=descriptions
    )

if __name__ == "__main__":
    app.run(debug=True)
