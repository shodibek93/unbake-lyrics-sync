import requests
import os
import uuid


def download_audio(url: str, save_dir: str = "data") -> str:
    os.makedirs(save_dir, exist_ok=True)

    file_name = f"{uuid.uuid4()}.m4a"
    file_path = os.path.join(save_dir, file_name)

    response = requests.get(url, stream=True)

    with open(file_path, "wb") as f:
        for chunk in response.iter_content(chunk_size=8192):
            f.write(chunk)

    return file_path