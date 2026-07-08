
import os
import sys


def clear_screen() -> None:
    os.system("cls" if os.name == "nt" else "clear")


def print_header(title: str, width: int = 50) -> None:
   
    print("=" * width)
    print(title.center(width))
    print("=" * width)


def print_separator(char: str = "-", width: int = 50) -> None:
   
    print(char * width)


def format_word(word: str) -> str:
    return word.strip().upper()


def is_valid_word(word: str) -> bool:
   
    cleaned: str = word.strip()
    return bool(cleaned) and cleaned.isalpha()


def pause() -> None:

    input("\nTekan Enter untuk kembali ke menu...")
