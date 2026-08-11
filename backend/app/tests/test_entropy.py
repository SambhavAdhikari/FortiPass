from app.services.entropy import calculate_entropy


def test_empty_password():
    assert calculate_entropy("") == 0.0


def test_simple_password():
    assert calculate_entropy("password") > 30


def test_strong_password():
    assert calculate_entropy("P@ssw0rd123!") > 60