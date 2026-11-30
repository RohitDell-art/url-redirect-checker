# URL Redirect Checker

A Python script that tests URL redirects and generates an HTML report with the results.

## Features

- Reads test cases from CSV file
- Checks if source URLs redirect to expected destinations
- Generates a detailed HTML report with pass/fail status

## Prerequisites

- Python 3.6 or higher
- Required Python packages:
  - `requests`

## Installation

1. Clone the repository:
```bash
git clone https://github.com/RohitDell-art/url-redirect-checker.git
cd url-redirect-checker
```

2. Install required packages:
```bash
pip install requests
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

### CSV Format

The CSV file `Redirect Test Sheet.csv` is included in the repository. It should have the following columns:
- `Url` - The source URL to test
- `Should Redirect To` - The expected destination URL after redirect

You can edit this file to add or modify test URLs. Your changes can be committed and shared with others.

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

- If you get "ModuleNotFoundError", install the required packages: `pip install requests`
- If redirects fail, check your network connection and URL accessibility

## License

This project is open source and available for use.
