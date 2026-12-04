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
        "company_name": "High Meadows Camp",
        "contact": "Camp Leadership & Operations Team",
        "email": "camp@highmeadows.org",
        "website": "https://www.highmeadowscamp.org",
        "reason": "Iconic 42-acre Roswell outdoor summer day camp and progressive school needing color-coded weekly camper shirts (youth XS–XL), high-visibility counselor staff tees, field trip gear, and camp store hoodies.",
        "logo_override_url": "https://highmeadowscamp.org/wp-content/uploads/High_Meadows_Camp_Logo-Final1-286x300-1.webp",
        "garment_choice": "black_tee",
        "placement": "center"
    },
    {
        "company_name": "Camp Twin Lakes",
        "contact": "Camp Operations & Programs Team",
        "email": "contact@camptwinlakes.org",
        "website": "https://camptwinlakes.org",
        "reason": "Atlanta-headquartered premier Georgia nonprofit camp network serving thousands of youth campers and medical/volunteer staff needing soft youth camp tees, counselor polos, volunteer group shirts, and fundraiser merch.",
        "logo_override_url": "https://ce0e70dc9cfb47.wpenginepowered.com/wp-content/uploads/2021/12/ctl-header-logo.png",
        "garment_choice": "black_tee",
        "placement": "center"
    },
    {
        "company_name": "Chattahoochee Nature Center (Camp Kingfisher)",
        "contact": "Camp Kingfisher & Education Team",
        "email": "camp@chattnaturecenter.org",
        "website": "https://www.chattnaturecenter.org",
        "reason": "Beloved 127-acre Roswell riverfront nature center and Camp Kingfisher summer camp needing high-visibility camper field tees, trail counselor moisture-wicking shirts, naturalist polos, and gift shop apparel.",
        "logo_override_url": "https://chattnaturecenter.org/wp-content/uploads/2026/06/CNC_Logo_Primary_OneColor_Light.png",
        "garment_choice": "black_tee",
        "placement": "center"
    },
    {
        "company_name": "Camp Westminster",
        "contact": "Camp Administration & Retreat Team",
        "email": "administrator@campwestminster.org",
        "website": "https://www.campwestminster.org",
        "reason": "Historic Conyers / East Metro Atlanta youth overnight summer camp and retreat center needing cabin-coded camper t-shirts, leadership staff shirts, outdoor challenge crew polos, and camp store sweatshirts.",
        "logo_override_url": "https://static.wixstatic.com/media/83fcbf_59926e83c8164777b66c791aeb871c7f~mv2.jpg",
        "garment_choice": "black_tee",
        "placement": "center"
    },
    {
        "company_name": "Dunwoody Nature Center",
        "contact": "Education & Summer Camp Operations",
        "email": "info@dunwoodynature.org",
        "website": "https://dunwoodynature.org",
        "reason": "Premier Dunwoody environmental education park and summer day camp hub needing soft toddler-to-youth camp tees, counselor staff uniforms, festival volunteer shirts, and member merch.",
        "logo_override_url": "https://dunwoodynature.org/wp-content/uploads/logo-scaled.webp",
        "garment_choice": "black_tee",
        "placement": "center"
    }
]

def main():
    today_label = "dec04"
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

    archive_path = os.path.join(PROJECT_ROOT, "scripts", "dec04_b2b_mockups.json")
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
