from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def index():
    print(request.form)
    urce= request.form["ure"]
    plača= request.form["plača_ure"]

    skupaj = urce * plača 
    
    
    return render_template("index.html")