import time
import os
import subprocess


def read_log_file(file_path="/var/log/auth.log"):
    if os.path.exists(file_path):
        try:
            with open(file_path, "r") as file:
                file.seek(0, 2)

                while True:
                    line = file.readline()

                    if not line:
                        time.sleep(1)
                        continue

                    yield line.strip()

        except PermissionError:
            print("Error: Permission denied. Try running with sudo.")
            return

    else:
        print("auth.log not found, switching to journalctl...\n")

        try:
            process = subprocess.Popen(
                ["journalctl", "-f", "--no-pager"],
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True
            )

            for line in process.stdout:
                yield line.strip()

        except Exception as e:
            print(f"Error while reading logs: {e}")
            return
