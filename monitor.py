import re
import csv
import subprocess
import datetime
from collections import defaultdict

# Output files
CSV_FILE = "report.csv"
BLACKLIST_FILE = "blacklist.txt"

# Store failed attempts
failed_attempts = defaultdict(int)

# Store blacklisted IPs
blocked_ips = set()

print("\n===================================")
print("   REAL-TIME SECURITY MONITOR")
print("===================================\n")

try:

    # Read SSH logs from journalctl
    logs = subprocess.check_output(
        "journalctl -u ssh --no-pager | grep 'Failed password'",
        shell=True,
        text=True
    )

    # Split logs line-by-line
    lines = logs.split("\n")

    total_attempts = 0

    for line in lines:

        # Skip empty lines
        if line.strip() == "":
            continue

        print("\nLOG DETECTED:")
        print(line)

        # Extract Username
        username_match = re.search(
            r"Failed password for (invalid user )?(\w+)",
            line
        )

        # Extract IP Address (IPv4 + IPv6)
        ip_match = re.search(
            r"from ([a-fA-F0-9:.]+)",
            line
        )

        # Continue only if both found
        if username_match and ip_match:

            username = username_match.group(2)
            ip = ip_match.group(1)

            # Increase failed attempt count
            failed_attempts[ip] += 1
            total_attempts += 1

            # Severity Levels
            if failed_attempts[ip] >= 6:
                severity = "HIGH"
            elif failed_attempts[ip] >= 3:
                severity = "MEDIUM"
            else:
                severity = "LOW"

            # Dashboard Output
            print("\n===================================")
            print("        SECURITY DASHBOARD")
            print("===================================")

            print(f"Timestamp        : {datetime.datetime.now()}")
            print(f"Username         : {username}")
            print(f"IP Address       : {ip}")
            print(f"Failed Attempts  : {failed_attempts[ip]}")
            print(f"Severity Level   : {severity}")

            print("\n----------- STATISTICS ------------")
            print(f"Total Attempts   : {total_attempts}")
            print(f"Suspicious IPs   : {len(blocked_ips)}")

            # Save report to CSV
            with open(CSV_FILE, "a", newline="") as csvfile:

                writer = csv.writer(csvfile)

                writer.writerow([
                    datetime.datetime.now(),
                    username,
                    ip,
                    failed_attempts[ip],
                    severity
                ])

            # ALERT GENERATION
            if failed_attempts[ip] >= 3:

                print("\n ALERT: Possible brute-force attack detected! ")

                # Add IP to blacklist only once
                if ip not in blocked_ips:

                    blocked_ips.add(ip)

                    with open(BLACKLIST_FILE, "a") as blacklist:
                        blacklist.write(ip + "\n")

                    print(f"Blacklisted IP: {ip}")

except Exception as e:

    print(f"Error: {e}")