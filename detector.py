from datetime import datetime, timedelta

# Dictionary used to store failed login attempts for each IP address
attempts = {}

# Set used to remember which IPs have already been flagged
flagged_ips = set()

# Detection parameters
MAX_ATTEMPTS = 5
TIME_WINDOW = 60  # seconds


def detect_bruteforce(ip, timestamp):
    """
    Detects possible brute-force login attempts.

    Parameters:
        ip (str): Source IP address of the failed login attempt
        timestamp (datetime): Time at which the failed attempt occurred

    Returns:
        tuple:
            detected (bool): True if suspicious activity is detected
            count (int): Number of attempts within the defined time window
    """

    if ip not in attempts:
        attempts[ip] = []

    attempts[ip].append(timestamp)

    time_limit = timestamp - timedelta(seconds=TIME_WINDOW)
    attempts[ip] = [t for t in attempts[ip] if t >= time_limit]

    count = len(attempts[ip])

    if count < MAX_ATTEMPTS and ip in flagged_ips:
        flagged_ips.remove(ip)

    if count >= MAX_ATTEMPTS and ip not in flagged_ips:
        flagged_ips.add(ip)
        return True, count

    return False, count


if __name__ == "__main__":
    ip = "192.168.1.50"

    test_times = [
        datetime(2026, 3, 16, 12, 0, 0),
        datetime(2026, 3, 16, 12, 0, 10),
        datetime(2026, 3, 16, 12, 0, 20),
        datetime(2026, 3, 16, 12, 0, 30),
        datetime(2026, 3, 16, 12, 0, 40),
        datetime(2026, 3, 16, 12, 0, 50),
    ]

    for t in test_times:
        detected, count = detect_bruteforce(ip, t)
        print(f"IP: {ip}, Time: {t}, Attempts: {count}, Suspicious: {detected}")
