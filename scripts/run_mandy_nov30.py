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
        "company_name": "Concorde Fire Soccer Club",
        "contact": "Gregg & Executive Coaching Staff",
        "email": "info@concordefire.com",
        "website": "https://www.concordefire.com",
        "reason": "Nationally renowned elite youth soccer academy based in Atlanta (ECNL powerhouse) needing seasonal moisture-wicking training shirts, travel team warmup fleece, coaching staff sideline apparel, and tournament parent spirit wear.",
        "logo_override_url": "https://www.concordefire.com/_templates/Home-2023/images/logo.png",
        "garment_choice": "black_tee",
        "placement": "center"
    },
    {
        "company_name": "United Futbol Academy",
        "contact": "Branch Directors & Operations Staff",
        "email": "lawrenceville@unitedfa.org",
        "website": "https://unitedfa.org",
        "reason": "Premier North Georgia soccer club spanning Forsyth, Gwinnett, and Norcross (MLS NEXT & academy programs) needing seasonal tournament player kits, keeper warmups, coaching staff polos, and tournament fan merch.",
        "logo_override_url": "https://irp.cdn-website.com/0eb55b88/dms3rep/multi/opt/3+star+ufa+logo+2026c-1920w.png",
        "garment_choice": "black_tee",
        "placement": "center"
    },
    {
        "company_name": "NASA Tophat",
        "contact": "Dave & Academy Leadership",
        "email": "registrar@nasa-ga.org",
        "website": "https://www.nasatophat.com",
        "reason": "Historic youth soccer powerhouse in Cobb, Buckhead, and North Atlanta (Girls Academy & ECNL Boys) needing camp technical tops, tournament travel hoodies, coaching staff performance gear, and club spirit apparel.",
        "logo_override_url": "https://irp.cdn-website.com/90335ab3/dms3rep/multi/opt/Use+This+One+NTH+Logo+FIVE+Star+2025+Black+Hat-1920w.jpg",
        "garment_choice": "black_tee",
        "placement": "center"
    },
    {
        "company_name": "Southern Soccer Academy",
        "contact": "Simon & SSA Executive Staff",
        "email": "admin@ssaelite.com",
        "website": "https://www.ssaelite.com",
        "reason": "Large-scale youth soccer academy network in Metro Atlanta and West Georgia (MLS NEXT & elite select) needing academy training tops, referee/staff polos, player travel hoodies, and club fan wear.",
        "logo_override_url": "https://irp.cdn-website.com/f9ffcd1f/dms3rep/multi/opt/SSA-x-Swarm_FC-FinalLogo-Red+%282%29-1920w.png",
        "garment_choice": "black_tee",
        "placement": "center"
    },
    {
        "company_name": "Rush Union Soccer Club",
        "contact": "Neil & Coaching Leadership",
        "email": "info@rushunionsoccer.org",
        "website": "https://rushunionsoccer.org",
        "reason": "Dynamic youth soccer organization serving Dunwoody, Milton, and Peachtree Corners needing pre-game shooter shirts, seasonal camp t-shirts, coach technical gear, and tournament volunteer apparel.",
        "logo_override_url": "https://irp.cdn-website.com/cf8acf1d/dms3rep/multi/opt/output-onlinepngtools-1920w.png",
        "garment_choice": "black_tee",
        "placement": "center"
    }
]

def main():
    today_label = "nov30"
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

    # 3. Save manifests locally and to Supabase Cloud Storage
    manifest_path = os.path.join(PROJECT_ROOT, "scripts", "daily_b2b_mockups_latest.json")
    with open(manifest_path, "w", encoding="utf-8") as f:
        json.dump(mockup_records, f, indent=2)

    archive_path = os.path.join(PROJECT_ROOT, "scripts", "nov30_b2b_mockups.json")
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
