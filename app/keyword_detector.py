import re
import unicodedata


def normalize(value: str) -> str:
    # Remove combining marks (so caffè/caffe and café/cafe compare equally).
    value = unicodedata.normalize("NFKD", value).casefold()
    return "".join(ch for ch in value if not unicodedata.combining(ch))


def compile_keywords(keywords):
    compiled = []
    for item in keywords:
        word = normalize(str(item).strip())
        if not word:
            continue
        if any(ord(ch) > 127 for ch in word):
            compiled.append((word, None))
        else:
            compiled.append(
                (
                    word,
                    re.compile(
                        r"(?<![\w])" + re.escape(word) + r"(?![\w])", re.UNICODE
                    ),
                )
            )
    return compiled


def matches(text: str, compiled_keywords) -> bool:
    text = normalize(text or "")
    for word, pattern in compiled_keywords:
        if pattern is None:
            if word in text:
                return True
        elif pattern.search(text):
            return True
    return False
