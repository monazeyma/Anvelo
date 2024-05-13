import os
from flask import Flask, render_template

app = Flask(__name__)

@app.route("/home")
@app.route("/")
def Homep():
    return render_template("home.html")

@app.route("/signin")
def about():
    return render_template("signin.html")


if  __name__ == '__main__':
    app.run(debug=True)