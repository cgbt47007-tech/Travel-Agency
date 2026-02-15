from flask import Flask, jsonify, render_template
import os

app = Flask(__name__,
            template_folder="../templates",
            static_folder="../static")

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/api/hello")
def hello():
    return jsonify({
        "message": "Hello from Flask on Vercel 🚀"
    })

@app.route("/api/add/<int:a>/<int:b>")
def add(a, b):
    return jsonify({
        "result": a + b
    })

# Required for Vercel
app = app
