import gspread
from oauth2client.service_account import ServiceAccountCredentials

SCOPE = [
    "https://spreadsheets.google.com/feeds",
    "https://www.googleapis.com/auth/drive",
]

CREDS_FILE = "credentials.json"


def get_client():
    creds = ServiceAccountCredentials.from_json_keyfile_name(CREDS_FILE, SCOPE)
    return gspread.authorize(creds)


def append_row(sheet_name: str, row: list):
    client = get_client()
    sheet = client.open(sheet_name).sheet1
    sheet.append_row(row)