# Tea Personality Quiz

A web app that asks for demographic and personality data, then rewards you with your perfect tea match. All submissions are stored in a Google Sheet.

## Setup

```bash
# Create a virtual environment and install dependencies
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# Configure environment variables
cp .env.example .env
# Edit .env with your Google credentials and Sheet ID (see below)

# Run the app
python app.py
```

The app will be available at **http://localhost:5000**.

## Google Sheets Integration

To store submissions in a Google Sheet:

1. Go to the [Google Cloud Console](https://console.cloud.google.com/) and create a project.
2. Enable the **Google Sheets API** and **Google Drive API**.
3. Create a **Service Account** under *IAM & Admin > Service Accounts*.
4. Generate a JSON key for the service account and save it as `credentials.json` in the project root.
5. Create a new Google Sheet and share it (as Editor) with the service account's email address.
6. Copy the Sheet ID from the URL (`https://docs.google.com/spreadsheets/d/<SHEET_ID>/edit`) and add it to your `.env` file.

If no Google credentials are configured, the app still works — it just won't persist data.

## How It Works

1. Users answer 10 quick questions (name, age, location, occupation, morning routine, flavor preference, caffeine level, stress, favorite season, social style).
2. A scoring engine matches their answers to one of 10 tea types.
3. The result is revealed with a description of why that tea fits their personality.
4. Every submission is appended as a row in the configured Google Sheet.

## License

[Unlicense](LICENSE) — public domain.
