
from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/ure", methods=["GET", "POST"])
def ure():
    ure = 0
    placa_ure = 0
    skupaj = 0

    if request.method == "POST":
        ure = float(request.form["ure"])
        placa_ure = float(request.form["placa_ure"])
        skupaj = ure * placa_ure

    return render_template(
        "ure.html",
        ure=ure,
        placa_ure=placa_ure,
        skupaj=skupaj
    )

app.run(debug=True,port = 2345)
