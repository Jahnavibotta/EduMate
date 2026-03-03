import pandas as pd
import joblib
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import StratifiedKFold, cross_val_score

MODEL_PATH = "ml/domain_classifier.pkl"

def train_model():
    # Load dataset
    data = pd.read_csv("data/domain_training.csv")

    # Features and target
    X = data[["q1", "q2", "q3", "q4", "q5"]]
    y = data["domain"]

    # Create model
    model = RandomForestClassifier(
        n_estimators=100,
        random_state=42
    )

    # Stratified Cross Validation
    skf = StratifiedKFold(n_splits=3, shuffle=True, random_state=42)

    scores = cross_val_score(model, X, y, cv=skf)

    print("Cross Validation Accuracy Scores:", scores)
    print("Mean Accuracy:", scores.mean())

    # Train on full dataset
    model.fit(X, y)

    # Save model
    joblib.dump(model, MODEL_PATH)
    print("Model trained and saved successfully!")

def predict_domain(answers):
    model = joblib.load(MODEL_PATH)
    prediction = model.predict([answers])
    return prediction[0]
