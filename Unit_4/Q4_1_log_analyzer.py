# Name: Animesh Bhawnani
# Roll Number: RU-25-10194
# Unit: 4 | Question: 4.1 - Multi-File Log Analyzer and Report Generator

from collections import Counter
from datetime import datetime
from pathlib import Path

folder = Path(__file__).parent
log = folder / "server.log"

events = ["INFO User login successful",
          "INFO User opened dashboard",
          "WARNING Slow database connection",
          "ERROR Database connection failed",
          "INFO User logout successful"]

if not log.exists():
    with open(log, "w") as file:
        for minute in range(20):
            print(f"2026-12-01 09:{minute:02d}:00", events[minute % 5], file=file)

with open(log, "r") as file:
    text = file.read()

levels = Counter()
words = Counter()

for line in text.splitlines():
    date, time, level, message = line.split(maxsplit=3)
    levels[level] += 1
    words.update(message.lower().split())

with open(folder / "report.txt", "w") as file:
    print("SERVER LOG REPORT", file=file)
    print("Total lines:", len(text.splitlines()), file=file)
    print("Total words:", len(text.split()), file=file)
    print("Total characters:", len(text), file=file)

    print("\nSeverity counts", file=file)
    for level in levels:
        print(level, levels[level], file=file)

    print("\nTop 5 message words", file=file)
    for word, count in words.most_common(5):
        print(word, count, file=file)

with open(folder / "audit.txt", "a") as file:
    print(datetime.now(), "- report.txt generated", file=file)

# Display report
with open(folder / "report.txt", "r") as file:
    print(file.read())

print("Saved report.txt and updated audit.txt.")