from app.audio_convert import convert_to_wav
from app.transcriber import transcribe_audio


input_file = "data/test.mp3"

wav_file = convert_to_wav(input_file)
print("Converted:", wav_file)

result = transcribe_audio(wav_file)
print(result)