import os, time, zipfile
from datetime import datetime

UPLOAD_DIR = "/mnt/vol1/images/logs"
ARCHIEVE_DIR = "/mnt/vol2/Backup"
REPORT_FILE = "/mnt/vol1/daily_report.txt"

DAY_7 = 7*24*60*60
DAY_30 = 30*24*60*60

now = time.time()

zipped_files = []
deleted_archieves = []

os.makedirs(ARCHIEVE_DIR, exist_ok=True)

for file_name in os.listdir(UPLOAD_DIR):
    file_path = os.path.join(UPLOAD_DIR, file_name)

    if not os.path.isfile(file_path):
        continue

    file_age = now - os.path.getmtime(file_path)

    if file_age > DAY_7:
        zip_name = file_name + ".zip"
        zip_path = os.path.join(ARCHIEVE_DIR, zip_name)

        with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as zipf:
            zipf.write(file_path, arcname=file_name)

        os.remove(file_path)
        zipped_files.append(file_name)

# Dlt files from archieve directory
for archieve in os.listdir(ARCHIEVE_DIR):
    archieve_path = os.path.join(ARCHIEVE_DIR, archieve)

    if not archieve.endswith(".zip"):
        continue

    archieve_age = now - os.path.getmtime(archieve_path)

    if archieve_age > DAY_30:
        os.remove(archieve_path)
        deleted_archieves.append(archieve)

# Daily Report

with open(REPORT_FILE, "a") as report:
    report.write("\n")
    report.write(f"Report Date : {datetime.now()}\n")
    report.write(f"Zipped Files ({len(zipped_files)})\n")
    for f in zipped_files:
        report.write(f" - {f}\n")

    report.write(f"Deleted Archieves ({len(deleted_archieves)}):\n")
    for f in deleted_archieves:
        report.write(f" - {f}\n")
