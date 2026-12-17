import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import r2_score
import joblib

# Load dataset
data = pd.read_csv("parking.csv")

# Convert LastUpdated column to datetime
data['LastUpdated'] = pd.to_datetime(data['LastUpdated'])

# Extract Hour and Day
data['Hour'] = data['LastUpdated'].dt.hour
data['Day'] = data['LastUpdated'].dt.dayofweek

# Features
X = data[['Capacity', 'Hour', 'Day']]

# Target
y = data['Occupancy']

# Split data
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Train model
model = RandomForestRegressor(
    n_estimators=100,
    random_state=42
)

model.fit(X_train, y_train)

# Predict
y_pred = model.predict(X_test)

# Accuracy
r2 = r2_score(y_test, y_pred)

print("R2 Score:", r2)

# Save model
joblib.dump(model, "parking_model.pkl")

print("Model Saved Successfully!")