from datetime import datetime


def parse_log_line(line):
    if "Failed password" not in line:
        return None

    parts = line.split()

    if len(parts) < 2:
        return None

    timestamp = None

    # New format
    first_part = parts[0]

    if "T" in first_part and "-" in first_part:
        clean_time = first_part.split(".")[0]

        try:
            timestamp = datetime.strptime(clean_time, "%Y-%m-%dT%H:%M:%S")
        except:
            timestamp = None

    # Old format
    if timestamp is None and len(parts) >= 3:
        old_time = " ".join(parts[0:3])
        current_year = datetime.now().year

        try:
            timestamp = datetime.strptime(
                f"{current_year} {old_time}",
                "%Y %b %d %H:%M:%S"
            )
        except:
            return None

    if timestamp is None:
        return None

    ip = None

    if "from" in parts:
        index = parts.index("from") + 1
        if index < len(parts):
            ip = parts[index]

    if ip is None:
        return None

    return ip, timestamp
