import re, os

CRON_FILE = "./crons/scheduled_cron-faascron1"

active_crons = 0
per_minute_crons = 0

cron_pattern = re.compile(r'^(\S+)\s+(\S+)\s+(\S+)\s+(\S+)\s+(\S+)\s+.+')

with open(CRON_FILE, 'r') as f:
    for line in f:
        line = line.strip()
        if not line or line.startswith('#'):
            continue

        match = cron_pattern.match(line)
        if not match:
            continue
        
        active_crons += 1

        minute_field = match.group(1)
        if minute_field == '*' or minute_field == '*/1':
            per_minute_crons += 1

print(f"Total Active Crons: {active_crons}")
print(f"Crons Running Every Minute: {per_minute_crons}")