import pytest

from app.cli import parse_guess
from app.game import MAX_GUESSES


@pytest.mark.parametrize("raw_guess", ["", "abc", "12.5", "1e2"])
def test_invalid_non_numeric_input(raw_guess):
    with pytest.raises(ValueError, match="whole number"):
        parse_guess(raw_guess)


@pytest.mark.parametrize("raw_guess", ["0", "-1", "101", "1000"])
def test_out_of_range_input(raw_guess):
    with pytest.raises(ValueError, match="between 1 and 100"):
        parse_guess(raw_guess)


@pytest.mark.parametrize("raw_guess", ["1", "50", "100"])
def test_boundary_and_valid_guesses(raw_guess):
    assert parse_guess(raw_guess) == int(raw_guess)


def test_invalid_guesses_do_not_consume_attempts():
    from io import StringIO

    from app.cli import run_game

    output = StringIO()
    result = run_game(
        output=output,
        secret_generator=lambda: 50,
        guesses=["abc", "0", "50"],
    )

    assert result is True
    text = output.getvalue()
    assert "Please enter a whole number." in text
    assert "Please enter a number between 1 and 100." in text
    assert "Correct! You guessed the number in 1 guess." in text


def test_attempt_limit_constant():
    assert MAX_GUESSES == 10
