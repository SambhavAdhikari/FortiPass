"""
strength.py

Analyzes password strength.

Author: Sambhav
Project: FortiPass
"""

import re

from app.services.entropy import calculate_entropy


def analyze_password(password: str) -> dict:
    """
    Analyze password strength and return detailed results.
    """

    score = 0
    suggestions = []
    warnings = []

    # --------------------------
    # Length
    # --------------------------
    length = len(password)

    if length >= 12:
        score += 30
    elif length >= 8:
        score += 20
    else:
        warnings.append("Password is too short.")
        suggestions.append("Use at least 12 characters.")

    # --------------------------
    # Uppercase
    # --------------------------
    has_upper = bool(re.search(r"[A-Z]", password))
    if has_upper:
        score += 10
    else:
        suggestions.append("Add uppercase letters.")

    # --------------------------
    # Lowercase
    # --------------------------
    has_lower = bool(re.search(r"[a-z]", password))
    if has_lower:
        score += 10
    else:
        suggestions.append("Add lowercase letters.")

    # --------------------------
    # Numbers
    # --------------------------
    has_number = bool(re.search(r"\d", password))
    if has_number:
        score += 10
    else:
        suggestions.append("Add numbers.")

    # --------------------------
    # Symbols
    # --------------------------
    has_symbol = bool(re.search(r"[!@#$%^&*()_+\-=\[\]{};':\"\\|,.<>/?]", password))

    if has_symbol:
        score += 15
    else:
        suggestions.append("Add special characters.")

    # --------------------------
    # Repeated Characters
    # --------------------------
    if re.search(r"(.)\1{2,}", password):
        score -= 10
        warnings.append("Repeated characters detected.")

    # --------------------------
    # Sequential Numbers
    # --------------------------
    sequences = [
        "123456",
        "abcdef",
        "qwerty",
        "password"
    ]

    for seq in sequences:
        if seq in password.lower():
            score -= 15
            warnings.append(f"Contains common sequence: {seq}")
            suggestions.append("Avoid common words or keyboard patterns.")
            break

    # --------------------------
    # Entropy
    # --------------------------
    entropy = calculate_entropy(password)

    if entropy >= 60:
        score += 25
    elif entropy >= 45:
        score += 15
    elif entropy >= 30:
        score += 10

    # --------------------------
    # Clamp Score
    # --------------------------
    score = max(0, min(score, 100))

    # --------------------------
    # Strength Rating
    # --------------------------
    if score >= 85:
        strength = "Very Strong"
    elif score >= 70:
        strength = "Strong"
    elif score >= 50:
        strength = "Medium"
    elif score >= 30:
        strength = "Weak"
    else:
        strength = "Very Weak"

    return {
        "password_length": length,
        "entropy": entropy,
        "score": score,
        "strength": strength,
        "has_uppercase": has_upper,
        "has_lowercase": has_lower,
        "has_numbers": has_number,
        "has_symbols": has_symbol,
        "warnings": warnings,
        "suggestions": suggestions,
    }


if __name__ == "__main__":

    password = input("Enter Password: ")

    result = analyze_password(password)

    print("\n========== FORTIPASS REPORT ==========")

    print(f"Length      : {result['password_length']}")
    print(f"Entropy     : {result['entropy']} bits")
    print(f"Score        : {result['score']}/100")
    print(f"Strength    : {result['strength']}")

    print("\nCharacter Types")
    print("----------------------")
    print(f"Uppercase : {result['has_uppercase']}")
    print(f"Lowercase : {result['has_lowercase']}")
    print(f"Numbers   : {result['has_numbers']}")
    print(f"Symbols   : {result['has_symbols']}")

    if result["warnings"]:
        print("\nWarnings")
        print("----------------------")
        for warning in result["warnings"]:
            print(f"• {warning}")

    if result["suggestions"]:
        print("\nSuggestions")
        print("----------------------")
        for suggestion in result["suggestions"]:
            print(f"• {suggestion}")

    print("\n======================================")