"""Entry for make.fun competition u-makoyo-del-the-one-sentence-debugging-rule-b76110ed.

Writes one text to /output/entry.txt (gate: 200 chars).
"""
import os

LINE = 'If a bug only happens on Tuesdays, it is not a bug, it is a scheduled job you forgot: grep the cron before you blame the code.'


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
