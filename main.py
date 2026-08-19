from reader import read_log_file
from parser import parse_log_line
from detector import detect_bruteforce
from alert import generate_alert, print_summary


def main():
    RED = "\033[91m"
    CYAN = "\033[96m"
    GREEN = "\033[92m"
    YELLOW = "\033[93m"
    RESET = "\033[0m"

    try:
        for line in read_log_file("/var/log/auth.log"):
            data = parse_log_line(line)

            if data:
                ip, timestamp = data

                # Detect brute-force attack
                detected, count = detect_bruteforce(ip, timestamp)

                # Optional: show failed attempts (for debugging / demonstration)
                print(f"{RED}Failed Login Detected{RESET}")
                print(f"{CYAN}IP:{RESET} {ip}")
                print(f"{GREEN}Time:{RESET} {timestamp}")
                print(f"{YELLOW}Attempts:{RESET} {count}")
                print(f"{YELLOW}{'-' * 30}{RESET}")

                # Trigger alert ONLY if suspicious
                if detected:
                    generate_alert(ip, count, timestamp)

    except KeyboardInterrupt:
        print(f"\n{YELLOW}Stopped monitoring.{RESET}")

    # Print summary when program stops
    print_summary()


if __name__ == "__main__":
    main()
