"""Bus entry: one-sentence excuse, written to /output/entry.txt."""
import os

SENTENCE = "For $1.75 you made me wait six minutes for your coffee, rang my bell nine times, and still expected another wait at your stop, so I chose my forty passengers and drove past: schedule."

def main():
    assert 1 <= len(SENTENCE) <= 280
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)

if __name__ == "__main__":
    main()
