from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
  
def json():

    subjects={
        "Maths" : "B",
        "Eng" : "D",
        "S.St" : "A",
        "Islamiat" : "C",
        "Urdu" : "F"
    }
    marks={
        "Ali" :45,
        "bisma" : 67,
        "jerry" : 78,
        "kashaf" : 98
    }

    values = [subjects, marks]
    return jsonify(values)
app.run(debug=True)