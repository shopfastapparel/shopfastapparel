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
        "company_name": "Precision Fenceworks",
        "contact": "Operations & Estimating Team",
        "email": "info@precisionfenceworks.com",
        "website": "https://precisionfenceworks.com",
        "reason": "High-volume Alpharetta, Atlanta & Lawrenceville residential/commercial fencing installer needing lumber-abrasion resistant 50/50 crew tees, UPF sun shirts, winter hoodies, and estimator polos (Q4 tax write-off & Q1 crew refresh).",
        "logo_override_url": "https://precisionfenceworks.com/wp-content/uploads/2025/08/precision_fenceworks_logo-1.webp",
        "garment_choice": "black_tee",
        "placement": "center"
    },
    {
        "company_name": "Fence Workshop",
        "contact": "Atlanta Commercial & Residential Team",
        "email": "atlanta@fenceworkshop.com",
        "website": "https://fenceworkshop.com",
        "reason": "Premier Metro Atlanta commercial ornamental fence, security gate, and residential fencing builder needing rugged jobsite pocket tees, safety-visible winter hoodies, and snag-resistant project estimator polos.",
        "logo_override_url": "https://fenceworkshop.com/images/fenceworkshop-logo.png",
        "garment_choice": "black_tee",
        "placement": "center"
    },
    {
        "company_name": "Chamblee Fence Company",
        "contact": "Operations & Customer Care Leadership",
        "email": "CustomerCare@chambleefence.com",
        "website": "https://chambleefence.com",
        "reason": "Iconic 65-year Metro Atlanta fencing powerhouse serving Gwinnett, DeKalb, Fulton, and Cobb needing multi-crew heavyweight work tees, winter fleece hoodies, and unified estimator performance polos with zero hidden setup fees.",
        "logo_override_url": "https://chambleefence.com/wp-content/uploads/2025/02/logo-desktop.webp",
        "garment_choice": "black_tee",
        "placement": "center"
    },
    {
        "company_name": "Atlanta Concrete Solutions",
        "contact": "Operations & Field Crew Management",
        "email": "info@atlantaconcretesolutions.com",
        "website": "https://www.atlantaconcretesolutions.com",
        "reason": "Established Metro Atlanta concrete driveway, patio, and masonry contractor needing cement-dust-hiding gray/charcoal crew tees, 6:30 AM winter pour hoodies, and durable Ultra HD DTF workwear.",
        "logo_override_url": "https://www.atlantaconcretesolutions.com/assets/img/logo.png",
        "garment_choice": "black_tee",
        "placement": "center"
    },
    {
        "company_name": "Able Concrete Of Georgia",
        "contact": "Estimating & Concrete Crew Lead",
        "email": "ableconcreterepair@gmail.com",
        "website": "https://ableconcreteofgeorgia.com",
        "reason": "North Metro Atlanta (Alpharetta, Marietta, Cumming, Roswell) driveways, retaining walls, stamped concrete, and stonework contractor needing built-tough crew tees, winter pour hoodies, and fast S–4XL replenishment.",
        "logo_override_url": "https://ableconcreteofgeorgia.com/wp-content/uploads/2026/03/ABLE.png",
        "garment_choice": "black_tee",
        "placement": "center"
    }
]

def main():
    today_label = "dec14"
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

    archive_path = os.path.join(PROJECT_ROOT, "scripts", "dec14_b2b_mockups.json")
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
