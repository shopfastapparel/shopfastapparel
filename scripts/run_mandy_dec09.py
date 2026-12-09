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
        "company_name": "Hands On Atlanta",
        "contact": "Volunteer Programs & Events Team",
        "email": "hello@handsonatlanta.org",
        "website": "https://www.handsonatlanta.org",
        "reason": "Metro Atlanta's flagship civic volunteer mobilization hub preparing for massive MLK Day of Service 2027 volunteer t-shirt drops, multi-sponsor back grids, site-captain hoodies, and year-round corporate service shirts.",
        "logo_override_url": "https://images.squarespace-cdn.com/content/v1/5939441b1e5b6c8ab18e524f/1615313839090-QN5E64APXN5W3W74A606/logoV_highres.jpg?format=1500w",
        "garment_choice": "black_tee",
        "placement": "center"
    },
    {
        "company_name": "Boys & Girls Clubs of Metro Atlanta",
        "contact": "Marketing & Youth Programs Team",
        "email": "marketing@bgcma.org",
        "website": "https://bgcma.org",
        "reason": "Major 25+ club Metro Atlanta youth development organization (including Lawrenceville / Gwinnett clubs) needing youth field-trip safety tees, staff performance polos, winter hoodies, and sponsor fundraiser shirts.",
        "logo_override_url": "https://bgcma.org/wp-content/uploads/BGCMA-White-log.png",
        "garment_choice": "black_tee",
        "placement": "center"
    },
    {
        "company_name": "North Gwinnett Co-Op",
        "contact": "Operations & Volunteer Leadership",
        "email": "info@northgwinnettcoop.org",
        "website": "https://northgwinnettcoop.org",
        "reason": "Premier Buford / North Gwinnett community ministry running huge holiday meal/toy drives and weekly pantry operations needing volunteer crew tees, winter distribution hoodies, and donor event shirts.",
        "logo_override_url": "https://northgwinnettcoop.org/wp-content/uploads/2016/04/ngco-op_logo.png",
        "garment_choice": "black_tee",
        "placement": "center"
    },
    {
        "company_name": "Lawrenceville Cooperative Ministry",
        "contact": "Director & Volunteer Coordination Team",
        "email": "lawrencevillecoop@gmail.com",
        "website": "https://lawrencevilleco-op.org",
        "reason": "Beloved hometown Lawrenceville community outreach ministry (right in our backyard) needing soft volunteer crew shirts, winter food-drive sweatshirts, and local sponsor fundraiser tees with same-day local pickup.",
        "logo_override_url": "https://lawrencevilleco-op.org/wp-content/uploads/2022/02/Logo1a.png",
        "garment_choice": "black_tee",
        "placement": "center"
    },
    {
        "company_name": "Atlanta Mission",
        "contact": "Community Engagement & Operations Team",
        "email": "info@atlantamission.org",
        "website": "https://atlantamission.org",
        "reason": "Atlanta's largest nonprofit serving neighbors experiencing homelessness needing 5K Race to End Homelessness participant tees, holiday volunteer shirts, campus staff polos, and winter outreach hoodies.",
        "logo_override_url": "https://content.atlantamission.org/content/uploads/2021/06/10123050/atl-mark.png",
        "garment_choice": "black_tee",
        "placement": "center"
    }
]

def main():
    today_label = "dec09"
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

    archive_path = os.path.join(PROJECT_ROOT, "scripts", "dec09_b2b_mockups.json")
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
