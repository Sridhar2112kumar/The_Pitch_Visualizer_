import os
from openai import OpenAI
from config import OPENAI_API_KEY

client = OpenAI(api_key=OPENAI_API_KEY)

def generate_image(prompt, index):

    result = client.images.generate(
        model="gpt-image-1",
        prompt=prompt,
        size="1024x1024"
    )

    image_base64 = result.data[0].b64_json

    import base64
    image_bytes = base64.b64decode(image_base64)

    os.makedirs("static/generated_images", exist_ok=True)

    filename = f"static/generated_images/scene_{index}.png"

    with open(filename, "wb") as f:
        f.write(image_bytes)

    return filename