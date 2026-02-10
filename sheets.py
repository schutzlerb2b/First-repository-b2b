"""Google Sheets integration — appends quiz submissions as new rows."""

import os
import json
import logging
from datetime import datetime, timezone

import gspread
from google.oauth2.service_account import Credentials

logger = logging.getLogger(__name__)

SCOPES = [
    "https://www.googleapis.com/auth/spreadsheets",
    "https://www.googleapis.com/auth/drive",
]

# Column order written to the sheet.
COLUMNS = [
    "timestamp",
    "name",
    "age_range",
    "location",
    "occupation",
    "morning",
    "flavor",
    "caffeine",
    "stress",
    "season",
    "social",
    "tea_result",
]


def _get_client() -> gspread.Client:
    """Build an authorized gspread client from a service-account JSON file."""
    creds_path = os.environ.get("GOOGLE_CREDENTIALS_PATH", "credentials.json")

    # Support passing credentials JSON directly via env var (useful for deployment).
    creds_json = os.environ.get("GOOGLE_CREDENTIALS_JSON")
    if creds_json:
        info = json.loads(creds_json)
        creds = Credentials.from_service_account_info(info, scopes=SCOPES)
    else:
        creds = Credentials.from_service_account_file(creds_path, scopes=SCOPES)

    return gspread.authorize(creds)


def _ensure_header(worksheet):
    """Write header row if the sheet is empty."""
    if worksheet.row_count == 0 or worksheet.cell(1, 1).value is None:
        worksheet.update("A1", [COLUMNS])


def append_submission(answers: dict, tea_result: str) -> bool:
    """Append a quiz submission row to the configured Google Sheet.

    Parameters
    ----------
    answers : dict
        Form field values keyed by field name.
    tea_result : str
        The matched tea name.

    Returns
    -------
    bool
        True if the row was written successfully, False otherwise.
    """
    sheet_id = os.environ.get("GOOGLE_SHEET_ID")
    if not sheet_id:
        logger.warning("GOOGLE_SHEET_ID not set — skipping sheet write.")
        return False

    try:
        client = _get_client()
        spreadsheet = client.open_by_key(sheet_id)
        worksheet = spreadsheet.sheet1
        _ensure_header(worksheet)

        row = [
            datetime.now(timezone.utc).isoformat(),
            answers.get("name", ""),
            answers.get("age_range", ""),
            answers.get("location", ""),
            answers.get("occupation", ""),
            answers.get("morning", ""),
            answers.get("flavor", ""),
            answers.get("caffeine", ""),
            answers.get("stress", ""),
            answers.get("season", ""),
            answers.get("social", ""),
            tea_result,
        ]
        worksheet.append_row(row, value_input_option="USER_ENTERED")
        logger.info("Row appended to Google Sheet.")
        return True
    except Exception:
        logger.exception("Failed to write to Google Sheet.")
        return False
