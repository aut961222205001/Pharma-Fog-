from flask import Flask, render_template, request

import pandas as pd

app = Flask(__name__)

df = pd.read_csv("pharma_fog_dataset.csv")
print(df.head())

def calculate_risk(drug1, drug2, liver, kidney, food):
    if food == "Alcohol" or liver == "Severe":
        return "High", 90
    elif kidney == "Low":
        return "Medium", 65
    else:
        return "Low", 25

@app.route("/", methods=["GET", "POST"])
def home():
    result = None
    
    if request.method == "POST":
        drug1 = request.form["drug1"]
        drug2 = request.form["drug2"]
        liver = request.form["liver"]
        kidney = request.form["kidney"]
        food = request.form["food"]
        
        risk, score = calculate_risk(drug1, drug2, liver, kidney, food)
        
        result = {
            "drug1": drug1,
            "drug2": drug2,
            "risk": risk,
            "score": score
        }
    
    return render_template("index.html", result=result)

if __name__ == "__main__":
    app.run(debug=True)