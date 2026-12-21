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
        "company_name": "Special Kneads and Treats",
        "contact": "Bakery Leadership & Community Team",
        "email": "info@specialkneadsandtreats.org",
        "website": "https://specialkneadsandtreats.org",
        "reason": "Beloved hometown Lawrenceville nonprofit bakery (right on Scenic Hwy!) needing colorful Ultra HD DTF bakery staff tees, drawcord-free winter crewnecks, and community fundraiser retail merch printed locally with zero hidden setup fees.",
        "logo_override_url": "https://www.specialkneadsandtreats.org/wp-content/uploads/2026/10/full-color-transparent.png",
        "garment_choice": "black_tee",
        "placement": "center"
    },
    {
        "company_name": "J&J Donuts",
        "contact": "Sue Han & Donut Shop Team",
        "email": "suehan@jandjdonuts.com",
        "website": "https://www.jandjdonuts.com",
        "reason": "Favorite Suwanee neighborhood craft donut shop right up Peachtree Industrial Blvd needing breathable ringspun morning bakehouse tees, apron-smart back logo shirts, and fun retail donut-lover merch with 3-5 day local turnaround.",
        "logo_override_url": "https://images.squarespace-cdn.com/content/v1/5ae51d73b98a78282d516615/1533503719725-QC0XUKD1NTZNFTQJC44C/JJDonuts+Flat.png?format=1000w",
        "garment_choice": "black_tee",
        "placement": "center"
    },
    {
        "company_name": "The Gelatist",
        "contact": "Gelato Bar Management & Team",
        "email": "contact@thegelatistatl.com",
        "website": "https://thegelatistatl.com",
        "reason": "Artisan Italian gelato, cannoli, and espresso bar in Sandy Springs / Greater Atlanta needing sleek syrup-smart black scoop-counter tees, cozy freezer-ready crewnecks, and boutique countertop retail apparel with zero hidden setup fees.",
        "logo_override_url": "https://thegelatistatl.com/logo.webp",
        "garment_choice": "black_tee",
        "placement": "center"
    },
    {
        "company_name": "Sweet Living Bakery Cafe",
        "contact": "Bakery Cafe Owners & Pastry Team",
        "email": "contact@sweetlivingbakery.com",
        "website": "https://sweetlivingbakery.com",
        "reason": "Popular Marietta neighborhood bakery cafe needing soft breathable combed ringspun staff tees, cozy seasonal crewnecks, and vibrant full-color Ultra HD DTF customer merch printed right here in Metro Atlanta.",
        "logo_override_url": "https://popmenucloud.com/cdn-cgi/image/width=640,height=640,format=png,fit=scale-down/rougxmts/79ee62f4-5c3d-4c67-b7c7-4b9a6bc67687.png",
        "garment_choice": "black_tee",
        "placement": "center"
    },
    {
        "company_name": "Leaping Cow Ice Cream",
        "contact": "Trav & Ice Cream Events Team",
        "email": "Trav@LeapingCowIceCream.com",
        "website": "https://leapingcowicecream.com",
        "reason": "Local Metro Atlanta craft ice cream and event catering creamery needing crisp full-color cow-mascot scoop-crew tees, matching youth family merch, and cozy pop-up event crewnecks with fast local turnaround.",
        "logo_override_url": "https://www.leapingcowicecream.com/sites/default/files/LC-logo-3.png",
        "garment_choice": "black_tee",
        "placement": "center"
    }
]

def main():
    today_label = "dec21"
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

    archive_path = os.path.join(PROJECT_ROOT, "scripts", "dec21_b2b_mockups.json")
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
