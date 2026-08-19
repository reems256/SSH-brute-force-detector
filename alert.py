#alert.py
from datetime import datetime

# Store summary of suspicious IPs
alert_counts = {}

# File to store alerts
ALERT_FILE = "alerts.txt"

# Color codes
RED = "\033[91m"
CYAN = "\033[96m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
RESET = "\033[0m"


def generate_alert(ip, count, timestamp):
    """
    Generates an alert when a brute-force attack is detected.

    Parameters:
        ip (str): Suspicious IP address
        count (int): Number of failed attempts
        timestamp (datetime): Time of detection
    """

    if ip not in alert_counts:
        alert_counts[ip] = count
    else:
        alert_counts[ip] = max(alert_counts[ip], count)

    alert_message = (
        f"{RED}[ALERT] Possible SSH Brute Force Attack{RESET}\n"
        f"{CYAN}IP:{RESET} {ip}\n"
        f"{GREEN}Attempts:{RESET} {count}\n"
        f"{YELLOW}Time:{RESET} {timestamp}\n"
        f"{YELLOW}{'-'*40}{RESET}\n"
    )

    print(alert_message)
    save_alert_to_file(alert_message)


def save_alert_to_file(message):
    """
    Saves the alert message to alerts.txt.
    """
    with open(ALERT_FILE, "a") as file:
        file.write(message)


def print_summary():
    """
    Prints a summary of all suspicious IPs.
    """
    if not alert_counts:
        print("\nNo suspicious IPs detected.")
        return

    print(f"\n{CYAN}Suspicious IPs Detected{RESET}")
    print(f"{YELLOW}{'-'*30}{RESET}")

    for ip, count in alert_counts.items():
        print(f"{GREEN}IP:{RESET} {ip}  {RED}→{RESET}  {count} attempts")


if __name__ == "__main__":
    test_time = datetime.now()

    generate_alert("192.168.1.50", 6, test_time)
    generate_alert("192.168.1.80", 7, test_time)

    print_summary()
