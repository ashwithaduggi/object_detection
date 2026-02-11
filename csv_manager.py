import os
import csv
from drive_uploader import upload_to_drive

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")

def save_to_csv(data, session_time):
    os.makedirs(DATA_DIR, exist_ok=True)

    filename = os.path.join(DATA_DIR, "live_detection.csv")

    file_exists = os.path.exists(filename)

    with open(filename, "a", newline="") as f:   # ✅ APPEND MODE
        writer = csv.writer(f)

        # Write header ONLY once
        if not file_exists:
            writer.writerow(["Session Time", "Object Name", "Count"])

        # Append new rows
        for obj, count in data.items():
            writer.writerow([session_time, obj, count])

    print("✅ Data appended to CSV:", filename)

    # Upload updated file
    try:
        upload_to_drive(filename)
    except Exception as e:
        print("❌ Drive upload failed:", e)

    return filename, session_time





'''import os
import csv
from datetime import datetime
from drive_uploader import upload_to_drive   # IMPORT UPLOADER

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")

def save_to_csv(data, session_time):
    os.makedirs(DATA_DIR, exist_ok=True)

    filename = os.path.join(DATA_DIR, "live_detection.csv")

    # ✅ Check if file already exists
    file_exists = os.path.isfile(filename)

    # ✅ Open in APPEND mode
    with open(filename, "a", newline="") as f:
        writer = csv.writer(f)

        # Write header only once
        if not file_exists:
            writer.writerow(["Session Time", "Object Name", "Count"])

        # Append new data
        for obj, count in data.items():
            writer.writerow([session_time, obj, count])

    print("✅ CSV UPDATED (appended):", filename)

    # 🔥 AUTO UPLOAD TO GOOGLE DRIVE
    try:
        upload_to_drive(filename)
    except Exception as e:
        print("❌ Drive upload failed:", e)

    return filename, session_time'''




'''import os
import csv
from datetime import datetime
from drive_uploader import upload_to_drive   # IMPORT UPLOADER

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")

def save_to_csv(data, session_time):
    os.makedirs(DATA_DIR, exist_ok=True)

    filename = os.path.join(DATA_DIR, "live_detection.csv")

    with open(filename, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["Session Time", "Object Name", "Count"])

        for obj, count in data.items():
            writer.writerow([session_time, obj, count])

    print("✅ CSV SAVED:", filename)

    # 🔥 AUTO UPLOAD TO GOOGLE DRIVE
    try:
        upload_to_drive(filename)
    except Exception as e:
        print("❌ Drive upload failed:", e)

    return filename, session_time'''



