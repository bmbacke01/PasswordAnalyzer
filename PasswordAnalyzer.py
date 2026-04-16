import re

def analyze_password(password):
    score = 0
    feedback = []

    # Common weak passwords/patterns
    common_passwords = [
        "password", "123456", "qwerty", "abc123", "letmein",
        "welcome", "admin", "password123", "iloveyou"
    ]

    # Length check
    if len(password) >= 12:
        score += 3
    elif len(password) >= 8:
        score += 2
    elif len(password) >= 6:
        score += 1
        feedback.append("Make it longer. Aim for at least 8-12 characters.")
    else:
        feedback.append("Password is too short.")

    # Uppercase
    if re.search(r"[A-Z]", password):
        score += 1
    else:
        feedback.append("Add at least one uppercase letter.")

    # Lowercase
    if re.search(r"[a-z]", password):
        score += 1
    else:
        feedback.append("Add at least one lowercase letter.")

    # Numbers
    if re.search(r"\d", password):
        score += 1
    else:
        feedback.append("Add at least one number.")

    # Special characters
    if re.search(r"[!@#$%^&*(),.?\":{}|<>_\-+=/\\[\]~`]", password):
        score += 2
    else:
        feedback.append("Add at least one special character.")

    # Common password check
    if password.lower() in common_passwords:
        score -= 4
        feedback.append("This password is extremely common and unsafe.")

    # Repeated characters check
    if re.search(r"(.)\1\1", password):
        score -= 2
        feedback.append("Avoid repeating the same character 3 or more times in a row.")

    # Sequential patterns
    sequential_patterns = ["123", "abc", "qwerty", "987", "zyx"]
    for pattern in sequential_patterns:
        if pattern in password.lower():
            score -= 2
            feedback.append(f"Avoid predictable sequence: '{pattern}'")
            break

    # Strength rating
    if score >= 8:
        strength = "Strong"
    elif score >= 5:
        strength = "Moderate"
    else:
        strength = "Weak"

    return score, strength, feedback


def main():
    print("=== Password Analyzer ===")
    password = input("Enter a password to analyze: ")

    score, strength, feedback = analyze_password(password)

    print("\n--- Results ---")
    print(f"Password Strength: {strength}")
    print(f"Score: {score}")

    if feedback:
        print("\nSuggestions:")
        for item in feedback:
            print(f"- {item}")
    else:
        print("\nGreat job. Your password meets strong security checks.")

if __name__ == "__main__":
    main()