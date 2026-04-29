from app.audio_convert import convert_to_wav
from app.transcriber import transcribe_audio
from app.evaluator import evaluate_text, collect_predicted_text
from app.formatter import clean_repetitions


input_file = "data/test.mp3"

wav_file = convert_to_wav(input_file)
transcription = transcribe_audio(wav_file)

predicted_text = collect_predicted_text(transcription)

with open("data/reference.txt", "r", encoding="utf-8") as file:
    reference_text = file.read()

result = evaluate_text(reference_text, predicted_text)

print("Predicted text:")
print(predicted_text)

print("\nEvaluation:")
print(result)