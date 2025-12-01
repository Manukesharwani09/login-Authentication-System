# app.py
import streamlit as st
from backend import (
    register_user,
    login_user,
    password_strength,
    collision_demo,
    list_users,
)

st.markdown(
    "<h1 style='text-align:center; font-size:40px;'>Login Authentication System</h1>",
    unsafe_allow_html=True,
)

# ------------------------------------------------------------
# INITIALIZE SESSION FLAGS
# ------------------------------------------------------------
if "reset_register" not in st.session_state:
    st.session_state.reset_register = False

if "reset_login" not in st.session_state:
    st.session_state.reset_login = False


menu = ["Register", "Login", "Password Strength", "Hash Collision Demo", "Admin Panel", "About"]
choice = st.sidebar.selectbox("Menu", menu)


# ------------------------------------------------------------
# Helper: Strength Badge
# ------------------------------------------------------------
def show_strength(label, score):
    colors = {"WEAK": "#e74c3c", "MEDIUM": "#f39c12", "STRONG": "#27ae60"}
    st.markdown(
        f"""
        <div style="padding:10px;border-radius:6px;background:{colors[label]};
                    color:white;text-align:center;font-size:18px;">
            Strength: <b>{label}</b> ({score}/5)
        </div>
        """,
        unsafe_allow_html=True,
    )


# ------------------------------------------------------------
# REGISTER PAGE
# ------------------------------------------------------------
if choice == "Register":
    st.subheader("📝 Register (SHA-256 + Salt Demo)")

    # Clear fields BEFORE rendering widgets
    if st.session_state.reset_register:
        st.session_state["reg_email"] = ""
        st.session_state["reg_pw"] = ""
        st.session_state.reset_register = False

    email = st.text_input("Email", key="reg_email")
    pw = st.text_input("Password", type="password", key="reg_pw")

    if pw:
        label, color, score, tips = password_strength(pw)
        show_strength(label, score)
        st.write("### Suggestions:")
        for t in tips:
            st.write(f"- {t}")

    if st.button("Register"):
        # Set flag → next rerun clears fields
        st.session_state.reset_register = True

        if not email or not pw:
            st.error("Please enter both fields.")
        else:
            ok, msg, details = register_user(email, pw)

            if ok:
                st.success(msg)
                st.warning("Below details are shown for INS demonstration ONLY.")
                with st.expander("🔓 Show Salt + Hash"):
                    st.code(
f"""
Salt (hex): {details['salt']}
Hashed Password (SHA-256): {details['hash']}
"""
                    )
            else:
                st.error(msg)


# ------------------------------------------------------------
# LOGIN PAGE
# ------------------------------------------------------------
elif choice == "Login":
    st.subheader("🔑 Login")

    # Clear BEFORE widgets render
    if st.session_state.reset_login:
        st.session_state["login_email"] = ""
        st.session_state["login_pw"] = ""
        st.session_state.reset_login = False

    email = st.text_input("Email", key="login_email")
    pw = st.text_input("Password", type="password", key="login_pw")

    if st.button("Login"):
        st.session_state.reset_login = True

        if not email or not pw:
            st.error("Please enter both fields.")
        else:
            ok, msg = login_user(email, pw)
            (st.success if ok else st.error)(msg)


# ------------------------------------------------------------
# PASSWORD STRENGTH
# ------------------------------------------------------------
elif choice == "Password Strength":
    st.subheader("🔍 Password Strength Analyzer")

    pw = st.text_input("Enter password", type="password", key="strength_pw")

    if pw:
        label, color, score, tips = password_strength(pw)
        show_strength(label, score)

        st.write("### Tips:")
        for t in tips:
            st.write(f"- {t}")


# ------------------------------------------------------------
# HASH COLLISION DEMO
# ------------------------------------------------------------
elif choice == "Hash Collision Demo":
    st.subheader("⚠️ Hash Collision Demo (MD5)")

    if st.button("Run Demo"):
        st.info("Check terminal output for MD5 collision details.")
        collision_demo()


# ------------------------------------------------------------
# ADMIN PANEL
# ------------------------------------------------------------
elif choice == "Admin Panel":
    st.subheader("🛡️ Admin Panel")

    reveal = st.checkbox("Reveal full salts & hashes (unsafe)")

    users = list_users(mask=not reveal)

    if not users:
        st.info("No users to show.")
    else:
        st.json(users)


# ------------------------------------------------------------
# ABOUT PAGE
# ------------------------------------------------------------
elif choice == "About":
    st.markdown(
        """
        <style>
        .about-container {
            background: linear-gradient(135deg, #1e1e2f, #2d2d44);
            padding: 25px;
            border-radius: 12px;
            color: #f0f0f5;
            font-size: 17px;
            line-height: 1.65;
            box-shadow: 0 4px 12px rgba(0,0,0,0.4);
        }
        .section-title {
            color: #58d68d;
            font-size: 26px;
            margin-top: 15px;
            margin-bottom: 5px;
        }
        .sub-title {
            color: #85c1e9;
            font-size: 21px;
            margin-top: 20px;
        }
        .divider {
            border-bottom: 1px solid #444;
            margin: 18px 0;
        }
        .list li {
            margin-bottom: 8px;
        }
        .highlight {
            background-color: #273746;
            padding: 8px 12px;
            border-radius: 6px;
            font-family: monospace;
            color: #f5b041;
        }
        </style>

        <div class="about-container">

        <h2 style="text-align:center; font-size:32px; color:#f7dc6f;">🔐 INS PROJECT – PASSWORD SECURITY SYSTEM</h2>
        <p style="text-align:center; color:#d5d8dc; font-size:18px;">
            A complete demonstration of secure password storage, hashing, salting, entropy analysis, and authentication algorithms.
        </p>

        <div class="divider"></div>

        <h3 class="section-title">🚀 Overview</h3>
        <p>
            This project demonstrates how modern systems securely store and verify user passwords using 
            <b>cryptographic hashing</b>, <b>salt generation</b>, <b>login authentication</b>, and a 
            <b>password strength analyzer</b>. It also includes a <b>Hash Collision Demo</b> to show why 
            older hash functions like MD5 are insecure.
        </p>

        <div class="divider"></div>

        <h3 class="section-title">🧠 Core Components</h3>

        <h4 class="sub-title">1️⃣ SHA-256 Secure Hashing Algorithm</h4>
        <p>
            Passwords are never stored as plain text. Instead, they are transformed using:
        </p>
        <div class="highlight">SHA-256( salt + password )</div>
        <p>
            SHA-256 is a <b>one-way cryptographic hash</b> used widely in secure systems and blockchain technology.
        </p>

        <h4 class="sub-title">2️⃣ Salt Generation (Cryptographically Secure)</h4>
        <p>Salts ensure that even if two users choose the same password, their stored hashes are <b>different</b>.</p>
        <ul class="list">
            <li>Prevents Rainbow Table Attacks</li>
            <li>Prevents Pre-computation Attacks</li>
            <li>Makes each user's hash unique</li>
        </ul>

        <h4 class="sub-title">3️⃣ Password Strength Analyzer</h4>
        <p>
            The system evaluates password strength using:
        </p>
        <ul class="list">
            <li>Length (≥ 8)</li>
            <li>Uppercase letters</li>
            <li>Lowercase letters</li>
            <li>Digits</li>
            <li>Special characters (@#$%! etc.)</li>
        </ul>
        <p>
            It rates passwords as <b>Weak</b>, <b>Medium</b>, or <b>Strong</b> and provides personalized suggestions.
        </p>

        <h4 class="sub-title">4️⃣ Login Authentication Process</h4>
        <p>During login, the system performs:</p>
        <ol>
            <li>Fetch stored salt for the user</li>
            <li>Recompute hash using entered password</li>
            <li>Compare with stored hash securely</li>
        </ol>
        <p><b>No plaintext password is ever stored or compared.</b></p>

        <h4 class="sub-title">5️⃣ MD5 Collision Demonstration</h4>
        <p>
            The project includes a demonstration showing how different inputs can generate the 
            <b>same MD5 hash</b>, proving it is <u>cryptographically broken</u> and unsafe for real systems.
        </p>

        <div class="divider"></div>

        <h3 class="section-title">🗂️ Project Architecture</h3>
        <ul class="list">
            <li><b>backend.py</b> – Handles hashing, salting, verification, strength evaluation, user storage.</li>
            <li><b>app.py</b> – Streamlit UI for registration, login, analysis, and collision demo.</li>
            <li><b>users.json</b> – Secure storage of salts + hashes (never plaintext).</li>
        </ul>

        <div class="divider"></div>

        <h3 class="section-title">🎯 Purpose & Learning Outcomes</h3>
        <p>This project teaches essential INS concepts:</p>
        <ul class="list">
            <li>Secure password storage techniques</li>
            <li>How hashing algorithms work internally</li>
            <li>Why salting is mandatory</li>
            <li>Authentication flow in real systems</li>
            <li>Weak-hash vulnerabilities (MD5 collisions)</li>
        </ul>

        <div class="divider"></div>

        <h3 class="section-title">🏆 Conclusion</h3>
        <p>
            This INS project provides a complete, interactive understanding of 
            <b>password hashing, salting, authentication, collision attacks, and strength evaluation</b>.
            It is designed to clearly demonstrate real-world security techniques suitable for academic presentation.
        </p>

        </div>
        """,
        unsafe_allow_html=True,
    )
