from __future__ import annotations

import re
from functools import lru_cache
from pathlib import Path

from PIL import Image

try:
    import pytesseract
except Exception:
    pytesseract = None

try:
    from transformers import pipeline
except Exception:
    pipeline = None


@lru_cache(maxsize=1)
def _captioner():
    """
    Lazy-load a pretrained image captioning pipeline.
    First run may download the model from Hugging Face.
    """
    if pipeline is None:
        return None
    try:
        return pipeline(
            "image-to-text",
            model="nlpconnect/vit-gpt2-image-captioning",
        )
    except Exception:
        return None


def _heuristic_caption(image: Image.Image) -> str:
    w, h = image.size
    aspect = w / h if h else 1
    if aspect > 1.3:
        shape = "a wide image"
    elif aspect < 0.77:
        shape = "a tall image"
    else:
        shape = "a square or near-square image"

    rgb = image.convert("RGB")
    small = rgb.resize((1, 1))
    r, g, b = small.getpixel((0, 0))

    dominant = "bright" if (r + g + b) / 3 > 160 else "dark"
    if r > g and r > b:
        tone = "reddish"
    elif g > r and g > b:
        tone = "greenish"
    elif b > r and b > g:
        tone = "bluish"
    else:
        tone = "neutral"

    return f"This appears to be {shape} with a {dominant}, {tone} color tone."


def generate_caption(image: Image.Image) -> str:
    model = _captioner()
    if model is not None:
        try:
            result = model(image)
            if isinstance(result, list) and result:
                text = result[0].get("generated_text", "").strip()
                if text:
                    return text[0].upper() + text[1:] if len(text) > 1 else text
        except Exception:
            pass
    return _heuristic_caption(image)


def extract_text_from_image(image: Image.Image) -> str:
    if pytesseract is None:
        return ""
    try:
        raw = pytesseract.image_to_string(image)
        cleaned = re.sub(r"\n{3,}", "\n\n", raw).strip()
        return cleaned
    except Exception:
        return ""
