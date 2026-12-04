from pathlib import Path

import joblib

from src.preprocessing.text import normalize_review_text


PROJECT_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_MODEL_PATH = PROJECT_ROOT / "models" / "logistic_regression_model.joblib"


def load_model(artifact_path=None):
    """
    Load the serialized TF-IDF + Logistic Regression artifact.
    """
    path = Path(artifact_path) if artifact_path else DEFAULT_MODEL_PATH

    if not path.exists():
        raise FileNotFoundError(f"Model artifact not found: {path}")

    artifact = joblib.load(path)

    required_keys = {
        "vectorizer",
        "classifier",
        "threshold",
        "label_mapping"
    }

    missing_keys = required_keys.difference(artifact.keys())

    if missing_keys:
        raise ValueError(
            f"Model artifact is missing required keys: {sorted(missing_keys)}"
        )

    return artifact


def predict_review(review_text, review_title="", model_artifact=None):
    """
    Predict satisfaction for a user-provided review.

    The function does not persist or log the submitted review text.
    """
    if not isinstance(review_text, str):
        raise TypeError("Review body must be a string.")

    if not isinstance(review_title, str):
        raise TypeError("Review title must be a string.")

    combined_text = f"{review_title} {review_text}".strip()

    normalized_text = normalize_review_text(combined_text)

    if not normalized_text:
        raise ValueError("Please provide a review title or review body.")

    artifact = model_artifact if model_artifact is not None else load_model()

    vectorizer = artifact["vectorizer"]
    classifier = artifact["classifier"]
    threshold = float(artifact["threshold"])
    label_mapping = artifact["label_mapping"]

    features = vectorizer.transform([normalized_text])

    probabilities = classifier.predict_proba(features)[0]

    class_indices = {
        int(class_label): index
        for index, class_label in enumerate(classifier.classes_)
    }

    if 0 not in class_indices or 1 not in class_indices:
        raise ValueError("Classifier must contain classes 0 and 1.")

    satisfaction_probability = float(probabilities[class_indices[0]])
    dissatisfaction_probability = float(probabilities[class_indices[1]])

    predicted_class = (
        1 if dissatisfaction_probability >= threshold else 0
    )

    return {
        "predicted_class": predicted_class,
        "predicted_label": label_mapping[predicted_class],
        "satisfaction_probability": satisfaction_probability,
        "dissatisfaction_probability": dissatisfaction_probability,
        "threshold": threshold
    }
