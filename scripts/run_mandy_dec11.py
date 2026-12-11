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
        "company_name": "The Painting Group & Renovation",
        "contact": "Operations & Estimating Team",
        "email": "contact@thepaintinggroup.com",
        "website": "https://thepaintinggroup.com",
        "reason": "Premier Metro Atlanta & Alpharetta residential and commercial painting & renovation company needing heavyweight white painter tees, estimator performance polos, and winter crew hoodies for indoor winter projects and Q4 tax write-off uniform refreshes.",
        "logo_override_url": "https://thepaintinggroup.com/images/brand/logo-white.webp",
        "garment_choice": "black_tee",
        "placement": "center"
    },
    {
        "company_name": "Southern Perfection Painting Inc.",
        "contact": "Dave & Operations Team",
        "email": "dave@soperfectpaint.com",
        "website": "https://soperfectpaint.com",
        "reason": "Established Metro Atlanta commercial and residential painting powerhouse (SPPI) running multi-crew interior/exterior teams needing heavyweight painter pocket tees, long-sleeve prep shirts, foreman polos, and winter fleet hoodies.",
        "logo_override_url": "https://dmddvgpvmpiorrpslbdd.supabase.co/storage/v1/object/public/scraped-images/soperfectpaint.com/white_logo.png",
        "garment_choice": "black_tee",
        "placement": "center"
    },
    {
        "company_name": "Hardwood Floors Center",
        "contact": "Showroom & Installation Management",
        "email": "info@hardwoodfloorscenter.com",
        "website": "https://hardwoodfloorscenter.com",
        "reason": "Alpharetta & North Fulton hardwood, tile, and kitchen remodeling flooring specialist needing dust-hiding dark installer work tees, showroom sales polos, and heavyweight winter crew hoodies.",
        "logo_override_url": "https://hardwoodfloorscenter.com/wp-content/uploads/2020/06/Logo-HardwoodFloorsCenterWHITE100.png",
        "garment_choice": "black_tee",
        "placement": "center"
    },
    {
        "company_name": "EnviFloors",
        "contact": "Sales & Installation Operations",
        "email": "sales@envifloors.com",
        "website": "https://www.envifloors.com",
        "reason": "Major Metro Atlanta hardwood and eco-conscious flooring contractor needing durable residential install crew tees, sharp in-home estimator performance polos, and winter project hoodies with zero hidden setup fees.",
        "logo_override_url": "https://www.envifloors.com/uploads/1000/Editor/Images/header/EnviFloors-Logo.png",
        "garment_choice": "black_tee",
        "placement": "center"
    },
    {
        "company_name": "Atlanta Epoxy Floors",
        "contact": "Operations & Coating Crew Lead",
        "email": "info@atlantaepoxyfloors.com",
        "website": "https://atlantaepoxyfloors.com",
        "reason": "Metro Atlanta residential garage and commercial polyaspartic/epoxy floor coating specialist needing abrasion-resistant charcoal/black crew tees, moisture-wicking prep shirts, and winter garage-coating hoodies.",
        "logo_override_url": "https://atlantaepoxyfloors.com/wp-content/uploads/2019/06/atlanta-epoxy-floors.png",
        "garment_choice": "black_tee",
        "placement": "center"
    }
]

def main():
    today_label = "dec11"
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

    archive_path = os.path.join(PROJECT_ROOT, "scripts", "dec11_b2b_mockups.json")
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
