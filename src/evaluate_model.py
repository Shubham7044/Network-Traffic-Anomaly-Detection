import joblib
import seaborn as sns
import matplotlib.pyplot as plt
from sklearn.metrics import classification_report, confusion_matrix

from preprocess import load_data, clean_data, encode_labels, prepare_features
from sklearn.model_selection import train_test_split


DATA_PATH = "data/cicids2017.csv"


print("Loading dataset...")

df = load_data(DATA_PATH)

df = clean_data(df)

df, encoder = encode_labels(df)

X, y = prepare_features(df)


X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)


model = joblib.load("../models/network_intrusion_model.pkl")

preds = model.predict(X_test)


print("Classification Report")

print(classification_report(y_test, preds))


cm = confusion_matrix(y_test, preds)

plt.figure(figsize=(10,6))

sns.heatmap(cm, annot=True, fmt="d", cmap="Blues")

plt.title("Confusion Matrix")

plt.xlabel("Predicted")

plt.ylabel("Actual")

plt.show()