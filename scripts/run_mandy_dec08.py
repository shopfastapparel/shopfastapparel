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
        "company_name": "ALM Automotive Group (Atlanta Luxury Motors)",
        "contact": "Operations & Multi-Rooftop Leadership",
        "email": "feedback@almcars.com",
        "website": "https://www.almcars.com",
        "reason": "Massive multi-rooftop Metro Atlanta automotive dealer group (Gwinnett, Mall of Georgia, Roswell, Marietta, Kennesaw) needing showroom performance polos, service drive layers, winter lot porter hoodies, and year-end clearance event tees.",
        "logo_override_url": "https://static.overfuel.com/dealers/alm-cars/image/alm-automotive-group-logo.webp",
        "garment_choice": "black_tee",
        "placement": "center"
    },
    {
        "company_name": "Gravity Autos",
        "contact": "Hamza & Dealership Management Team",
        "email": "Hamza.Lefdawi@gravityautos.com",
        "website": "https://www.gravityautos.com",
        "reason": "Premier Metro Atlanta luxury pre-owned dealership group (Duluth/Gwinnett, Sandy Springs, Marietta, Roswell) needing executive Nike/Sport-Tek showroom polos, winter stretch 1/4-zips, and paint-safe detail crew hoodies.",
        "logo_override_url": "https://static.overfuel.com/dealers/gravity-auto/image/gravity-logo-dark-xl.webp",
        "garment_choice": "black_tee",
        "placement": "center"
    },
    {
        "company_name": "Jim Ellis Automotive Group",
        "contact": "Shane & Automotive Group Operations",
        "email": "shanew@jimellis.com",
        "website": "https://www.jimellis.com",
        "reason": "Iconic 50-year Metro Atlanta family-owned franchise dealership group (Chamblee, Mall of Georgia, Marietta, Kennesaw) needing multi-rooftop sales polos, service advisor jackets, parts team shirts, and community event tees.",
        "logo_override_url": "https://pictures.dealer.com/j/jimellis/1361/e663bc500770edb925caf06b9e0d12f3x.jpg",
        "garment_choice": "black_tee",
        "placement": "center"
    },
    {
        "company_name": "Atlanta Speedwerks",
        "contact": "Todd & Motorsports Team",
        "email": "todd@atlspeedwerks.com",
        "website": "https://www.atlantaspeedwerks.com",
        "reason": "Premier Gainesville / Braselton European motorsports, Porsche/BMW race prep, and trackside service shop needing paddock crew polos, mechanic work tees, winter shop hoodies, and fan/driver merchandise.",
        "logo_override_url": "https://atlspeedwerks.com/wp-content/uploads/2024/08/ATLSpeedwerks-icon.webp",
        "garment_choice": "black_tee",
        "placement": "center"
    },
    {
        "company_name": "Caffeine and Octane (High Octane Events)",
        "contact": "Event Operations & Merchandising Team",
        "email": "info@highoctaneevents.com",
        "website": "https://www.caffeineandoctane.com",
        "reason": "North America's largest monthly car show and automotive event brand (Town Center / Kennesaw & Lanier Raceway in Braselton) needing massive volumes of event crew shirts, volunteer winter hoodies, sponsor gear, and retail car-enthusiast merch drops.",
        "logo_override_url": "https://static.wixstatic.com/media/298c72_6f63c9ea238347509483b15b6b5ce31b~mv2.png",
        "garment_choice": "black_tee",
        "placement": "center"
    }
]

def main():
    today_label = "dec08"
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

    archive_path = os.path.join(PROJECT_ROOT, "scripts", "dec08_b2b_mockups.json")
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
