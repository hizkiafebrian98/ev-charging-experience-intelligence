from pathlib import Path

import joblib

from src.preprocessing.text import normalize_review_text


PROJECT_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_TOPIC_MODEL_PATH = PROJECT_ROOT / "models" / "lda_topic_model.joblib"


def load_topic_model(artifact_path=None):
    """
    Load the serialized seven-topic LDA artifact.
    """
    path = (
        Path(artifact_path)
        if artifact_path
        else DEFAULT_TOPIC_MODEL_PATH
    )

    if not path.exists():
        raise FileNotFoundError(f"Topic model artifact not found: {path}")

    artifact = joblib.load(path)

    required_keys = {"vectorizer", "model", "topic_names"}

    missing_keys = required_keys.difference(artifact.keys())

    if missing_keys:
        raise ValueError(
            f"Topic artifact is missing required keys: {sorted(missing_keys)}"
        )

    return artifact


def predict_topic(review_text, review_title="", topic_artifact=None):
    """
    Estimate topic proportions for a user-provided review.

    Returns all topic probabilities and the dominant topic.
    The function does not persist or log submitted review text.
    """
    if not isinstance(review_text, str):
        raise TypeError("Review body must be a string.")

    if not isinstance(review_title, str):
        raise TypeError("Review title must be a string.")

    combined_text = f"{review_title} {review_text}".strip()
    normalized_text = normalize_review_text(combined_text)

    if not normalized_text:
        raise ValueError("Please provide a review title or review body.")

    artifact = (
        topic_artifact
        if topic_artifact is not None
        else load_topic_model()
    )

    vectorizer = artifact["vectorizer"]
    model = artifact["model"]
    topic_names = artifact["topic_names"]

    document_term_matrix = vectorizer.transform([normalized_text])

    if document_term_matrix.nnz == 0:
        raise ValueError(
            "The review does not contain terms recognized by the topic model. "
            "Try providing more descriptive text about the charging experience."
        )

    topic_probabilities = model.transform(document_term_matrix)[0]

    dominant_topic_number = int(topic_probabilities.argmax()) + 1

    all_topics = {
        topic_number: {
            "topic_name": topic_names[topic_number],
            "probability": float(topic_probabilities[topic_number - 1])
        }
        for topic_number in range(1, len(topic_probabilities) + 1)
    }

    return {
        "dominant_topic": dominant_topic_number,
        "dominant_topic_name": topic_names[dominant_topic_number],
        "dominant_topic_probability": float(
            topic_probabilities[dominant_topic_number - 1]
        ),
        "topic_probabilities": all_topics
    }
