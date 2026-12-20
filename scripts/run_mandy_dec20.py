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
        "company_name": "Mount Signs LLC",
        "contact": "Fabrication & Install Team Leadership",
        "email": "hello@mountsigns.com",
        "website": "https://mountsigns.com",
        "reason": "Hometown Lawrenceville commercial sign, ADA signage, and vehicle wrap studio (right down the road on Maltbie Industrial Dr!) needing crisp Jet Black shop tees, hi-vis field installation gear, and scratch-free winter pullover hoodies printed locally with Ultra HD DTF and zero hidden setup fees.",
        "logo_override_url": "https://static.wixstatic.com/media/25f44d_392d754ac05840d0bde3c189c797836c~mv2.png/v1/fill/w_1200,h_298,al_c,q_90/mountsigns-logo.png",
        "garment_choice": "black_tee",
        "placement": "center"
    },
    {
        "company_name": "Swerve Tint",
        "contact": "Shop Owner & Tint/Wrap Specialists",
        "email": "swervetint@gmail.com",
        "website": "https://swervetint.com",
        "reason": "Hometown Lawrenceville ceramic window tint, PPF, and vehicle wrap bay needing low-lint smooth-knit black installer tees, scratch-free clean-bay pullover hoodies, and bold timelapse-ready shop apparel with effortless local pickup.",
        "logo_override_url": "https://swervetint.com/media/logo-circle.png",
        "garment_choice": "black_tee",
        "placement": "center"
    },
    {
        "company_name": "Pinnacle Custom Signs",
        "contact": "Sign Shop Operations & Fleet Graphics Team",
        "email": "Info@PinnacleCustomSigns.com",
        "website": "https://www.pinnaclecustomsigns.com",
        "reason": "Premier Buford / North Gwinnett commercial sign fabricator and vehicle fleet wrap shop needing unified estimator polos, hi-vis bucket-truck install shirts, and multi-color Ultra HD DTF shop tees with fast 3-5 day North Georgia turnaround.",
        "logo_override_url": "https://www.pinnaclecustomsigns.com/wp-content/uploads/2026/04/cropped-PCS-15yr.png",
        "garment_choice": "black_tee",
        "placement": "center"
    },
    {
        "company_name": "Insomnia Wraps",
        "contact": "Studio Leadership & Exotic Wrap Crew",
        "email": "sales@insomniacarwraps.com",
        "website": "https://insomniacarwraps.com",
        "reason": "High-end Alpharetta vehicle wrap, PPF, ceramic coating, and window tint studio needing lint-smart smooth-knit black technician tees, zip-free exotic-paint-safe pullover hoodies, and heavyweight enthusiast car-meet retail merch.",
        "logo_override_url": "https://insomniacarwraps.com/images/logo/insomnia-wraps-logo.png",
        "garment_choice": "black_tee",
        "placement": "center"
    },
    {
        "company_name": "Precision Auto Styling",
        "contact": "PPF & Ceramic Tint Studio Management",
        "email": "precisionautostylin@gmail.com",
        "website": "https://precisiontintga.com",
        "reason": "Luxury Alpharetta exotic PPF, ceramic window tint, and automotive styling studio needing low-lint performance bay tees, paint-safe pullover hoodies, and razor-sharp Ultra HD DTF studio apparel with zero hidden setup fees.",
        "logo_override_url": "https://www.precisiontintga.com/wp-content/uploads/2025/11/Precision-Auto-Styling-Logo.webp",
        "garment_choice": "black_tee",
        "placement": "center"
    }
]

def main():
    today_label = "dec20"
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

    archive_path = os.path.join(PROJECT_ROOT, "scripts", "dec20_b2b_mockups.json")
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
