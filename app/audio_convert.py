import os
import subprocess


def convert_to_wav(input_path: str, output_dir: str = "data") -> str:
    os.makedirs(output_dir, exist_ok=True)

    base_name = os.path.splitext(os.path.basename(input_path))[0]
    output_path = os.path.join(output_dir, f"{base_name}.wav")

    command = [
        "C:\\ffmpeg\\bin\\ffmpeg.exe",
        "-y",
        "-i", input_path,
        "-ac", "1",
        "-ar", "16000",
        output_path,
    ]

    subprocess.run(command, check=True)

    return output_path