import re   # tool for matching text patterns
import sys  # lets us read what the user typed after the script name

DEFAULT_LOG = "sample_auth.log"

# The pattern a GOOD line must match. Example:
# 2026-12-18 09:14:03 user=alice ip=192.168.1.10 status=SUCCESS
# (?P<name>...) = grab this piece and give it a name
LINE_PATTERN = re.compile(
    r"^(?P<timestamp>\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}) "  # date + time
    r"user=(?P<username>\S+) "                               # any text until a space
    r"ip=(?P<ip>\d{1,3}(?:\.\d{1,3}){3}) "                   # 4 numbers with dots
    r"status=(?P<status>SUCCESS|FAILED)$"                    # one of these two words
)


def parse_line(line):
    """Check one line against the pattern.
    Good line -> returns a dictionary like {"timestamp": ..., "username": ...}
    Bad line  -> returns None (meaning "nothing")."""
    match = LINE_PATTERN.match(line.strip())
    if match:
        return match.groupdict()
    return None


def main():
    # Use the file name the user typed, or the default one
    log_file = sys.argv[1] if len(sys.argv) > 1 else DEFAULT_LOG

    entries = []      # list that will hold one dictionary per good line
    total_lines = 0   # how many lines we read
    skipped = 0       # how many bad lines we skipped

    try:
        with open(log_file, "r") as f:
            for line in f:                      # read one line at a time
                total_lines += 1
                print(line.rstrip("\n"))        # print the line

                entry = parse_line(line)        # try to extract the 4 fields
                if entry is None:               # line didn't match the pattern
                    skipped += 1                # count it...
                    continue                    # ...and move on to the next line
                entries.append(entry)           # good line: save it in the list
    except FileNotFoundError:
        print(f"Error: file '{log_file}' not found.")
        sys.exit(1)

    # Count successes and failures from the saved dictionaries
    successes = sum(1 for e in entries if e["status"] == "SUCCESS")
    failures = sum(1 for e in entries if e["status"] == "FAILED")

    print("\n===== Summary =====")
    print(f"Total lines:         {total_lines}")
    print(f"Successful logins:   {successes}")
    print(f"Failed logins:       {failures}")
    print(f"Skipped (no match):  {skipped}")


# Only run main() when this file is run directly
if __name__ == "__main__":
    main()
