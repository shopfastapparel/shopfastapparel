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
        "company_name": "Stars and Strikes",
        "contact": "Operations & Events Management",
        "email": "info@starsandstrikes.org",
        "website": "https://starsandstrikes.com",
        "reason": "Massive Gwinnett (Buford / Dacula) & Metro Atlanta family entertainment powerhouse (bowling, laser tag, arcade, bumper cars) entering peak Winter Break crowds, needing role-coded neon-pop staff tees, party host shirts, manager polos, and birthday VIP merch.",
        "logo_override_url": "https://starsandstrikes.com/wp-content/uploads/2024/02/logo.webp",
        "garment_choice": "black_tee",
        "placement": "center"
    },
    {
        "company_name": "The Painted Pin",
        "contact": "William Stallworth & Events Team",
        "email": "william@thepaintedpin.com",
        "website": "https://www.thepaintedpin.com",
        "reason": "Iconic Buckhead upscale boutique bowling bar, parlor & corporate holiday event destination needing sleek retail-soft staff tees, bartender/server layers, private-event team shirts, and high-margin retro souvenir hoodies.",
        "logo_override_url": "https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjISKEzFVTyaa4I5mqIZrcRlxdMjl3WUSaMTqVennddEleEjOsvwZaJVY239_Yke2XgJtkhQeicbiajacdzDyWkcVGngvWtSxlkeEdPzJDen2KKelAMmCPkivKmJxgW7UHDj_b1fTJ9j9Y/s800/typelogo.png",
        "garment_choice": "black_tee",
        "placement": "center"
    },
    {
        "company_name": "Battle & Brew",
        "contact": "Marketing & Venue Operations Team",
        "email": "marketing@battleandbrew.com",
        "website": "https://www.battleandbrew.com",
        "reason": "Premier Sandy Springs & The Battery Atlanta gaming restaurant, esports lounge, and geek-culture hub needing vibrant full-color staff tees, tournament merch drops, Winter Break event shirts, and boutique retail hoodies with zero hidden setup fees.",
        "logo_override_url": "https://images.squarespace-cdn.com/content/v1/61f5592ca030af7bc24c0df6/0e1b6cc4-74cb-4e80-9c6c-f3ee2f42eeaa/BB-logo.png?format=1500w",
        "garment_choice": "black_tee",
        "placement": "center"
    },
    {
        "company_name": "Paranoia Quest Escape the Room",
        "contact": "Buford & Atlanta Venue Leadership",
        "email": "supportbuford@paranoiaquest.com",
        "website": "https://www.paranoiaquest.com",
        "reason": "Top-rated Buford (Mall of Georgia / Gwinnett) & Downtown Atlanta escape room attraction needing sharp dark Game Master staff tees, high-margin 'We Escaped' souvenir group shirts, and corporate team-building apparel.",
        "logo_override_url": "https://www.paranoiaquest.com/wp-content/uploads/2023/09/Logo@4x.png",
        "garment_choice": "black_tee",
        "placement": "center"
    },
    {
        "company_name": "Odyssey Escape Game",
        "contact": "Operations & Game Master Leadership",
        "email": "info@odysseyescapegame.com",
        "website": "https://www.odysseyescapegame.com",
        "reason": "Acclaimed Suwanee (Gwinnett County — right near our Lawrenceville shop) & Alpharetta escape room venue needing crisp Game Master staff tees, winter lobby hoodies, and corporate/holiday group victory tees.",
        "logo_override_url": "https://www.odysseyescapegame.com/airo-assets/images/logo/horizontal",
        "garment_choice": "black_tee",
        "placement": "center"
    }
]

def main():
    today_label = "dec17"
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

    archive_path = os.path.join(PROJECT_ROOT, "scripts", "dec17_b2b_mockups.json")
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
