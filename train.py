import pandas as pd
from feature_extraction import extract_features

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

import joblib


# ===============================
# Load Dataset
# ===============================
df = pd.read_csv("dataset/Phishing_Website_Dataset.csv")

print("Dataset Loaded Successfully!")
print("Total Records:", len(df))



# ===============================
# Feature Extraction
# ===============================
feature_list = []

print("\nExtracting Features...")

for url in df["URL"]:
    feature_list.append(extract_features(url))

X = pd.DataFrame(feature_list)
y = df["label"]

print("Feature Extraction Completed!")

print("\nNumber of Features:", X.shape[1])
print(X.head())


# ===============================
# Train Test Split
# ===============================
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)


# ===============================
# Train Model
# ===============================
print("\nTraining Model...")

model = RandomForestClassifier(
    n_estimators=300,
    max_depth=20,
    min_samples_split=5,
    random_state=42,
    n_jobs=-1
)

model.fit(X_train, y_train)

print("Model Trained Successfully!")


# ===============================
# Prediction
# ===============================
y_pred = model.predict(X_test)


# ===============================
# Evaluation
# ===============================
accuracy = accuracy_score(y_test, y_pred)

print("\nAccuracy :", round(accuracy * 100, 2), "%")

print("\nConfusion Matrix")
print(confusion_matrix(y_test, y_pred))

print("\nClassification Report")
print(classification_report(y_test, y_pred))


# ===============================
# Save Model
# ===============================
joblib.dump(model, "phishing_model.pkl")

print("\nModel Saved Successfully!")
print(model.classes_)