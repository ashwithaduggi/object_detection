import os
from pydrive2.auth import GoogleAuth
from pydrive2.drive import GoogleDrive

def upload_to_drive(file_path):
    print("☁️ Uploading:", file_path)

    gauth = GoogleAuth()
    gauth.LoadClientConfigFile("client_secrets.json")
    gauth.LoadCredentialsFile("drive_creds.json")

    if gauth.credentials is None:
        gauth.LocalWebserverAuth()
    elif gauth.access_token_expired:
        gauth.Refresh()
    else:
        gauth.Authorize()

    gauth.SaveCredentialsFile("drive_creds.json")
    drive = GoogleDrive(gauth)

    filename = os.path.basename(file_path)

    # 🔍 Search existing file in Drive
    file_list = drive.ListFile({'q': f"title='{filename}' and trashed=false"}).GetList()

    if file_list:
        file = file_list[0]   # Update existing file
        print("♻ Updating existing Drive file")
    else:
        file = drive.CreateFile({'title': filename})
        print("🆕 Creating new Drive file")

    file.SetContentFile(file_path)
    file.Upload()

    print("✅ Drive Updated:", file['id'])



'''def upload_to_drive(file_path):
    print("Uploading:", file_path)

    if not os.path.exists(file_path):
        print("❌ FILE NOT FOUND")
        return

    gauth = GoogleAuth()
    gauth.LoadClientConfigFile("client_secrets.json")
    gauth.LoadCredentialsFile("drive_creds.json")

    if gauth.credentials is None:
        print("🔑 First time login...")
        gauth.LocalWebserverAuth()
    elif gauth.access_token_expired:
        print("♻ Refreshing token...")
        gauth.Refresh()
    else:
        gauth.Authorize()

    gauth.SaveCredentialsFile("drive_creds.json")

    drive = GoogleDrive(gauth)

    filename = os.path.basename(file_path)
    file = drive.CreateFile({'title': filename})
    file.SetContentFile(file_path)
    file.Upload()

    print("✅ Uploaded. File ID:", file['id'])
    if __name__ == "__main__":
        upload_to_drive("data/live_detection.csv")'''


'''import os
from pydrive2.auth import GoogleAuth
from pydrive2.drive import GoogleDrive


def upload_to_drive(file_path):
    print("☁️ Uploading to Google Drive:", file_path)

    # Auth setup
    gauth = GoogleAuth()
    gauth.LoadClientConfigFile("client_secrets.json")

    # Save credentials so login happens only once
    gauth.LoadCredentialsFile("drive_creds.json")

    if gauth.credentials is None:
        gauth.LocalWebserverAuth()   # First time login popup
    elif gauth.access_token_expired:
        gauth.Refresh()
    else:
        gauth.Authorize()

    gauth.SaveCredentialsFile("drive_creds.json")

    drive = GoogleDrive(gauth)

    # Get filename safely (Windows + Linux)
    filename = os.path.basename(file_path)

    file = drive.CreateFile({'title': filename})
    file.SetContentFile(file_path)
    file.Upload()

    print("✅ Uploaded Successfully! File ID:", file['id'])
    return file['id']'''
