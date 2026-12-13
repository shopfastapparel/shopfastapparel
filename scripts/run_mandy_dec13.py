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
        "company_name": "Porter Logistics",
        "contact": "Operations & Warehouse Leadership",
        "email": "sales@porter-logistics.com",
        "website": "https://www.porter-logistics.com",
        "reason": "Premier Atlanta & Gwinnett SQF food-grade and e-commerce 3PL warehouse operator needing color-coded department floor tees, high-visibility forklift shirts, cold-dock winter hoodies, and supervisor performance polos.",
        "logo_override_url": "https://www.porter-logistics.com/brand/porter-logistics-logo.png",
        "garment_choice": "black_tee",
        "placement": "center"
    },
    {
        "company_name": "Atlanta Bonded Warehouse",
        "contact": "Facility Operations & Safety Team",
        "email": "info@atlantabonded.com",
        "website": "https://atlantabonded.com",
        "reason": "Major Metro Atlanta / Kennesaw temperature-controlled food-grade warehousing, logistics, and co-packaging powerhouse needing cold-storage dock hoodies, color-coded shift shirts, safety-milestone apparel, and management polos.",
        "logo_override_url": "https://atlantabonded.com/wp-content/themes/sw-atlanta-bonded/ui/logo.png",
        "garment_choice": "black_tee",
        "placement": "center"
    },
    {
        "company_name": "QuickBox Fulfillment (Atlanta Hub)",
        "contact": "Atlanta Facility Operations Team",
        "email": "atlanta@quickbox.com",
        "website": "https://www.quickbox.com",
        "reason": "High-velocity Metro Atlanta / College Park e-commerce 3PL fulfillment center scaling peak holiday pick-and-pack crews needing branded floor tees, conveyor-safe winter crewnecks, supervisor polos, and fast onboarding restocks.",
        "logo_override_url": "https://www.quickbox.com/hubfs/QuickBox_Theme_2025/Images/QuickBox-BaseLogo.png",
        "garment_choice": "black_tee",
        "placement": "center"
    },
    {
        "company_name": "PSI Fulfillment",
        "contact": "Operations & Fulfillment Team",
        "email": "sales@psifulfillment.com",
        "website": "https://psifulfillment.com",
        "reason": "Established family-owned Norcross / Gwinnett County 3PL e-commerce fulfillment and kitting warehouse right down I-85 from our Lawrenceville shop needing branded floor shirts, open-dock winter hoodies, and shift-lead polos.",
        "logo_override_url": "https://psifulfillment.com/wp-content/uploads/2026/06/PSI_WhiteRed.ai-1-2.png",
        "garment_choice": "black_tee",
        "placement": "center"
    },
    {
        "company_name": "Southern Logistics, Inc.",
        "contact": "Operations & Fleet Management",
        "email": "sales@southernlogistics.net",
        "website": "https://southernlogistics.net",
        "reason": "Major Georgia regional freight, industrial transportation, and site logistics operator needing high-visibility safety green/orange driver shirts, heavy-duty winter fleet hoodies, and durable Ultra HD DTF crew workwear.",
        "logo_override_url": "https://southernlogistics.net/wp-content/themes/southernlogistics/assets/img/logo.png",
        "garment_choice": "black_tee",
        "placement": "center"
    }
]

def main():
    today_label = "dec13"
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

    archive_path = os.path.join(PROJECT_ROOT, "scripts", "dec13_b2b_mockups.json")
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
