
# 🔐 Python Password Strength Checker

## 📌 Project Overview

A Python-based cybersecurity project that evaluates
password strength and provides recommendations
to encourage better password security practices.

This project was developed by Rosso, a BSc (Hons)
Cyber Security graduate with First Class Honours
from the University of West London.

## 🎯 Project Objectives

- Develop practical Python programming skills.
- Explore password security principles.
- Evaluate passwords against basic complexity rules.
- Provide feedback to improve weak passwords.
- Practise testing and documenting a security tool.

## 🛠️ Technologies Used

- Python 3
- Python string module
- Python getpass module
- Windows Command Prompt
- GitHub

## ⚙️ How the Program Works

The program asks the user to enter a sample password.

It checks five conditions:

1. At least 12 characters long.
2. Contains an uppercase letter.
3. Contains a lowercase letter.
4. Contains a number.
5. Contains a special character.

Each satisfied condition contributes one point.

### Password Strength Ratings

| Score | Rating |
|---|---|
| 0–2 | WEAK |
| 3–4 | MODERATE |
| 5 | STRONG |

The program provides recommendations for
conditions that have not been satisfied.

## 💻 How to Run the Program

### Requirements

Python 3 must be installed.

### Instructions

1. Download this repository from GitHub.
2. Extract the ZIP file.
3. Open the extracted project folder.
4. Open Command Prompt inside the folder.
5. Run the following command:

```bash
py password_checker.py
```

6. Enter an invented sample password.
7. Review the strength rating and recommendations.

Do not enter real account passwords into
demonstration or testing tools.

## 🧪 Testing and Results

The program was tested using sample passwords
representing different complexity levels.

### Test 1: Weak Password

Example: `hello123`

Expected result: WEAK

### Test 2: Moderate Password

Example: `Christopher1991`

Expected result: MODERATE

### Test 3: Strong Password

Example: `Blue!River82#Cloud`

Observed result: STRONG

The strong test satisfied all five complexity
conditions.

These examples are for educational testing only
and should not be used as real account passwords.

## 📸 Project Screenshot

The following screenshot demonstrates the
password checker running successfully.

![Password Strength Checker Test](Screenshot%202026-12-15%20131714.png)

## 🔒 Security Considerations

This project is an educational demonstration.

Its rating system checks basic password
complexity, but it does not guarantee security.

A more advanced password checker would consider:

- Password uniqueness
- Common or predictable passwords
- Compromised password detection
- Overall password length and unpredictability
- Better password strength estimation

## 📚 Skills Demonstrated

- Python programming
- Conditional statements
- Functions and loops
- String manipulation
- Basic security validation
- Command-line interaction
- Program testing
- GitHub documentation

## 🚀 Future Improvements

Potential improvements include:

- Detecting commonly used passwords
- Checking for predictable patterns
- Improving strength estimation
- Creating automated unit tests
- Building a graphical user interface

## 👨‍💻 Author

**Rosso**

BSc (Hons) Cyber Security — First Class Honours

University of West London

GitHub: https://github.com/Rosso-lab

## 📄 Conclusion

This project demonstrates basic password
complexity evaluation using Python.

It provided an opportunity to practise
programming, security concepts, testing,
and technical documentation.

The project forms part of my ongoing
cybersecurity learning and development.
