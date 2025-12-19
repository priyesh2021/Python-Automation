import os
import re
import json
import csv
from collections import Counter

LOG_DIR = "./logs"
CSV_OUTPUT = "./output/log_summary.csv"

CUSTOM_REGEX = re.compile(r'\b(client_id:[A-Z0-9]+|[a-f0-9]{16,})\b')

level_count = Counter()
message_count = Counter()
error_name_count = Counter()
regex_matches = []

def process_logs():
    for file in os.listdir(LOG_DIR):
        if not file.endswith(".txt"):
            continue

        file_path = os.path.join(LOG_DIR, file)

        with open(file_path, 'r') as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue

                try:
                    log = json.loads(line)
                except json.JSONDecodeError:
                    continue

                level = log.get("level", "UNKNOWN")
                message = log.get("log_message", "UNKNOWN")

                level_count[level] += 1
                message_count[message] += 1

                description = log.get("description")
                if description:
                    try:
                        desc_json = json.loads(description)
                        error_name = desc_json.get("error_name")
                        if error_name:
                            error_name_count[error_name] += 1
                        
                        regex_matches.extend(CUSTOM_REGEX.findall(description))

                    except json.JSONDecodeError:
                        pass

def print_summary():
    print("\n📊 Log Level Summary")
    print("-" * 40)
    for level, count in level_count.items():
        print(f"{level}: {count}")

    print("\n🔥 Top 10 Log Messages")
    print("-" * 40)
    for msg, count in message_count.most_common(10):
        print(f"{count} - {msg}")

    print("\n🚨 Top Error Names (from description)")
    print("-" * 40)
    for err, count in error_name_count.most_common(10):
        print(f"{count} - {err}")

    if regex_matches:
        print("\n🔍 Regex Extracted Values")
        print("-" * 40)
        for val in set(regex_matches):
            print(val)

def export_csv():
    os.makedirs("output", exist_ok=True)

    with open(CSV_OUTPUT, "w", newline="") as csvfile:
        writer = csv.writer(csvfile)
        writer.writerow(["Type", "Key", "Count"])

        for level, count in level_count.items():
            writer.writerow(["LEVEL", level, count])

        for msg, count in message_count.most_common(10):
            writer.writerow(["MESSAGE", msg, count])

        for err, count in error_name_count.items():
            writer.writerow(["ERROR_NAME", err, count])

    print(f"\n📁 CSV exported to {CSV_OUTPUT}")

if __name__ == "__main__":
    process_logs()
    print_summary()
    export_csv()

            