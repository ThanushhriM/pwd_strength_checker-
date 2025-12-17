import re
import bcrypt

def check_password_strength(password):
    score = 0
    feedback = []

    if len(password) >= 8:
        score += 1
    else:
        feedback.append("Use at least 8 characters")

    if re.search(r"[A-Z]", password):
        score += 1
    else:
        feedback.append("Add an uppercase letter")

    if re.search(r"[a-z]", password):
        score += 1
    else:
        feedback.append("Add a lowercase letter")

    if re.search(r"[0-9]", password):
        score += 1
    else:
        feedback.append("Add a number")

    if re.search(r"[^A-Za-z0-9]", password):
        score += 1
    else:
        feedback.append("Add a symbol")

    return score, feedback

password = input("Enter password: ")

score, feedback = check_password_strength(password)

if score <= 2:
    print("❌ Weak Password")
elif score <= 4:
    print("⚠️ Medium Password")
else:
    print("✅ Strong Password")

if feedback:
    print("Suggestions:")
    for f in feedback:
        print("-", f)

# Hashing (secure)
hashed = bcrypt.hashpw(password.encode(), bcrypt.gensalt())
print("Hashed Password:", hashed)