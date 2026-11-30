# URL Redirect Checker - Setup Guide

This guide provides step-by-step instructions for setting up and using the URL Redirect Checker.

## Prerequisites

- Python 3.6 or higher installed on your system
- Git installed (for cloning the repository)
- Internet connection (for testing URL redirects)

## Step 1: Clone the Repository

Clone the repository from GitHub to your local machine:

```bash
git clone https://github.com/RohitDell-art/url-redirect-checker.git
cd url-redirect-checker
```

## Step 2: Install Python Dependencies

Install the required Python packages:

```bash
pip install -r requirements.txt
```

Or install manually:

```bash
pip install requests python-dotenv
```

## Step 3: Review the CSV File

The repository includes a `Redirect Test Sheet.csv` file with sample test URLs. You can:

- **Option A:** Use the existing URLs in the file
- **Option B:** Edit the file to add your own test URLs

### CSV File Format

The CSV file should have the following columns:
- `Url` - The source URL to test
- `Should Redirect To` - The expected destination URL after redirect

Example:
```csv
Url,Should Redirect To
https://outlet.us.dell.com/,https://www.dell.com/en-us/dfh/lp/outlet
https://outlet.euro.dell.com/,https://www.dell.com/en-gb/dfh/lp/outlet
```

### Editing the CSV File

1. Open `Redirect Test Sheet.csv` in a text editor (Notepad, VS Code, etc.)
2. Add or modify URLs as needed
3. Save the file

## Step 4: Run the Redirect Checker

Execute the script to test the redirects:

```bash
python redirect_checker.py
```

The script will:
- Read URLs from `Redirect Test Sheet.csv`
- Test each redirect
- Display results in the console
- Generate an HTML report (`redirect_report.html`)

## Step 5: View the Results

### Console Output

The script displays real-time progress:
```
Checking: https://outlet.us.dell.com/
  [PASS]
Checking: https://outlet.euro.dell.com/
  [PASS]
Summary: 2/2 passed
```

### HTML Report

Open `redirect_report.html` in your web browser to view:
- Summary of total, passed, and failed tests
- Detailed table with all test results
- Color-coded status (green for pass, red for fail)
- Clickable links for all URLs

## Step 6: (Optional) Configure Notifications

### Power Automate Notification

Create a `.env` file in the same directory and add:

```env
POWER_AUTOMATE_URL=https://your-webhook-url
```

### Email Notification (for failures only)

Add to `.env` file:

```env
SMTP_SERVER=smtp.gmail.com
SMTP_PORT=587
SMTP_USERNAME=your-email@gmail.com
SMTP_PASSWORD=your-app-password
FROM_EMAIL=your-email@gmail.com
TO_EMAIL=recipient@example.com
```

## Step 7: (Optional) Scheduler Mode

To run the script automatically every Monday at 5:00 PM:

```bash
python redirect_checker.py --schedule
```

Press Ctrl+C to stop the scheduler.

## Updating the CSV File

To add or modify test URLs:

1. Edit `Redirect Test Sheet.csv`
2. Add your URLs in the format: `Url,Should Redirect To`
3. Save the file
4. Run `python redirect_checker.py` to test

## Committing Changes (Optional)

If you want to share your CSV changes with others:

```bash
git add "Redirect Test Sheet.csv"
git commit -m "Update test URLs"
git push
```

## Troubleshooting

### "ModuleNotFoundError: No module named 'requests'"
Install the required packages:
```bash
pip install requests python-dotenv
```

### "File not found: Redirect Test Sheet.csv"
Ensure you're in the correct directory:
```bash
cd url-redirect-checker
ls
```

### Redirects failing
- Check your network connection
- Verify the URLs are accessible
- Check if the expected redirect URL is correct

### Permission denied on CSV file
- Close the CSV file if it's open in Excel or another program
- Try running the script again

## File Structure

```
url-redirect-checker/
├── .gitignore                  # Files to exclude from Git
├── README.md                   # Main documentation
├── SETUP_GUIDE.md             # This file
├── requirements.txt           # Python dependencies
├── redirect_checker.py        # Main script
├── Redirect Test Sheet.csv    # Test URLs (tracked in Git)
└── redirect_report.html       # Generated report (not tracked)
```

## Support

For issues or questions:
- Check the README.md for additional information
- Review the script comments in redirect_checker.py
- Contact the repository maintainer
