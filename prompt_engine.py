from config import IMAGE_STYLE

def enhance_prompt(sentence):

    prompt = f"""
Create a highly detailed visual scene based on the following narrative:

Scene: {sentence}

Environment details, cinematic composition, expressive characters,
storytelling illustration.

Style: {IMAGE_STYLE}
"""

    return prompt.strip()