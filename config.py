import os
from dotenv import load_dotenv

load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
IMAGE_STYLE = "digital art, cinematic lighting, professional storyboard illustration"