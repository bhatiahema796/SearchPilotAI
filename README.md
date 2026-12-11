\# SearchPilot AI

\### SEO \& AEO Automation Agency



\## 1. Project Overview



SearchPilot AI is a custom Python-based AI agency that automates SEO and Answer Engine Optimization (AEO) tasks using eight specialized AI employees.



A Project Manager coordinates employee tasks, while a Quality Auditor reviews their reports before approval.



\## 2. AI Employees



1\. Project Manager

2\. Keyword Researcher

3\. SEO Content Writer

4\. Technical SEO Auditor

5\. AEO Specialist

6\. Competitor Analyst

7\. Performance Analyst

8\. Quality Auditor



\## 3. Main Features



\- AI-powered employee task execution.

\- Automated task assignment and coordination.

\- Quality review and revision workflow.

\- Employee activity logging.

\- Google Sheets activity tracking.

\- Automated Gmail daily performance reports.

\- Streamlit management dashboard.

\- Local JSON task and activity records.



\## 4. Technology Stack



\- Python

\- Streamlit

\- OpenRouter API

\- Google Sheets API

\- Gmail SMTP

\- JSON

\- Git and GitHub



\## 5. Project Structure



\- `main.py` - Main application entry point.

\- `employees/` - Employee instructions and workflows.

\- `shared/` - AI engine, task manager and employee runner.

\- `dashboard/` - Streamlit dashboard.

\- `integrations/` - Google Sheets and Gmail integrations.

\- `config/` - Agency configuration.

\- `data/` - Task records and history.

\- `logs/` - Employee activity logs.

\- `reports/` - Employee reports and quality reviews.

\- `.installed.json` - Custom project installation manifest.

\- `requirements.txt` - Python dependencies.

\- `.env.example` - Environment variable template.



## 6. Installation and Setup

### Step 1: Clone the Repository

```bash
git clone https://github.com/bhatiahema796/SearchPilotAI.git
cd SearchPilotAI
```

### Step 2: Create a Virtual Environment

```bash
python -m venv .venv
```

### Step 3: Activate the Environment

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### Step 4: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 5: Configure Environment Variables

Create a `.env` file using `.env.example` as a template.

Copy `.env.example` to `.env`, then configure the Boss login, OpenRouter,
Google Sheets, and Gmail values. Never upload `.env` or the service-account
JSON to GitHub.

### Step 6: Run the Agency

```bash
python main.py
```

### Step 7: Launch the Dashboard

```bash
.\.venv\Scripts\python.exe -m streamlit run dashboard/app.py
```

## 7. Google Sheets ledger

1. Create a Google Sheet and copy its spreadsheet ID.
2. Share the sheet with the Google service account email.
3. Set `GOOGLE_SHEET_ID`.
4. Set `GOOGLE_SERVICE_ACCOUNT_JSON` to the full service-account JSON, or place
   the JSON at `integrations/google_service_account.json` for local development.
5. Run `python -c "from integrations.google_sheets import setup_headers; setup_headers()"`.

The ledger uses these columns:

`Task ID | Timestamp | Assigned By | Agent Name | Task Description | Priority | Status | Output / Result Link | Completion Time | Deadline`

## 8. Daily email automation

Run `python integrations/email_report.py` to send the live ledger report.
The included GitHub Actions workflow runs it daily at 08:00 UTC and supports
manual runs. Add the required values as GitHub Actions secrets:

- `GOOGLE_SHEET_ID`
- `GOOGLE_SERVICE_ACCOUNT_JSON`
- `GMAIL_ADDRESS`
- `GMAIL_APP_PASSWORD`
- `GMAIL_TO`

For local scheduled execution, run `daily_email.bat` from Windows Task Scheduler.

## 9. Public deployment

### Render

1. Push the repository to GitHub.
2. Create a Render Blueprint from `render.yaml`.
3. Add the secret environment variables shown in the Blueprint.
4. Use the generated public URL as the submission URL.

### Streamlit Community Cloud

1. Create a Streamlit app from the repository with main file
   `dashboard/app.py`.
2. Copy `.streamlit/secrets.toml.example` into Streamlit Secrets and replace
   every placeholder.
3. Deploy and verify the public URL.

The app uses `SEARCHPILOT_DB_PATH` for persistent storage. On Render, the
provided disk is mounted at `/var/data`.

## 10. Security

- API keys and passwords are stored in the local `.env` file.
- Google Service Account credentials are stored separately.
- Sensitive files are excluded using `.gitignore`.
- `.env.example` contains placeholders only.

## Boss Command Center

The dashboard provides Boss login, task assignment, live task filtering,
employee status cards, per-employee reports, CSV exports, ledger-backed chat,
and saved chat history.

Set `BOSS_USERNAME` and `BOSS_PASSWORD` in your local `.env` file before
launching the dashboard. Do not commit the `.env` file or share these values.

## 11. Submission documents

- [Agency proposal](docs/agency_proposal.md)
- [Agency plan](docs/agency_plan.md)
- [Project presentation](docs/SearchPilot_AI_Project_Presentation.pptx)
- [8-minute dashboard demo](docs/SearchPilot_AI_Demo.webm)
- [Dashboard screenshots](docs/screenshots/)
- [Deployment configuration](render.yaml)
- [Daily email workflow](.github/workflows/daily-email.yml)

## 12. Project Objective

To demonstrate a coordinated AI agency in which specialized AI employees perform SEO and AEO tasks, the Project Manager coordinates execution, and the Quality Auditor reviews employee outputs.



Clone the repository:



```bash

git clone YOUR\_GITHUB\_REPOSITORY\_URL

cd SearchPilotAI
