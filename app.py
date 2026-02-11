import threading
import webbrowser
import time
from flask import Flask, render_template, jsonify

from detector import detect_objects
from csv_manager import save_to_csv
from drive_uploader import upload_to_drive

app = Flask(__name__)

# ---------------- MAIN PIPELINE ----------------
from datetime import datetime
from detector import detect_objects
from csv_manager import save_to_csv


def run_pipeline():
    session_start_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    print(f"🚀 Detection started at: {session_start_time}")

    # Pass timestamp to detector
    detect_objects(save_to_csv, session_start_time)



'''def run_pipeline():
    print("🚀 Detection started...")

    data = detect_objects()
    print("✅ Detection finished:", data)

    csv_file, session_time = save_to_csv(data)

    try:
        file_id = upload_to_drive(csv_file)
        print("☁️ Uploaded to Google Drive:", file_id)
    except Exception as e:
        print("❌ Google Drive upload failed:", e)

    print("🎯 Session completed:", session_time)'''


# ---------------- ROUTES ----------------

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/start", methods=["POST"])
def start_detection():
    threading.Thread(target=run_pipeline, daemon=True).start()
    return jsonify({"status": "Detection Started"})


def auto_upload_loop():
    while True:
        time.sleep(30)
        try:
            upload_to_drive("data/live_detection.csv")
            print("☁️ Auto uploaded to Drive")
        except:
            pass

threading.Thread(target=auto_upload_loop, daemon=True).start()
# ---------------- AUTO OPEN BROWSER ----------------

def open_browser():
    time.sleep(1)
    webbrowser.open("http://127.0.0.1:5000")


# ---------------- RUN SERVER ----------------

if __name__ == "__main__":
    print("🌐 Server running at: http://127.0.0.1:5000")

    # Open browser automatically
    threading.Thread(target=open_browser).start()

    app.run(host="127.0.0.1", port=5000, debug=False)




'''from flask import Flask, render_template, jsonify
from detector import detect_objects
from csv_manager import save_to_csv
from drive_uploader import upload_to_drive
import threading

app = Flask(__name__)

def run_pipeline():
    data = detect_objects()
    csv_file, session_time = save_to_csv(data)
    file_id = upload_to_drive(csv_file)
    print(f"Session {session_time} uploaded. File ID: {file_id}")

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/start", methods=["POST"])
def start():
    threading.Thread(target=run_pipeline, daemon=True).start()
    return jsonify({"status": "Detection Started"})

if __name__ == "__main__":
    app.run(debug=True, use_reloader=False)'''

