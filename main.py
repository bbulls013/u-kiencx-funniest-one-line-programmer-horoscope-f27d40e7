"""Write one programmer horoscope line to /output/entry.txt."""

import os

LINE = "Virgo, this week you'll call the ticket 'almost done' in Monday's standup — by Friday you'll be ready to premiere the sequel."

def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
