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
        "company_name": "Georgia Classic Pool",
        "contact": "Design & Construction Operations Team",
        "email": "info@georgiaclassicpool.com",
        "website": "https://www.georgiaclassicpool.com",
        "reason": "Award-winning Metro Atlanta luxury custom gunite pool builder (Roswell / Alpharetta / North Atlanta) needing UPF 50+ sun-protective field crew shirts, moisture-wicking designer polos, construction workwear, and seasonal fleece jackets.",
        "logo_override_url": "https://georgiaclassicpool.com/wp-content/uploads/2024/04/gcp-bubble-logo-transparent.png",
        "garment_choice": "black_tee",
        "placement": "center"
    },
    {
        "company_name": "Poolsmith",
        "contact": "Project Management & Field Team",
        "email": "info@poolsmith.com",
        "website": "https://www.poolsmith.com",
        "reason": "Premier Metro Atlanta custom pool builder and outdoor living firm needing chlorine-resistant service crew tees, UPF 50+ sun hoodies for excavation/masonry teams, sales designer polos, and homeowner welcome gear.",
        "logo_override_url": "https://poolsmith.com/wp-content/uploads/2019/01/PoolSmithLogo-500px.png",
        "garment_choice": "black_tee",
        "placement": "center"
    },
    {
        "company_name": "Neptune Pools",
        "contact": "Operations & Construction Leadership",
        "email": "info@neptunepools.com",
        "website": "https://www.neptunepools.com",
        "reason": "High-end Metro Atlanta custom swimming pool designer, builder, and renovation specialist needing breathable jobsite tees, moisture-wicking project manager polos, and durable winter crew sweatshirts.",
        "logo_override_url": "https://www.neptunepools.com/wp-content/uploads/Neptune-Pools-LOGO_edited-01-1.png",
        "garment_choice": "black_tee",
        "placement": "center"
    },
    {
        "company_name": "Sweetwater Pools",
        "contact": "Atlanta Staffing & Aquatic Operations",
        "email": "atlantastaffing@sweetwaterpools.net",
        "website": "https://www.sweetwaterpoolsinc.com",
        "reason": "Major Metro Atlanta HOA aquatic management and lifeguard staffing company (Sandy Springs / Gwinnett / North Metro) needing high-visibility lifeguard tanks, UPF 50+ sun shirts, route technician tees, and supervisor polos.",
        "logo_override_url": "https://sweetwaterpoolsinc.com/wp-content/uploads/2015/03/logo.png",
        "garment_choice": "black_tee",
        "placement": "center"
    },
    {
        "company_name": "Hilltop Pools and Spas",
        "contact": "Kelly & Operations Team",
        "email": "info@hilltoppools.com",
        "website": "https://www.hilltoppools.com",
        "reason": "Historic 50-year Metro Atlanta pool builder, renovation specialist, and retail spa center (Jonesboro / Fayetteville / South Metro) needing retail showroom polos, route maintenance UPF shirts, and construction crew apparel.",
        "logo_override_url": "https://www.hilltoppools.com/wp-content/uploads/2024/04/Asset-11.png",
        "garment_choice": "black_tee",
        "placement": "center"
    }
]

def main():
    today_label = "dec02"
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

    archive_path = os.path.join(PROJECT_ROOT, "scripts", "dec02_b2b_mockups.json")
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
