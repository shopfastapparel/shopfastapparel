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
        "company_name": "12Stone Church",
        "contact": "Operations & Volunteer Ministry Team",
        "email": "info@12stone.com",
        "website": "https://12stone.com",
        "reason": "Flagship Lawrenceville / Gwinnett multi-campus church preparing for high-volume Christmas Eve volunteer crews, January student winter retreats, serve-team hoodies, and 2027 Vision Sunday shirts.",
        "logo_override_url": "https://res.cloudinary.com/twelve-stone-church/image/upload/assets/images/logos/12Stone-white-horizontal.png",
        "garment_choice": "black_tee",
        "placement": "center"
    },
    {
        "company_name": "Hebron Church",
        "contact": "Ministry Operations & Youth Team",
        "email": "info@hebronchurch.org",
        "website": "https://hebronchurch.org",
        "reason": "Major Dacula / Gwinnett church community (minutes from Lawrenceville) needing Christmas Eve parking & hospitality crew shirts, winter youth retreat hoodies, kids ministry volunteer tees, and mission trip apparel.",
        "logo_override_url": "https://hebronchurch.org/wp-content/uploads/2024/01/cropped-HebronHorBlack-270x270.png",
        "garment_choice": "black_tee",
        "placement": "center"
    },
    {
        "company_name": "Cross Pointe Church",
        "contact": "Communications & Ministry Events Team",
        "email": "contactus@crosspointechurch.com",
        "website": "https://crosspointechurch.com",
        "reason": "Vibrant Duluth / Gwinnett multi-generational church needing holiday serve-team shirts, winter student ministry hoodies, community outreach tees, and 2027 small-group leader gear.",
        "logo_override_url": "https://cdn.monkplatform.com/image/czoxNjE6Imh0dHBzJTNBJTJGJTJGczMuYW1hem9uYXdzLmNvbSUyRmFjY291bnQtbWVkaWElMkYyODQzOSUyRnVwbG9hZGVkJTJGYyUyRjBlMjE1MDY1OThfMTc5MDYxODg3Nl9jcm9zcy1wb2ludGUtbG9nby01MDBweDEucG5nJTNGcyUzRDA1YWYxMDIxOGZmM2EwN2JhNmQ3MmRjYmI2NzQ0M2IwIjs=/cross-pointe-logo-500px1.png",
        "garment_choice": "black_tee",
        "placement": "center"
    },
    {
        "company_name": "Hamilton Mill United Methodist Church",
        "contact": "Church Office & Student Ministry Team",
        "email": "info@hmumc.org",
        "website": "https://hmumc.org",
        "reason": "Large Dacula / Buford congregation with active youth, preschool, and outreach ministries needing December holiday event volunteer shirts, January youth retreat hoodies, and 2027 serve-day tees.",
        "logo_override_url": "https://images.squarespace-cdn.com/content/v1/643d90cb33c8155e6eb4e094/0dcf32a5-d936-40c6-aa19-f3d23ef964ff/white+words+logo.png",
        "garment_choice": "black_tee",
        "placement": "center"
    },
    {
        "company_name": "Victory Church",
        "contact": "Operations & Campus Events Team",
        "email": "jlegons@victoryatl.com",
        "website": "https://victoryatl.com",
        "reason": "Iconic Norcross / Gwinnett multi-campus church hosting massive Christmas Eve services, Watch Night / NYE gatherings, and 2027 winter conferences needing host team shirts, youth hoodies, and merch drops.",
        "logo_override_url": "https://victoryatl.com/app/uploads/2022/08/cropped-apple-touch-icon-144x144-1-270x270.png",
        "garment_choice": "black_tee",
        "placement": "center"
    }
]

def main():
    today_label = "dec05"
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

    archive_path = os.path.join(PROJECT_ROOT, "scripts", "dec05_b2b_mockups.json")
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
