from app.services.strength import analyze_password


def test_weak_password():
    result = analyze_password("123")

    assert result["strength"] in ["Very Weak", "Weak"]


def test_strong_password():
    result = analyze_password("P@ssword123456")

    assert result["score"] >= 70


def test_has_symbols():
    result = analyze_password("Hello@123")

    assert result["has_symbols"] is True