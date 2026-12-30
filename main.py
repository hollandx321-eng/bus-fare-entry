"""Bus entry: one-sentence excuse, written to /output/entry.txt."""
import os

SENTENCE = "For $1.75 you rode me two stops, rang my bell nine times, and demanded I wait while you bought coffee, so I left you chasing me past Rudi's wedding: fare."

def main():
    assert 1 <= len(SENTENCE) <= 280
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)

if __name__ == "__main__":
    main()
