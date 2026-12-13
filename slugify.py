import re
import unicodedata


def slugify(text: str) -> str:
    """Turn a post title into a URL slug: 'Hello, World!' -> 'hello-world'."""
    text = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode()
    text = text.lower()
    return re.sub(r"[^a-z0-9]", "-", text)
