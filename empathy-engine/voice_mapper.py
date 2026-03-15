def map_voice_params(emotion: str) -> dict:
    """Maps an emotion label to pyttsx3 voice parameters."""
    params = {
        "happy":      {"rate": 200, "pitch": 150},
        "frustrated": {"rate": 120, "pitch": 80},
        "neutral":    {"rate": 160, "pitch": 100},
    }
    return params.get(emotion, params["neutral"])
