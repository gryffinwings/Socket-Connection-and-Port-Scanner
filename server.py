#!/usr/bin/env python3
"""
CYB 333 Midterm - Part 1
Simple TCP echo server.

This script:
- Listens for a single client connection
- Receives text messages from the client
- Echoes a response back to the client
- Handles errors and shuts down cleanly
"""

import socket
from datetime import datetime

HOST = "127.0.0.1"      # Listen only on localhost
PORT = 5001             # Port to listen on
BUFFER_SIZE = 1024      # Max bytes per recv()
ENCODING = "utf-8"      # Text encoding


def main() -> None:
    """Start the TCP server and handle one client connection."""
    print(f"[{datetime.now()}] Starting server on {HOST}:{PORT}")

    # AF_INET = IPv4, SOCK_STREAM = TCP
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server_sock:
        # Allow quick restart of the server after it closes
        server_sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

        # Bind to address and start listening
        server_sock.bind((HOST, PORT))
        server_sock.listen()
        print("[*] Server listening for incoming connections...")

        try:
            # Block until a client connects
            conn, addr = server_sock.accept()
            with conn:
                print(f"[+] Connection established from {addr}")

                while True:
                    # Receive data from client
                    data = conn.recv(BUFFER_SIZE)
                    if not data:
                        # Empty bytes means the client closed the connection
                        print("[*] Client closed the connection.")
                        break

                    message = data.decode(ENCODING).strip()
                    print(f"[>] Received from client: {message!r}")

                    # Allow client to request clean shutdown
                    if message.lower() in {"quit", "exit"}:
                        response = "Goodbye from server.\n"
                        conn.sendall(response.encode(ENCODING))
                        print("[*] Closing connection on client request.")
                        break

                    # Normal echo-style response
                    response = f"Server received: {message}\n"
                    conn.sendall(response.encode(ENCODING))

        except KeyboardInterrupt:
            print("\n[!] KeyboardInterrupt: shutting down server.")
        except Exception as exc:
            print(f"[!] Unexpected error: {exc!r}")

    print(f"[{datetime.now()}] Server shutdown complete.")


if __name__ == "__main__":
    main()
