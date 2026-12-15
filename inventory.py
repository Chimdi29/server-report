"""Generate a concise inventory and health report from servers.json."""

import csv
import json
from pathlib import Path


PROJECT_DIR = Path(__file__).resolve().parent
INPUT_FILE = PROJECT_DIR / "servers.json"
OUTPUT_FILE = PROJECT_DIR / "report.csv"
CPU_THRESHOLD = 80


def load_servers(file_path=INPUT_FILE):
    """Load server records from JSON, handling a missing or invalid file."""
    try:
        with file_path.open("r", encoding="utf-8") as file:
            servers = json.load(file)
        if not isinstance(servers, list) or any(not isinstance(s, dict) for s in servers):
            raise ValueError("The JSON root must be a list of servers.")
        return servers
    except FileNotFoundError:
        print(f"Error: {file_path} was not found. Place servers.json beside inventory.py.")
    except json.JSONDecodeError as error:
        print(f"Error: {file_path} contains invalid JSON: {error}")
    except ValueError as error:
        print(f"Error: {error}")
    return None


def count_server_status(servers):
    """Count running and stopped servers and print the inventory totals."""
    running = sum(1 for server in servers if server.get("status") == "running")
    stopped = sum(1 for server in servers if server.get("status") == "stopped")
    print(f"Servers: {len(servers)}")
    print(f"Running: {running}")
    print(f"Stopped: {stopped}")


def find_servers_missing_owner(servers):
    """Return and print servers that do not have an owner tag."""
    missing = [
        server["name"]
        for server in servers
        if not isinstance(server.get("tags"), dict) or not server.get("tags", {}).get("owner")
    ]
    print(f"Missing owner tag: {', '.join(missing) if missing else 'None'}")
    return missing


def find_high_cpu_servers(servers, threshold=CPU_THRESHOLD):
    """Return servers whose CPU usage meets or exceeds the threshold."""
    flagged = []
    for server in servers:
        try:
            cpu = float(server.get("cpu", 0))
        except (TypeError, ValueError):
            continue
        if cpu >= threshold:
            flagged.append(server)
    names = [server.get("name", "(unnamed)") for server in flagged]
    print(f"High CPU ({threshold}%+): {', '.join(names) if names else 'None'}")
    return flagged


def save_flagged_servers(flagged_servers, file_path=OUTPUT_FILE):
    """Write flagged server details to a CSV file with a header."""
    fieldnames = ["name", "env", "status", "cpu"]
    with file_path.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        for server in flagged_servers:
            writer.writerow({field: server.get(field, "") for field in fieldnames})
    print(f"Report saved to {file_path}")


def main():
    """Run the five report steps in order."""
    servers = load_servers()
    if servers is None:
        return

    count_server_status(servers)
    find_servers_missing_owner(servers)
    flagged_servers = find_high_cpu_servers(servers)
    save_flagged_servers(flagged_servers)


if __name__ == "__main__":
    main()
