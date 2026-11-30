import csv
import requests
import os
import smtplib
import time
import pandas as pd
from datetime import datetime
from urllib.parse import urlparse
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from office365.runtime.auth.authentication_context import AuthenticationContext
from office365.sharepoint.client_context import ClientContext

try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass

def is_scheduled_time():
    now = datetime.now()
    return now.weekday() == 0 and now.hour == 17 and now.minute == 0

def check_redirect(source_url, expected_url):
    try:
        response = requests.get(source_url, allow_redirects=True, timeout=10)
        actual_url = response.url
        return actual_url == expected_url, actual_url, None
    except Exception as e:
        return False, None, str(e)

def generate_html_report(results, output_file):
    passed = sum(1 for r in results if r['status'] == 'pass')
    failed = len(results) - passed
    
    html = f"""<!DOCTYPE html>
<html>
<head>
    <title>Redirect Test Report</title>
    <style>
        body {{ font-family: Arial, sans-serif; margin: 20px; }}
        h1 {{ color: #333; }}
        .summary {{ background: #f5f5f5; padding: 15px; border-radius: 5px; margin-bottom: 20px; }}
        .pass {{ color: green; }}
        .fail {{ color: red; }}
        table {{ border-collapse: collapse; width: 100%; }}
        th, td {{ border: 1px solid #ddd; padding: 10px; text-align: left; }}
        th {{ background-color: #4CAF50; color: white; }}
        tr:nth-child(even) {{ background-color: #f2f2f2; }}
        .status-pass {{ background-color: #d4edda; }}
        .status-fail {{ background-color: #f8d7da; }}
    </style>
</head>
<body>
    <h1>Redirect Test Report</h1>
    <p>Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</p>
    
    <div class="summary">
        <p><strong>Total:</strong> {len(results)} | <span class="pass"><strong>Passed:</strong> {passed}</span> | <span class="fail"><strong>Failed:</strong> {failed}</span></p>
    </div>
    
    <table>
        <tr>
            <th>Source URL</th>
            <th>Expected Redirect</th>
            <th>Actual Redirect</th>
            <th>Status</th>
            <th>Error</th>
        </tr>
"""
    for r in results:
        status_class = 'status-pass' if r['status'] == 'pass' else 'status-fail'
        html += f"""
        <tr class="{status_class}">
            <td><a href="{r['source']}" target="_blank">{r['source']}</a></td>
            <td><a href="{r['expected']}" target="_blank">{r['expected']}</a></td>
            <td><a href="{r['actual']}" target="_blank">{r['actual']}</a></td>
            <td><strong>{r['status'].upper()}</strong></td>
            <td>{r['error'] or '-'}</td>
        </tr>
"""
    
    html += """
    </table>
</body>
</html>
"""
    
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write(html)
    print(f"HTML report generated: {output_file}")

def run_scheduler():
    print("Redirect Checker Scheduler Started")
    print("Scheduled to run every Monday at 5:00 PM IST")
    print("Press Ctrl+C to stop the scheduler\n")
    
    last_run_date = None
    
    try:
        while True:
            now = datetime.now()
            current_date = now.date()
            
            if now.weekday() == 0 and now.hour == 17 and now.minute == 0:
                if last_run_date != current_date:
                    print(f"\n{'='*60}")
                    print(f"Scheduled run at {now.strftime('%Y-%m-%d %H:%M:%S')}")
                    print(f"{'='*60}\n")
                    main()
                    last_run_date = current_date
                    print(f"\nNext run: Next Monday at 5:00 PM IST\n")
            
            time.sleep(30)
    except KeyboardInterrupt:
        print("\n\nScheduler stopped by user")

def send_power_automate_notification(results, passed, failed):
    webhook_url = os.environ.get('POWER_AUTOMATE_URL')
    
    if not webhook_url:
        print("Power Automate notification skipped - POWER_AUTOMATE_URL not set in environment")
        return
    
    timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    
    if failed == 0:
        status = "PASS"
        emoji = "✅"
        color = "Good"
    else:
        status = "FAIL"
        emoji = "🚨"
        color = "Attention"
    
    failed_details = []
    for r in results:
        if r['status'] == 'fail':
            failed_details.append({
                "url": r['source'],
                "expected": r['expected'],
                "actual": r['actual'],
                "error": r['error']
            })
    
    payload = {
        "status": status,
        "emoji": emoji,
        "timestamp": timestamp,
        "total": len(results),
        "passed": passed,
        "failed": failed,
        "failed_urls": failed_details,
        "report_path": os.path.abspath('redirect_report.html')
    }
    
    try:
        response = requests.post(webhook_url, json=payload, timeout=10)
        if response.status_code == 200:
            print(f"Power Automate notification sent successfully")
        else:
            print(f"Failed to send Power Automate notification: {response.status_code} - {response.text}")
    except Exception as e:
        print(f"Failed to send Power Automate notification: {e}")

def read_from_sharepoint():
    """Read redirect test data from SharePoint Excel file"""
    sharepoint_url = os.environ.get('SHAREPOINT_URL')
    sharepoint_site = os.environ.get('SHAREPOINT_SITE')
    sharepoint_file = os.environ.get('SHAREPOINT_FILE')
    client_id = os.environ.get('SHAREPOINT_CLIENT_ID')
    client_secret = os.environ.get('SHAREPOINT_CLIENT_SECRET')
    
    # If SharePoint credentials are not set, fall back to local CSV
    if not all([sharepoint_url, sharepoint_site, sharepoint_file, client_id, client_secret]):
        print("SharePoint credentials not configured. Using local CSV file.")
        return None
    
    try:
        # Authenticate with SharePoint
        ctx_auth = AuthenticationContext(sharepoint_url)
        if ctx_auth.acquire_token_for_app(client_id, client_secret):
            ctx = ClientContext(sharepoint_site, ctx_auth)
            
            # Get the file from SharePoint
            file_url = f"/sites/{sharepoint_site}/Shared Documents/{sharepoint_file}"
            file = ctx.web.get_file_by_server_relative_url(file_url)
            
            # Download file content
            file_content = file.read()
            ctx.execute_query()
            
            # Save to temporary file
            temp_file = "temp_redirect_sheet.xlsx"
            with open(temp_file, 'wb') as f:
                f.write(file_content)
            
            # Read Excel file
            df = pd.read_excel(temp_file)
            
            # Clean up temp file
            os.remove(temp_file)
            
            # Convert to list of dictionaries
            data = []
            for _, row in df.iterrows():
                data.append({
                    'Url': row.get('Url', ''),
                    'Should Redirect To': row.get('Should Redirect To', '')
                })
            
            print(f"Successfully loaded {len(data)} URLs from SharePoint")
            return data
        else:
            print("Failed to authenticate with SharePoint")
            return None
    except Exception as e:
        print(f"Error reading from SharePoint: {e}")
        print("Falling back to local CSV file")
        return None

def send_email_notification(results, failed_count):
    smtp_server = os.environ.get('SMTP_SERVER')
    smtp_port = int(os.environ.get('SMTP_PORT', '587'))
    smtp_username = os.environ.get('SMTP_USERNAME')
    smtp_password = os.environ.get('SMTP_PASSWORD')
    from_email = os.environ.get('FROM_EMAIL')
    to_email = os.environ.get('TO_EMAIL')
    
    if not all([smtp_server, smtp_username, smtp_password, from_email, to_email]):
        print("Email notification skipped - missing environment variables")
        return
    
    if failed_count == 0:
        print("All tests passed - no email notification sent")
        return
    
    subject = f"Redirect Test Alert: {failed_count} Failure(s)"
    
    body = f"""
Redirect Test Report - {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

Summary:
- Total: {len(results)}
- Passed: {len(results) - failed_count}
- Failed: {failed_count}

Failed URLs:
"""
    for r in results:
        if r['status'] == 'fail':
            body += f"\n- {r['source']}"
            body += f"\n  Expected: {r['expected']}"
            body += f"\n  Actual: {r['actual']}"
            if r['error']:
                body += f"\n  Error: {r['error']}"
            body += "\n"
    
    body += f"\nPlease check the full report at: redirect_report.html"
    
    msg = MIMEMultipart()
    msg['From'] = from_email
    msg['To'] = to_email
    msg['Subject'] = subject
    msg.attach(MIMEText(body, 'plain'))
    
    try:
        server = smtplib.SMTP(smtp_server, smtp_port)
        server.starttls()
        server.login(smtp_username, smtp_password)
        server.send_message(msg)
        server.quit()
        print(f"Email notification sent to {to_email}")
    except Exception as e:
        print(f"Failed to send email: {e}")

def main():
    csv_file = "Redirect Test Sheet.csv"
    output_file = "redirect_report.html"
    
    # Try to read from SharePoint first
    sharepoint_data = read_from_sharepoint()
    
    results = []
    
    if sharepoint_data:
        # Use data from SharePoint
        for row in sharepoint_data:
            source = str(row['Url']).strip()
            expected = str(row['Should Redirect To']).strip()
            
            if not source or not expected:
                continue
            
            print(f"Checking: {source}")
            is_match, actual, error = check_redirect(source, expected)
            
            results.append({
                'source': source,
                'expected': expected,
                'actual': actual or 'N/A',
                'status': 'pass' if is_match else 'fail',
                'error': error
            })
            
            status = "[PASS]" if is_match else "[FAIL]"
            print(f"  {status}")
            if not is_match:
                print(f"  Expected: {expected}")
                print(f"  Actual: {actual}")
                if error:
                    print(f"  Error: {error}")
    else:
        # Fall back to local CSV file
        if os.path.exists(csv_file):
            with open(csv_file, 'r', encoding='utf-8') as f:
                reader = csv.DictReader(f)
                for row in reader:
                    source = row['Url'].strip()
                    expected = row['Should Redirect To'].strip()
                    
                    print(f"Checking: {source}")
                    is_match, actual, error = check_redirect(source, expected)
                    
                    results.append({
                        'source': source,
                        'expected': expected,
                        'actual': actual or 'N/A',
                        'status': 'pass' if is_match else 'fail',
                        'error': error
                    })
                    
                    status = "[PASS]" if is_match else "[FAIL]"
                    print(f"  {status}")
                    if not is_match:
                        print(f"  Expected: {expected}")
                        print(f"  Actual: {actual}")
                        if error:
                            print(f"  Error: {error}")
        else:
            print(f"Error: CSV file '{csv_file}' not found and SharePoint not configured.")
            return
    
    generate_html_report(results, output_file)
    
    passed = sum(1 for r in results if r['status'] == 'pass')
    failed = len(results) - passed
    print(f"\nSummary: {passed}/{len(results)} passed")
    
    send_power_automate_notification(results, passed, failed)

if __name__ == "__main__":
    import sys
    
    if len(sys.argv) > 1 and sys.argv[1] == "--schedule":
        run_scheduler()
    else:
        main()
