import os
import requests

HF_API_URL = "https://api-inference.huggingface.co/models/stabilityai/stable-diffusion-2"
HF_TOKEN = os.environ.get("HF_TOKEN", "")

def generate_image(prompt: str, save_path: str) -> str:
    """
    Calls the HuggingFace Inference API to generate an image from a prompt.
    Saves the result to save_path and returns the path.
    """
    headers = {"Authorization": f"Bearer {HF_TOKEN}"}
    response = requests.post(HF_API_URL, headers=headers, json={"inputs": prompt}, timeout=60)

    if response.status_code != 200:
        raise RuntimeError(f"HuggingFace API error {response.status_code}: {response.text}")

    os.makedirs(os.path.dirname(save_path), exist_ok=True)
    with open(save_path, "wb") as f:
        f.write(response.content)

    return save_path
