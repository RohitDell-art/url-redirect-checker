import csv
import requests
from datetime import datetime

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

def main():
    csv_file = "Redirect Test Sheet.csv"
    output_file = "redirect_report.html"
    
    results = []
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
    
    generate_html_report(results, output_file)
    
    passed = sum(1 for r in results if r['status'] == 'pass')
    failed = len(results) - passed
    print(f"\nSummary: {passed}/{len(results)} passed")

if __name__ == "__main__":
    main()
