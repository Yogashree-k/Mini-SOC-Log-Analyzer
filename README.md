
# 🛡️ Mini SOC Log Analyzer

A beginner cybersecurity project built using Python to analyze authentication logs, identify repeated failed login attempts, and visualize suspicious activity through a Streamlit dashboard.

## 📌 Project Overview

This project simulates a basic Security Operations Center (SOC) monitoring workflow by analyzing authentication logs and detecting suspicious login behavior.

It identifies repeated failed login attempts within a 10-minute window, assigns alert severity, and displays the results through an interactive dashboard.

## 🚀 Features

- Parses and validates authentication log records
- Tracks successful and failed login attempts
- Monitors activity by username
- Detects repeated failed logins within a 10-minute window
- Classifies alerts as MEDIUM or HIGH severity
- Identifies invalid log entries
- Interactive dashboard with metrics and visualizations
- Username and status filtering
- Handles empty and invalid log files

## 📊 Dashboard

### Overview
Displays total events, successful logins, failed logins, and security alerts.

### User Activity
Visualizes login activity for individual users.

### Security Alerts
Highlights suspicious login activity with severity levels and detection time windows.

### Log Records
Provides a filterable view of authentication log entries.

## 🖼️ Screenshots

_Add screenshots of the dashboard here._
![Dashboard Overview](screenshots/dashboard_overview.png)
![User Activity & Alerts](screenshots/user_activity_alerts.png)
![Log Records](screenshots/log_records.png)

## 🧪 Detection Logic

| Failed Attempts | Time Window | Severity |
|---|---|---|
| 3–4 | Within 10 minutes | MEDIUM |
| 5 or more | Within 10 minutes | HIGH |
| Below 3 | Within 10 minutes | No alert |

## 🛠️ Technologies Used

- Python
- Streamlit
- Pandas
- Git
- GitHub

## ▶️ How to Run

### 1. Clone the repository

```bash
git clone https://github.com/Yogashree-k/Mini-SOC-Log-Analyzer.git
```

### 2. Navigate to the project folder

```bash
cd Mini-SOC-Log-Analyzer
```

### 3. Install dependencies

```bash
pip install streamlit pandas
```

### 4. Run the analyzer

```bash
python log_analyzer.py
```

### 5. Launch the dashboard

```bash
streamlit run dashboard.py
```

## 🔬 Testing

The project was tested with multiple scenarios:

- Repeated failed logins triggering HIGH alerts
- Three failed attempts triggering MEDIUM alerts
- Failed attempts spread across time without triggering alerts
- Invalid log records
- Empty log files

## ⚠️ Disclaimer

This project uses simulated authentication logs for educational purposes. It is a beginner-level defensive cybersecurity project and is not a production SOC monitoring system.

