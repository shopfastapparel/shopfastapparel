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
        "company_name": "Port Royale Marina",
        "contact": "Marina Operations & Retail Leadership",
        "email": "Corporate@bestinboating.com",
        "website": "https://www.bestinboating.com/port-royale-marina/",
        "reason": "Flagship Lake Lanier marina, ship store, and boat rental hub in Gainesville needing UPF 50+ dockhand sun shirts, Atlanta Boat Show exhibitor crew apparel, and retail-ready ship-store merch printed locally with Ultra HD DTF transfers and zero hidden setup fees.",
        "logo_override_url": "https://www.bestinboating.com/wp-content/uploads/2020/08/Port-Royale-Marina-Logo-white.png",
        "garment_choice": "black_tee",
        "placement": "center"
    },
    {
        "company_name": "Gainesville Marina and Boat Sales",
        "contact": "Pamela Carlan & Dealership Team",
        "email": "pamelacarlan@gainesvillemarina.com",
        "website": "https://www.gainesvillemarina.com",
        "reason": "Full-service Lake Lanier boat dealership, marine service yard, and marina in Gainesville needing sharp Atlanta Boat Show showroom polos, service-tech crew tees, and customer boat-delivery welcome apparel with fast North Georgia turnaround.",
        "logo_override_url": "https://www.gainesvillemarina.com/images/gainesvillemarina-dealer-logo.png",
        "garment_choice": "black_tee",
        "placement": "center"
    },
    {
        "company_name": "Bait Shack Watersports",
        "contact": "Dock Crew & Rental Operations",
        "email": "info@lakelanierboat.com",
        "website": "https://www.lakelanierboat.com",
        "reason": "Popular Lake Lanier boat rental and watersports outfitter at Tidwell Park needing sun-ready dock staff tees, UPF 50+ performance long sleeves, and fun lake-life retail souvenir shirts for renters and weekend boaters.",
        "logo_override_url": "https://www.lakelanierboat.com/wp-content/uploads/2021/07/bait-Logo-1.png",
        "garment_choice": "black_tee",
        "placement": "center"
    },
    {
        "company_name": "Lanier Sailing Academy",
        "contact": "Captains & Sailing School Leadership",
        "email": "laniersail1969@gmail.com",
        "website": "https://laniersail.com",
        "reason": "Premier Lake Lanier ASA sailing school and charter fleet at Holiday Marina in Buford needing crisp instructor UPF 50+ sun shirts, regatta crew tees, and student certification merchandise right up I-985 from Lawrenceville.",
        "logo_override_url": "https://laniersail.com/wp-content/uploads/2022/01/Logo3.png",
        "garment_choice": "black_tee",
        "placement": "center"
    },
    {
        "company_name": "Hammond's Fishing Center",
        "contact": "Pro Shop & Outfitters Management",
        "email": "hammondsfishing@yahoo.com",
        "website": "https://www.hammondsfishing.com",
        "reason": "Iconic Lake Lanier fishing and tackle superstore in Cumming needing high-margin retail angler tees, UPF 50+ tournament performance jerseys, and vibrant multi-color Ultra HD DTF shop merch with zero hidden setup fees.",
        "logo_override_url": "https://www.hammondsfishing.com/cdn/shop/files/hammonds-grey-scale_c0ea4712-f389-49d5-ba8c-2f1ed0b4e03a.png?v=1761768887&width=800",
        "garment_choice": "black_tee",
        "placement": "center"
    }
]

def main():
    today_label = "dec19"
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

    archive_path = os.path.join(PROJECT_ROOT, "scripts", "dec19_b2b_mockups.json")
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
