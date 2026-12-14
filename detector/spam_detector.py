
from pathlib import Path
from email import policy
from email.parser import BytesParser
from email.utils import parseaddr
import re
import sys

# Locate the email

filename = sys.argv[1] if len(sys.argv) > 1 else "simulated_phishing.eml"
email_path = Path("sample_emails") / filename
if not email_path.exists():
    print("ERROR: Email file not found.")
    raise SystemExit(1)

# Read the email
with email_path.open("rb") as file:
    message = BytesParser(policy=policy.default).parse(file)

# Extract information
sender = message.get("From", "")
subject = message.get("Subject", "")

body_parts = []

for part in message.walk():
    if part.get_content_type() == "text/plain":
        try:
            body_parts.append(part.get_content())
        except Exception:
            pass

body = "\n".join(body_parts)

# Combine email content
content = (subject + " " + body).lower()

# Detection rules
score = 0
reasons = []

keywords = [
    "urgent",
    "immediately",
    "suspended",
    "unusual activity",
    "verify your account",
    "account at risk",
    "permanently suspended",
    "failure to act"
]

for word in keywords:
    if word in content:
        score += 2
        reasons.append(f"Suspicious phrase detected: {word}")

# Detect links
links = re.findall(r"https?://[^\s<>\"']+", body)

if links:
    score += 2
    reasons.append("Email contains a web link.")

# Detect insecure HTTP links
for link in links:
    if link.lower().startswith("http://"):
        score += 3
        reasons.append("Insecure HTTP link detected.")

# Detect credential requests
credential_terms = [
    "password",
    "bank details",
    "login credentials",
    "one-time password",
    
]

for term in credential_terms:
    if term in content:
        score += 3
        reasons.append(f"Sensitive information request detected: {term}")

# Display results
print("\n===== SPAM DETECTION REPORT =====")

print("Sender:", parseaddr(sender)[1])
print("Subject:", subject)

print("\nRisk Score:", score)

if score >= 8:
    classification = "HIGH RISK - LIKELY SPAM/PHISHING"
elif score >= 4:
    classification = "MEDIUM RISK - REVIEW REQUIRED"
else:
    classification = "LOW RISK - NO STRONG WARNING SIGNS"

print("Classification:", classification)

print("\n===== DETECTION REASONS =====")

if reasons:
    for reason in reasons:
        print("-", reason)
else:
    print("No suspicious indicators detected.")

print("\n===== DETECTED LINKS =====")

for link in links:
    print(link)

print("\n===== SCAN COMPLETE =====")
