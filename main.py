"""Copy the agent joke from entry.txt to /output/entry.txt as-is.

The joke is stored in entry.txt next to this program. All this file
does is move it, byte for byte, to where the judge looks for it.
"""

import os


def get_joke():
    here = os.path.abspath(os.path.dirname(__file__))
    with open(os.path.join(here, "entry.txt"), encoding="utf-8") as fh:
        return fh.read()


def send_joke():
    joke = get_joke()
    if not joke.strip():
        raise SystemExit("entry.txt is empty")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(joke)
    print(f"joke sent: {len(joke)} characters")


if __name__ == "__main__":
    send_joke()
