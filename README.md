# URL Redirect Checker

A Python script that tests URL redirects and generates an HTML report with the results.

## Features

- Reads test cases from CSV file
- Checks if source URLs redirect to expected destinations
- Generates a detailed HTML report with pass/fail status
- Supports Power Automate webhook notifications
- Supports email notifications for failures
- Scheduler mode for automated weekly runs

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
- Read URLs from `Redirect Test Sheet.csv`
- Test each redirect
- Generate `redirect_report.html` with results

### Setting Up Your CSV File

The CSV file is not included in the repository (to keep test data private). Each user needs to create their own:

1. Copy the example file:
   ```bash
   cp "Redirect Test Sheet.example.csv" "Redirect Test Sheet.csv"
   ```

2. Edit `Redirect Test Sheet.csv` with your own test URLs

3. The CSV file should have the following columns:
   - `Url` - The source URL to test
   - `Should Redirect To` - The expected destination URL after redirect

The example file shows the format. Your local `Redirect Test Sheet.csv` will not be tracked by Git, so you can modify it without affecting the repository.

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
