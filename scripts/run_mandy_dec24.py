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
        "company_name": "Petal & Pond",
        "contact": "Garden Center Leadership & Horticulture Team",
        "email": "info@petalandpond.com",
        "website": "https://petalandpond.com",
        "reason": "Iconic hometown Lawrenceville independent garden center and water-garden destination right in our backyard needing soil-smart earth-tone yard tees, UPF 50+ spring greenhouse shirts, and botanical retail merch printed locally with zero hidden setup fees.",
        "logo_override_url": "https://petalandpond.com/wp-content/uploads/2024/12/Petal-and-Pond-primary-logo-white.png",
        "garment_choice": "black_tee",
        "placement": "center"
    },
    {
        "company_name": "Quail Hollow Nurseries",
        "contact": "Nursery Operations & Wholesale Grower Team",
        "email": "info@quailhollownurseries.com",
        "website": "https://quailhollownurseries.com",
        "reason": "Major Gwinnett County wholesale plant nursery right next door in Dacula/Lawrenceville needing durable UPF 50+ outdoor grower shirts, thorn-safe smooth-knit yard crew tees, and cozy winter greenhouse hoodies with fast local pickup.",
        "logo_override_url": "https://static.wixstatic.com/media/3a72df_5a1a5ec2b74749ed88431984f04c8f51~mv2.png",
        "garment_choice": "black_tee",
        "placement": "center"
    },
    {
        "company_name": "The Victorian Atlanta",
        "contact": "Shop Owners & Botanical Merch Team",
        "email": "hello@thevictorianatlanta.com",
        "website": "https://www.thevictorianatlanta.com",
        "reason": "Beloved Atlanta houseplant boutique (Ponce City Market & East Atlanta) needing soft garment-dyed botanical graphic retail tees, cozy vintage plant-shop crewnecks, and apron-smart staff shirts printed via Commercial Ultra HD DTF with zero hidden setup fees.",
        "logo_override_url": "https://thevictorianatlanta.com/cdn/shop/files/vic-logo_800x.png?v=1672347508",
        "garment_choice": "black_tee",
        "placement": "center"
    },
    {
        "company_name": "Autumn Hill Nursery",
        "contact": "Nursery Management & Seasonal Staff Team",
        "email": "info@autumnhillnursery.com",
        "website": "https://autumnhillnursery.com",
        "reason": "Thriving North Metro Atlanta independent garden center in Woodstock/Canton needing role-coded spring planting crew shirts, breathable UPF 50+ greenhouse tops, and high-margin botanical souvenir tees ahead of spring season.",
        "logo_override_url": "https://www.autumnhillnursery.com/wp-content/uploads/2026/03/AHN-LOGO-March-2026.png",
        "garment_choice": "black_tee",
        "placement": "center"
    },
    {
        "company_name": "Bloom Floral Design",
        "contact": "Cathy Brim & Floral Design Team",
        "email": "bloomfloraldesignatl@gmail.com",
        "website": "https://bloomfloraldesignatl.com",
        "reason": "Upscale Decatur wedding and event floral design studio needing polished black and olive install crew tees, drawcord-free 38F floral-cooler crewnecks, and Valentine's delivery driver apparel with fast Metro Atlanta turnaround.",
        "logo_override_url": "https://static.wixstatic.com/media/63861c_f14a645c8ade4ef6b0fccb7d05e9abb0~mv2.png",
        "garment_choice": "black_tee",
        "placement": "center"
    }
]

def main():
    today_label = "dec24"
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

    archive_path = os.path.join(PROJECT_ROOT, "scripts", "dec24_b2b_mockups.json")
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
