"""The generated README blocks in the four translations.

src/assets/locales.json maps every English phrase to its translations, {} stands for a value.
A phrase that is no longer in the English blocks stops the build, so the pages can not drift."""
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LANGS = ("tr", "es", "zh", "ru")
# English "," and "." inside a number
MARKS = {"tr": ".,", "es": ".,", "zh": ",.", "ru": "\u00a0,"}

with open(os.path.join(ROOT, "assets", "locales.json"), encoding="utf-8") as f:
    PHRASES = json.load(f)


def translate(blocks, lang):
    text = "\0".join(blocks.values())
    marks = str.maketrans(",.", MARKS[lang])
    text = re.sub(r"\d{1,3}(?:,\d{3})+|\d+\.\d+", lambda m: m[0].translate(marks), text)
    for en in sorted(PHRASES, key=len, reverse=True):
        pat = re.escape(en).replace(r"\{\}", "(.+?)")
        text, n = re.subn(pat, lambda m: PHRASES[en][lang].format(*m.groups()), text)
        if not n:
            raise SystemExit(f"src/assets/locales.json: not in the README blocks any more: {en}")
    if lang == "tr":
        text = re.sub(r"(\d[\d.,]*)%", r"%\1", text)
    return dict(zip(blocks, text.replace("](src/", "](../../src/").split("\0")))
