from faster_whisper import WhisperModel
from app.formatter import clean_repetitions


# Load model once (important for performance)
model = WhisperModel("small", device="cpu", compute_type="int8")


def transcribe_audio(audio_path: str):
    segments, info = model.transcribe(
        audio_path,
        word_timestamps=True,
        vad_filter=False,
        beam_size=1
    )

    results = []

    for segment in segments:
        words = []

        if segment.words:
            for w in segment.words:
                if w.probability and w.probability > 0.5:
                    words.append({
                        "word": w.word.strip(),
                        "start": float(w.start),
                        "end": float(w.end),
                        "confidence": float(w.probability),
                    })

        results.append({
            "start": float(segment.start),
            "end": float(segment.end),
            "text": clean_repetitions(" ".join(word["word"] for word in words)),
            "words": words,
        })

    return {
        "language": info.language,
        "duration": info.duration,
        "segments": results,
    }