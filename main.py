import argparse
from dotenv import load_dotenv
import os
from seo_audit import audit_seo
from accessibility_audit import audit_accessibility
from speed_audit import audit_speed
from report_generator import generate_report

load_dotenv()

OPENAI_API_KEY = os.getenv('OPENAI_API_KEY')

def main(url):
    print(f"Auditing {url}...")
    seo_results = audit_seo(url)
    accessibility_results = audit_accessibility(url)
    speed_results = audit_speed(url)
    report = generate_report(seo_results, accessibility_results, speed_results, OPENAI_API_KEY)
    print(report)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Website Auditor Bot")
    parser.add_argument('--url', required=True, help='URL to audit')
    args = parser.parse_args()
    main(args.url)
