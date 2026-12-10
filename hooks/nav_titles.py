"""Usa il titolo (prima riga '# ...') di ogni index.md come nome della sezione nel menu.

Così le cartelle possono avere prefissi numerici per l'ordine (01-invertebrati)
senza che compaiano nel menu.
"""
import re


def _h1(path):
    try:
        with open(path, encoding="utf-8") as f:
            text = f.read()
    except OSError:
        return None
    text = re.sub(r"\A---\n.*?\n---\n", "", text, flags=re.S)
    m = re.search(r"^#\s+(.+?)\s*$", text, re.M)
    return m.group(1) if m else None


def _walk(items):
    for item in items:
        if getattr(item, "children", None):
            for child in item.children:
                if getattr(child, "is_page", False) and child.file.name == "index":
                    title = _h1(child.file.abs_src_path)
                    if title:
                        item.title = title
                    break
            _walk(item.children)


def on_nav(nav, config, files):
    _walk(nav.items)
    return nav
