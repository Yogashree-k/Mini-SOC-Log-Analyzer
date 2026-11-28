
# Mini SOC Log Analyzer

A beginner cybersecurity project built using Python to analyze simulated authentication logs, track login activity, identify repeated failed logins, and generate security alerts based on predefined thresholds.

## About the Project

This project simulates a basic Security Operations Center (SOC) log-monitoring workflow. It reads authentication logs, validates entries, analyzes login activity, and flags users with repeated failed login attempts.

The goal was to understand how basic security monitoring and rule-based detection work using Python.

## Features

- Reads authentication logs from a file.
- Parses timestamps, usernames, and login statuses.
- Validates log entries and counts invalid records.
- Tracks successful and failed login events.
- Calculates login activity for each user.
- Detects repeated failed login activity.
- Assigns alert severity levels.
- Displays a summary of generated alerts.

## Detection Rules

| Failed Login Count | Severity |
|---|---|
| 0–2 | No alert |
| 3–4 | Medium |
| 5 or more | High |

These are demonstration thresholds configured for this project and are not universal security standards.

## Technologies Used

- Python 3
- VS Code
- Git and GitHub

## Project Structure

Mini-SOC-Log-Analyzer/
├── log_analyzer.py
├── README.md
└── data/
    └── auth.log

## How to Run

1. Clone or download this repository.
2. Make sure Python is installed.
3. Open the project folder in VS Code or a terminal.
4. Run:

   python log_analyzer.py

## Sample Output

===== LOGIN ANALYSIS =====
Total events: 10
Successful logins: 5
Failed logins: 5
Invalid log entries: 0

===== USER ACTIVITY =====
alex : 3 login events
sam : 5 login events
maya : 2 login events

===== FAILED LOGIN SUMMARY =====
sam : 4 failed logins
maya : 1 failed login

===== SECURITY ALERTS =====
ALERT: MEDIUM
User: sam
Failed attempts: 4
Reason: Repeated failed login activity

Total alerts generated: 1

## Learning Outcomes

- Python file handling
- Lists and dictionaries
- Loops and conditional statements
- Parsing structured text
- Data validation
- Basic security event analysis
- Rule-based alert detection

## Limitations

- Uses simulated authentication logs.
- Detection is based on simple thresholds.
- Failed login counts are calculated over the entire log file, not a time window.
- This is an educational project and is not a production SOC monitoring system.

## Disclaimer

This project is intended for educational purposes using fictional log data only.
