# 🔐 Password Strength Checker (Python)

A **simple Python-based Password Strength Checker** that evaluates password security and securely hashes the password using **bcrypt**. This project is beginner-friendly and runs as a **single Python file**.

---

## 📌 What This Project Does

* Checks password strength
* Validates:

  * Minimum length (8 characters)
  * Uppercase letters
  * Lowercase letters
  * Numbers
  * Special characters
* Gives suggestions to improve weak passwords
* Hashes the password securely using **bcrypt**

---

## 🛠️ Technologies Used

* Python 3
* Regular Expressions (`re`)
* bcrypt

---

## 📄 File Used

```
password_checker.py
```

*(Single-file project)*

---

## ▶️ How to Run

### 1️⃣ Install bcrypt (one-time)

```bash
py -m pip install bcrypt
```

### 2️⃣ Run the program

```bash
py password_checker.py
```

### 3️⃣ Enter password when prompted

```
Enter password: Hello@123
```

---

## 🧪 Sample Output

```
✅ Strong Password
🔐 Hashed Password: $2b$12$...
```

---

## 🔐 Security Note

* Passwords are **not stored in plain text**
* bcrypt uses **salting** and **one-way hashing**

---

## ⚠️ Disclaimer

This project is for **educational purposes only** and demonstrates basic password security concepts.

---

## 📜 License

MIT License

---

⭐ Beginner-friendly project to learn password security fundamentals.
