import streamlit as st
import pandas as pd
from pathlib import Path
from datetime import datetime, timedelta

st.set_page_config(
    page_title="Mini SOC Dashboard",
    page_icon="🛡️",
    layout="wide"
)

st.title("🛡️ Mini SOC Log Analyzer")
st.caption("Authentication Monitoring & Threat Detection")

# Read log file
log_file = Path("data/auth.log")
logs = []
invalid_lines = 0

if log_file.exists():
    with open(log_file, "r") as file:
        for line in file:
            parts = line.strip().split("|")

            if len(parts) != 3:
                invalid_lines += 1
                continue

            timestamp_text = parts[0].strip()
            username = parts[1].strip()
            status = parts[2].strip()

            try:
                timestamp = datetime.strptime(
                    timestamp_text, "%Y-%m-%d %H:%M:%S"
                )
            except ValueError:
                invalid_lines += 1
                continue

            if not username or status not in ["SUCCESS", "FAILED"]:
                invalid_lines += 1
                continue

            logs.append({
                "timestamp": timestamp,
                "username": username,
                "status": status
            })

else:
    st.error("Log file not found!")
    st.stop()

# Calculate statistics
total_events = len(logs)
successful = sum(1 for log in logs if log["status"] == "SUCCESS")
failed = sum(1 for log in logs if log["status"] == "FAILED")
users = set(log["username"] for log in logs)

# Failed login tracking
failed_timestamps = {}

for log in logs:
    if log["status"] == "FAILED":
        username = log["username"]

        if username not in failed_timestamps:
            failed_timestamps[username] = []

        failed_timestamps[username].append(log["timestamp"])

# Detection
alerts = []
time_window = timedelta(minutes=10)

for username, timestamps in failed_timestamps.items():
    timestamps = sorted(timestamps)
    max_failures = 0
    best_window = []

    for start_time in timestamps:
        window = []

        for timestamp in timestamps:
            if start_time <= timestamp <= start_time + time_window:
                window.append(timestamp)

        if len(window) > max_failures:
            max_failures = len(window)
            best_window = window

    if max_failures >= 5:
        severity = "HIGH"
    elif max_failures >= 3:
        severity = "MEDIUM"
    else:
        continue

    alerts.append({
        "username": username,
        "severity": severity,
        "count": max_failures,
        "start": best_window[0],
        "end": best_window[-1]
    })

# Dashboard metrics
st.divider()

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Events", total_events)
col2.metric("Successful Logins", successful)
col3.metric("Failed Logins", failed)
col4.metric("Security Alerts", len(alerts))

st.caption(f"Unique users: {len(users)} | Invalid entries: {invalid_lines}")

st.divider()

# Login status chart
st.subheader("Login Status Overview")

login_data = pd.DataFrame({
    "Status": ["Successful", "Failed"],
    "Count": [successful, failed]
})

st.bar_chart(login_data.set_index("Status"))

# User activity chart
st.subheader("User Activity")

user_counts = {}

for log in logs:
    username = log["username"]

    if username not in user_counts:
        user_counts[username] = 0

    user_counts[username] += 1

if user_counts:
    user_data = pd.DataFrame({
        "Username": list(user_counts.keys()),
        "Login Events": list(user_counts.values())
    })

    st.bar_chart(user_data.set_index("Username"))

# Alerts
st.divider()
st.subheader("Security Alerts")

high_alerts = sum(1 for alert in alerts if alert["severity"] == "HIGH")
medium_alerts = sum(1 for alert in alerts if alert["severity"] == "MEDIUM")

alert_col1, alert_col2 = st.columns(2)

alert_col1.metric("🔴 High Severity", high_alerts)
alert_col2.metric("🟠 Medium Severity", medium_alerts)

if alerts:
    for alert in alerts:
        if alert["severity"] == "HIGH":
            st.error(f"HIGH ALERT — {alert['username']}")
        else:
            st.warning(f"MEDIUM ALERT — {alert['username']}")

        st.write(f"Failed attempts within 10 minutes: {alert['count']}")
        st.write(f"Window start: {alert['start'].strftime('%Y-%m-%d %H:%M:%S')}")
        st.write(f"Window end: {alert['end'].strftime('%Y-%m-%d %H:%M:%S')}")
        st.write("Recommendation: Review authentication logs for context.")
        st.divider()

else:
    st.success("No suspicious login activity detected.")

# Sidebar filters
st.sidebar.title("🔎 Log Filters")

selected_user = st.sidebar.selectbox(
    "Filter by Username",
    ["All"] + sorted(users)
)

selected_status = st.sidebar.selectbox(
    "Filter by Status",
    ["All", "SUCCESS", "FAILED"]
)

# Raw log viewer
st.subheader("Log Records")

display_logs = []

for log in logs:
    display_logs.append({
        "Timestamp": log["timestamp"].strftime("%Y-%m-%d %H:%M:%S"),
        "Username": log["username"],
        "Status": log["status"]
    })

filtered_logs = []

for log in display_logs:
    user_match = (
        selected_user == "All"
        or log["Username"] == selected_user
    )

    status_match = (
        selected_status == "All"
        or log["Status"] == selected_status
    )

    if user_match and status_match:
        filtered_logs.append(log)

st.write(f"Showing {len(filtered_logs)} log records")

st.dataframe(filtered_logs, use_container_width=True)