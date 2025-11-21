import os
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report
from sklearn.ensemble import RandomForestClassifier
from joblib import dump

from features import extract_features_from_url, FEATURE_ORDER

DATA_PATH = "data/phishing_dataset.csv"
MODEL_DIR = "models"
MODEL_PATH = os.path.join(MODEL_DIR, "rf_model.pkl")

def prepare_dataset(df: pd.DataFrame):
    # Expect df with columns: 'url' and 'label' (1 phishing, 0 legit)
    feature_rows = []
    labels = []
    for _, row in df.iterrows():
        url = str(row["url"])
        label = int(row["label"])
        feats = extract_features_from_url(url)
        feature_rows.append([feats[name] for name in FEATURE_ORDER])
        labels.append(label)

    X = np.array(feature_rows, dtype=float)
    y = np.array(labels, dtype=int)
    return X, y

def main():
    if not os.path.exists(DATA_PATH):
        raise FileNotFoundError(f"Dataset not found at {DATA_PATH}. Ensure CSV with columns 'url','label'.")

    df = pd.read_csv(DATA_PATH)
    if "url" not in df.columns or "label" not in df.columns:
        raise ValueError("CSV must contain 'url' and 'label' columns.")

    X, y = prepare_dataset(df)

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )

    # Random Forest
    clf = RandomForestClassifier(
        n_estimators=200,
        max_depth=None,
        min_samples_split=2,
        random_state=42,
        n_jobs=-1
    )
    clf.fit(X_train, y_train)

    y_pred = clf.predict(X_test)
    acc = accuracy_score(y_test, y_pred)
    print(f"Test Accuracy: {acc:.4f}")
    print("\nClassification Report:")
    print(classification_report(y_test, y_pred, digits=4))

    os.makedirs(MODEL_DIR, exist_ok=True)
    dump(clf, MODEL_PATH)
    print(f"Model saved to {MODEL_PATH}")

if __name__ == "__main__":
    main()
