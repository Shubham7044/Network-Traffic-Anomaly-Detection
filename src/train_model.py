import os
import joblib

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier

from preprocess import load_data, clean_data, encode_labels, prepare_features


# =====================================
# DATASET PATH
# =====================================

DATA_PATH = "data/cicids2017.csv"


# =====================================
# LOAD DATASET
# =====================================

print("Loading dataset...")

df = load_data(DATA_PATH)


# =====================================
# CLEAN DATA
# =====================================

print("Cleaning dataset...")

df = clean_data(df)


# =====================================
# ENCODE LABELS
# =====================================

print("Encoding labels...")

df, encoder = encode_labels(df)


# =====================================
# FEATURE / TARGET SPLIT
# =====================================

X, y = prepare_features(df)


# =====================================
# TRAIN TEST SPLIT
# =====================================

print("Splitting dataset...")

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)


# =====================================
# TRAIN MODEL
# =====================================

print("Training RandomForest model...")

model = RandomForestClassifier(
    n_estimators=120,
    max_depth=12,
    n_jobs=-1,
    random_state=42
)

model.fit(X_train, y_train)

print("Training complete.")


# =====================================
# SAVE MODEL + METADATA
# =====================================

print("Saving model...")

# Create models directory if it doesn't exist
os.makedirs("models", exist_ok=True)

# Save trained model
joblib.dump(model, "models/network_intrusion_model.pkl")

# Save feature column names
joblib.dump(X.columns.tolist(), "models/feature_columns.pkl")

# Save label encoder
joblib.dump(encoder, "models/label_encoder.pkl")

print("Model and metadata saved successfully.")