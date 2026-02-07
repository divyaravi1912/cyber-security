import re
import hashlib

def hash_password(password):
    hashed = hashlib.sha256(password.encode()).hexdigest()
    print(f"🔐 SHA-256 Hash: {hashed}")

def check_password_strength(password):
    score = 0
    feedback = []

    if len(password) >= 8:
        score += 1
    else:
        feedback.append("Password should be at least 8 characters.")

    if re.search(r"[A-Z]", password):
        score += 1
    else:
        feedback.append("Include at least one uppercase letter.")

    if re.search(r"[a-z]", password):
        score += 1
    else:
        feedback.append("Include at least one lowercase letter.")

    if re.search(r"[0-9]", password):
        score += 1
    else:
        feedback.append("Include at least one number.")

    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        score += 1
    else:
        feedback.append("Include at least one special character.")

    return score, feedback

if __name__ == "__main__":
    password = input("Enter a password to check: ")
    score, feedback = check_password_strength(password)
    hash_password(password)

    if score == 5:
        print("✅ Strong password!")
    elif score >= 3:
        print("⚠️ Moderate password. Consider improving it.")
    else:
        print("❌ Weak password.")

    for f in feedback:
        print("👉", f)


