import os
from pydrive2.auth import GoogleAuth
from pydrive2.drive import GoogleDrive

def upload_to_drive(file_path):
    print("☁️ Uploading:", file_path)

    # Check file exists
    if not os.path.exists(file_path):
        print("❌ FILE NOT FOUND:", file_path)
        return None

    # Auth setup
    gauth = GoogleAuth()
    gauth.LoadClientConfigFile("client_secrets.json")
    gauth.LoadCredentialsFile("drive_creds.json")

    # Login logic
    if gauth.credentials is None:
        print("🔑 First time Google login...")
        gauth.LocalWebserverAuth()
    elif gauth.access_token_expired:
        print("♻ Refreshing token...")
        gauth.Refresh()
    else:
        gauth.Authorize()

    # Save credentials
    gauth.SaveCredentialsFile("drive_creds.json")

    # Connect to Drive
    drive = GoogleDrive(gauth)

    # Upload file
    filename = os.path.basename(file_path)
    file = drive.CreateFile({'title': filename})
    file.SetContentFile(file_path)
    file.Upload()

    print("✅ Uploaded Successfully! File ID:", file['id'])
    return file['id']


# ---------------- TEST UPLOAD ----------------
if __name__ == "__main__":
    upload_to_drive("data/live_detection.csv")
