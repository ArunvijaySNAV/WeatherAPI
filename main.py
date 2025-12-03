from flask import Flask

app = Flask("Webpage")

@app.route("/home")
def home():
    return "tutorial.html"