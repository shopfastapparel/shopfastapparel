import os
import sys
import csv
import json
import time

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

from scripts.send_b2b_outreach_customer import dispatch_b2b_outreach

MANIFESTS = [
    ("nov05", "scripts/nov05_b2b_mockups.json"),
    ("nov18", "scripts/nov18_b2b_mockups.json"),
    ("nov29", "scripts/nov29_b2b_mockups.json"),
    ("dec03", "scripts/dec03_b2b_mockups.json"),
    ("dec05", "scripts/dec05_b2b_mockups.json"),
    ("dec06", "scripts/dec06_b2b_mockups.json"),
    ("dec12", "scripts/dec12_b2b_mockups.json"),
    ("dec14", "scripts/dec14_b2b_mockups.json"),
    ("dec15", "scripts/dec15_b2b_mockups.json"),
    ("dec16", "scripts/dec16_b2b_mockups.json"),
    ("dec17", "scripts/dec17_b2b_mockups.json"),
]

def load_contacted():
    emails = set()
    companies = set()
    path = os.path.join(PROJECT_ROOT, "scripts", "leads_contacted.csv")
    with open(path, "r", encoding="utf-8", errors="ignore") as f:
        reader = csv.reader(f)
        for row in reader:
            if not row:
                continue
            if len(row) >= 1:
                companies.add(row[0].strip().lower())
            if len(row) >= 2:
                emails.add(row[1].strip().lower())
    return emails, companies

def main():
    contacted_emails, contacted_companies = load_contacted()
    queue = []
    skipped = []

    seen_emails = set()
    seen_companies = set()

    for label, rel_path in MANIFESTS:
        full_path = os.path.join(PROJECT_ROOT, rel_path)
        if not os.path.exists(full_path):
            continue
        with open(full_path, "r", encoding="utf-8") as f:
            leads = json.load(f)
        for lead in leads:
            em = lead.get("email", "").strip().lower()
            co = lead.get("company_name", "").strip().lower()
            if em in contacted_emails or co in contacted_companies or em in seen_emails or co in seen_companies:
                skipped.append({"batch": label, "company": lead.get("company_name"), "email": lead.get("email")})
                continue
            seen_emails.add(em)
            seen_companies.add(co)
            queue.append((label, lead))

    print("==================================================")
    print(f"DISPATCHING ALL UNSENT DAILY PROSPECTS — DEC 17, 2026")
    print(f"Queue size: {len(queue)} | Safely skipped (already contacted): {len(skipped)}")
    print("==================================================")

    results = []
    for idx, (label, lead) in enumerate(queue, 1):
        company_name = lead["company_name"]
        contact_name = lead.get("contact", "Team")
        target_email = lead["email"]
        mockup_url = lead["public_url"]
        garment_specs = f"{lead['garment_label']} ({lead['colorway']})"
        print_specs = lead["placement_label"]
        website = lead.get("website", "")
        reason = lead.get("reason", "")
        alteration_note = lead.get("alteration_note", "")

        print(f"\n[{idx}/{len(queue)}] ({label}) Sending to {company_name} <{target_email}>...")
        try:
            res = dispatch_b2b_outreach(
                company_name=company_name,
                contact_name=contact_name,
                target_email=target_email,
                mockup_url=mockup_url,
                garment_specs=garment_specs,
                print_specs=print_specs,
                website=website,
                industry=reason,
                alteration_note=alteration_note
            )
            email_id = res.get("id", res.get("email_id", "N/A")) if isinstance(res, dict) else str(res)
            status = res.get("status", "OK") if isinstance(res, dict) else "OK"
            results.append({
                "batch": label,
                "company": company_name,
                "email": target_email,
                "status": status,
                "resend_id": email_id
            })
        except Exception as e:
            print(f"  ❌ FAILED for {company_name}: {e}")
            results.append({
                "batch": label,
                "company": company_name,
                "email": target_email,
                "status": f"ERROR: {e}",
                "resend_id": "N/A"
            })
        time.sleep(1.5)

    report_path = os.path.join(PROJECT_ROOT, "scripts", "dispatch_all_unsent_dec17_report.json")
    with open(report_path, "w", encoding="utf-8") as f:
        json.dump({"sent": results, "skipped": skipped}, f, indent=2)

    ok_count = sum(1 for r in results if str(r["status"]).lower() in ("success", "ok"))
    print("\n==================================================")
    print(f"🏁 ALL UNSENT DISPATCHES COMPLETE: {ok_count}/{len(results)} SUCCEEDED")
    print(f"Report saved to: {report_path}")
    print("==================================================")

if __name__ == "__main__":
    main()
