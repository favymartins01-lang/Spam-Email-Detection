
from pathlib import Path
from email import policy
from email.parser import BytesParser
import re

# Locate the original email
email_path = Path("sample_emails") / "simulated_phishing.eml"

# Check whether the email exists
if not email_path.exists():
    print("Email file not found!")
    raise SystemExit

# Read and parse the email
with email_path.open("rb") as file:
    message = BytesParser(policy=policy.default).parse(file)

# Display email information
print("===== EMAIL ANALYSIS =====")

print("Sender:", message.get("From"))
print("Recipient:", message.get("To"))
print("Subject:", message.get("Subject"))
print("Date:", message.get("Date"))

# Extract email body
body = []

for part in message.walk():
    if part.get_content_type() == "text/plain":
        body.append(part.get_content())

email_body = "\n".join(body)

# Find links
links = re.findall(r"https?://[^\s<>\"']+", email_body)

print("\n===== EMAIL LINKS =====")

if links:
    for link in links:
        print(link)
else:
    print("No links found.")

print("\n===== ANALYSIS COMPLETE =====")
