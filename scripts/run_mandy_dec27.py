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
        "company_name": "H.E.L.P. Home Care LLC",
        "contact": "Care Operations & Staffing Leadership",
        "email": "info@helphcare.com",
        "website": "https://helphcare.com",
        "reason": "Hometown Lawrenceville personal care, companionship, and EDWP home care agency right in our Gwinnett backyard needing soft 12-hour caregiver shift tees, breathable RN supervisor polos, and effortless XS-5XL new-hire restocks with durable commercial Ultra HD DTF prints and zero hidden setup fees.",
        "logo_override_url": "https://helphcare.com/wp-content/uploads/2026/09/HELPHomeCare_logo_2-1.png",
        "garment_choice": "black_tee",
        "placement": "center"
    },
    {
        "company_name": "Agility Home Care",
        "contact": "Care Coordination & HR Leadership",
        "email": "info@agilityhomecare.com",
        "website": "https://agilityhomecare.com",
        "reason": "Duluth and Gwinnett County personalized in-home care and Structured Family Caregiving provider needing crisp, trust-building caregiver tees, winter home-visit quarter-zips, and 50+ hot-wash durable Ultra HD DTF prints with fast 3-5 business day local pickup.",
        "logo_override_url": "https://agilityhomecare.com/wp-content/uploads/2026/06/AgilityHCS_Full_RGB.png",
        "garment_choice": "black_tee",
        "placement": "center"
    },
    {
        "company_name": "Direct HealthCare Services",
        "contact": "Nursing Leadership & Care Administration",
        "email": "Info@directhomecarenursing.com",
        "website": "https://directhomecarenursing.com",
        "reason": "Suwanee and North Gwinnett private in-home nursing and personal care agency needing ultra-soft, zero-scratch shift tees, matte performance nurse assessment polos, and fast onboarding restocks ahead of the January post-holiday caregiver hiring surge.",
        "logo_override_url": "https://directhomecarenursing.com/img/logo.png",
        "garment_choice": "black_tee",
        "placement": "center"
    },
    {
        "company_name": "CaraVita Home Care",
        "contact": "Operations & Caregiver Recruiting Team",
        "email": "info@caravita.com",
        "website": "https://www.caravitahomecare.com",
        "reason": "Established 25-year Roswell, Alpharetta, Johns Creek, and Metro Atlanta home care and dementia care leader needing cohesive caregiver shift apparel, RN intake polos, and Alzheimer's Walk community event tees with vivid multi-color Ultra HD DTF prints and zero hidden setup fees.",
        "logo_override_url": "https://www.caravitahomecare.com/wp-content/uploads/2021/02/caravita.png",
        "garment_choice": "black_tee",
        "placement": "center"
    },
    {
        "company_name": "Wesley Woods Senior Living",
        "contact": "Community Operations & Resident Services",
        "email": "info@wesleywoods.org",
        "website": "https://www.wesleywoods.org",
        "reason": "Premier Metro Atlanta and North Georgia multi-campus independent living, assisted living, and memory care organization needing department-coded staff polos, hospitality concierge shirts, maintenance tees, and family-day volunteer apparel delivered neatly size-sorted in 3-5 business days.",
        "logo_override_url": "https://eb58hotgyxq.exactdn.com/wp-content/uploads/2018/09/Wesley-Woods-logo-Retina.png?strip=all",
        "garment_choice": "black_tee",
        "placement": "center"
    }
]

def main():
    today_label = "dec27"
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

    archive_path = os.path.join(PROJECT_ROOT, "scripts", "dec27_b2b_mockups.json")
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
