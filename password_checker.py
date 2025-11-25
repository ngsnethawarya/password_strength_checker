import re

def check_password_strength(password: str) -> str:
    """
    Evaluate password strength based on common criteria.
    Returns: Weak, Medium, or Strong.
    """
    score = 0

    # Length check
    if len(password) >= 8:
        score += 1
    if len(password) >= 12:
        score += 1

    # Character variety
    if re.search(r"[A-Z]", password):
        score += 1
    if re.search(r"[a-z]", password):
        score += 1
    if re.search(r"\d", password):
        score += 1
    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        score += 1

    # Common dictionary words
    common_words = ["password", "welcome", "admin", "qwerty", "letmein"]
    if any(word in password.lower() for word in common_words):
        score -= 2

    # Final rating
    if score <= 2:
        return "Weak"
    elif 3 <= score <= 4:
        return "Medium"
    else:
        return "Strong"


if __name__ == "__main__":
    pwd = input("Enter a password to check: ")
    print(f"Password Strength: {check_password_strength(pwd)}")
