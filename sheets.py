import os
from dotenv import load_dotenv
from pathlib import Path
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build
from google_auth_oauthlib.flow import InstalledAppFlow
from google.auth.transport.requests import Request
from google.oauth2.service_account import Credentials
from googleapiclient.discovery import build

# Load environment variables
dotenv_path = Path(__file__).resolve().parent / ".env"
if dotenv_path.exists():
    load_dotenv(dotenv_path=dotenv_path)

SPREADSHEET_ID = os.getenv("SHEETS_SPREADSHEET_ID")  # set this in .env
WORKSHEET_NAME = os.getenv("SHEETS_WORKSHEET_NAME", "Invoices")

SCOPES = ["https://www.googleapis.com/auth/spreadsheets"]

def _get_service():
    creds = Credentials.from_service_account_file(
        "service_account.json", 
        scopes=["https://www.googleapis.com/auth/spreadsheets"]
    )
    return build("sheets", "v4", credentials=creds)

def append_invoice_row(fields: dict):
    """
    Appends a single invoice to Google Sheets.
    Line items are flattened into one string.
    """
    service = _get_service()

    # Flatten line items into one cell
    items_str = "; ".join(
        [f"{i['description']} x{i['quantity']} @{i['unit_price']}={i['line_total']}"
         for i in fields.get("line_items", [])]
    )

    values = [[
        fields.get("invoice_number"),
        fields.get("invoice_date"),
        fields.get("vendor"),
        fields.get("subtotal"),
        fields.get("tax"),
        fields.get("total"),
        fields.get("currency"),
        items_str
    ]]

    body = {"values": values}
    range_name = f"{WORKSHEET_NAME}!A:H"
    service.spreadsheets().values().append(
        spreadsheetId=SPREADSHEET_ID,
        range=range_name,
        valueInputOption="USER_ENTERED",
        insertDataOption="INSERT_ROWS",
        body=body
    ).execute()
