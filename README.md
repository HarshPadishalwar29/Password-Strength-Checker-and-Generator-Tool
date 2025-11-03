# 🔐 Password Strength Checker & Generator

A powerful Python-based tool that analyzes password security, detects weak patterns, flags common passwords, and generates secure, customizable passwords. Designed for cybersecurity learners, ethical security practice, and anyone wanting to strengthen personal password hygiene.

---

## ✅ Features

| Feature                           | Description                                        |
| --------------------------------- | -------------------------------------------------- |
| 🧠 **Password Strength Analysis** | Detects weak passwords with detailed feedback      |
| 🚫 **Common Password Detection**  | Flags passwords used frequently by attackers       |
| 🔑 **Secure Password Generator**  | Generates strong random passwords (8–50 chars)     |
| ⚙️ **Custom Options**             | Enable/disable numbers and special characters      |
| 📊 **Security Scoring**           | Rates passwords: Weak → Very Strong                |
| 📜 **History Tracking**           | Stores generated passwords with timestamps         |
| 🛡️ **Security Reminders**        | Encourages best practices (2FA, password managers) |
| 💻 **CLI Menu Interface**         | Easy navigation and clean UX                       |

---

## 🧠 How It Works

The tool performs:

* Length and character complexity checks
* Dictionary/common password validation
* Sequence & repeated-character detection
* Strength scoring system
* Secure random password generation
* Session history logging

---

## 🛠 Tech Stack

| Component         | Purpose                       |
| ----------------- | ----------------------------- |
| Python 3          | Core logic                    |
| `re`              | Regex-based pattern checks    |
| `random / string` | Secure password generation    |
| `datetime`        | Timestamping password history |

---

## 📦 Requirements

* **Python 3.8+**
* Works on **Windows, macOS, Linux**
* No external packages required (fully standard library)

---

### 📟 Menu Preview

```
==================================================
                 MAIN MENU
==================================================
1. Check password strength
2. Generate strong password
3. View password history
4. Exit
==================================================
```

---

### 📊 Example Output

#### 🔎 Strength Checking

```
Password: ************
Strength: Strong 👍

Recommendations:
✅ Contains uppercase letters
✅ Contains lowercase letters
✅ Contains numbers
⚠️ Add special characters (!@#$% etc.)
✅ Good length (12+ characters)
```

#### 🔐 Generated Password

```
🎉 Your Generated Password:
   T!pPz9aVq#rK
   Strength: Very Strong 💪
```

---

## 🏆 Highlights

✅ Accurate password security scoring

✅ Real-time improvement suggestions

✅ Custom-strength password generation

✅ Stores password history securely (local)

✅ Fully offline — privacy-focused

---

## ⚠️ Security Note

This tool is for:

✅ Personal security improvement

✅ Cybersecurity learning

✅ Ethical & educational use


❌ Do **NOT** use to test others' passwords without consent
Unauthorised access testing is illegal.

---
