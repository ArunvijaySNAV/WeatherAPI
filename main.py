from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("tutorial.html")

@app.route("/about/")
def about():
    return render_template("about.html")

@app.route("/api/v1/<station>/<date>")
def details(station, date):
    temperature = 28
    return {"data": date,
            "station": station,
            "temperature":temperature}

@app.route("/contact-us/")
def contact():
    return render_template("contact.html")

app.run(debug=True)