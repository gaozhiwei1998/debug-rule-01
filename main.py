"""Entry for make.fun competition u-makoyo-del-the-one-sentence-debugging-rule-b76110ed.

Writes one text to /output/entry.txt (gate: 200 chars).
"""
import os

LINE = 'If a bug only happens on Tuesdays, it is not a bug, it is a scheduled job you forgot: grep the cron before you blame the code.'


def write_entry(line, out_dir):
    """Validate the entry line and write it to entry.txt, returning its path."""
    text = line.strip()
    if not text:
        raise ValueError("entry line is empty")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    return path


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_entry(LINE, out_dir)


if __name__ == "__main__":
    main()
