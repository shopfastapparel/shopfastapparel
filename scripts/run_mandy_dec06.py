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
        "company_name": "CrossFit Terminus",
        "contact": "Gym Leadership & Community Team",
        "email": "info@crossfitterminus.com",
        "website": "https://www.crossfitterminus.com",
        "reason": "Flagship West Midtown Atlanta CrossFit gym preparing for January 1 New Year's Transformation Challenge shirts, winter member heavyweight hoodies, coach athletic tees, and competition drop merch.",
        "logo_override_url": "https://crossfitterminus.com/wp-content/uploads/2021/03/TerminusLogo-Primary-FullColor-RGB-1024x580.png",
        "garment_choice": "black_tee",
        "placement": "center"
    },
    {
        "company_name": "CrossFit Rx",
        "contact": "Ownership & Coaching Staff",
        "email": "info@crossfitrx.com",
        "website": "https://www.crossfitrx.com",
        "reason": "Premier East Cobb / Marietta CrossFit and functional fitness community needing soft January New Year's Challenge shirts, winter fleece hoodies, ladies' racerback workout tanks, and coach uniforms.",
        "logo_override_url": "https://images.squarespace-cdn.com/content/v1/633d997d1481e92b25d5f3ca/029e463f-a6cb-4dc8-9890-fbf476a63c29/CFRX+Logo.png",
        "garment_choice": "black_tee",
        "placement": "center"
    },
    {
        "company_name": "Atlanta Barbell",
        "contact": "Strength Coaching & Member Merch Team",
        "email": "atlantabarbell@gmail.com",
        "website": "https://www.atlantabarbellgym.com",
        "reason": "Beloved Decatur / Avondale Estates strength, powerlifting, and Olympic weightlifting gym needing heavyweight 10 oz winter training hoodies, pump cover oversized tees, meet team singlets/warmups, and pro-shop retail drops.",
        "logo_override_url": "https://atlantabarbellgym.com/wp-content/uploads/2024/01/Atlanta-Barbell-Logo.png",
        "garment_choice": "black_tee",
        "placement": "center"
    },
    {
        "company_name": "1858 Athletic Club (CrossFit Alpharetta)",
        "contact": "Club Ownership & Member Experience",
        "email": "info@1858ac.com",
        "website": "https://www.crossfitalpharetta.com",
        "reason": "Premier North Fulton strength and conditioning club in Alpharetta needing January 2027 New Year's member welcome tees, luxury retail winter hoodies, staff performance polos, and community workout gear.",
        "logo_override_url": "https://1858ac.com/wp-content/uploads/2026/01/1858-athletic-club-logo-1.webp",
        "garment_choice": "black_tee",
        "placement": "center"
    },
    {
        "company_name": "CrossFit South Cobb",
        "contact": "Coaching Leadership & Community Team",
        "email": "athletes@crossfitsouthcobb.com",
        "website": "https://crossfitsouthcobb.com",
        "reason": "High-energy Smyrna / Cobb County CrossFit community preparing for January New Year's Kickoff challenges, winter member sweatshirts, moisture-wicking training tees, and CrossFit Open 2027 team shirts.",
        "logo_override_url": "https://crossfitsouthcobb.com/wp-content/uploads/2024/09/transparent-background-logo.webp",
        "garment_choice": "black_tee",
        "placement": "center"
    }
]

def main():
    today_label = "dec06"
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

    archive_path = os.path.join(PROJECT_ROOT, "scripts", "dec06_b2b_mockups.json")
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
