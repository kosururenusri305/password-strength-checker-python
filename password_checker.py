import re
import matplotlib.pyplot as plt

def check_password_strength(password):
    score = 0

    # Conditions
    length = len(password) >= 8
    digit = re.search(r"\d", password)
    uppercase = re.search(r"[A-Z]", password)
    special = re.search(r"[!@#$%^&*(),.?\":{}|<>]", password)

    # Scoring
    if length:
        score += 1
    if digit:
        score += 1
    if uppercase:
        score += 1
    if special:
        score += 1

    return score, length, digit, uppercase, special


def visualize(score):
    labels = ["Length", "Number", "Uppercase", "Special Char"]
    values = [1 if score >= i else 0 for i in range(1, 5)]

    plt.bar(labels, values)
    plt.title("Password Strength Visualization")
    plt.xlabel("Criteria")
    plt.ylabel("Met (1) / Not Met (0)")
    plt.show()


# Main Program
password = input("Enter your password: ")

score, length, digit, uppercase, special = check_password_strength(password)

# Output checks
print("\n🔍 Password Analysis:")
print("✔ Minimum Length (8):", "Yes" if length else "No")
print("✔ Contains Number:", "Yes" if digit else "No")
print("✔ Contains Uppercase:", "Yes" if uppercase else "No")
print("✔ Contains Special Character:", "Yes" if special else "No")

# Final Result
if score == 4:
    print("\n💪 Strong Password")
elif score >= 2:
    print("\n⚠️ Medium Password")
else:
    print("\n❌ Weak Password")

# Visualization
visualize(score)