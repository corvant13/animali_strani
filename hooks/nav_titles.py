"""Usa i titoli degli indici nel menu e nasconde i gruppi animali senza schede."""
import os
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


def _source_path(page, config):
    return os.path.relpath(page.file.abs_src_path, config.docs_dir).replace(os.sep, "/")


def _is_taxonomy_index(page, config):
    path = _source_path(page, config)
    return (path.startswith("animali/") and path.endswith("/index.md")) or path == "animali/index.md"


def _nav_order(item):
    title = getattr(item, "title", "") or ""
    match = re.match(r"^([A-Z])(\d*)\.", title)
    if match:
        return 0, match.group(1), int(match.group(2) or 0), title.casefold()
    return 1, "", 0, title.casefold()


def _has_animal_page(items, config):
    for item in items:
        if getattr(item, "is_page", False):
            path = _source_path(item, config)
            if path.startswith("animali/") and item.file.name != "index":
                return True
        if getattr(item, "children", None) and _has_animal_page(item.children, config):
            return True
    return False


def _walk(items, config):
    for item in list(items):
        if getattr(item, "children", None):
            index_page = None
            for child in item.children:
                if getattr(child, "is_page", False) and child.file.name == "index":
                    index_page = child
                    break
            if index_page:
                title = _h1(index_page.file.abs_src_path)
                if title:
                    item.title = title

            _walk(item.children, config)
            if index_page and _is_taxonomy_index(index_page, config):
                if not _has_animal_page(item.children, config):
                    items.remove(item)
                    continue
                item.children.sort(key=_nav_order)


def on_nav(nav, config, files):
    _walk(nav.items, config)
    return nav
