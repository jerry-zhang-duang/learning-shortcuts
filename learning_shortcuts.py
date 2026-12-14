#!/usr/bin/env python3
"""A tiny spaced-repetition flashcard study helper."""

import argparse
import json
import random
from pathlib import Path

DATA_FILE = Path.home() / ".learning-shortcuts.json"


def load_cards() -> list[dict[str, str]]:
    if not DATA_FILE.exists():
        return []
    with DATA_FILE.open("r", encoding="utf-8") as file:
        return json.load(file)


def save_cards(cards: list[dict[str, str]]) -> None:
    with DATA_FILE.open("w", encoding="utf-8") as file:
        json.dump(cards, file, ensure_ascii=False, indent=2)


def add_card(question: str, answer: str) -> None:
    cards = load_cards()
    cards.append({"question": question, "answer": answer})
    save_cards(cards)
    print("Card added.")


def review_cards() -> None:
    cards = load_cards()
    if not cards:
        print("No cards yet. Add one with: python learning_shortcuts.py add <question> <answer>")
        return

    random.shuffle(cards)
    for index, card in enumerate(cards, start=1):
        print(f"\n{index}. {card['question']}")
        input("Press Enter to show the answer...")
        print(f"Answer: {card['answer']}")
        input("Press Enter for the next card...")


def main() -> None:
    parser = argparse.ArgumentParser(description="A simple flashcard learning shortcut")
    subparsers = parser.add_subparsers(dest="command", required=True)

    add_parser = subparsers.add_parser("add", help="Add a flashcard")
    add_parser.add_argument("question")
    add_parser.add_argument("answer")

    subparsers.add_parser("review", help="Review all flashcards")

    args = parser.parse_args()
    if args.command == "add":
        add_card(args.question, args.answer)
    else:
        review_cards()


if __name__ == "__main__":
    main()
