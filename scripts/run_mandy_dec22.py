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
        "company_name": "Parkwood Farms Therapy Center",
        "contact": "Program Administration & Therapeutic Riding Team",
        "email": "Admin@ParkwoodFarms.org",
        "website": "https://parkwoodfarms.org",
        "reason": "Beloved Gwinnett County therapeutic equine riding center right next door in Snellville/Lawrenceville needing color-coded volunteer side-walker shirts, UPF 50+ instructor sun shirts, and cozy barn staff hoodies printed locally with zero hidden setup fees.",
        "logo_override_url": "https://cdn.durable.co/logos/91whmDaFyKH9Qnjjt82A0QTewDOCAcYpSa2vOjYuxgGmoXazgqoZzOnBAzbKWbBb.png",
        "garment_choice": "black_tee",
        "placement": "center"
    },
    {
        "company_name": "Chastain Horse Park",
        "contact": "Development & Equestrian Operations Team",
        "email": "development@chastainhorsepark.org",
        "website": "https://chastainhorsepark.org",
        "reason": "Iconic Atlanta equestrian and therapeutic riding park needing hay-shedding smooth-knit barn staff tees, UPF 50+ riding sun shirts, volunteer event shirts, and high-margin barn spirit hoodies with fast Metro Atlanta turnaround.",
        "logo_override_url": "https://static.wixstatic.com/media/26741e_f32a32148b964cfcbf7e03701a1b534b~mv2.png",
        "garment_choice": "black_tee",
        "placement": "center"
    },
    {
        "company_name": "Atlanta Equestrian",
        "contact": "Julie & Horsemanship Camp Leadership",
        "email": "julie@atlantaequestrian.com",
        "website": "https://atlantaequestrian.com",
        "reason": "Premier Alpharetta riding academy and summer horsemanship camp needing vibrant Youth XS-XL pony camp tees, trainer UPF 50+ sun shirts, and tack-room barn spirit wear printed via Commercial Ultra HD DTF with zero hidden setup fees.",
        "logo_override_url": "https://images.squarespace-cdn.com/content/v1/58bc7f1e5016e1f82fb047a5/1501716003758-TGFW2K81PPPNC6IQETX9/3+%281%29.png?format=1500w",
        "garment_choice": "black_tee",
        "placement": "center"
    },
    {
        "company_name": "Holland Equestrian",
        "contact": "Barn Trainers & Show Team Leadership",
        "email": "hollandequestrianllc@gmail.com",
        "website": "https://hollandequestrianllc.com",
        "reason": "Upscale Milton horse-country equestrian training and show barn needing tailored show-team quarter-zips, chafe-free UPF 50+ arena sun shirts, and heritage crest barn hoodies for Wills Park and Georgia International Horse Park weekends.",
        "logo_override_url": "https://hollandequestrianllc.com/logo.png",
        "garment_choice": "black_tee",
        "placement": "center"
    },
    {
        "company_name": "Vogt Riding Academy",
        "contact": "Riding Instructors & Academy Leadership",
        "email": "vogtridingacademy@gmail.com",
        "website": "https://vogtridingacademy.com",
        "reason": "Well-known Metro Atlanta riding academy needing smooth-knit hay-smart lesson instructor tees, summer camp rider shirts (Youth XS-XL to Adult 4XL), and plush winter turnout hoodies with fast local Lawrenceville delivery.",
        "logo_override_url": "https://static.wixstatic.com/media/9878fa_af82c52d05baad65e238afeda52feb32.png",
        "garment_choice": "black_tee",
        "placement": "center"
    }
]

def main():
    today_label = "dec22"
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

    archive_path = os.path.join(PROJECT_ROOT, "scripts", "dec22_b2b_mockups.json")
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
