import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix
)

# ---------------------------------------
# Load Training Dataset
# ---------------------------------------

df = pd.read_csv("training_dataset.csv")

print("Dataset Loaded")
print(df.shape)

# ---------------------------------------
# Features and Labels
# ---------------------------------------

X = df.drop(columns=["Timestamp", "TRI", "Label"])
y = df["Label"]

print("\nNumber of Features:", X.shape[1])

# ---------------------------------------
# Train Test Split
# ---------------------------------------

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

print("\nTraining Samples:", len(X_train))
print("Testing Samples :", len(X_test))

# ---------------------------------------
# Random Forest
# ---------------------------------------

model = RandomForestClassifier(
    n_estimators=300,
    max_depth=10,
    random_state=42
)

model.fit(X_train, y_train)

# ---------------------------------------
# Prediction
# ---------------------------------------

y_pred = model.predict(X_test)

# ---------------------------------------
# Accuracy
# ---------------------------------------

print("\nAccuracy")
print(accuracy_score(y_test, y_pred))

print("\nConfusion Matrix")
print(confusion_matrix(y_test, y_pred))

print("\nClassification Report")
print(classification_report(y_test, y_pred))

# ---------------------------------------
# Feature Importance
# ---------------------------------------

importance = pd.DataFrame({
    "Feature": X.columns,
    "Importance": model.feature_importances_
})

importance = importance.sort_values(
    by="Importance",
    ascending=False
)

print("\nTop 10 Important Features")
print(importance.head(10))

# ---------------------------------------
# Save Model
# ---------------------------------------

joblib.dump(model, "turbulence_model.pkl")

print("\nModel Saved Successfully")