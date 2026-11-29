from pathlib import Path
from datetime import datetime, timedelta

log_file = Path("data/auth.log")

logs = []
invalid_lines = 0

with open(log_file, "r") as file:
    for line in file:
        line = line.strip()

        if not line:
            continue

        parts = line.split("|")

        if len(parts) != 3:
            invalid_lines += 1
            continue

        timestamp = parts[0].strip()
        username = parts[1].strip()
        status = parts[2].strip()

        if not timestamp or not username or status not in ["SUCCESS", "FAILED"]:
            invalid_lines += 1
            continue

        try:
            timestamp = datetime.strptime(timestamp, "%Y-%m-%d %H:%M:%S")
        except ValueError:
            invalid_lines += 1
            continue

        entry = {
            "timestamp": timestamp,
            "username": username,
            "status": status
        }

        logs.append(entry)

# Basic statistics
total_logs = len(logs)

successful_logins = 0
failed_logins = 0

users = {}
failed_users = {}
failed_timestamps = {}

# Analyze login events
for log in logs:
    username = log["username"]

    if username not in users:
        users[username] = 0

    users[username] += 1

    if log["status"] == "SUCCESS":
        successful_logins += 1

    elif log["status"] == "FAILED":
        failed_logins += 1

        if username not in failed_users:
            failed_users[username] = 0
            failed_timestamps[username] = []

        failed_users[username] += 1
        failed_timestamps[username].append(log["timestamp"])

# Login analysis report
print("\n===== LOGIN ANALYSIS =====")
print("Total events:", total_logs)
print("Successful logins:", successful_logins)
print("Failed logins:", failed_logins)
print("Invalid log entries:", invalid_lines)

# User activity report
print("\n===== USER ACTIVITY =====")

for username, count in users.items():
    print(username, ":", count, "login events")

# Failed login summary
print("\n===== FAILED LOGIN SUMMARY =====")

for username, count in failed_users.items():
    print(username, ":", count, "failed logins")

# Security alerts
print("\n===== SECURITY ALERTS =====")

alerts_generated = 0
time_window = timedelta(minutes=10)

for username, timestamps in failed_timestamps.items():

    timestamps = sorted(timestamps)
    max_failures_in_window = 0
    alert_start = None
    alert_end = None

    for start_time in timestamps:
        count = 0
        window_end = start_time + time_window

        for timestamp in timestamps:
            if start_time <= timestamp <= window_end:
                count += 1

        if count > max_failures_in_window:
            max_failures_in_window = count
            alert_start = start_time
            alert_end = window_end

    if max_failures_in_window >= 5:
        severity = "HIGH"

    elif max_failures_in_window >= 3:
        severity = "MEDIUM"

    else:
        continue

    alerts_generated += 1

    print("ALERT:", severity)
    print("User:", username)
    print("Failed attempts within 10 minutes:", max_failures_in_window)
    print("Window start:", alert_start)
    print("Window end:", alert_end)
    print("Reason: Repeated failed login activity in a short time")
    print("Recommendation: Review authentication logs for context")
    print("-" * 35)

if alerts_generated == 0:
    print("No suspicious login activity detected.")

print("Total alerts generated:", alerts_generated)