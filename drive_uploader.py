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



