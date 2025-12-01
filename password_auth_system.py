import hashlib
import os
import json
import re
from pathlib import Path

USERS_FILE = "users.json"

# -----------------------------------------------------------------
# Load / Save users in JSON file
# -----------------------------------------------------------------

def load_users():
    if not Path(USERS_FILE).exists():
        return {}
    with open(USERS_FILE, "r") as f:
        return json.load(f)

def save_users(users):
    with open(USERS_FILE, "w") as f:
        json.dump(users, f, indent=4)

# -----------------------------------------------------------------
# Generate SALT
# -----------------------------------------------------------------

def generate_salt(length=16):
    salt = os.urandom(length).hex()
    print(f"[+] Generated Salt: {salt}")
    return salt

# -----------------------------------------------------------------
# Hash Password using SHA-256
# -----------------------------------------------------------------

def hash_password(password, salt):
    salted = (salt + password).encode()
    hashed = hashlib.sha256(salted).hexdigest()

    print(f"[+] SHA-256 Hash: {hashed}")
    return hashed

# -----------------------------------------------------------------
# Password Verification
# -----------------------------------------------------------------

def verify_password(stored_hash, password, salt):
    print("\n--- Verifying Password ---")
    test_hash = hash_password(password, salt)
    is_match = (test_hash == stored_hash)
    print(f"[+] Password Match: {is_match}\n")
    return is_match

# -----------------------------------------------------------------
# Password Strength Check
# -----------------------------------------------------------------

def password_strength(password):
    print("\n--- Password Strength Check ---")
    score = 0

    if len(password) >= 8: score += 1
    if re.search(r"[A-Z]", password): score += 1
    if re.search(r"[a-z]", password): score += 1
    if re.search(r"[0-9]", password): score += 1
    if re.search(r"[@#$%^&+=!]", password): score += 1

    print(f"[+] Strength Score: {score}/5")

    if score <= 2:
        print("[!] Strength: WEAK")
    elif score == 3:
        print("[!] Strength: MEDIUM")
    else:
        print("[!] Strength: STRONG")

# -----------------------------------------------------------------
# Weak Hash Collision Demo (MD5)
# -----------------------------------------------------------------

def collision_demo():
    print("\n--- Weak Hash Collision Demo (MD5) ---")
    s1 = "aa"
    s2 = "bA"

    h1 = hashlib.md5(s1.encode()).hexdigest()
    h2 = hashlib.md5(s2.encode()).hexdigest()

    print(f"MD5('{s1}') = {h1}")
    print(f"MD5('{s2}') = {h2}")

    if h1 == h2:
        print("[!] Collision detected — MD5 is weak!")
    else:
        print("[+] No collision (but MD5 is still insecure).")

# -----------------------------------------------------------------
# Email Validation
# -----------------------------------------------------------------

def valid_email(email):
    pattern = r"^[\w\.-]+@[\w\.-]+\.\w+$"
    return re.match(pattern, email)

# -----------------------------------------------------------------
# REGISTER SYSTEM
# -----------------------------------------------------------------

def register():
    print("\n========== REGISTER ==========")
    users = load_users()

    email = input("Enter email: ").strip()

    if not valid_email(email):
        print("[!] Invalid Email Format")
        return

    if email in users:
        print("[!] User already exists!")
        return

    password = input("Enter password: ")
    password_strength(password)

    salt = generate_salt()
    hashed = hash_password(password, salt)

    users[email] = {
        "salt": salt,
        "hash": hashed
    }

    save_users(users)

    print("\n[+] User Registered Successfully!")
    print(f"[+] Stored Record: {email} : {salt}:{hashed}")

# -----------------------------------------------------------------
# LOGIN SYSTEM
# -----------------------------------------------------------------

def login():
    print("\n========== LOGIN ==========")
    users = load_users()

    email = input("Enter email: ").strip()

    if email not in users:
        print("[!] User does NOT exist!")
        return

    password = input("Enter password: ")

    user_record = users[email]
    salt = user_record["salt"]
    stored_hash = user_record["hash"]

    if verify_password(stored_hash, password, salt):
        print("[+] Login Successful!")
    else:
        print("[!] Incorrect Password!")

# -----------------------------------------------------------------
# MAIN MENU
# -----------------------------------------------------------------

def main():
    print("\n=========== PASSWORD AUTHENTICATION SYSTEM ===========")

    while True:
        print("\n1. Register")
        print("2. Login")
        print("3. Collision Demo")
        print("4. Exit")

        choice = input("\nEnter option: ")

        if choice == "1":
            register()
        elif choice == "2":
            login()
        elif choice == "3":
            collision_demo()
        elif choice == "4":
            print("Exiting...")
            break
        else:
            print("Invalid choice!")

if __name__ == "__main__":
    main()
