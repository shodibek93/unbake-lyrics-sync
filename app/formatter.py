def seconds_to_lrc_time(seconds: float) -> str:
    minutes = int(seconds // 60)
    remaining_seconds = seconds % 60
    return f"{minutes:02d}:{remaining_seconds:05.2f}"


def to_lrc(transcription: dict) -> str:
    lines = []

    for segment in transcription["segments"]:
        timestamp = seconds_to_lrc_time(segment["start"])
        text = segment["text"]
        lines.append(f"[{timestamp}] {text}")

    return "\n".join(lines)

def clean_repetitions(text: str) -> str:
    words = text.split()
    cleaned = []

    for w in words:
        if not cleaned or cleaned[-1] != w:
            cleaned.append(w)

    return " ".join(cleaned)