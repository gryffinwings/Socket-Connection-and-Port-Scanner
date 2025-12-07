# Socket Connection and Port Scanner

This repository contains two small Python projects that demonstrate basic network security automation using sockets:

- A **TCP port scanner**
- A **TCP client/server** message exchange

These scripts were created as part of a security automation assignment and are designed to show both successful and unsuccessful connection attempts with proper error handling and timestamps.

---

## Files in this repository

- `port_scanner.py` – Interactive TCP port scanner
- `server.py` – Simple TCP server that accepts a single client and echoes messages
- `client.py` – TCP client that connects to the server and sends messages
- `*.jpg` – Screenshots of program execution used for assignment documentation

---

## Port Scanner (`port_scanner.py`)

The port scanner lets the user choose a target host (localhost or an approved test host) and either perform a basic scan of common ports or scan a specific port range. The script reports each port as **OPEN** or **closed** and includes timestamps for when the scan starts and finishes.

### Original version

The original basic scanner was a straightforward loop that:

- Scanned a small set of ports on `127.0.0.1`
- Printed whether each port was open or closed
- Did **not** include timestamps, input validation, or detailed error handling

It was useful as a starting point, but it wasn’t very robust for real troubleshooting or security work.

### Improvements for the midterm

For the midterm submission, the scanner was expanded to be more realistic and fault tolerant:

- Added **timestamped logging** at the start and end of each scan
- Added **input validation** for the port range (non-integer values, invalid ranges, and out-of-bounds ports)
- Added **host selection** (localhost or `scanme.nmap.org` as an approved external test host)
- Implemented **error handling** for:
  - Invalid user input
  - DNS/host resolution problems
  - Other socket-related errors
- Demonstrated both **successful** and **unsuccessful** connection attempts in the screenshots

---

## Client/Server Programs (`server.py` and `client.py`)

The client/server scripts demonstrate a simple TCP message exchange:

- The **server** listens on a chosen port, accepts a connection, receives messages, and logs connection status with timestamps.
- The **client** connects to the server, sends messages, and can request to close the connection.

Both scripts:

- Show a **successful connection** when the server is running
- Show an **unsuccessful connection** when the client runs without the server
- Use basic error handling so that connection failures are handled cleanly instead of crashing

These examples show how Python sockets can be used for simple security automation tasks such as testing connectivity, validating configurations, and capturing useful diagnostic information with timestamps.
