"""A beginner-friendly password strength checker.

This program checks a password locally. It does not save or send the password.
"""


def check_password(password):
    """Return a simple score and feedback for the given password."""
    checks = {
        "At least 8 characters": len(password) >= 8,
        "Contains an uppercase letter": any(char.isupper() for char in password),
        "Contains a lowercase letter": any(char.islower() for char in password),
        "Contains a number": any(char.isdigit() for char in password),
        "Contains a special character": any(not char.isalnum() for char in password),
    }

    score = sum(checks.values())

    if score <= 2:
        strength = "Weak"
    elif score <= 4:
        strength = "Moderate"
    else:
        strength = "Strong"

    return checks, strength


def main():
    print("===== PASSWORD STRENGTH CHECKER =====")
    print("Your password is checked locally and is not saved.\n")

    password = input("Enter a password to check: ")

    if not password:
        print("Please enter a password.")
        return

    checks, strength = check_password(password)

    print("\n--- Check results ---")
    for description, passed in checks.items():
        result = "Pass" if passed else "Needs improvement"
        print(f"{description}: {result}")

    print(f"\nOverall strength: {strength}")
    print("Tip: Use a long, unique password. Never share your real password.")


if __name__ == "__main__":
    main()
