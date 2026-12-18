import os
import warnings

import joblib
import pandas as pd
from sklearn.ensemble import RandomForestRegressor

# InconsistentVersionWarning moved across sklearn versions; handle gracefully.
try:
    from sklearn.exceptions import InconsistentVersionWarning
except Exception:  # pragma: no cover
    class InconsistentVersionWarning(Warning):
        pass


def _train_fallback_model(model_path):
    """Retrain the model from the project dataset when a saved pickle is incompatible."""
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    data_path = os.path.join(base_dir, "data", "ultimate_student_metrics_30k.csv")

    df = pd.read_csv(data_path)
    features = ["Study_Hours_Daily", "Sleep_Hours_Daily", "Phone_Usage_Hours_Daily"]
    target = "Exam_Score"

    X = df[features]
    y = df[target]

    model = RandomForestRegressor(n_estimators=100, random_state=42)
    model.fit(X, y)

    # Persist the freshly trained model for future runs (skip if filesystem is read-only).
    try:
        os.makedirs(os.path.dirname(model_path), exist_ok=True)
        joblib.dump(model, model_path, compress=3)
    except OSError:
        pass

    return model


def load_forecasting_model(model_path):
    """
    Loads the trained Random Forest model.
    Falls back to retraining from the source dataset if the pickle is incompatible
    with the current Python/sklearn runtime (e.g., Streamlit Cloud version drift).
    """
    try:
        with warnings.catch_warnings():
            warnings.simplefilter("error", InconsistentVersionWarning)
            return joblib.load(model_path)
    except (TypeError, ValueError, AttributeError, InconsistentVersionWarning, Exception):
        return _train_fallback_model(model_path)


def get_prediction(model, study_hours, sleep_hours, phone_usage):
    """
    Takes the user inputs, packages them into a DataFrame,
    and returns the predicted exam score.
    """
    # Package inputs exactly how the model expects them
    input_data = pd.DataFrame({
        "Study_Hours_Daily": [study_hours],
        "Sleep_Hours_Daily": [sleep_hours],       # <--- THIS IS THE FIXED LINE
        "Phone_Usage_Hours_Daily": [phone_usage]
    })

    # Make the prediction and return the single float value
    predicted_score = model.predict(input_data)[0]

    return predicted_score
