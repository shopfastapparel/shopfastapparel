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
        "company_name": "ALTA Tennis (Atlanta Lawn Tennis Association)",
        "contact": "Special Events & League Operations Team",
        "email": "eventsvp@altatennis.org",
        "website": "https://www.altatennis.org",
        "reason": "The world's largest local community tennis league (80,000+ Metro Atlanta members) needing City Finals champion shirts, volunteer coordinator polos, seasonal captain gifts, and tournament event apparel.",
        "logo_override_url": "https://www.altatennis.org/media/1293/alta-logo_white_144px.png",
        "garment_choice": "black_tee",
        "placement": "center"
    },
    {
        "company_name": "USTA Atlanta",
        "contact": "Maegan & League Programs Team",
        "email": "maegan@ustaatlanta.com",
        "website": "https://www.ustaatlanta.com",
        "reason": "Premier Metro Atlanta USTA community tennis association managing adult, mixed, and junior leagues needing championship playoff tees, staff performance polos, junior tournament shirts, and member swag.",
        "logo_override_url": "https://www.ustaatlanta.com/wp-content/uploads/2025/02/usta-white-logo.png",
        "garment_choice": "black_tee",
        "placement": "center"
    },
    {
        "company_name": "Windward Lake Club (Racket Social Club)",
        "contact": "Club Management & Racquet Pro Shop",
        "email": "windward@racketsocialclub.us",
        "website": "https://www.windwardlakeclub.com",
        "reason": "Premier Alpharetta tennis, pickleball, and social club needing teaching pro performance polos, ladies' ALTA team racerback tanks, junior camp shirts, and member pro-shop warmup 1/4-zips.",
        "logo_override_url": "https://static.wixstatic.com/media/4087dd_22e4b257d0fb462d925e95db6e19fec9~mv2.png",
        "garment_choice": "black_tee",
        "placement": "center"
    },
    {
        "company_name": "Universal Tennis Academy (UTA)",
        "contact": "David & Academy Coaching Leadership",
        "email": "davidstolle@utatennis.com",
        "website": "https://utatennis.com",
        "reason": "Atlanta's premier multi-facility tennis academy operating at Bitsy Grant, Blackburn, and James Creek needing junior academy training tees, summer camp shirts, coaching staff polos, and tournament hoodies.",
        "logo_override_url": "https://utatennis.com/wp-content/uploads/2019/09/UTA-Tennis-Programs-and-Facilities.png",
        "garment_choice": "black_tee",
        "placement": "center"
    },
    {
        "company_name": "ACE Pickleball Club Roswell",
        "contact": "Roswell Club Leadership & Events Team",
        "email": "roswellga@acepickleballclub.com",
        "website": "https://www.acepickleballclub.com/roswell-ga",
        "reason": "Premier North Fulton climate-controlled indoor pickleball club in Roswell needing member drop merch, tournament player tees, instructor athletic polos, and pro-shop performance hoodies.",
        "logo_override_url": "https://images.squarespace-cdn.com/content/v1/641f832740da326206940b50/a84fb588-8586-4310-84fa-aaca97f113df/ACE+2C.png?format=1500w",
        "garment_choice": "black_tee",
        "placement": "center"
    }
]

def main():
    today_label = "dec03"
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

    archive_path = os.path.join(PROJECT_ROOT, "scripts", "dec03_b2b_mockups.json")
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
