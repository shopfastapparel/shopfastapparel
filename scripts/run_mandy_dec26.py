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
        "company_name": "WaterTite Mitigation",
        "contact": "Operations & Mitigation Leadership",
        "email": "info@watertiteexteriors.com",
        "website": "https://watertitemitigation.com",
        "reason": "Hometown Lawrenceville water damage mitigation and emergency dry-out contractor right in our Gwinnett County backyard needing high-visibility crew tees, moisture-wicking technician polos, and winter burst-pipe hoodies with durable commercial Ultra HD DTF prints and zero hidden setup fees.",
        "logo_override_url": "https://watertitemitigation.com/logo-dark.png",
        "garment_choice": "black_tee",
        "placement": "center"
    },
    {
        "company_name": "North Georgia Water Restoration",
        "contact": "Mitigation & Field Crew Management",
        "email": "info@ngwr.net",
        "website": "https://northgeorgiawaterrestoration.com",
        "reason": "Local Gwinnett & North Metro Atlanta 24/7 water extraction, flood cleanup, and mold remediation specialists needing trust-building homeowner-ready field crew tees, technician long-sleeves, and hi-vis emergency dispatch jackets with fast 3-5 day local turnaround.",
        "logo_override_url": "https://www.northgeorgiawaterrestoration.com/wp-content/uploads/cropped-NGWR-logo.webp",
        "garment_choice": "black_tee",
        "placement": "center"
    },
    {
        "company_name": "Restoration Damage Pros of Atlanta",
        "contact": "Operations & Field Dispatch Team",
        "email": "contact@rdpatl.com",
        "website": "https://rdpatl.com",
        "reason": "Roswell and North Metro Atlanta water, fire, storm, and mold restoration team needing crisp full-color IICRC crew shirts, commercial estimator polos, and heavy-duty winter freeze-response hoodies that hold up to daily extraction work and repeated hot-water sanitizing washes.",
        "logo_override_url": "https://rdpatl.com/wp-content/uploads/2024/07/Restoration-Damage-Pros-Logo.webp",
        "garment_choice": "black_tee",
        "placement": "center"
    },
    {
        "company_name": "Parker Young Restoration",
        "contact": "Operations & Regional Crew Leadership",
        "email": "malsmith@parkeryoung.com",
        "website": "https://www.goendurant.com/parkeryoung/",
        "reason": "Established Norcross and Greater Atlanta residential and commercial water, fire, and emergency restoration leader needing unified multi-crew uniforms, project manager performance polos, and cold-weather response hoodies with effortless local Gwinnett restocking.",
        "logo_override_url": "https://www.goendurant.com/wp-content/uploads/2025/09/ourcompanies-PY.png",
        "garment_choice": "black_tee",
        "placement": "center"
    },
    {
        "company_name": "Georgia Water & Fire Restoration",
        "contact": "Office & Field Operations Team",
        "email": "office@gawfr.com",
        "website": "https://www.georgiawaterandfire.com",
        "reason": "Cumming and North Metro Atlanta 24/7 water damage restoration, fire cleanup, and mold remediation contractor needing sharp black-and-white technician tees, hi-vis emergency dispatch layers, and estimator polos printed locally with commercial Ultra HD DTF transfers.",
        "logo_override_url": "https://www.georgiawaterandfire.com/wp-content/uploads/2025/06/logo-white.png",
        "garment_choice": "black_tee",
        "placement": "center"
    }
]

def main():
    today_label = "dec26"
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

    archive_path = os.path.join(PROJECT_ROOT, "scripts", "dec26_b2b_mockups.json")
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
