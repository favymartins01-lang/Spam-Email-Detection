\# Spam Email Detection Using Python



A beginner-friendly cybersecurity project that analyses email messages and identifies suspicious characteristics commonly associated with phishing attacks.



\## Project Overview



This project uses Python to analyse email files (`.eml`), extract important information, identify suspicious indicators, and assign risk classifications.



It was tested using:

\- A simulated phishing email.

\- A genuine LinkedIn email.



\## Features



\- Extracts email sender, recipient, subject, and date.

\- Extracts plain-text email content.

\- Identifies web links.

\- Detects insecure HTTP links.

\- Checks for suspicious keywords and credential requests.

\- Assigns LOW RISK, MEDIUM RISK, or HIGH RISK classifications.



\## Technologies Used



\- Python 3.14.11

\- Windows 11

\- Gmail

\- Command Prompt

\- Python email module

\- Python re module



\## Project Structure



```text

Spam-Email-Detection/

├── sample\_emails/

├── analysis/

│   └── email\_analysis.py

├── detector/

│   └── spam\_detector.py

├── reports/

│   └── final\_project\_report.md

├── screenshots/

└── README.md

```



\## How to Run



1\. Install Python 3.

2\. Open Command Prompt in the project folder.

3\. Run the email analysis script:



```bash

python analysis/email\_analysis.py

```



4\. Analyse a specific email:



```bash

python detector/spam\_detector.py simulated\_phishing.eml

```



For a legitimate email:



```bash

python detector/spam\_detector.py legitimate\_email.eml

```



\## Testing Results



| Email Sample | Final Result |

|---|---|

| Genuine LinkedIn email | LOW RISK |

| Simulated phishing email | HIGH RISK |



\## Important Disclaimer



This project is an educational demonstration. Its rule-based classifications are not proof that an email is malicious or safe. It is not intended to replace professional email security solutions.



\## Author



Favour Martins



\## Future Improvements



\- Sender domain analysis.

\- SPF, DKIM, and DMARC verification.

\- Improved URL analysis.

\- HTML email analysis.

\- Automated investigation reports.

