import pyttsx3

def speak_and_save(text: str, params: dict, output_path: str = "output.wav") -> None:
    """Synthesizes speech with given params and saves to a WAV file."""
    engine = pyttsx3.init()

    engine.setProperty("rate", params["rate"])

    # pyttsx3 doesn't expose pitch directly on all drivers;
    # on SAPI5 (Windows) we can adjust via voice properties.
    # This is a best-effort attempt — pitch may be a no-op on some platforms.
    voices = engine.getProperty("voices")
    if voices:
        engine.setProperty("voice", voices[0].id)

    engine.save_to_file(text, output_path)
    engine.runAndWait()
    print(f"Audio saved to {output_path}")
