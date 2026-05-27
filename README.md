# Real-Time Linux Log Monitoring & Alert System

A Python-based cybersecurity monitoring system that analyzes Linux SSH authentication logs to detect suspicious login attempts and brute-force attacks in real time.

---

## Features

* Real-time SSH log monitoring
* Failed login detection
* Brute-force attack detection
* IPv4 and IPv6 support
* Severity classification
* CSV report generation
* Blacklist generation
* Security dashboard alerts
* Regex-based log parsing
* Incident tracking and monitoring

---

## Technologies Used

* Python
* Kali Linux
* SSH
* Regex
* CSV
* Linux Logs
* journalctl

---

## Cybersecurity Concepts Used

* Log Analysis
* Threat Detection
* Security Monitoring
* Incident Detection
* Brute-Force Monitoring
* Security Automation
* Linux Authentication Monitoring
* Blue Team Operations

---

## How the Project Works

SSH Authentication Logs
↓
Python Monitoring Engine
↓
Regex-Based Log Parsing
↓
Threat Detection
↓
Alert Generation
↓
CSV Reporting
↓
Blacklist Creation

---

## Project Workflow

1. The system monitors Linux SSH authentication logs using `journalctl`.
2. Failed login attempts are extracted using regular expressions.
3. IP addresses and usernames are identified from logs.
4. Failed attempts are counted per IP address.
5. Severity levels are assigned:

   * LOW
   * MEDIUM
   * HIGH
6. Alerts are generated after multiple failed login attempts.
7. Suspicious IPs are stored in a blacklist file.
8. Reports are automatically generated in CSV format.

---

## Files Included

| File          | Description                    |
| ------------- | ------------------------------ |
| monitor.py    | Main monitoring script         |
| report.csv    | Generated attack report        |
| blacklist.txt | Stores suspicious IP addresses |
| README.md     | Project documentation          |

---

## Run the Project

```bash
python3 monitor.py
```

---

## Sample Alert

```text
 ALERT: Possible brute-force attack detected!
Blacklisted IP: ::1
```

---

## Sample Dashboard Output

```text
===================================
        SECURITY DASHBOARD
===================================

Username         : fakeuser
IP Address       : ::1
Failed Attempts  : 3
Severity Level   : MEDIUM
```

---

## Future Improvements

* Email alert integration
* GUI dashboard
* Real-time monitoring loop
* Firewall automation
* SIEM integration
* Threat intelligence integration
* Web-based monitoring dashboard

---

## Author

Cybersecurity & Python-based monitoring project developed for learning Linux security monitoring, threat detection, and incident analysis.
