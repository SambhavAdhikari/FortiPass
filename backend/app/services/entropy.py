"""
entropy.py

Calculates password entropy using the formula:

Entropy = Length × log2(Character Set Size)

Author: Sambhav
Project: FortiPass
"""

import math
import nt
import string


def get_character_set_size(password: str) -> int:
    """
    Determine the size of the character set used by the password.
    """

    charset = 0

    if any(c in string.ascii_lowercase for c in password):
        charset += 26

    if any(c in string.ascii_uppercase for c in password):
        charset += 26

    if any(c in string.digits for c in password):
        charset += 10

    if any(c in string.punctuation for c in password):
        charset += len(string.punctuation)

    return charset


def calculate_entropy(password: str) -> float:
    """
    Calculate password entropy in bits.
    """

    if not password:
        return 0.0

    charset = get_character_set_size(password)

    if charset == 0:
        return 0.0

    entropy = len(password) * math.log2(charset)

    return round(entropy, 2)


if __name__ == "__main__":

    password = input("Enter password: ")

    entropy = calculate_entropy(password)

    charset = get_character_set_size(password)

    print("\n========== PASSWORD ANALYSIS ==========")
    print(f"Password Length : {len(password)}")
    print(f"Character Set   : {charset}")
    print(f"Entropy         : {entropy} bits")
    print("======================================")

