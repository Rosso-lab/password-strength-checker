
import string
import getpass

def check_password_strength(password):
    score = 0
    feedback = []

    # Check password length
    if len(password) >= 12:
        score += 1
    else:
        feedback.append(
            "Use at least 12 characters."
        )

    # Check for uppercase letters
    if any(char.isupper() for char in password):
        score += 1
    else:
        feedback.append(
            "Add an uppercase letter."
        )

    # Check for lowercase letters
    if any(char.islower() for char in password):
        score += 1
    else:
        feedback.append(
            "Add a lowercase letter."
        )

    # Check for numbers
    if any(char.isdigit() for char in password):
        score += 1
    else:
        feedback.append(
            "Add a number."
        )

    # Check for special characters
    if any(char in string.punctuation for char in password):
        score += 1
    else:
        feedback.append(
            "Add a special character."
        )

    # Determine password rating
    if score <= 2:
        strength = "WEAK"
    elif score <= 4:
        strength = "MODERATE"
    else:
        strength = "STRONG"

    return strength, feedback


def main():
    print("=" * 45)
    print("     CYBERSECURITY PASSWORD CHECKER")
    print("=" * 45)

    print("\nWelcome to Rosso's Security Tool!")

    password = getpass.getpass(
        "\nEnter a sample password to check: "
    )

    strength, feedback = check_password_strength(
        password
    )

    print("\nPassword Strength:", strength)

    if feedback:
        print("\nRecommendations:")

        for tip in feedback:
            print("-", tip)

    else:
        print("\nAll five checks passed!")

    print("\nThank you for using this tool.")


if __name__ == "__main__":
    main()

