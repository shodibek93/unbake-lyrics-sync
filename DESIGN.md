# Lyrics Sync API Design

## Goal

Build an API that receives a presigned S3 URL to a vocal audio file and returns lyrics synchronized with timestamps.

Input audio:
- vocals extracted by Demucs v4
- m4a, 256 kbps
- may contain lead and backing vocals

Output:
- synchronized lyrics
- preferably word-level timestamps
- format close to LRCLIB/LRC

## API

POST /sync-lyrics

Request:

```json
{
  "audio_url": "https://s3-presigned-url...",
  "language": "ru"
}

Response:

{
  "language": "ru",
  "duration": 238.14,
  "lines": [
    {
      "start": 60.0,
      "end": 63.42,
      "text": "example lyrics line",
      "words": [
        {
          "word": "example",
          "start": 60.0,
          "end": 60.4,
          "confidence": 0.91
        }
      ]
    }
  ]
}


Current prototype

Pipeline:

1.Download audio from URL
2.Convert to WAV 16 kHz mono with FFmpeg
3.Transcribe with faster-whisper
4.Extract word timestamps
5.Filter low-confidence words
6.Format result as JSON and LRC
7.Evaluate result with WER/CER

Tested configurations
| Config | Model | Beam size | Device | WER |  CER | Notes                      |
| ------ | ----- | --------: | ------ | --: | ---: | -------------------------- |
| 1      | tiny  |         1 | CPU    | 250 | 1090 | Too many hallucinations    |
| 2      | small |         1 | CPU    | 113 |  587 | Best tested result         |
| 3      | small |         5 | CPU    | 119 |  609 | Slightly worse than beam 1 |


Conclusion from prototype

Pure ASR is not accurate enough for music vocals.

The best tested config was:

faster-whisper small, CPU int8, beam_size=1

But WER/CER are still too high. This means the production solution should not rely only on Whisper transcription.


Proposed production architecture

Best approach:

iOS app uses ShazamKit to identify the song when possible.
Backend receives:
vocal audio URL
optional song metadata from client
Backend finds candidate lyrics from lyric databases.
Backend uses ASR only as a helper, not as the only source of truth.
Backend aligns known lyrics to audio using forced alignment.
If song is custom cover or unknown, fallback to ASR-only mode.
Why this approach is better

For known songs:

better text accuracy
fewer hallucinations
cheaper than large ASR-only models
faster correction and alignment

For custom covers:

ASR fallback still works
confidence scores help detect unreliable output

Why this approach is better

For known songs:

better text accuracy
fewer hallucinations
cheaper than large ASR-only models
faster correction and alignment

For custom covers:

ASR fallback still works
confidence scores help detect unreliable output

Alternatives considered
1. Whisper-only ASR

Pros:

simple
works for unknown/custom songs
no dependency on external lyric database

Cons:

weak on music
hallucinations
poor accuracy on noisy Demucs vocals
high WER/CER in prototype


Cost estimate

For the first stage, 100 requests/day:

Recommended server:

CPU VPS
4–8 vCPU
16 GB RAM
around $40–80/month

Expected cost:

under $0.05 per 3-minute track
CPU inference is slower, but acceptable for small audience

For scaling to 10,000 requests/day:

queue-based architecture
GPU workers
batch processing
caching for known songs