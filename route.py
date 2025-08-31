from main import app
from flask import render_template

@app.route('/')
def homepage():
    return render_template("index.html")


@app.route('/loja')
def loja():
    return render_template("af1.html") 