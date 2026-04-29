from jiwer import wer, cer


def evaluate_text(reference_text: str, predicted_text: str) -> dict:
    if not predicted_text.strip():
        return {
            "error": "Predicted text is empty",
            "wer": None,
            "cer": None,
        }

    return {
        "wer": wer(reference_text, predicted_text),
        "cer": cer(reference_text, predicted_text),
    }


def collect_predicted_text(transcription: dict) -> str:
    return " ".join(
        segment["text"]
        for segment in transcription["segments"]
    )