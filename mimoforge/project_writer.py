from __future__ import annotations
from pathlib import Path

class UnsafePathError(ValueError):
    pass

def safe_join(base: str | Path, relative_path: str) -> Path:
    base_path = Path(base).resolve()
    target = (base_path / relative_path).resolve()
    if not str(target).startswith(str(base_path)):
        raise UnsafePathError(f"Unsafe path outside output directory: {relative_path}")
    return target

def write_files(base: str | Path, files: dict[str, str]) -> list[Path]:
    written: list[Path] = []
    for rel_path, content in files.items():
        path = safe_join(base, rel_path)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")
        written.append(path)
    return written

def render_tree(base: str | Path) -> str:
    base_path = Path(base)
    lines: list[str] = []
    for path in sorted(base_path.rglob("*")):
        if path.is_dir():
            continue
        rel = path.relative_to(base_path)
        lines.append(str(rel).replace("\\", "/"))
    return "\n".join(lines)
