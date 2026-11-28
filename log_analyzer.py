
from pathlib import Path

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

# Analyze login events
for log in logs:
    username = log["username"]

    if log["status"] == "SUCCESS":
        successful_logins += 1

    elif log["status"] == "FAILED":
        failed_logins += 1

        if username not in failed_users:
            failed_users[username] = 0

        failed_users[username] += 1

    if username not in users:
        users[username] = 0

    users[username] += 1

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

for username, count in failed_users.items():

    if count >= 5:
        severity = "HIGH"

    elif count >= 3:
        severity = "MEDIUM"

    else:
        continue

    alerts_generated += 1

    print("ALERT:", severity)
    print("User:", username)
    print("Failed attempts:", count)
    print("Reason: Repeated failed login activity")
    print("-" * 35)

if alerts_generated == 0:
    print("No suspicious login activity detected.")

print("Total alerts generated:", alerts_generated)