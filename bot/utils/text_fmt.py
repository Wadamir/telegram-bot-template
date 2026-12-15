# Text formatting and parsing, HTML escaping and long message truncation

import html


def escape_html(text: str) -> str:
    return html.escape(text, quote=False)


def truncate_text(text: str, max_length: int = 4000, suffix: str = "...") -> str:
    if len(text) <= max_length:
        return text
    return text[: max_length - len(suffix)] + suffix
