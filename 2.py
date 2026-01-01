#!/usr/bin/env python3
"""Concatenate multiple sentences into a single paragraph.

Usage:
  - Provide sentences as command-line arguments:
      python 2.py "first sentence" "second sentence"
  - Or run without args and enter sentences line by line (blank line to finish):
      python 2.py
"""

import sys
import argparse
import re


def normalize_sentence(s: str) -> str:
    s = s.strip()
    if not s:
        return ""
    # Collapse internal whitespace
    s = re.sub(r"\s+", " ", s)
    # Ensure sentence ends with ., ?, or !
    if not re.search(r"[.!?]$", s):
        s = s + "."
    return s


def concatenate_sentences(sentences):
    """Return a single paragraph string from an iterable of sentence strings."""
    cleaned = [normalize_sentence(s) for s in sentences if s and s.strip()]
    if not cleaned:
        return ""
    # Capitalize first character of the first sentence
    first = cleaned[0]
    cleaned[0] = first[0].upper() + first[1:] if first else first
    return " ".join(cleaned)


def main():
    parser = argparse.ArgumentParser(description="Concatenate multiple sentences into one paragraph.")
    parser.add_argument('sentences', nargs='*', help='Sentences to concatenate.')
    args = parser.parse_args()

    sentences = list(args.sentences)
    if not sentences:
        # Read interactive lines from stdin until a blank line
        print("Enter sentences one per line (blank line to finish):")
        for line in sys.stdin:
            line = line.rstrip('\n')
            if line == "":
                break
            sentences.append(line)

    result = concatenate_sentences(sentences)
    if result:
        print(result)
    else:
        print("No sentences provided.")


if __name__ == '__main__':
    main()
