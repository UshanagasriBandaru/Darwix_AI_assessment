import os
from flask import Flask, render_template, request
from segmenter import split_sentences
from prompt_engineer import build_prompt
from image_generator import generate_image

app = Flask(__name__)
IMAGES_DIR = os.path.join("static", "images")

@app.route("/", methods=["GET", "POST"])
def index():
    slides = []

    if request.method == "POST":
        text = request.form.get("text", "").strip()
        if text:
            sentences = split_sentences(text)
            for i, sentence in enumerate(sentences):
                prompt = build_prompt(sentence)
                filename = f"slide_{i}.png"
                save_path = os.path.join(IMAGES_DIR, filename)
                try:
                    generate_image(prompt, save_path)
                    image_url = f"/static/images/{filename}"
                except RuntimeError as e:
                    image_url = None
                    print(f"[warn] {e}")

                slides.append({"caption": sentence, "image_url": image_url})

    return render_template("storyboard.html", slides=slides)

if __name__ == "__main__":
    os.makedirs(IMAGES_DIR, exist_ok=True)
    app.run(debug=True)
