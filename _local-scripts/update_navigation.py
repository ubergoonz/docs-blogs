#!/usr/bin/env python3
"""Add missing Tech Docs Markdown pages to Zensical navigation."""

import os
import stat
import sys
import tempfile
import tomllib
import unicodedata
from pathlib import Path

import tomlkit
from tomlkit.exceptions import TOMLKitError
from tomlkit.items import Array, InlineTable


ROOT = Path(__file__).resolve().parent.parent


def title(name: str) -> str:
    return name.replace("-", " ").replace("_", " ").title()


def normalise(name: str) -> str:
    return "".join(c for c in unicodedata.normalize("NFKC", name).casefold() if c.isalnum())


def entries(section: Array):
    for entry in section:
        if isinstance(entry, str):
            yield None, entry, None
        elif isinstance(entry, InlineTable) and len(entry) == 1:
            label, value = next(iter(entry.items()))
            if not isinstance(value, (str, Array)):
                raise ValueError(f"Unsupported navigation entry: {label}")
            yield label, value, entry
        else:
            raise ValueError("Tech Docs navigation entries must be strings or single-key inline tables")


def paths(section: Array) -> set[str]:
    result = set()
    for _, value, _ in entries(section):
        if isinstance(value, str):
            result.add(value)
        else:
            result.update(paths(value))
    return result


def find_group(section: Array, directory: str) -> tuple[str | None, str | Array, InlineTable | None] | None:
    index = f"{directory}/index.md"
    by_path = []
    by_label = []
    for label, value, table in entries(section):
        if isinstance(value, str):
            matches_path = value == index
        else:
            matches_path = any(isinstance(child, str) and child == index for _, child, _ in entries(value))
        if matches_path:
            by_path.append((label, value, table))
        elif label is not None and normalise(label) == normalise(directory.rsplit("/", 1)[-1]):
            by_label.append((label, value, table))
    matches = by_path or by_label
    if len(matches) > 1:
        raise ValueError(f"Ambiguous navigation group for {directory}")
    return matches[0] if matches else None


def child_group(section: Array, directory: str) -> Array:
    match = find_group(section, directory)
    if match is None:
        table = tomlkit.inline_table()
        group = tomlkit.array()
        table[title(directory.rsplit("/", 1)[-1])] = group
        section.append(table)
        return group

    label, value, table = match
    if isinstance(value, Array):
        return value

    group = tomlkit.array()
    if table is None:
        group.append(value)
        index = section.index(value)
        replacement = tomlkit.inline_table()
        replacement[title(directory.rsplit("/", 1)[-1])] = group
        section[index] = replacement
    else:
        assert label is not None
        existing_entry = tomlkit.inline_table()
        existing_entry[label] = value
        group.append(existing_entry)
        table[label] = group
    return group


def update_navigation(config_path: Path, docs_path: Path) -> int:
    source = config_path.read_text(encoding="utf-8")
    config = tomlkit.parse(source)
    nav = config["project"]["nav"]
    if not isinstance(nav, Array):
        raise ValueError("project.nav must be an array")
    tech_sections = [item["Tech Docs"] for item in nav if isinstance(item, InlineTable) and "Tech Docs" in item]
    if len(tech_sections) != 1 or not isinstance(tech_sections[0], Array):
        raise ValueError("project.nav must contain exactly one Tech Docs section with an array")
    section = tech_sections[0]
    tech_docs = docs_path / "tech-docs"
    if not tech_docs.is_dir():
        raise ValueError(f"Tech Docs directory does not exist: {tech_docs}")

    existing = paths(section)
    files = [path.relative_to(docs_path).as_posix() for path in tech_docs.rglob("*.md") if path.is_file()]
    files.sort(key=lambda path: (path.rsplit("/", 1)[0], not path.endswith("/index.md"), path))
    missing = [path for path in files if path not in existing]
    for path in missing:
        parts = path.split("/")
        current = section
        for end in range(2, len(parts)):
            current = child_group(current, "/".join(parts[:end]))
        if parts[-1] == "index.md":
            current.append(path)
        else:
            entry = tomlkit.inline_table()
            entry[title(Path(parts[-1]).stem)] = path
            current.append(entry)

    if missing:
        updated = tomlkit.dumps(config)
        tomllib.loads(updated)
        mode = stat.S_IMODE(config_path.stat().st_mode)
        fd, name = tempfile.mkstemp(prefix=f".{config_path.name}.", dir=config_path.parent)
        temporary = Path(name)
        try:
            with os.fdopen(fd, "w", encoding="utf-8") as file:
                file.write(updated)
            temporary.chmod(mode)
            temporary.replace(config_path)
        finally:
            temporary.unlink(missing_ok=True)
    return len(missing)


def main() -> int:
    if len(sys.argv) != 1:
        print(f"Usage: {sys.argv[0]}", file=sys.stderr)
        return 2
    try:
        count = update_navigation(ROOT / "zensical.toml", ROOT / "docs")
    except (OSError, KeyError, TOMLKitError, tomllib.TOMLDecodeError, ValueError) as error:
        print(f"Navigation update failed: {error}", file=sys.stderr)
        return 1
    print(f"Added {count} Tech Docs page(s) to navigation.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
