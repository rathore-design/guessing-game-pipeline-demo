from io import StringIO

from app.cli import run_game


def test_complete_winning_game():
    output = StringIO()

    result = run_game(
        output=output,
        secret_generator=lambda: 42,
        guesses=["50", "40", "42"],
    )

    assert result is True
    text = output.getvalue()
    assert "Guess the number between 1 and 100." in text
    assert "Lower." in text
    assert "Higher." in text
    assert "Correct! You guessed the number in 3 guesses." in text


def test_complete_losing_game():
    output = StringIO()

    result = run_game(
        output=output,
        secret_generator=lambda: 50,
        guesses=["1"] * 10,
    )

    assert result is False
    text = output.getvalue()
    assert text.count("Higher.") == 10
    assert "You lose. The secret number was 50." in text


def test_invalid_input_followed_by_valid_input():
    output = StringIO()

    result = run_game(
        output=output,
        secret_generator=lambda: 100,
        guesses=["not-a-number", "101", "100"],
    )

    assert result is True
    text = output.getvalue()
    assert "Please enter a whole number." in text
    assert "Please enter a number between 1 and 100." in text
    assert "Correct! You guessed the number in 1 guess." in text


def test_eof_ends_game_without_crashing():
    output = StringIO()

    def input_that_reaches_eof(prompt):
        raise EOFError

    result = run_game(
        input_func=input_that_reaches_eof,
        output=output,
        secret_generator=lambda: 50,
    )

    assert result is False
    assert "Game ended before a guess was entered." in output.getvalue()
