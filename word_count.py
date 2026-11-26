"""
Day 1 - Word Frequency Counter
Reads a text file and prints the most common words.

Usage:
    python word_count.py                 # reads sample.txt, shows top 10
    python word_count.py myfile.txt      # reads myfile.txt, shows top 10
    python word_count.py myfile.txt 20   # reads myfile.txt, shows top 20
"""

import string
import sys
from collections import Counter

# Common filler words to ignore (like "the", "and"), so results are meaningful
STOP_WORDS = {
    "the", "a", "an", "and", "or", "but", "is", "are", "was", "were", "to",
    "of", "in", "on", "at", "for", "with", "it", "this", "that", "as", "by",
    "be", "i", "you", "he", "she", "we", "they", "my", "your", "from",
}


def read_file(path: str) -> str:
    """Return the full text of a file, or exit with a friendly message."""
    try:
        with open(path, encoding="utf-8") as f:
            return f.read()
    except FileNotFoundError:
        print(f"Error: could not find '{path}'. Check the file name and folder.")
        sys.exit(1)


def clean_words(text: str) -> list[str]:
    """Lowercase the text, remove punctuation, and split it into words."""
    text = text.lower()
    # str.maketrans builds a table that deletes every punctuation character
    text = text.translate(str.maketrans("", "", string.punctuation))
    return text.split()


def count_words(words: list[str]) -> dict[str, int]:
    """Count words the manual way, with a dictionary (good for learning)."""
    counts: dict[str, int] = {}
    for word in words:
        counts[word] = counts.get(word, 0) + 1
    return counts


def main() -> None:
    # Read optional command-line arguments: file name and how many to show
    path = sys.argv[1] if len(sys.argv) > 1 else "sample.txt"
    top_n = int(sys.argv[2]) if len(sys.argv) > 2 else 10

    text = read_file(path)
    words = clean_words(text)

    if not words:
        print("The file has no words to count.")
        return

    # Version 1: manual dictionary counting
    counts = count_words(words)

    # Version 2: the same thing with Python's built-in Counter (one line)
    counter = Counter(words)
    assert counts == dict(counter)  # both methods give identical results

    # Ignore stop words when ranking
    meaningful = Counter({w: c for w, c in counter.items() if w not in STOP_WORDS})

    print(f"File:          {path}")
    print(f"Total words:   {len(words)}")
    print(f"Unique words:  {len(counter)}")
    print(f"\nTop {top_n} words (ignoring common filler words):")
    print("-" * 30)
    for rank, (word, count) in enumerate(meaningful.most_common(top_n), start=1):
        print(f"{rank:>2}. {word:<15} {count}")


# This runs main() only when you execute the file directly
if __name__ == "__main__":
    main()
