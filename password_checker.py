import re
import getpass

def check_password_strength(password):
    score = 0
    suggestions = []

    if len(password) >= 8:
        score += 1
    else:
        suggestions.append("Use at least 8 characters")

    if re.search(r"[A-Z]", password):
        score += 1
    else:
        suggestions.append("Add at least one uppercase letter")

    if re.search(r"[a-z]", password):
        score += 1
    else:
        suggestions.append("Add at least one lowercase letter")

    if re.search(r"[0-9]", password):
        score += 1
    else:
        suggestions.append("Include at least one digit")

    if re.search(r"[@$!%*?&]", password):
        score += 1
    else:
        suggestions.append("Include at least one special character")

    if score <= 2:
        strength = "Weak ❌"
    elif score <= 4:
        strength = "Medium ⚠️"
    else:
        strength = "Strong ✅"

    return strength, suggestions


password = getpass.getpass("Enter your password: ")
strength, suggestions = check_password_strength(password)

print("\nPassword Strength:", strength)

if suggestions:
    print("\nSuggestions to improve:")
    for s in suggestions:
        print("-", s) 