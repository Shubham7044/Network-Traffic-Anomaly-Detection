import joblib
import pandas as pd
import numpy as np

print("\n=== Network Traffic Intrusion Detection ===\n")

# Load model
model = joblib.load("../models/network_intrusion_model.pkl")

# Load feature column list
feature_columns = joblib.load("models/feature_columns.pkl")

# Load dataset for mean values
df = pd.read_csv("data/cicids2017.csv", low_memory=False)
df.columns = df.columns.str.strip()

X = df.drop("Label", axis=1)

# Convert everything to numeric where possible
X = X.apply(pd.to_numeric, errors="coerce")

# Calculate means
feature_means = X.mean()

# Important features for user input
important_features = [
    "Destination Port",
    "Flow Duration",
    "Total Fwd Packets",
    "Total Backward Packets",
    "Flow Bytes/s",
    "Flow Packets/s"
]

# Start with default mean values
user_features = feature_means.to_dict()

print("Enter network traffic values:\n")

for feature in important_features:
    value = float(input(f"{feature}: "))
    user_features[feature] = value

# Create dataframe
input_df = pd.DataFrame([user_features])

# Ensure exact feature order used in training
input_df = input_df[feature_columns]

# Predict
prediction = model.predict(input_df)[0]

# Label mapping
label_map = {
0: "BENIGN",
1: "Bot Attack",
2: "DDoS Attack",
3: "DoS GoldenEye",
4: "DoS Hulk",
5: "DoS slowloris",
6: "DoS Slowhttptest",
7: "Heartbleed Attack",
8: "Infiltration Attack",
9: "PortScan Attack"
}

print("\n==============================")
print("Predicted Traffic Type:", label_map[prediction])
print("==============================\n")