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
        "company_name": "Aaron Overhead Doors",
        "contact": "Operations & Fleet Management",
        "email": "sales@aaronoverheaddoors.com",
        "website": "https://aaronoverheaddoors.com",
        "reason": "Premier Buford / Suwanee / Gwinnett & North Atlanta garage door installation and service fleet (right next door to our Lawrenceville shop) needing grease-hiding dark 50/50 tech tees, unheated-garage winter hoodies, and estimator performance polos.",
        "logo_override_url": "https://cdn-ilecplf.nitrocdn.com/QmvxVNQJKmmPXleWMXjwFGjWuzaveJbr/assets/images/optimized/rev-3886e96/aaronoverheaddoors.com/wp-content/uploads/2026/01/AOD-Dark-Text-Transparent-BG-330x86.png",
        "garment_choice": "black_tee",
        "placement": "center"
    },
    {
        "company_name": "All Four Seasons Garage Doors",
        "contact": "Fleet & Service Operations Team",
        "email": "info@all4seasonsgarages.com",
        "website": "https://www.all4seasonsgarages.com",
        "reason": "Major 25-year Metro Atlanta, Marietta & Alpharetta garage door repair and installation fleet needing track-snag-free Commercial Ultra HD DTF tech pocket tees, winter fleet crewnecks/hoodies, and sales consultant polos.",
        "logo_override_url": "https://www.all4seasonsgarages.com/logo.png",
        "garment_choice": "black_tee",
        "placement": "center"
    },
    {
        "company_name": "North Georgia Replacement Windows",
        "contact": "Installation & Sales Operations",
        "email": "info@ngwindows.com",
        "website": "https://www.ngwindows.com",
        "reason": "Leading Roswell / Alpharetta / Metro Atlanta residential window and door replacement company needing sharp in-home design consultant polos, abrasion-resistant installer tees, and winter project hoodies with zero hidden setup fees.",
        "logo_override_url": "https://octanecdn.com/ngwindowsnew/ngwindowsnew_829196717.png",
        "garment_choice": "black_tee",
        "placement": "center"
    },
    {
        "company_name": "Siding Depot",
        "contact": "Marietta Showroom & Crew Operations",
        "email": "office@sidingdepot.com",
        "website": "https://www.sidingdepot.com",
        "reason": "Established Marietta / Metro Atlanta James Hardie Elite exterior siding, replacement windows, and doors contractor needing long-sleeve trim-guard crew shirts, estimator polos, and heavyweight winter hoodies.",
        "logo_override_url": "https://www.sidingdepot.com/assets/logo-sidingdepot-BJ_-4xYX.webp",
        "garment_choice": "black_tee",
        "placement": "center"
    },
    {
        "company_name": "M&M Home Exteriors",
        "contact": "Project Management & Crew Team",
        "email": "info@sidingatlanta.com",
        "website": "https://www.sidingatlanta.com",
        "reason": "Full-service Metro Atlanta siding, replacement window, gutter, and exterior remodeling crew needing unified high-contrast jobsite tees, winter fleet hoodies, and fast no-minimum new-hire uniform replenishment.",
        "logo_override_url": "https://www.sidingatlanta.com/wp-content/uploads/2018/04/hero-logo.png",
        "garment_choice": "black_tee",
        "placement": "center"
    }
]

def main():
    today_label = "dec16"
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

    archive_path = os.path.join(PROJECT_ROOT, "scripts", "dec16_b2b_mockups.json")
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
