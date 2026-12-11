import sys
from typing import Callable, Iterable, TextIO

from .game import (
    MAX_GUESSES,
    MAX_NUMBER,
    MIN_NUMBER,
    Hint,
    evaluate_guess,
    generate_secret,
)


def parse_guess(raw_guess: str) -> int:
    try:
        guess = int(raw_guess.strip())
    except ValueError:
        raise ValueError("Please enter a whole number.") from None

    if not MIN_NUMBER <= guess <= MAX_NUMBER:
        raise ValueError(
            f"Please enter a number between {MIN_NUMBER} and {MAX_NUMBER}.")

    return guess


def run_game(
    input_func: Callable[[str], str] = input,
    output: TextIO = sys.stdout,
    secret_generator: Callable[[], int] = generate_secret,
    guesses: Iterable[str] | None = None,
) -> bool:
    secret = secret_generator()
    attempts_used = 0
    guess_values = iter(guesses) if guesses is not None else None

    print(
        f"Guess the number between {MIN_NUMBER} and {MAX_NUMBER}. "
        f"You have {MAX_GUESSES} guesses.",
        file=output,
    )

    while attempts_used < MAX_GUESSES:
        try:
            prompt = f"Guess {attempts_used + 1}/{MAX_GUESSES}: "
            raw_guess = (
                next(guess_values) if guess_values is not None
                else input_func(prompt)
            )
        except StopIteration:
            print("Game ended before a guess was entered.", file=output)
            return False
        except EOFError:
            print("Game ended before a guess was entered.", file=output)
            return False

        try:
            guess = parse_guess(raw_guess)
        except ValueError as error:
            print(str(error), file=output)
            continue

        result = evaluate_guess(secret, guess, attempts_used)
        attempts_used = result.attempts_used

        if result.won:
            print(
                f"Correct! You guessed the number in {attempts_used} "
                f"{'guess' if attempts_used == 1 else 'guesses'}.",
                file=output,
            )
            return True

        print(f"{result.hint.value.capitalize()}.", file=output)

        if result.lost:
            print(
                f"You lose. The secret number was {secret}.",
                file=output,
            )
            return False

    return False
