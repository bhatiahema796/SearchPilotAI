
import json
import os
import tempfile
from pathlib import Path

from google.oauth2.service_account import Credentials
from googleapiclient.discovery import build
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")

CREDENTIALS_FILE = BASE_DIR / "integrations" / "google_service_account.json"
SPREADSHEET_ID = os.getenv("GOOGLE_SHEET_ID", "")

SCOPES = [
    "https://www.googleapis.com/auth/spreadsheets",
    "https://www.googleapis.com/auth/drive",
]


def get_sheets_service():
    if not SPREADSHEET_ID:
        raise ValueError("GOOGLE_SHEET_ID is not configured.")

    credentials_json = os.getenv("GOOGLE_SERVICE_ACCOUNT_JSON")
    if credentials_json:
        credentials_info = json.loads(credentials_json)
        credentials = Credentials.from_service_account_info(
            credentials_info,
            scopes=SCOPES,
        )
    elif CREDENTIALS_FILE.exists():
        credentials = Credentials.from_service_account_file(
            str(CREDENTIALS_FILE),
            scopes=SCOPES,
        )
    else:
        raise FileNotFoundError(
            "Configure GOOGLE_SERVICE_ACCOUNT_JSON or add "
            "integrations/google_service_account.json."
        )

    return build("sheets", "v4", credentials=credentials)


def create_ledger_spreadsheet(title="SearchPilot AI Task Ledger"):
    if CREDENTIALS_FILE.exists():
        credentials = Credentials.from_service_account_file(
            str(CREDENTIALS_FILE),
            scopes=SCOPES,
        )
    else:
        credentials_json = os.getenv("GOOGLE_SERVICE_ACCOUNT_JSON")
        if not credentials_json:
            raise FileNotFoundError(
                "Configure GOOGLE_SERVICE_ACCOUNT_JSON or add "
                "integrations/google_service_account.json."
            )
        credentials = Credentials.from_service_account_info(
            json.loads(credentials_json),
            scopes=SCOPES,
        )

    sheets = build("sheets", "v4", credentials=credentials)
    spreadsheet = sheets.spreadsheets().create(
        body={
            "properties": {"title": title},
            "sheets": [{"properties": {"title": "Sheet1"}}],
        }
    ).execute()
    spreadsheet_id = spreadsheet["spreadsheetId"]

    owner_email = os.getenv("GMAIL_TO") or os.getenv("GMAIL_ADDRESS")
    if owner_email:
        drive = build("drive", "v3", credentials=credentials)
        drive.permissions().create(
            fileId=spreadsheet_id,
            sendNotificationEmail=True,
            body={
                "type": "user",
                "role": "writer",
                "emailAddress": owner_email,
            },
        ).execute()

    return spreadsheet_id


def setup_headers():
    service = get_sheets_service()

    values = [[
        "Task ID",
        "Timestamp",
        "Assigned By",
        "Agent Name",
        "Task Description",
        "Priority",
        "Status",
        "Output / Result Link",
        "Completion Time",
        "Deadline",
    ]]

    service.spreadsheets().values().update(
        spreadsheetId=SPREADSHEET_ID,
        range="Sheet1!A1:J1",
        valueInputOption="RAW",
        body={"values": values}
    ).execute()

    print("Google Sheets headers verified successfully.")


def log_activity(timestamp, agent_name, task_performed, output_status):
    service = get_sheets_service()

    values = [[
        timestamp,
        agent_name,
        task_performed,
        output_status
    ]]

    service.spreadsheets().values().append(
        spreadsheetId=SPREADSHEET_ID,
        range="Sheet1!A:D",
        valueInputOption="USER_ENTERED",
        insertDataOption="INSERT_ROWS",
        body={"values": values}
    ).execute()

    print(f"Google Sheets log saved: {agent_name}")


def log_task(
    task_id,
    timestamp,
    assigned_by,
    agent_name,
    description,
    priority,
    status,
    result_link="",
    completion_time="",
    deadline="",
):
    """Create or update one ledger row for a task."""
    service = get_sheets_service()
    values = [[
        task_id,
        timestamp,
        assigned_by,
        agent_name,
        description,
        priority,
        status,
        result_link,
        completion_time,
        deadline,
    ]]
    response = service.spreadsheets().values().get(
        spreadsheetId=SPREADSHEET_ID,
        range="Sheet1!A2:J",
    ).execute()
    rows = response.get("values", [])
    row_number = next(
        (
            index + 2
            for index, row in enumerate(rows)
            if row and row[0] == task_id
        ),
        None,
    )

    if row_number:
        service.spreadsheets().values().update(
            spreadsheetId=SPREADSHEET_ID,
            range=f"Sheet1!A{row_number}:J{row_number}",
            valueInputOption="USER_ENTERED",
            body={"values": values},
        ).execute()
    else:
        service.spreadsheets().values().append(
            spreadsheetId=SPREADSHEET_ID,
            range="Sheet1!A:J",
            valueInputOption="USER_ENTERED",
            insertDataOption="INSERT_ROWS",
            body={"values": values},
        ).execute()


def read_task_ledger():
    service = get_sheets_service()
    response = service.spreadsheets().values().get(
        spreadsheetId=SPREADSHEET_ID,
        range="Sheet1!A2:J",
    ).execute()
    headers = [
        "Task ID",
        "Timestamp",
        "Assigned By",
        "Agent Name",
        "Task Description",
        "Priority",
        "Status",
        "Output / Result Link",
        "Completion Time",
        "Deadline",
    ]
    return [
        dict(zip(headers, row + [""] * (len(headers) - len(row))))
        for row in response.get("values", [])
    ]
