#!/usr/bin/env python3
"""
Simple TCP port scanner for CYB 333 Midterm.

Features:
- Basic scan of common ports on localhost
- Interactive scan of a user-specified port range
- Restricts targets to localhost or scanme.nmap.org
- Validates port ranges and handles bad input
- Handles unreachable hosts / DNS failures gracefully
"""

import socket
import time
import datetime
from typing import Tuple

# Common ports to check on localhost
COMMON_PORTS = [21, 22, 80, 443, 3389]


def log(message: str) -> None:
    """Print a timestamped log message."""
    now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S.%f")
    print(f"[{now}] {message}")


def choose_target_host() -> str:
    """Let the user choose between localhost and scanme.nmap.org."""
    print("Choose target host:")
    print("  1) localhost (127.0.0.1)")
    print("  2) scanme.nmap.org (approved test host)")
    choice = input("Enter 1 or 2: ").strip()

    if choice == "1":
        return "127.0.0.1"
    elif choice == "2":
        return "scanme.nmap.org"
    else:
        print("[!] Invalid choice; defaulting to localhost.")
        return "127.0.0.1"


def parse_port_range(range_str: str) -> Tuple[int, int]:
    """
    Parse a port range string like '20-1024'.

    Returns:
        (start_port, end_port)

    Raises:
        ValueError: if the input is not a valid range.
    """
    try:
        start_str, end_str = range_str.split("-")
        start_port = int(start_str)
        end_port = int(end_str)
    except Exception:
        raise ValueError("Port numbers must be integers.")

    if not (1 <= start_port <= 65535 and 1 <= end_port <= 65535 and start_port <= end_port):
        raise ValueError("Ports must be between 1 and 65535.")

    return start_port, end_port


def scan_port(host: str, port: int) -> bool:
    """
    Scan a single TCP port on the specified host.

    Returns:
        True  - if scanning should continue
        False - if a fatal error occurred (e.g., host unreachable)
    """
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
            # Short timeout so scans don't hang forever
            sock.settimeout(0.5)

            try:
                # 0 = success, non-zero = error
                result = sock.connect_ex((host, port))
            except socket.gaierror as e:
                log(f"Host resolution failed for {host}: {e}")
                return False
            except OSError as e:
                log(f"Network error while scanning port {port} on {host}: {e}")
                return False

            if result == 0:
                print(f"Port {port:>5}: OPEN")
            else:
                print(f"Port {port:>5}: closed")

        # Be polite and avoid hammering the target
        time.sleep(0.1)
        return True

    except Exception as e:
        log(f"Unexpected error while scanning port {port} on {host}: {e}")
        return False


def basic_scan_localhost() -> None:
    """Run a quick scan of common ports on localhost."""
    host = "127.0.0.1"
    log(f"Starting basic scan of {host}")
    print(f"Scanning ports: {COMMON_PORTS}\n")

    for port in COMMON_PORTS:
        if not scan_port(host, port):
            log("Stopping basic scan due to error.")
            return

    log("Basic scan finished.\n")


def range_scan(host: str, start_port: int, end_port: int) -> None:
    """Scan a range of ports on the specified host."""
    log(f"Starting scan of {host}")
    print(f"Scanning ports from {start_port} to {end_port}...")

    for port in range(start_port, end_port + 1):
        if not scan_port(host, port):
            log("[!] Stopping scan due to network/host error.")
            break

    log("Scan finished.")


def main() -> None:
    # Part 1: quick common-port scan on localhost
    basic_scan_localhost()

    # Part 2: interactive scan of a custom port range
    host = choose_target_host()
    print(f"\nTarget host: {host} (localhost)" if host == "127.0.0.1" else f"\nTarget host: {host}")

    range_str = input("Enter port range to scan (example: 20-1024): ").strip()

    try:
        start_port, end_port = parse_port_range(range_str)
    except ValueError as e:
        print(f"[!] Invalid port range: {e}")
        return

    print()
    range_scan(host, start_port, end_port)


if __name__ == "__main__":
    main()
