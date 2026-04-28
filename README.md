# CodeLens 🔍

AI Powered Code Reviewer — Find bugs, security issues, and improvements instantly.

## Live Demo

[CodeLens Live](https://aicodereviewer-version.streamlit.app)

---

## What it does

Paste any code and CodeLens will instantly review it for:

- **Bugs** — Logic errors and mistakes
- **Security Issues** — Vulnerabilities and risks
- **Performance** — Bottlenecks and improvements
- **Better Approach** — Cleaner ways to write the same code
- **Overall Rating** — Score out of 10

---

## Supported Languages

- Python
- JavaScript
- Java
- C++
- TypeScript
- Go
- Rust

---

## Tech Stack

- Streamlit — Frontend
- Groq API — LLM inference
- LLaMA 3.3 70B — AI Model
- Python — Backend

---

## Run Locally

Clone the project

```bash
git clone https://github.com/munishmalhotra6230/ai_code_reviewer.git
cd ai_code_reviewer
```

Install dependencies

```bash
pip install -r requirements.txt
```

Create `.env` file
## Usage Examples

### Example 1 — Bug Detection

```python
def divide(a, b):
    return a / b

result = divide(10, 0)
print(result)
```

CodeLens will detect: ZeroDivisionError — no check for b=0

---

### Example 2 — Security Issue

```python
import sqlite3

def get_user(username):
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()
    query = "SELECT * FROM users WHERE username = '" + username + "'"
    cursor.execute(query)
    return cursor.fetchone()
```

CodeLens will detect: SQL Injection vulnerability — use parameterized queries

---

### Example 3 — Performance Issue

```python
def find_duplicates(lst):
    duplicates = []
    for i in range(len(lst)):
        for j in range(len(lst)):
            if i != j and lst[i] == lst[j]:
                if lst[i] not in duplicates:
                    duplicates.append(lst[i])
    return duplicates
```

CodeLens will detect: O(n³) complexity — can be reduced to O(n) using sets

---

### Example 4 — Better Approach

```python
numbers = [1, 2, 3, 4, 5]
squared = []
for n in numbers:
    squared.append(n ** 2)
print(squared)
```

CodeLens will suggest: Use list comprehension — `squared = [n**2 for n in numbers]`
## Screenshots
<img width="1920" height="1080" alt="image" src="https://github.com/user-attachments/assets/b8a824f5-218d-418a-89a7-8751d91cce00" />
<img width="1920" height="1080" alt="Screenshot 2026-04-28 191812" src="https://github.com/user-attachments/assets/16415ac8-1ee7-4997-95c2-325e7e8afbea" />


