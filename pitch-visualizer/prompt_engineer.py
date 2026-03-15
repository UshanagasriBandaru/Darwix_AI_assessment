def build_prompt(sentence: str) -> str:
    """Wraps a sentence into a descriptive image generation prompt."""
    return (
        f"A vivid, cinematic illustration of: {sentence.strip()} "
        "High detail, dramatic lighting, concept art style."
    )
