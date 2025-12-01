# backend.py
import hashlib
import os
import json
import re
from pathlib import Path

USERS_FILE = "users.json"

# -----------------------------------------------------------
# USER STORAGE
# -----------------------------------------------------------

def load_users():
    """Load users from JSON. Auto-handle empty file."""
    if not Path(USERS_FILE).exists():
        return {}
    try:
        with open(USERS_FILE, "r") as f:
            content = f.read().strip()
            if not content:
                return {}
            return json.loads(content)
    except:
        return {}

def save_users(users):
    with open(USERS_FILE, "w") as f:
        json.dump(users, f, indent=4)



# -----------------------------------------------------------
# SHA-256 HASHING + SALTING  (Your INS requirement)
# -----------------------------------------------------------

def generate_salt(length=16):
    """Generate a random salt in hex format."""
    salt = os.urandom(length).hex()
    print(f"[+] Generated Salt (hex): {salt}")
    return salt


def sha256_hash(data: str):
    """Return SHA-256 hash of input string."""
    hash_val = hashlib.sha256(data.encode()).hexdigest()
    print(f"[+] SHA-256({data}) = {hash_val}")
    return hash_val


def hash_with_salt(password, salt):
    """
    INS DEMO METHOD:
    Hash = SHA-256( salt + password )
    Simple, educational, and shows salting clearly.
    """
    print("\n--- HASHING PROCESS ---")
    combined = salt + password
    print(f"[+] Combining salt + password = {combined}")
    final_hash = sha256_hash(combined)
    print(f"[+] Final Hashed Password = {final_hash}\n")
    return final_hash



# -----------------------------------------------------------
# VERIFY PASSWORD
# -----------------------------------------------------------

def verify_password(stored_hash, entered_password, salt):
    print("\n--- VERIFYING PASSWORD ---")
    test_hash = hash_with_salt(entered_password, salt)
    match = stored_hash == test_hash
    print(f"[+] Do hashes match? {match}\n")
    return match



# -----------------------------------------------------------
# PASSWORD STRENGTH ANALYZER
# -----------------------------------------------------------
def password_strength(password):
    """
    Returns label, color, score, tips
    """
    rules = {
        "len>=8": len(password) >= 8,
        "upper": bool(re.search(r"[A-Z]", password)),
        "lower": bool(re.search(r"[a-z]", password)),
        "digit": bool(re.search(r"[0-9]", password)),
        "special": bool(re.search(r"[@#$%^&+=!]", password)),
    }

    score = sum(rules.values())

    if score <= 2:
        label = "WEAK"
        color = "red"
    elif score == 3:
        label = "MEDIUM"
        color = "orange"
    else:
        label = "STRONG"
        color = "green"

    tips = []
    if not rules["len>=8"]: tips.append("Use at least 8 chars.")
    if not rules["upper"]: tips.append("Add uppercase letters.")
    if not rules["lower"]: tips.append("Add lowercase letters.")
    if not rules["digit"]: tips.append("Add digits.")
    if not rules["special"]: tips.append("Add special symbols.")

    return label, color, score, tips



# -----------------------------------------------------------
# REGISTER USER (using SHA-256 + SALT)
# -----------------------------------------------------------

def register_user(email, password):
    users = load_users()

    if email in users:
        return False, "User already exists", None

    # Strength check
    label, color, score, tips = password_strength(password)

    salt = generate_salt()
    hashed = hash_with_salt(password, salt)

    users[email] = {
        "salt": salt,
        "hash": hashed
    }

    save_users(users)

    return True, "Registration successful", {"salt": salt, "hash": hashed}



# -----------------------------------------------------------
# LOGIN USER
# -----------------------------------------------------------

def login_user(email, password):
    users = load_users()

    if email not in users:
        return False, "User does not exist"

    salt = users[email]["salt"]
    stored_hash = users[email]["hash"]

    if verify_password(stored_hash, password, salt):
        return True, "Login successful"

    return False, "Incorrect password"



# -----------------------------------------------------------
# HASH COLLISION DEMO (Weak hash like MD5)
# -----------------------------------------------------------

def collision_demo():
    print("\n--- HASH COLLISION DEMO (MD5) ---")

    a = "aa"
    b = "bA"

    h1 = hashlib.md5(a.encode()).hexdigest()
    h2 = hashlib.md5(b.encode()).hexdigest()

    print(f"MD5('{a}') = {h1}")
    print(f"MD5('{b}') = {h2}")

    if h1 == h2:
        print("[!] Collision detected — MD5 is weak!\n")
    else:
        print("[+] No collision — but MD5 is still insecure.\n")



# -----------------------------------------------------------
# LIST USERS (Masked or Unmasked)
# -----------------------------------------------------------

def list_users(mask=True):
    users = load_users()

    if mask:
        masked = {}
        for email, rec in users.items():
            masked[email] = {
                "salt": rec["salt"][:4] + "..." + rec["salt"][-4:],
                "hash": rec["hash"][:8] + "..." + rec["hash"][-8:],
            }
        return masked

    return users
