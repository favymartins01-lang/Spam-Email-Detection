\# Spam Email Detection Using Python



\## 1. Project Overview



This project focuses on building a simple Python-based email analysis and spam detection tool.



The purpose is to identify suspicious characteristics commonly associated with phishing emails and distinguish them from legitimate emails.



The project uses two email samples:

\- A simulated phishing email created for controlled testing.

\- A genuine LinkedIn email used as a legitimate comparison sample.



The detector analyses email content, identifies suspicious indicators, assigns a risk score, and classifies emails as LOW RISK, MEDIUM RISK, or HIGH RISK.



\## 2. Project Objectives



\- Understand the structure of email files.

\- Extract email headers, subjects, message bodies, and links.

\- Identify suspicious email characteristics.

\- Develop a basic email detection script using Python.

\- Test the detector against legitimate and simulated phishing emails.

\- Identify and reduce false positives.



\## 3. Tools and Technologies



The following tools and technologies were used:



| Tool | Purpose |

|---|---|

| Windows 11 | Operating system |

| Python 3.14.11 | Programming language |

| Command Prompt (CMD) | Running Python scripts |

| Notepad | Writing and editing Python code |

| Gmail | Creating and receiving test emails |

| Python email module | Reading and parsing email files |

| Python re module | Identifying patterns and extracting links |

| File Explorer | Organising project files |



\## 4. Project Structure



The project was organised into the following folders:



\- `sample\_emails` – Stores the simulated phishing and legitimate email samples.

\- `analysis` – Contains the email analysis script.

\- `detector` – Contains the spam detection script.

\- `reports` – Stores project documentation.

\- `screenshots` – Stores screenshots showing project progress and test results.



\## 5. Methodology



The project was completed in the following stages:



\### Stage 1: Email Simulation

A fictional phishing-style email was created and sent to my own Gmail inbox for controlled testing.



\### Stage 2: Email Collection

The original email was downloaded in `.eml` format to preserve its headers and message content.



A genuine LinkedIn email was also downloaded for comparison.



\### Stage 3: Email Analysis

A Python script was developed to extract:

\- Sender address

\- Recipient address

\- Subject

\- Date

\- Plain-text message body

\- Web links



\### Stage 4: Spam Detection

A second Python script was developed to inspect email content and identify suspicious indicators.



The detector checks for:

\- Suspicious keywords and phrases

\- Web links

\- Insecure HTTP links

\- Requests for sensitive login information



\### Stage 5: Risk Classification

The detector assigns points to suspicious indicators and uses the resulting score to classify an email as LOW RISK, MEDIUM RISK, or HIGH RISK.



\### Stage 6: Testing and Improvement

The detector was tested against both the simulated phishing email and the genuine LinkedIn email.



The initial test showed that the detector incorrectly treated an OTP mention as suspicious. The rule was adjusted by removing OTP from the sensitive-information keyword list.



\## 6. Testing and Results



Two email samples were used to evaluate the detector.



\### Test 1: Genuine LinkedIn Email



\*\*Initial result:\*\* MEDIUM RISK



The detector initially flagged the email because it contained a web link and mentioned OTP.



\*\*Improvement:\*\* OTP was removed from the sensitive-information keyword list because mentioning OTP does not automatically indicate phishing.



\*\*Final result:\*\* LOW RISK



The detector identified a web link but did not classify the email as suspicious.



\### Test 2: Simulated Phishing Email



\*\*Initial result:\*\* MEDIUM RISK



The detector identified the following warning signs:

\- Email contains a web link.

\- Insecure HTTP link detected.

\- Sensitive information request detected: login credentials.



\*\*Improvement:\*\* The score assigned to insecure HTTP links was increased from 2 to 3.



\*\*Final result:\*\* HIGH RISK



The detector successfully classified the simulated phishing email as high risk.



\### Test Summary



| Email sample | Final classification |

|---|---|

| Genuine LinkedIn email | LOW RISK |

| Simulated phishing email | HIGH RISK |



The tests demonstrated that adjusting detection rules can help reduce false positives while maintaining detection of suspicious indicators.



\## 7. Limitations



The detector has some limitations:



1\. It uses basic keyword matching and may miss phishing emails that use different wording.

2\. Legitimate emails may contain suspicious-looking links or security-related words.

3\. An HTTP link is a warning indicator, not proof that a website is malicious.

4\. The detector does not currently verify sender authentication records such as SPF, DKIM, or DMARC.

5\. The detector does not inspect attachments for malware.

6\. The risk score is based on manually assigned rules and is not a calibrated probability of an email being malicious.



Further development would be required before using the tool in a real production environment.



\## 8. Conclusion



This project provided practical experience in email analysis, phishing detection, Python scripting, and basic cybersecurity investigation.



The detector successfully distinguished the tested legitimate LinkedIn email from the simulated phishing email after adjustments were made to its detection rules.



The project also demonstrated the importance of testing security tools against both suspicious and legitimate samples to identify false positives.



\## 9. Future Improvements



Possible future improvements include:



\- Checking sender domains and email authentication results.

\- Improving URL analysis.

\- Supporting HTML email analysis.

\- Adding attachment analysis.

\- Generating automated investigation reports.

\- Testing against a larger collection of legitimate and phishing emails.

