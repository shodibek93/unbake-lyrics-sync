from fastapi import FastAPI
from app.schemas import SyncLyricsRequest, SyncLyricsResponse, LyricLine, WordTimestamp
from app.downloader import download_audio
from app.audio_convert import convert_to_wav
from app.transcriber import transcribe_audio
from app.formatter import to_lrc

app = FastAPI(
    title="Unbake Lyrics Sync API",
    description="API for recognizing vocal audio and returning synchronized lyrics.",
    version="0.2.0",
)


@app.get("/")
def root():
    return {"message": "Unbake Lyrics Sync API is running"}


@app.post("/sync-lyrics", response_model=SyncLyricsResponse)
def sync_lyrics(request: SyncLyricsRequest):
    audio_path = download_audio(request.audio_url)
    wav_path = convert_to_wav(audio_path)
    transcription = transcribe_audio(wav_path)

    lines = []

    for segment in transcription["segments"]:
        words = [
            WordTimestamp(
                word=word["word"],
                start=word["start"],
                end=word["end"],
                confidence=word["confidence"],
            )
            for word in segment["words"]
        ]

        lines.append(
            LyricLine(
                start=segment["start"],
                end=segment["end"],
                text=segment["text"],
                words=words,
            )
        )

    return SyncLyricsResponse(
        language=transcription["language"],
        duration=transcription["duration"],
        lines=lines,
    )

@app.get("/test-local")
def test_local():
    input_path = "data/test.mp3"

    wav_path = convert_to_wav(input_path)
    transcription = transcribe_audio(wav_path)

    return {
        "raw": transcription,
        "lrc": to_lrc(transcription),
    }