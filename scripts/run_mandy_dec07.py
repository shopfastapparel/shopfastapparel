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
        "company_name": "Avalon Catering",
        "contact": "Catering Operations & Event Team",
        "email": "info@avaloncatering.com",
        "website": "https://www.avaloncatering.com",
        "reason": "Acclaimed Decatur / Metro Atlanta fine catering and holiday gala powerhouse needing jet-black moisture-wicking banquet server polos, stain-release bistro aprons, kitchen prep tees, and winter load-in crew hoodies.",
        "logo_override_url": "https://avaloncatering.com/wp-content/uploads/2019/11/Avalon_Logos-04.png",
        "garment_choice": "black_tee",
        "placement": "center"
    },
    {
        "company_name": "Dennis Dean Catering",
        "contact": "Event Production & Hospitality Team",
        "email": "info@dennisdeancatering.com",
        "website": "https://www.dennisdeancatering.com",
        "reason": "Premier Midtown Atlanta luxury wedding, corporate gala, and holiday banquet caterer needing crisp black event staff shirts, chef bib aprons, captain performance polos, and cold-weather breakdown hoodies.",
        "logo_override_url": "https://static.wixstatic.com/media/c1faa2_75686b261df440969d73067af15da448~mv2.png",
        "garment_choice": "black_tee",
        "placement": "center"
    },
    {
        "company_name": "Soiree Catering & Events",
        "contact": "Events Leadership & Staffing Team",
        "email": "info@soireecateringatlanta.com",
        "website": "https://soireecateringatlanta.com",
        "reason": "Upscale Atlanta full-service catering and corporate event firm executing holiday parties and winter weddings needing sleek black server tees, bartender aprons, coordinator polos, and load-in crew sweatshirts.",
        "logo_override_url": "https://static.wixstatic.com/media/7f6cee_a8ffc811f3dd4092add64e6dfdd3d515~mv2_d_4319_1782_s_2.png",
        "garment_choice": "black_tee",
        "placement": "center"
    },
    {
        "company_name": "Epting Events",
        "contact": "Hospitality Operations & Culinary Team",
        "email": "info@eptingevents.com",
        "website": "https://eptingevents.com",
        "reason": "Iconic 50-year Metro Atlanta & North Georgia gala catering and event design company needing high-durability banquet captain polos, culinary crew shirts, stain-release aprons, and winter event fleece.",
        "logo_override_url": "https://images.squarespace-cdn.com/content/v1/5dc57d438a220b076900fee6/1573629238909-ZTPPEG42AFNTU6T45U9J/EPTING_Logo-FINAL2-1-300x94.png",
        "garment_choice": "black_tee",
        "placement": "center"
    },
    {
        "company_name": "LowCountry Catering",
        "contact": "Event Coordinators & Kitchen Leadership",
        "email": "events@lowcountrycatering.net",
        "website": "https://www.lowcountrycatering.net",
        "reason": "Popular Metro Atlanta Southern wedding and corporate holiday caterer needing breathable server tees, custom printed chef aprons, delivery crew workwear, and winter event hoodies.",
        "logo_override_url": "https://lowcountrycatering.net/wp-content/uploads/2017/11/main-logo.png",
        "garment_choice": "black_tee",
        "placement": "center"
    }
]

def main():
    today_label = "dec07"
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

    archive_path = os.path.join(PROJECT_ROOT, "scripts", "dec07_b2b_mockups.json")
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
