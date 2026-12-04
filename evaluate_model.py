import joblib
import pandas as pd

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix,
    classification_report
)

# ----------------------------------------
# Load Model
# ----------------------------------------

model = joblib.load("turbulence_model.pkl")

print("✅ Model Loaded Successfully")

# ----------------------------------------
# Load Dataset
# ----------------------------------------

df = pd.read_csv("training_dataset.csv")

print(f"Dataset Shape : {df.shape}")

# ----------------------------------------
# Features and Labels
# ----------------------------------------

# Remove columns that were NOT used for training
X = df.drop(columns=["Timestamp", "TRI", "Label"])
y = df["Label"]


print("\nFeatures being used:")
print(X.columns.tolist())
print(f"\nTotal Features: {X.shape[1]}")

# ----------------------------------------
# Prediction
# ----------------------------------------

y_pred = model.predict(X)

# ----------------------------------------
# Metrics
# ----------------------------------------

accuracy = accuracy_score(y, y_pred)
precision = precision_score(y, y_pred, average="weighted")
recall = recall_score(y, y_pred, average="weighted")
f1 = f1_score(y, y_pred, average="weighted")

print("\n==============================")
print("MODEL EVALUATION")
print("==============================")

print(f"Accuracy : {accuracy*100:.2f}%")
print(f"Precision: {precision*100:.2f}%")
print(f"Recall   : {recall*100:.2f}%")
print(f"F1 Score : {f1*100:.2f}%")

# ----------------------------------------
# Confusion Matrix
# ----------------------------------------

print("\n==============================")
print("CONFUSION MATRIX")
print("==============================")

print(confusion_matrix(y, y_pred))

# ----------------------------------------
# Classification Report
# ----------------------------------------

print("\n==============================")
print("CLASSIFICATION REPORT")
print("==============================")

print(classification_report(y, y_pred))

# ----------------------------------------
# Feature Importance
# ----------------------------------------

print("\n==============================")
print("FEATURE IMPORTANCE")
print("==============================")

importance = pd.DataFrame({
    "Feature": X.columns,
    "Importance": model.feature_importances_
})

importance = importance.sort_values(
    by="Importance",
    ascending=False
)

print(importance)