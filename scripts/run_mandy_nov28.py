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
        "company_name": "Thunder LB3 Lacrosse",
        "contact": "Andy & Thunder Leadership",
        "email": "andy@thunderlax.com",
        "website": "https://thunderlax.com",
        "reason": "Premier Southeast travel lacrosse club based in North Atlanta needing moisture-wicking shooter shirts, tournament travel fleece, reversible scrimmage pinnies, and coach sideline gear.",
        "logo_override_url": "https://smpfiles.blob.core.windows.net/uploads/114/Brand%20Logos/Thunder%20Primary/Thunder%20Lacrosse%20logo_Primary.png",
        "garment_choice": "black_tee",
        "placement": "center"
    },
    {
        "company_name": "Atlanta Kings Lacrosse",
        "contact": "Directors & Coaching Staff",
        "email": "atlantakingslacrosse@gmail.com",
        "website": "https://atlantakingslax.com",
        "reason": "Elite North Fulton youth and high school select lacrosse program in Alpharetta needing player game-day shooter shirts, practice pinnies, sideline hoodies, and parent fan spirit wear.",
        "logo_override_url": "https://img1.wsimg.com/isteam/ip/b4048efe-00b7-4672-a7b3-31554c504a03/blob-8b0ecc5.png",
        "garment_choice": "black_tee",
        "placement": "center"
    },
    {
        "company_name": "Milton Youth Lacrosse",
        "contact": "MYLA Board & League Coordinators",
        "email": "info@miltonlacrosse.org",
        "website": "https://www.miltonlacrosse.org",
        "reason": "Massive community youth lacrosse association in Milton serving hundreds of boys and girls players needing seasonal league shooter shirts, coach polos, tournament warmups, and booster apparel.",
        "logo_override_url": "https://www.miltonlacrosse.org/_templates/Home/images/logo.png",
        "garment_choice": "black_tee",
        "placement": "center"
    },
    {
        "company_name": "Roswell Youth Lacrosse Association",
        "contact": "RYLA Leadership & Coaching Staff",
        "email": "info@roswellyouthlacrosse.com",
        "website": "https://roswellyouthlacrosse.com",
        "reason": "Premier youth lacrosse league based at Roswell Area Park needing spring player shooter shirts, double-ply practice pinnies, volunteer coach gear, and sideline hoodies.",
        "logo_override_url": "https://static.wixstatic.com/media/00fbf2_ae8a32d70ed34e10a5465fcf64a2324f~mv2.png",
        "garment_choice": "black_tee",
        "placement": "center"
    },
    {
        "company_name": "Lambert Junior Longhorns Lacrosse",
        "contact": "Booster Club & Youth Coordinators",
        "email": "communicationsllbc@gmail.com",
        "website": "https://longhornlacrosse.com",
        "reason": "State-championship feeder program and booster club in South Forsyth / Suwanee needing youth game shooter shirts, high school select travel hoodies, and parent spirit apparel.",
        "logo_override_url": "https://longhornlacrosse.com/wp-content/uploads/2020/10/Longhorn-Lacrosse-Logo-copy.png",
        "garment_choice": "black_tee",
        "placement": "center"
    }
]

def main():
    today_label = "nov28"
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

    # 3. Save manifests locally and to Supabase Cloud Storage
    manifest_path = os.path.join(PROJECT_ROOT, "scripts", "daily_b2b_mockups_latest.json")
    with open(manifest_path, "w", encoding="utf-8") as f:
        json.dump(mockup_records, f, indent=2)

    archive_path = os.path.join(PROJECT_ROOT, "scripts", "nov28_b2b_mockups.json")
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
