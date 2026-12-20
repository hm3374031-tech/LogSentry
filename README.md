# LogSentry

A small Python learning project that parses authentication logs, which is a core skill for any security analyst.

## Legal and ethical notice

**Scanning or attacking systems you do not own or have written permission to test is illegal.**
This project uses only generated sample logs (`sample_auth.log`). All usernames are made up and all IP addresses are private (`192.168.1.x`). Do not use this project against real systems or real people's data without authorization.

## Files

| File | Purpose |
|---|---|
| `sample_auth.log` | Generated sample login log (60 lines, includes 2 deliberately malformed lines) |
| `logsentry.py` | Reads the log, parses each line, prints a summary |

## Log format

```
YYYY-MM-DD HH:MM:SS user=<username> ip=<ip> status=<SUCCESS|FAILED>
```

Example: `2026-12-18 09:14:03 user=alice ip=192.168.1.10 status=SUCCESS`

## Usage

```
python3 logsentry.py                # uses sample_auth.log
python3 logsentry.py other_file.log # or pass your own file
```

## What it does

1. Opens the log and prints each line.
2. Uses a regular expression to extract timestamp, username, IP and status.
3. Stores each parsed line as a dictionary in a list.
4. Prints a summary: total lines, successful logins, failed logins.
5. Skips lines that do not match the pattern and counts them instead of crashing.
