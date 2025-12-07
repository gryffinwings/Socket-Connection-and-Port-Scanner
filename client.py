#!/usr/bin/env python3
"""
CYB 333 Midterm - Part 1
Simple TCP client.

This script:
- Connects to the server on localhost
- Lets the user type messages to send
- Displays responses from the server
- Demonstrates error handling when the server is not running
"""

import socket
from datetime import datetime

HOST = "127.0.0.1"      # Server address (localhost)
PORT = 5001             # Server port (must match server.py)
BUFFER_SIZE = 1024
ENCODING = "utf-8"


def main() -> None:
    """Connect to the server and exchange messages."""
    print(f"[{datetime.now()}] Attempting to connect to {HOST}:{PORT}")

    try:
        # Create TCP socket and connect
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
            sock.settimeout(5)  # seconds
            sock.connect((HOST, PORT))
            print("[+] Connected to server. Type messages or 'quit' to exit.")

            while True:
                user_input = input("Client > ").strip()
                if not user_input:
                    # Ignore empty lines
                    continue

                # Send message to server
                sock.sendall((user_input + "\n").encode(ENCODING))

                # Receive response from server
                data = sock.recv(BUFFER_SIZE)
                if not data:
                    print("[*] Server closed the connection.")
                    break

                print("Server >", data.decode(ENCODING).strip())

                # If we sent quit/exit, we already got the final response
                if user_input.lower() in {"quit", "exit"}:
                    print("[*] Client requested to close the connection.")
                    break

    except ConnectionRefusedError:
        # This is your “server not running” test case
        print("[!] Connection failed: is the server running?")
    except socket.timeout:
        print("[!] Connection attempt timed out.")
    except Exception as exc:
        print(f"[!] Unexpected error: {exc!r}")

    print(f"[{datetime.now()}] Client finished.")


if __name__ == "__main__":
    main()
