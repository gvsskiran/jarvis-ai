import pandas as pd
import os
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split

# Load dataset (safe path)
file_path = os.path.join(os.path.dirname(__file__), "rain_data.csv")
data = pd.read_csv(file_path)

# Features & Target
X = data[["temperature", "humidity", "wind"]]
y = data["rain"]

# Train-test split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

# Model
model = RandomForestClassifier()
model.fit(X_train, y_train)

# Accuracy
accuracy = model.score(X_test, y_test)

# Prediction function
def predict_rain(temp, humidity, wind):
    prediction = model.predict([[temp, humidity, wind]])

    if prediction[0] == 1:
        return "🌧️ Rain expected"
    else:
        return "☀️ No Rain"