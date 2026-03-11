import glob
import json
import os


def find_transcripts(directory: str) -> list[str]:
    """Return all .txt files in the given directory."""
    return sorted(glob.glob(os.path.join(directory, "*.txt")))


def load_transcript(path: str) -> str:
    """Read and return the contents of a transcript file."""
    with open(path, "r", encoding="utf-8") as f:
        return f.read()


def save_json(data: dict, path: str) -> None:
    """Write data as formatted JSON to path, creating directories as needed."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)


def strip_code_fences(text: str) -> str:
    """Remove markdown code fences (```json ... ```) if present."""
    text = text.strip()
    if text.startswith("```"):
        lines = text.splitlines()
        # Drop the opening fence line and the closing fence line
        inner = lines[1:] if len(lines) > 1 else lines
        if inner and inner[-1].strip() == "```":
            inner = inner[:-1]
        return "\n".join(inner).strip()
    return text
