"""Prepare Arabic text for Tk widgets, which do not shape Arabic themselves."""

import arabic_reshaper
from bidi.algorithm import get_display
from tkinter import font as tkfont


def _recover_misdecoded_utf8(text):
    """Undo UTF-8 text that was mistakenly decoded as a Western code page."""
    while True:
        try:
            raw = bytearray()
            for char in text:
                try:
                    raw.extend(char.encode("latin-1"))
                except UnicodeEncodeError:
                    raw.extend(char.encode("cp1252"))
            recovered = raw.decode("utf-8")
        except (UnicodeEncodeError, UnicodeDecodeError):
            return text
        if recovered == text:
            return text
        text = recovered


def display_arabic(text):
    """Repair, join, and order Arabic for display in Tk widgets."""
    repaired = _recover_misdecoded_utf8(str(text))
    return get_display(arabic_reshaper.reshape(repaired))


def wrap_arabic(text, font, max_width):
    """Wrap logical Arabic before converting each line to Tk display order."""
    repaired = _recover_misdecoded_utf8(str(text))
    measure = tkfont.Font(font=font).measure
    lines = []
    current = ""

    for word in repaired.split():
        candidate = f"{current} {word}" if current else word
        shaped_candidate = get_display(arabic_reshaper.reshape(candidate))
        if current and measure(shaped_candidate) > max_width:
            lines.append(display_arabic(current))
            current = word
        else:
            current = candidate

    if current:
        lines.append(display_arabic(current))
    return "\n".join(lines)
