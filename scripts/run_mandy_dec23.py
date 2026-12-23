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
        "company_name": "Wolf Mountain Vineyards",
        "contact": "Tasting Room & Retail Merch Leadership",
        "email": "info@wolfmountainvineyards.com",
        "website": "https://www.wolfmountainvineyards.com",
        "reason": "Iconic award-winning Dahlonega estate winery and mountain wedding venue needing boutique garment-dyed gift-shop tees, plush sunset-patio crewnecks, and wine-stain-smart tasting room staff apparel printed locally with Commercial Ultra HD DTF and zero hidden setup fees.",
        "logo_override_url": "https://images.squarespace-cdn.com/content/v1/6673282c8895947cdfea94b8/d0722d44-1fa5-406a-84c6-4f1c4b843c3e/logo.png?format=1500w",
        "garment_choice": "black_tee",
        "placement": "center"
    },
    {
        "company_name": "Montaluce Winery",
        "contact": "Winery Events & Gift Shop Management",
        "email": "info@montaluce.com",
        "website": "https://montaluce.com",
        "reason": "Flagship Tuscan-style Dahlonega estate winery, restaurant, and wine-hike destination needing elevated estate-crest retail hoodies, softstyle wine-tour crew tees, and hospitality event staff polos with fast 3-5 day North Georgia restocks.",
        "logo_override_url": "https://static.wixstatic.com/media/0d1437_766a167a192a4ed2b812ea15e269b26c~mv2.png",
        "garment_choice": "black_tee",
        "placement": "center"
    },
    {
        "company_name": "Three Sisters Vineyards",
        "contact": "Sharon & Vineyard Tasting Room Team",
        "email": "contact@threesistersvineyards.com",
        "website": "https://www.threesistersvineyards.com",
        "reason": "Historic family-owned Dahlonega founding vineyard needing vibrant full-color folk-art retail tees, cozy mountain-breeze wine-club crewnecks, and UPF 50+ harvest crew shirts printed right down the road in Lawrenceville with zero hidden setup fees.",
        "logo_override_url": "https://threesistersvineyards.com/wp-content/uploads/2026/02/Three-Sisters-logo_white.png",
        "garment_choice": "black_tee",
        "placement": "center"
    },
    {
        "company_name": "Cavender Creek Vineyards",
        "contact": "Tasting Room & Wine Club Leadership",
        "email": "hello@cavendercreekvineyards.com",
        "website": "https://cavendercreekvineyards.com",
        "reason": "Beloved Dahlonega boutique vineyard and live-music tasting barn needing garment-dyed retail souvenir tees, warm fall-patio pullover hoodies, and crisp wine-pourer staff shirts with fast local Georgia turnaround.",
        "logo_override_url": "https://images.squarespace-cdn.com/content/v1/645d30aa019ab74af9bc04e7/2f623629-954f-4f23-ad68-ec4a84dd595d/CavCreek-Logo-2023_FINAL-01.png?format=1500w",
        "garment_choice": "black_tee",
        "placement": "center"
    },
    {
        "company_name": "Frogtown Cellars",
        "contact": "Estate Management & Tasting Bar Team",
        "email": "hello@frogtown.com",
        "website": "https://frogtown.com",
        "reason": "Renowned 100%-estate-grown Dahlonega winery needing sleek dark-garment tasting room uniforms, high-margin boutique gift-shop crewnecks, and wine-club release merch printed via Commercial Ultra HD DTF with zero hidden setup fees.",
        "logo_override_url": "https://frogtown.com/cdn/shop/files/frogtown-logo-wordmark-w_800x.png?v=1736987250",
        "garment_choice": "black_tee",
        "placement": "center"
    }
]

def main():
    today_label = "dec23"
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

    archive_path = os.path.join(PROJECT_ROOT, "scripts", "dec23_b2b_mockups.json")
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
