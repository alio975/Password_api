from fastapi import FastAPI, HTTPException, Body
from fastapi.responses import HTMLResponse
import re

app = FastAPI(title="Password Strength Checker API")

@app.get("/", response_class=HTMLResponse)
def home():
    return """
    <html>
        <head>
            <title>Password Strength Checker</title>
        </head>
        <body>
            <h1>Welcome to Password Strength Checker API</h1>
            <p>Use the <a href="/docs">API docs</a> to test password strength.</p>
        </body>
    </html>
    """

def check_password_strength(password: str):
    reasons = []
    strength_points = 0

    if len(password) < 8:
        reasons.append("Password is too short; minimum 8 characters required.")
    else:
        strength_points += 1

    if re.search(r"[a-z]", password):
        strength_points += 1
    else:
        reasons.append("Add lowercase letters.")

    if re.search(r"[A-Z]", password):
        strength_points += 1
    else:
        reasons.append("Add uppercase letters.")

    if re.search(r"\d", password):
        strength_points += 1
    else:
        reasons.append("Add digits.")

    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        strength_points += 1
    else:
        reasons.append("Add special characters.")

    common_passwords = {"password", "123456", "qwerty", "letmein"}
    if password.lower() in common_passwords:
        reasons.append("Password is too common.")

    if strength_points <= 2:
        strength = "Weak"
    elif strength_points == 3 or strength_points == 4:
        strength = "Medium"
    else:
        strength = "Strong"

    return strength, reasons

@app.post("/check-password")
def check_password(password: str = Body(..., media_type="text/plain")):
    if not password:
        raise HTTPException(status_code=400, detail="Password must not be empty.")

    strength, reasons = check_password_strength(password)

    return {
        "password": password,
        "strength": strength,
        "feedback": reasons or ["Good password!"]
    }
