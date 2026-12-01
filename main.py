"""Write and validate a single game pitch without a trailing newline.
The tutorial boss earns promotion by losing, making defeat the playable hook.
"""

import hashlib
import os
import tempfile
from pathlib import Path

LINE = "Tutorial Boss: teach heroes to fight, lose on purpose, get promoted."
CHAR_LIMIT = 140


def _resolve_output_dir() -> Path:
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        path = Path(env_dir)
        path.mkdir(parents=True, exist_ok=True)
        return path
    try:
        out = Path("out")
        out.mkdir(parents=True, exist_ok=True)
        return out
    except OSError:
        return Path(tempfile.mkdtemp(prefix="makefun-pitch-game-a0014c57-"))


def validate(path: Path) -> None:
    data = path.read_bytes()
    text = data.decode("utf-8")
    if text != LINE:
        raise ValueError("entry.txt content does not match LINE")
    if not 1 <= len(text) <= CHAR_LIMIT:
        raise ValueError("line must be 1-140 chars")
    if "\n" in text or "\r" in text:
        raise ValueError("line must be a single line")
    if text.endswith("\n"):
        raise ValueError("no trailing newline")
    if text != text.strip():
        raise ValueError("no leading/trailing whitespace")


def main() -> None:
    out_dir = _resolve_output_dir()
    entry = out_dir / "entry.txt"
    entry.write_bytes(LINE.encode("utf-8"))
    validate(entry)
    print(hashlib.sha256(LINE.encode("utf-8")).hexdigest())


if __name__ == "__main__":
    main()
