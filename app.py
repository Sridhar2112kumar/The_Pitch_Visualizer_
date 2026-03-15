import os
from flask import Flask, render_template, request
from text_segmenter import segment_text
from prompt_engine import enhance_prompt
from image_generator import generate_image

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/generate", methods=["POST"])
def generate():

    text = request.form["story"]
    scenes = segment_text(text)

    storyboard = []

    for i, scene in enumerate(scenes):
        prompt = enhance_prompt(scene)
        image_path = generate_image(prompt, i)

        storyboard.append({
            "scene": scene,
            "image": image_path
        })

    return render_template("storyboard.html", storyboard=storyboard)


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)