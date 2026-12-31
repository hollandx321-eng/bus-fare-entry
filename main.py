"""Bus entry: one-sentence excuse, written to /output/entry.txt."""
import os

SENTENCE = "At 7:42 you waved me down holding coffee for the driver behind me, so I left you to your date and kept my forty passengers rolling: second."

def main():
    assert 1 <= len(SENTENCE) <= 280
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)

if __name__ == "__main__":
    main()
