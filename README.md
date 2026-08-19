# SSH Brute-Force Detector

### A Real-Time SSH Brute-Force Detection and Alerting System

A Python-based cybersecurity project that monitors Linux SSH authentication logs in real time, detects potential brute-force attacks based on repeated failed login attempts, and generates alerts for suspicious activity.

The system was developed and tested using two virtual machines:

- **Kali Linux** — target machine running the detection system
- **Ubuntu Linux** — attacker machine used to simulate repeated failed SSH login attempts

---

## Module Description

- **`reader.py`** — Reads SSH authentication log entries in real time and provides the log data to the detection pipeline.

- **`parser.py`** — Processes failed SSH authentication entries and extracts relevant information such as the source IP address and timestamp.

- **`detector.py`** — Tracks failed login attempts by source IP address, maintains the 60 second time window, and determines when the 5 attempt threshold for a potential brute-force attack has been reached.

- **`alert.py`** — Generates alerts when a potential brute-force attack is detected, displays the alert in the terminal, records it in `alerts.txt`, and maintains information about suspicious IP addresses.

- **`main.py`** — Coordinates the different modules and runs the overall SSH brute-force detection system.


---

## Overview

SSH brute-force attacks attempt to gain unauthorized access by repeatedly guessing login credentials.

This project implements a real-time, log-based detection system that monitors failed SSH authentication attempts and identifies suspicious activity using a predefined threshold.

The detection rule is:

> **5 failed SSH login attempts from the same IP address within 60 seconds → potential brute-force attack**

Individual failed login attempts are displayed in the terminal, while activity that reaches the detection threshold generates a more prominent alert and is recorded in `alerts.txt`.

---

## Detection Logic

The detector tracks failed SSH login attempts by source IP address and evaluates them within a defined time window.

A potential SSH brute-force attack is detected when:

**5 failed login attempts occur from the same IP address within 60 seconds.**

The detector continuously removes attempts that fall outside the time window, ensuring that only recent authentication failures contribute to the detection decision.

Individual failed login attempts are also displayed with information such as the source IP, timestamp, and current attempt count.

When the threshold is reached, the source IP is flagged as suspicious and an alert is generated.

---

## Alerting and Reporting

When a potential brute-force attack is detected, the system generates an alert containing:

- Source IP address
- Number of failed attempts
- Detection timestamp

The alert is:

1. Displayed in the terminal for real-time visibility
2. Appended to `alerts.txt` for persistent record keeping
3. Included in a suspicious-IP summary

The alert module also maintains the highest recorded attempt count for each suspicious IP address and provides a summary of detected attackers.

---

## Log Parsing

The parser processes failed SSH authentication log entries and extracts:

- Source IP address
- Timestamp

The parser supports both older and newer log timestamp formats and converts extracted timestamps into Python `datetime` objects for use by the detection logic.

---

## Project Architecture

The system follows a modular pipeline architecture in which each component is responsible for a specific stage of the detection process.

---
## How to Run

The project requires two virtual machines: **Kali Linux**, which acts as the target machine, and **Ubuntu Linux**, which acts as the attacker machine.

1. **On the Kali Linux target machine**, find its IP address by running:

```bash
ip addr

```
2. **On the Kali Linux target machine**, start the detection system:
```bash
sudo python3 main.py
```
Keep this terminal running.

3. **On the Kali Linux target machine**, open a second terminal and monitor failed SSH login attempts:
```bash
sudo journalctl -f | grep "Failed password"

```
Keep this terminal running.

4. **On the Ubuntu Linux attacker machine**, initiate an SSH connection to the Kali machine using its IP address:
```bash
ssh username@KALI_IP_ADDRESS

```
Replace KALI_IP_ADDRESS with the IP address obtained from the Kali machine.

When prompted for the password, enter an incorrect password to generate a failed SSH login attempt. Repeat the login attempts to simulate a brute-force attack.
The detection system tracks failed attempts from the same source IP. 5 failed attempts within 60 seconds trigger a potential brute-force alert.
The alert is displayed in the Kali terminal and saved to alerts.txt

---
## Work flow

```text
Linux Authentication Logs
          │
          ▼
      reader.py
          │
          ▼
      parser.py
          │
          ▼
     detector.py
          │
          ▼
       alert.py
          │
          ├──► Terminal Alert
          │
          └──► alerts.txt


                 main.py
        coordinates the modules
```
---
## Contributors

This project was developed as a group project by:

-ASEEL KHALID 
-DANIA TARIQ 
-SALMA AHMED 
-REEM MOHAMMED 
