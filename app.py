from flask import Flask, jsonify, request, render_template
import joblib
import pandas as pd

app = Flask(__name__)

model = joblib.load("parking_model.pkl")


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/predict")
def predict():

    try:
        capacity = int(request.args.get("capacity"))
        hour = int(request.args.get("hour"))
        day = int(request.args.get("day"))

        if capacity <= 0 or not 0 <= hour <= 23 or not 0 <= day <= 6:
            return jsonify({
                "error": "Invalid input values"
            }), 400

        input_data = pd.DataFrame({
            "Capacity": [capacity],
            "Hour": [hour],
            "Day": [day]
        })

        prediction = model.predict(input_data)

        occupancy = max(
            0, min(capacity, float(prediction[0]))
        )

        available_slots = capacity - occupancy

        if available_slots > 100:
            status = "Available"
        elif available_slots > 30:
            status = "Moderate"
        else:
            status = "Nearly Full"

        return jsonify({
            "capacity": capacity,
            "hour": hour,
            "day": day,
            "predicted_occupancy": occupancy,
            "available_slots": available_slots,
            "status": status
        })

    except (ValueError, TypeError):
        return jsonify({
            "error": "Please enter valid numbers"
        }), 400

    except Exception:
        app.logger.exception("Prediction failed")
        return jsonify({
            "error": "Prediction failed"
        }), 500


if __name__ == "__main__":
    app.run(debug=False)