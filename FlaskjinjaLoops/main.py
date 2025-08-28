from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def hello_world():
      marks={
            "Dr.Mantasha":98,
            "Ali":45,
            "Muntaha":95,
            "Momna":78,
            "Maha":66,
            "Hadia":23
      }
      return render_template("index.html", marks=marks)



app.run(debug=True)