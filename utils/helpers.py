import re

def clean_text(text: str) -> str:
    """Clean tweet text by removing links, special characters, and lowercasing."""
    text = re.sub(r"http\S+", "", text)  # remove links
    text = re.sub(r"[^A-Za-z0-9 ]+", "", text)  # remove special chars
    return text.lower().strip()
