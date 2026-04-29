# Unbake Lyrics Sync Prototype## Run API```bashpython -m uvicorn app.main:app --reload
Open:
http://127.0.0.1:8000/docs
Run local transcription test
python test_transcribe.py
Run evaluation
python test_evaluate.py
Notes
Prototype uses faster-whisper, FFmpeg, WER/CER evaluation, and LRC formatting.
After that we’ll make the final Telegram message to send with the project.


## What this project demonstrates

- Audio processing (FFmpeg)
- ASR pipeline (faster-whisper)
- Word-level timestamps
- Confidence filtering
- Evaluation with WER/CER
- API design with FastAPI