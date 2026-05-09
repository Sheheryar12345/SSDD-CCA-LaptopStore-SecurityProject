# Secure Software Development Project

#  TechZone Laptop Store

A vulnerable and secure web application developed using Flask, SQLite, HTML, and CSS.

---

# Project Overview

This project was created for the Secure Software Development course.

The goal of this project is to demonstrate how common web application vulnerabilities can affect a system when secure coding practices are not followed.

The application simulates a laptop store called **TechZone**, where users can:

* Browse products
* Login into the system
* Submit customer reviews
* Access user account information

The project contains:

✅ A vulnerable version of the application
✅ A secure version of the application
✅ Automated security tests
✅ Frontend user interface
✅ Demonstration of attacks and fixes

---

# Vulnerabilities Implemented

The vulnerable version intentionally contains the following security vulnerabilities:

| Vulnerability                           | Description                                                    |
| --------------------------------------- | -------------------------------------------------------------- |
| SQL Injection                           | Allows attackers to bypass login using malicious SQL payloads  |
| Cross-Site Scripting (XSS)              | Allows attackers to inject JavaScript into the webpage         |
| Insecure Direct Object Reference (IDOR) | Allows users to access other users’ data without authorization |

---

# Project Structure

```text
SSDD-Project/
│
├── index.html
├── vulnerableapp.py
├── secureapp.py
├── test_security.py
├── shop.db
├── requirements.txt
└── README.md
```

---

# Technologies Used

| Technology | Purpose             |
| ---------- | ------------------- |
| Python     | Backend Programming |
| Flask      | Web Framework       |
| SQLite     | Database            |
| HTML/CSS   | Frontend UI         |
| PyTest     | Automated Testing   |
| MarkupSafe | XSS Prevention      |

---

# 🎨 Frontend Features

The frontend includes:

* Premium laptop store UI
* Product cards
* Hero section
* Login form
* Customer review section
* Responsive product layout
* Modern CSS styling

---

# Vulnerable Application

File:

```text
vulnerableapp.py
```

This version intentionally contains insecure coding practices.

---

# Vulnerability 1 — SQL Injection

# Description

The login system directly inserts user input into the SQL query.

This allows attackers to manipulate the query and bypass authentication.

---

## Vulnerable Code

```python
query = f"SELECT * FROM users WHERE username='{username}' AND password='{password}'"
```

---

# Attack Payload

```text
Username: admin' --
Password: anything
```

---

## Result

The attacker logs in without knowing the actual password.

---

##  Why This Happens

Because user input is directly concatenated into the SQL query.

---

# Vulnerability 2 — Cross-Site Scripting (XSS)

#  Description

The review system stores and displays user input without sanitization.

This allows attackers to inject malicious JavaScript code.

---

# Vulnerable Code

```python
output += f"<p>{r[0]}</p>"
```

---

# Attack Payload

```html
<script>alert('XSS')</script>
```

---


# Result

A popup alert appears in the browser.

---

#  Why This Happens

Because the application renders raw user input directly into HTML.

---

#  Vulnerability 3 — IDOR

# Description

The application allows users to access account information by changing the ID in the URL.

---

#  Vulnerable Code

```python
data = c.execute(f"SELECT username, password FROM users WHERE rowid={user_id}").fetchone()
```

---

# Attack Example

```text
/user?id=1
/user?id=2
```

---

# Result

Users can view other users’ sensitive data.

---

# Why This Happens

Because no authorization or access control checks are implemented.

---

# Secure Application

File:

```text
secureapp.py
```

This version fixes all vulnerabilities using secure coding practices.

---

# SQL Injection Fix

# Solution

Parameterized queries were implemented.

---

# Secure Code

```python
user = c.execute(
    "SELECT id, username FROM users WHERE username=? AND password=?",
    (username, password)
).fetchone()
```

---

# Result

Malicious SQL payloads no longer bypass authentication.

---

# XSS Fix

# Solution

Output escaping was implemented using MarkupSafe.

---

# Secure Code

```python
from markupsafe import escape
```

```python
output += f"<p>{escape(r[0])}</p>"
```

---

# Result

Scripts are displayed as plain text instead of executing.

---

# IDOR Fix

# Solution

Authorization checks were added using Flask sessions.

---

# Secure Code

```python
if str(session['user_id']) != user_id:
    return "Access Denied"
```

---

# Result

Users can only access their own account information.

---

# Automated Security Testing

File:

```text
test_security.py
```

The project includes automated tests using PyTest.

These tests:

* FAIL on the vulnerable application
* PASS on the secure application

This proves that vulnerabilities existed and were later fixed successfully.

---

# How To Install And Run The Project

# Step 1 — Install Python

Download and install Python:

[https://www.python.org/downloads/](https://www.python.org/downloads/)

Make sure Python is added to PATH during installation.

---

# Step 2 — Install Required Libraries

Open terminal or command prompt:

```bash
pip install flask pytest markupsafe
```

---

# Step 3 — Run Vulnerable Application

```bash
python vulnerableapp.py
```

The server will start on:

```text
http://127.0.0.1:5000
```

---

# Step 4 — Open Frontend

Open:

```text
index.html
```

inside your browser.

---

# How To Perform Vulnerability Testing

# SQL Injection Test

Use:

```text
Username: admin' --
Password: anything
```

Expected Result:

```text
Login Successful
```

---

# XSS Test

Enter:

```html
<script>alert('XSS')</script>
```

inside review section.

Expected Result:

Popup alert appears.

---

# IDOR Test

Open:

```text
http://127.0.0.1:5000/user?id=1
```

Then change ID:

```text
http://127.0.0.1:5000/user?id=2
```

Expected Result:

Different users’ data becomes visible.

---

# Running Automated Tests

# Testing Vulnerable Version

Inside:

```text
test_security.py
```

Use:

```python
from vulnerableapp import app
```

Run:

```bash
pytest test_security.py -v
```

Expected Result:

```text
3 FAILED
```

This proves vulnerabilities exist.

---

# Testing Secure Version

Change import:

```python
from secureapp import app
```

Run:

```bash
pytest test_security.py -v
```

Expected Result:

```text
3 PASSED
```

This proves vulnerabilities were fixed.

---

# Recommended Demo Flow

1. Run vulnerable application
2. Demonstrate SQL Injection
3. Demonstrate XSS
4. Demonstrate IDOR
5. Run automated tests (FAILED)
6. Run secure application
7. Demonstrate fixes
8. Run automated tests again (PASSED)

---

Educational Purpose

This project was developed for educational purposes only.

The vulnerabilities included in the vulnerable version are intentionally implemented to demonstrate security risks and secure coding practices.

---

Conclusion

This project demonstrates the importance of secure software development practices.

It shows how insecure coding techniques can introduce serious vulnerabilities into web applications and how security controls such as parameterized queries, output escaping, and authorization checks can successfully mitigate these threats.

The project also demonstrates how automated testing can be used to verify application security effectively.
