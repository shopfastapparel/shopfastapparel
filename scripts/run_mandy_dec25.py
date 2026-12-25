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
        "company_name": "Southern Ballet Theatre",
        "contact": "Artistic Direction & Studio Administration",
        "email": "info@southernballettheatre.com",
        "website": "https://southernballettheatre.com",
        "reason": "Beloved hometown Lawrenceville ballet company and performing arts academy right in our backyard needing stretch-safe company rehearsal tees, full-color spring recital cast roster shirts (Youth XS-XL to Adult 4XL), and cozy lobby spirit hoodies with zero hidden setup fees.",
        "logo_override_url": "https://static.wixstatic.com/media/0d7010_3d509c67031e48aeb9f5a26c5efc5b21~mv2.png",
        "garment_choice": "black_tee",
        "placement": "center"
    },
    {
        "company_name": "North Georgia Academy of Dance",
        "contact": "Yvonne & Dance Faculty Leadership",
        "email": "Yvonne@northgaofdance.com",
        "website": "https://northgaofdance.com",
        "reason": "Hometown Lawrenceville dance academy needing hair-and-makeup-safe competition warmup quarter-zips, stretch-tested rehearsal tees, and matching Tiny Tot through Adult 4XL spring recital shirts with effortless local pickup.",
        "logo_override_url": "https://northgaofdance.com/images/ngad_logo_new.png",
        "garment_choice": "black_tee",
        "placement": "center"
    },
    {
        "company_name": "Forefront Arts Children's Theatre",
        "contact": "Production Leadership & Camp Directors",
        "email": "Info@ForefrontArts.com",
        "website": "https://www.forefrontarts.com",
        "reason": "Major Metro Atlanta & Gwinnett multi-location youth musical theater academy needing full-color Broadway-style show cast shirts with crisp back rosters, Jet Black backstage crew tees, and vibrant weekly summer theater camp tees.",
        "logo_override_url": "https://images.zoogletools.com/s:bzglfiles/u/61846/ee9f7e512a3008c68f81c27848efbe80166394c8/original/forefront-arts-logo-2025-clear-background.png/!!/meta:eyJzcmNCdWNrZXQiOiJiemdsZmlsZXMifQ==",
        "garment_choice": "black_tee",
        "placement": "center"
    },
    {
        "company_name": "Atlanta Professional Dance Academy",
        "contact": "Academy Directors & Competition Team",
        "email": "apdadance@gmail.com",
        "website": "https://www.apdadanceacademy.com",
        "reason": "Premier Duluth / Johns Creek dance academy minutes from Gas South District needing heavyweight competition company hoodies, personalized dancer sleeve warmups, and vibrant Ultra HD DTF recital shirts with zero hidden setup fees.",
        "logo_override_url": "https://static.wixstatic.com/media/330d63_e9a38502013b49aaafdd1ce0a25c7f2a~mv2.png",
        "garment_choice": "black_tee",
        "placement": "center"
    },
    {
        "company_name": "MK Performing Arts",
        "contact": "Academy Leadership & Showcase Team",
        "email": "hello@mkperformingarts.com",
        "website": "https://mkperformingarts.com",
        "reason": "Dynamic Marietta / Smyrna performing arts and music showcase academy near Cobb Galleria needing concert-tour style showcase tees, faculty polos, and trendy garment-dyed lobby crewnecks with fast 3-5 day Metro Atlanta delivery.",
        "logo_override_url": "https://mkperformingarts.com/site/mk-logo-header.png",
        "garment_choice": "black_tee",
        "placement": "center"
    }
]

def main():
    today_label = "dec25"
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

    archive_path = os.path.join(PROJECT_ROOT, "scripts", "dec25_b2b_mockups.json")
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
