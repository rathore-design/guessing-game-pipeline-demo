import random
from dataclasses import dataclass
from enum import Enum
from typing import Callable


MIN_NUMBER = 1
MAX_NUMBER = 100
MAX_GUESSES = 10


class Hint(Enum):
    HIGHER = "higher"
    LOWER = "lower"
    CORRECT = "correct"


@dataclass(frozen=True)
class GuessResult:
    hint: Hint
    attempts_used: int
    won: bool
    lost: bool


def generate_secret(
    minimum: int = MIN_NUMBER,
    maximum: int = MAX_NUMBER,
    random_number: Callable[[int, int], int] = random.randint,
) -> int:
    return random_number(minimum, maximum)


def evaluate_guess(secret: int, guess: int, attempts_used: int) -> GuessResult:
    next_attempt = attempts_used + 1

    if guess == secret:
        return GuessResult(Hint.CORRECT, next_attempt, True, False)
    if guess < secret:
        hint = Hint.HIGHER
    else:
        hint = Hint.LOWER

    return GuessResult(
        hint,
        next_attempt,
        False,
        next_attempt >= MAX_GUESSES,
    )
