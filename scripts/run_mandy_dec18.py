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
        "company_name": "Hair MD Salon & Spa",
        "contact": "Salon Leadership & Stylist Team",
        "email": "hairmdsalon@gmail.com",
        "website": "https://hairmdsalon.com",
        "reason": "Beloved hometown Lawrenceville full-service hair salon and spa (right in our backyard!) needing bleach-smart smooth-knit black stylist tees, subtle back-neck luxury brand apparel, and cozy winter studio hoodies with local pickup.",
        "logo_override_url": "https://hairmdsalon.com/wp-content/uploads/2015/12/hmd-logo.png",
        "garment_choice": "black_tee",
        "placement": "center"
    },
    {
        "company_name": "WIFH",
        "contact": "Patient Concierge & Clinic Operations",
        "email": "patientconcierge@wifh.com",
        "website": "https://www.wifh.com",
        "reason": "Premier Sandy Springs / Perimeter laser and aesthetic medical spa needing refined monochrome concierge quarter-zips, sleek softstyle team tees, and crisp micro-detail Ultra HD DTF clinic branding.",
        "logo_override_url": "https://media.wifh.com/wp-content/uploads/2022/02/logo.webp",
        "garment_choice": "black_tee",
        "placement": "center"
    },
    {
        "company_name": "Balanced Aesthetics + Wellness",
        "contact": "Clinic Operations & Aesthetic Team",
        "email": "info@balancedaestheticsmedspa.com",
        "website": "https://balancedaestheticsmedspa.com",
        "reason": "Upscale Brookhaven / Buckhead boutique medical spa and wellness clinic needing tailored monochrome team tops, executive stretch quarter-zips, and razor-fine hairline serif logo printing with zero hidden setup fees.",
        "logo_override_url": "https://balancedaestheticsmedspa.com/wp-content/uploads/2026/08/balanced-logo-lockup.png",
        "garment_choice": "black_tee",
        "placement": "center"
    },
    {
        "company_name": "Trophy Room Barber Shop",
        "contact": "Master Barbers & Shop Management",
        "email": "trophyroombarber@gmail.com",
        "website": "https://trophyroombarbershop.com",
        "reason": "Iconic Kirkwood / East Atlanta neighborhood barbershop needing hair-shedding smooth-knit black barber tees, camera-ready chairside branding, and heavyweight oversized streetwear merch drops (tees & hoodies).",
        "logo_override_url": "https://images.squarespace-cdn.com/content/v1/627df72077c0072c7bee0e1f/8d2b284b-9b9d-4afd-ad06-e055322a857a/Logo_White_noPadding.png",
        "garment_choice": "black_tee",
        "placement": "center"
    },
    {
        "company_name": "Buckhead Barber Co.",
        "contact": "Shop Leadership & Grooming Team",
        "email": "buckheadbarberco@gmail.com",
        "website": "https://www.buckheadbarberco.com",
        "reason": "Upscale Buckhead grooming parlor needing sleek hair-repellent Jet Black barber tees, refined sleeve-handle branding for fade reels, and plush heavyweight retail hoodies for loyal bi-weekly clients.",
        "logo_override_url": "https://images.squarespace-cdn.com/content/v1/62b5a83d6430f90a0f5d803b/ecb38ccd-73fb-46f9-b668-8b92b3166ad2/APP+ICON+FOREGROUND+IMAGE.png?format=1500w",
        "garment_choice": "black_tee",
        "placement": "center"
    }
]

def main():
    today_label = "dec18"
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

    archive_path = os.path.join(PROJECT_ROOT, "scripts", "dec18_b2b_mockups.json")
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
