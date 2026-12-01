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
        "company_name": "Arrow Exterminators",
        "contact": "Operations & Fleet Uniform Team",
        "email": "info@arrowexterminators.com",
        "website": "https://www.arrowexterminators.com",
        "reason": "Atlanta-headquartered premier pest control and wildlife management leader (Sandy Springs / Perimeter) needing snag-resistant field technician polos, moisture-wicking summer service tees, crawlspace workwear, and winter fleet jackets.",
        "logo_override_url": "https://api.arrowexterminators.com/wp-content/uploads/2026/03/Arrow-62.png",
        "garment_choice": "black_tee",
        "placement": "center"
    },
    {
        "company_name": "Northwest Exterminating",
        "contact": "Field Operations & Purchasing Team",
        "email": "customercare@callnorthwest.com",
        "website": "https://www.callnorthwest.com",
        "reason": "75-year Metro Atlanta pest management powerhouse headquartered in Marietta needing durable service technician performance polos, attic/crawlspace pocket tees, branch manager gear, and community event apparel.",
        "logo_override_url": "https://www.callnorthwest.com/wp-content/uploads/2026/04/75-yrs-logo-w_green-2.png",
        "garment_choice": "black_tee",
        "placement": "center"
    },
    {
        "company_name": "Peachtree Pest Control",
        "contact": "Branch Management & Uniform Team",
        "email": "customerservice@pestban.com",
        "website": "https://www.peachtreepestcontrol.com",
        "reason": "Leading Metro Atlanta residential and commercial pest control provider (Peachtree Corners / Gwinnett & Fulton) needing breathable route technician shirts, termite crew workwear, sales inspector polos, and fleece outerwear.",
        "logo_override_url": "https://www.peachtreepestcontrol.com/wp-content/uploads/2016/12/ppc-greensky-new-logo-white200x64.png",
        "garment_choice": "black_tee",
        "placement": "center"
    },
    {
        "company_name": "Active Pest Control",
        "contact": "Operations & Technician Team",
        "email": "customerservice@activepestcontrol.com",
        "website": "https://www.activepestcontrol.com",
        "reason": "Fast-growing Metro Atlanta and South Metro pest and wildlife control leader based in McDonough needing high-durability technician polos, mosquito/lawn crew moisture-wicking tees, and seasonal hooded sweatshirts.",
        "logo_override_url": "https://activepestcontrol.com/wp-content/uploads/2022/01/active-logo-blue.webp",
        "garment_choice": "black_tee",
        "placement": "center"
    },
    {
        "company_name": "Zone Home Solutions",
        "contact": "Management & Field Crew Operations",
        "email": "info@zonehomesolutions.com",
        "website": "https://www.zonehomesolutions.com",
        "reason": "Local Gwinnett County multi-division home services leader in Buford (Zone Pest Solutions, Zone HVAC, Zone Water) needing unified technician uniforms, stain-resistant field tees, inspector polos, and cold-weather crew fleece.",
        "logo_override_url": "https://www.zonehomesolutions.com/wp-content/uploads/2026/04/zone-pest-logo-2024-white-resized.png",
        "garment_choice": "black_tee",
        "placement": "center"
    }
]

def main():
    today_label = "dec01"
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

    archive_path = os.path.join(PROJECT_ROOT, "scripts", "dec01_b2b_mockups.json")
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
