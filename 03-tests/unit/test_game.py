from app.game import (
    MAX_GUESSES,
    MAX_NUMBER,
    MIN_NUMBER,
    Hint,
    evaluate_guess,
    generate_secret,
)


def test_generate_secret_uses_inclusive_requested_bounds():
    values = []
    for minimum, maximum in [(1, 100), (1, 1), (100, 100)]:
        secret = generate_secret(
            minimum,
            maximum,
            random_number=lambda low, high: values.append((low, high)) or low,
        )
        assert secret == minimum

    assert values == [(1, 100), (1, 1), (100, 100)]


def test_correct_guess():
    result = evaluate_guess(secret=50, guess=50, attempts_used=2)

    assert result.hint == Hint.CORRECT
    assert result.attempts_used == 3
    assert result.won is True
    assert result.lost is False


def test_guess_too_low_returns_higher_hint():
    result = evaluate_guess(secret=50, guess=49, attempts_used=0)

    assert result.hint == Hint.HIGHER
    assert result.attempts_used == 1


def test_guess_too_high_returns_lower_hint():
    result = evaluate_guess(secret=50, guess=51, attempts_used=0)

    assert result.hint == Hint.LOWER
    assert result.attempts_used == 1


def test_winning_before_attempt_limit():
    result = evaluate_guess(secret=50, guess=50, attempts_used=8)

    assert result.won is True
    assert result.attempts_used == 9
    assert result.lost is False


def test_losing_after_ten_incorrect_guesses():
    result = evaluate_guess(secret=50, guess=49, attempts_used=9)

    assert result.hint == Hint.HIGHER
    assert result.attempts_used == 10
    assert result.lost is True


def test_attempt_limit_is_ten():
    assert MAX_GUESSES == 10


def test_boundary_values_are_supported():
    assert MIN_NUMBER == 1
    assert MAX_NUMBER == 100

    low_secret = generate_secret(1, 1, random_number=lambda low, high: low)
    high_secret = generate_secret(
        100,
        100,
        random_number=lambda low, high: high,
    )

    assert evaluate_guess(low_secret, 1, 0).won is True
    assert evaluate_guess(high_secret, 100, 0).won is True
