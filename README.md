# URL Redirect Checker

A Python script that tests URL redirects and generates an HTML report with the results.

## Features

- Reads test cases from CSV file OR Excel file
- Checks if source URLs redirect to expected destinations
- Generates a detailed HTML report with pass/fail status
- Supports Power Automate webhook notifications
- Supports email notifications for failures
- Scheduler mode for automated weekly runs
- Automatic fallback to CSV if Excel file is not found
- Handles locked Excel files by creating temporary copies

## Prerequisites

- Python 3.6 or higher
- Required Python packages:
  - `requests`
  - `python-dotenv` (optional, for environment variables)

## Installation

1. Clone the repository:
```bash
git clone https://github.com/RohitDell-art/url-redirect-checker.git
cd url-redirect-checker
```

2. Install required packages:
```bash
pip install requests python-dotenv
```

## Usage

### Basic Run

Run the redirect checker:
```bash
python redirect_checker.py
```

This will:
- Read URLs from `Redirect Sheet.xlsx` (if found) or `Redirect Test Sheet.csv` (fallback)
- Test each redirect
- Generate `redirect_report.html` with results

### File Format

The script supports both CSV and Excel files. Place either file in the same directory as the script:

**CSV Format (`Redirect Test Sheet.csv`):**
- Columns: `Url` and `Should Redirect To`

**Excel Format (`Redirect Sheet.xlsx`):**
- Same columns as CSV: `Url` and `Should Redirect To`
- The script will automatically try to read from Excel first, then fall back to CSV
- If the Excel file is locked (open in Excel or syncing), the script creates a temporary copy

Example:
```csv
Url,Should Redirect To
https://outlet.us.dell.com/,https://www.dell.com/en-us/dfh/lp/outlet
https://outlet.euro.dell.com/,https://www.dell.com/en-gb/dfh/lp/outlet
```

### Scheduler Mode

Run the script in scheduler mode to execute automatically every Monday at 5:00 PM:
```bash
python redirect_checker.py --schedule
```

Press Ctrl+C to stop the scheduler.

## Environment Variables (Optional)

Create a `.env` file in the same directory to configure notifications:

### Power Automate Notification
```
POWER_AUTOMATE_URL=https://your-webhook-url
```

### Email Notification (for failures only)
```
SMTP_SERVER=smtp.gmail.com
SMTP_PORT=587
SMTP_USERNAME=your-email@gmail.com
SMTP_PASSWORD=your-app-password
FROM_EMAIL=your-email@gmail.com
TO_EMAIL=recipient@example.com
```

## Output

The script generates an HTML report (`redirect_report.html`) with:
- Summary of total, passed, and failed tests
- Detailed table with:
  - Source URL
  - Expected Redirect
  - Actual Redirect
  - Status (PASS/FAIL)
  - Error details (if any)

## Troubleshooting

- If you get "ModuleNotFoundError", install the required packages: `pip install requests python-dotenv`
- If redirects fail, check your network connection and URL accessibility
- For scheduler mode, ensure your system is running at the scheduled time

## License

This project is open source and available for use.
