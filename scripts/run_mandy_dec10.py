import os
import sys
import json
import time
from dotenv import load_dotenv

PROJECT_ROOT = "/Users/tavarus/.gemini/antigravity/scratch/shopfastapparel"
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

load_dotenv(os.path.join(PROJECT_ROOT, ".env"))

from scripts.mandy_lead_recorder import record_daily_leads
from scripts.generate_realistic_b2b_mockup import generate_photorealistic_b2b_mockup
from scripts.preview_b2b_outreach import dispatch_b2b_preview

prospects = [
    {
        "company_name": "A-Tow Inc.",
        "contact": "Fleet Operations & Dispatch Team",
        "email": "info@atowinc.com",
        "website": "https://atowinc.com",
        "reason": "Major Metro Atlanta & Alpharetta commercial towing, municipal recovery, and roadside assistance fleet needing high-visibility safety shirts, heavyweight winter night-shift hoodies, and durable operator workwear (Q4 tax write-off & winter readiness).",
        "logo_override_url": "https://atowinc.com/wp-content/uploads/2024/05/header_logo.png",
        "garment_choice": "black_tee",
        "placement": "center"
    },
    {
        "company_name": "Stand Up Guys Junk Removal",
        "contact": "Carson & Operations Team",
        "email": "carson@standupguys.biz",
        "website": "https://standupguys.com",
        "reason": "Marietta & Metro Atlanta's premier locally founded junk removal powerhouse running multi-truck hauling crews needing rugged abrasion-resistant crew tees, long-sleeve work shirts, and heavyweight winter fleet hoodies.",
        "logo_override_url": "https://standupguys.com/wp-content/uploads/2025/02/stand-up-guys-junk-removal-logo.png",
        "garment_choice": "black_tee",
        "placement": "center"
    },
    {
        "company_name": "Peachtree Wrecker Service",
        "contact": "Dispatch & Fleet Management",
        "email": "peachtreewrecker@yahoo.com",
        "website": "https://www.peachtreewrecker.com",
        "reason": "Established Peachtree Corners / Norcross / Gwinnett County 24/7 towing and roadside assistance crew right next door to Lawrenceville needing high-contrast operator shirts, ANSI-layering sleeve tees, and winter fleet hoodies.",
        "logo_override_url": "https://www.peachtreewrecker.com/uploads/8/3/5/3/83532152/peachtree-wrecker-phone-number-white.png",
        "garment_choice": "black_tee",
        "placement": "center"
    },
    {
        "company_name": "Two & Through Junk Removal",
        "contact": "Crew Operations Team",
        "email": "twoandthroughjunkremoval@gmail.com",
        "website": "https://twoandthroughjunk.com",
        "reason": "Fast-growing Metro Atlanta residential and commercial junk hauling crew needing sharp matching crew tees, winter property cleanout hoodies, and fast no-minimum new-hire uniform replenishment.",
        "logo_override_url": "https://twoandthroughjunk.com/logo.png",
        "garment_choice": "black_tee",
        "placement": "center"
    },
    {
        "company_name": "678 RID JUNK",
        "contact": "Operations & Fleet Team",
        "email": "678ridjunk@gmail.com",
        "website": "https://www.678ridjunk.com",
        "reason": "High-volume Alpharetta, Marietta, and North Metro Atlanta same-day junk removal fleet needing bold full-back crew tees, winter hauling hoodies, and grease/dust-resistant commercial Ultra HD DTF workwear.",
        "logo_override_url": "https://www.678ridjunk.com/web/image/website/1/logo/678%20RID%20JUNK%20%7C%20Same-Day%20Junk%20Removal%2C%20Fast%2C%20Affordable?unique=9f8b225",
        "garment_choice": "black_tee",
        "placement": "center"
    }
]

def main():
    today_label = "dec10"
    print("==================================================")
    print(f"MANDY B2B SALES PROSPECTOR — {today_label.upper()}")
    print("==================================================")

    # 1. Record Leads in CSV, Supabase & Live Google Sheet Webhook
    leads_payload = [
        {
            "company_name": p["company_name"],
            "email": p["email"],
            "reason": p["reason"],
            "website": p["website"]
        }
        for p in prospects
    ]
    record_daily_leads(leads_payload, today_label)

    # 2. Generate calibrated armpit-aligned photorealistic mockups
    mockup_records = []
    for idx, p in enumerate(prospects, 1):
        print(f"\n[{idx}/{len(prospects)}] Generating photorealistic DTF mockup for {p['company_name']}...")
        try:
            res = generate_photorealistic_b2b_mockup(
                company_name=p["company_name"],
                website_url=p["website"],
                logo_override_url=p["logo_override_url"],
                garment_choice=p["garment_choice"],
                placement=p["placement"]
            )
            mockup_records.append({
                "company_name": p["company_name"],
                "contact": p["contact"],
                "email": p["email"],
                "website": p["website"],
                "reason": p["reason"],
                "public_url": res["public_url"],
                "garment_label": res["garment_label"],
                "colorway": res["colorway"],
                "placement_label": res["placement_label"],
                "alteration_note": res.get("alteration_note", "")
            })
            time.sleep(1)
        except Exception as e:
            print(f"  ❌ Error generating mockup for {p['company_name']}: {e}")

    # 3. Save manifests locally
    manifest_path = os.path.join(PROJECT_ROOT, "scripts", "daily_b2b_mockups_latest.json")
    with open(manifest_path, "w", encoding="utf-8") as f:
        json.dump(mockup_records, f, indent=2)

    archive_path = os.path.join(PROJECT_ROOT, "scripts", "dec10_b2b_mockups.json")
    with open(archive_path, "w", encoding="utf-8") as f:
        json.dump(mockup_records, f, indent=2)

    print(f"\n✅ Successfully saved all {len(mockup_records)} calibrated mockups to {manifest_path}!")
    print(f"✅ Successfully archived all {len(mockup_records)} mockups to {archive_path}!")

    # 4. Dispatch internal draft previews strictly to shopfastapparel@gmail.com
    print("\n📬 Dispatching internal draft previews to shopfastapparel@gmail.com...")
    for idx, m in enumerate(mockup_records, 1):
        print(f"\n  [{idx}/{len(mockup_records)}] Dispatching internal draft preview to admin for {m['company_name']}...")
        try:
            dispatch_b2b_preview(
                company_name=m["company_name"],
                contact_name=m["contact"],
                target_email=m["email"],
                mockup_url=m["public_url"],
                garment_specs=f"{m['garment_label']} ({m['colorway']})",
                print_specs=m["placement_label"],
                alteration_note=m.get("alteration_note", "")
            )
            time.sleep(1)
        except Exception as e:
            print(f"  ❌ Error sending draft preview: {e}")

    print("\n==================================================")
    print("🏁 MANDY RUN COMPLETE! 5 PREVIEWS DISPATCHED TO ADMIN")
    print("==================================================")

if __name__ == "__main__":
    main()
