import argparse
from emotion_detector import detect_emotion
from voice_mapper import map_voice_params
from tts_engine import speak_and_save

def main():
    parser = argparse.ArgumentParser(description="Empathy Engine — emotion-aware TTS")
    parser.add_argument("text", type=str, help="Text to synthesize")
    parser.add_argument("--output", type=str, default="output.wav", help="Output WAV file path")
    args = parser.parse_args()

    emotion = detect_emotion(args.text)
    params = map_voice_params(emotion)

    print(f"Detected emotion : {emotion}")
    print(f"Voice parameters : rate={params['rate']}, pitch={params['pitch']}")

    speak_and_save(args.text, params, args.output)

if __name__ == "__main__":
    main()
