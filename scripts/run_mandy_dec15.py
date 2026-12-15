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
        "company_name": "Swanky Paws Pet Spa",
        "contact": "Spa Management & Grooming Team",
        "email": "receptionist@swankypaws.com",
        "website": "https://swankypaws.com",
        "reason": "Beloved hometown Lawrenceville luxury pet spa and grooming salon (right in our backyard!) hitting peak holiday grooming volume, needing fur-repellent performance grooming tees, front-desk polos, and cozy winter staff hoodies.",
        "logo_override_url": "https://swankypaws.com/wp-content/uploads/2016/12/swanky-logo.png",
        "garment_choice": "black_tee",
        "placement": "center"
    },
    {
        "company_name": "Dog Mountain Pet Resort & Spa",
        "contact": "Resort Leadership & Care Team",
        "email": "contactus@dogmountainpetresort.com",
        "website": "https://www.dogmountainpetresort.com",
        "reason": "Premier Gwinnett / Dacula / Buford / Hoschton pet resort and boarding lodge hitting peak Christmas & New Year's boarding occupancy, needing snag-free play-yard tees, winter outdoor hoodies, and lobby retail merch.",
        "logo_override_url": "https://www.dogmountainpetresort.com/wp-content/uploads/2023/03/logo.png",
        "garment_choice": "black_tee",
        "placement": "center"
    },
    {
        "company_name": "Off The Chain K9 Academy",
        "contact": "Training & Boarding Leadership",
        "email": "info@offthechaink9.com",
        "website": "https://offthechaink9.com",
        "reason": "High-volume Marietta / Woodstock / North Atlanta K9 obedience training, board-and-train, daycare, and grooming academy needing nail-snag-free trainer tees, winter outdoor yard hoodies, and client graduation merch.",
        "logo_override_url": "https://offthechaink9.com/wp-content/uploads/2025/12/otck9groomingschool-logo.png",
        "garment_choice": "black_tee",
        "placement": "center"
    },
    {
        "company_name": "Doguroo",
        "contact": "Facility Operations & Retail Team",
        "email": "info@doguroo.com",
        "website": "https://www.doguroo.com",
        "reason": "Iconic West Midtown Atlanta doggy daycare, luxury boarding, grooming, and training center needing role-coded fur-resistant staff shirts, webcam-ready play-yard tees, winter hoodies, and boutique pet-parent retail merch.",
        "logo_override_url": "https://images.ctfassets.net/rt5zmd3ipxai/z13wGivkg272flDhjIRwv/dd6318c096fbcf4884e34878060d4d36/Doguroo-HeaderLogo.png",
        "garment_choice": "black_tee",
        "placement": "center"
    },
    {
        "company_name": "Bark ATL",
        "contact": "Daycare & Boarding Operations Team",
        "email": "info@barkatl.com",
        "website": "https://barkatl.com",
        "reason": "Popular Downtown / West Midtown Atlanta dog boarding, daycare, and grooming spa hitting peak December holiday occupancy, needing durable quick-dry bather shirts, concierge polos, and winter walk hoodies.",
        "logo_override_url": "https://barkatl.com/wp-content/themes/virtuoso/images/logo.png",
        "garment_choice": "black_tee",
        "placement": "center"
    }
]

def main():
    today_label = "dec15"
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

    archive_path = os.path.join(PROJECT_ROOT, "scripts", "dec15_b2b_mockups.json")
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
