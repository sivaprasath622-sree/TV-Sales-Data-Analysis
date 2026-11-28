from flask import Flask, request, jsonify 
import numpy as np  
import joblib

app = Flask(__name__)

model= joblib.load("Tv_sales.pkl")

@app.route("/")
def home():
    return "Tv Sales Prediction API is running!"

@app.route("/predict", methods=["POST"])
def predict():
    data= request.get_json()

    features= [data["tv"]]
    input_data = np.array(features).reshape(1, -1)
    prediction = model.predict(input_data)

    return jsonify({"predicted_sales": float(prediction[0])})
if __name__ == "__main__":
    app.run(debug=True)
