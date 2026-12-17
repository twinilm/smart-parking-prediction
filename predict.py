import joblib
import pandas as pd

model = joblib.load("parking_model.pkl")

capacity = 500

new_data = pd.DataFrame({
    "Capacity": [capacity],
    "Hour": [10],
    "Day": [3]
})

prediction = model.predict(new_data)

occupancy = max(0, min(capacity, float(prediction[0])))
available_slots = capacity - occupancy

print("Predicted Occupancy:", round(occupancy, 2))
print("Available Slots:", round(available_slots, 2))