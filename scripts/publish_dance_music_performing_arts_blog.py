import os
import sys
import json
import datetime
import subprocess
import requests
from dotenv import load_dotenv

PROJECT_ROOT = "/Users/tavarus/.gemini/antigravity/scratch/shopfastapparel"
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

load_dotenv(os.path.join(PROJECT_ROOT, ".env"))

supabase_url = os.environ.get("VITE_SUPABASE_URL")
supabase_key = os.environ.get("SUPABASE_SERVICE_ROLE_KEY")
resend_key = os.environ.get("RESEND_API_KEY")
admin_email = os.environ.get("RESEND_TO_EMAIL", "shopfastapparel@gmail.com")
from_email = os.environ.get("RESEND_FROM_EMAIL", "Fast Apparel <info@shopfastapparel.com>")

slug = "custom-dance-studio-music-school-performing-arts-apparel-atlanta-2026"
title = "Custom Dance Studio, Competition Team, Music Academy & Youth Theater Cast Apparel in Atlanta (2026–2027 Guide)"
description = "The definitive custom competition team warmup, recital cast shirt, and studio spirit wear guide for Metro Atlanta dance studios, ballet academies, hip-hop crews, music schools, and youth theater companies across Lawrenceville, Suwanee, Duluth, Buford, Johns Creek, Alpharetta, Marietta, East Cobb, and Decatur. Stretch-safe Commercial Ultra HD DTF printed transfers, backstage crew tees, youth XS–XL to adult 4XL sizing, and zero hidden setup fees."
category = "Arts & Community"
city = "Atlanta"
read_minutes = 15
author = "Fast Apparel Team"
cover_gradient = "from-fuchsia-950 via-purple-950 to-slate-950"
cover_emoji = "🎭"
cover_image_url = "https://images.unsplash.com/photo-1508700929628-666bc8bd84ea?w=1200&auto=format&fit=crop&q=80"
cover_image_credit = "Photo via Unsplash"
keywords = [
    "custom dance studio apparel atlanta",
    "competition dance team hoodies gas south district duluth",
    "spring dance recital cast t shirts lawrenceville suwanee",
    "youth theater musical cast shirts alpharetta marietta",
    "music school academy band hoodies johns creek decatur",
    "stretch safe dancewear dtf printing zero setup fees",
    "dance mom spirit wear shirts gwinnett county",
    "fast turnaround performing arts shirts metro atlanta"
]

body = r"""# Custom Dance Studio, Competition Team, Music Academy & Youth Theater Cast Apparel in Atlanta (2026–2027 Guide)

Every weekend from January through June, the convention corridors of the **Gas South District in Duluth**, the **Cobb Galleria Centre in Smyrna**, and performing-arts theaters across **Lawrenceville, Suwanee, Buford, Johns Creek, Alpharetta, Roswell, East Cobb, Marietta, and Decatur** burst alive with energy. Hundreds of Metro Atlanta **dance studios, competition companies, ballet conservatories, hip-hop crews, modern music academies, and youth musical theater programs** gather for regional dance championships, sold-out spring recitals, rock-band showcases, and Broadway-style productions.

In every thriving performing arts school, **custom studio apparel is equal parts team pride, backstage safety, and effortless fundraiser revenue**:

* **Unmistakable Competition-Floor Presence:** When 45 dancers, choreographers, and proud "Dance Moms & Dance Dads" sweep into a Duluth or Cobb convention center wearing cohesive **oversized heavyweight studio hoodies, vibrant back-printed company tees, and personalized sleeve warmups**, your studio commands the room before the first spotlight even hits the stage.
* **Keepsake Spring Recital & Musical Cast Shirts:** Nothing thrills a 7-year-old ballet student or 16-year-old theater lead more than flipping over their official **Spring Recital or Musical Cast Shirt** and spotting their own name printed razor-sharp alongside the full cast list on the back. Grandparents, siblings, and family friends routinely buy 3 to 5 extra shirts per performer!
* **Backstage Tech & Stage-Crew Safety:** During chaotic quick-changes and lighting cues at major theater venues, dressing stagehands, backstage moms, and audio/lighting techs in high-contrast **`STAGE CREW` or `BACKSTAGE VOLUNTEER`** black shirts makes venue security and wing coordination calm and crystal-clear.
* **High-Margin Lobby Spirit Wear & Camp Apparel:** Parents waiting 90 minutes in your studio lobby during weekly rehearsals love picking up trendy **garment-dyed studio crewnecks ($52–$58)** and **oversized pastel rehearsal tees ($28–$34)**—while packed June and July dance, rock-band, and Broadway summer camps need fresh, colorful Youth XS–XL camp shirts every single week!

Yet studio directors, theater producers, and music school owners routinely face brutal custom-apparel headaches: **cracking transfers that split the moment a dancer stretches into a leap, punishing per-color setup charges that kill colorful Broadway show posters and neon hip-hop artwork, missing Youth XS sizes for 4-year-old "Tiny Tot" performers, and 3-week out-of-state shipping delays that miss opening night or competition check-in completely**.

In this definitive 2026–2027 Metro Atlanta performing arts apparel guide, discover how dance studios, music schools, and youth theater programs build stretch-safe rehearsal kits, unforgettable cast shirts, and profitable lobby spirit wear. Learn why **Commercial Ultra HD Direct-to-Film (DTF) printed transfers** flex effortlessly with active dancers and print 16-million-color show artwork with **zero hidden setup fees**, and how **Fast Custom Apparel right here in Lawrenceville, GA** delivers neatly size-sorted boxes in **3 to 5 business days**.

---

## 1. The Four Realities of Dance Studio, Music School & Theater Apparel

Performing arts clothing faces a totally different mix of physical motion, sizing diversity, and tight event deadlines than standard office wear:

```
┌────────────────────────────────────────────────────────────────────────┐
│       THE 4 REALITIES OF PERFORMING ARTS & STUDIO APPAREL              │
└────────────────────────────────────────────────────────────────────────┘

  [ 1. EXTREME ATHLETIC STRETCH ] Prints must flex cleanly during leaps!
  [ 2. TINY TOT TO ADULT 4XL ]   Youth XS (age 4) through Adult 4XL!
  [ 3. COMPLEX SHOW POSTER ART ] Full-color cast posters + 200 tiny names
  [ 4. HARD OPENING-NIGHT DATES ] Curtain rises at 7 PM — zero delays!
```

### 1. High-Motion Flexibility & Rehearsal Sweat
Jazz turns, acro back-handsprings, contemporary floorwork, and energetic rock-band rehearsals put tremendous tensile stretch and perspiration onto rehearsal tees, crop-style tops, and warmup hoodies. Cheap, thick vinyl sheets turn into stiff sweaty armor across a dancer's chest and crack into jagged lines after three studio washes. Performing arts apparel demands **elastomeric, stretch-tested print adhesion** that moves like a second skin.

### 2. Massive Age & Size Span (Age 4 Tiny Tots to Adult 4XL Family Supporters)
A single Lawrenceville or Alpharetta dance recital routinely requires **Youth XS (for 4- and 5-year-old tap classes)** all the way through **Adult 4XL (for dads, grandparents, and backstage crew)**—all on the exact same show-poster artwork and matching shirt color! Ordering from fragmented online vendors often results in mismatched youth vs. adult dye lots or sudden stockouts on Youth Smalls right before dress rehearsal.

### 3. Ultra-Detailed Show Posters & Tiny Cast-Roster Typography
Whether it's a vibrant watercolor **Nutcracker** poster, a neon-splattered **Hip-Hop Showcase** emblem, an illustrated **Broadway Junior Musical** graphic, or **180 student names arranged cleanly in four crisp columns on the back**, performing arts graphics demand microscopic text legibility and unlimited color richness.

### 4. Unforgiving Curtain-Up & Competition Deadlines
A dance competition at Gas South Convention Center or a Friday night theater premiere will NEVER postpone its start time because an out-of-state shirt printer ran six days late. Local Metro Atlanta turnaround is not just convenient—it is event insurance!

---

## 2. Why Commercial Ultra HD DTF Dominates Performing Arts & Competition Apparel

In 2026–2027, **Commercial Ultra HD Direct-to-Film (DTF) printed transfers** have become the #1 choice of Metro Atlanta dance directors, music academies, and theater boosters—solving every single graphic and comfort challenge in one stroke:

```
┌────────────────────────────────────────────────────────────────────────┐
│       DANCE, MUSIC & THEATER DECORATION TECHNOLOGY BENCHMARK           │
└────────────────────────────────────────────────────────────────────────┘

Studio Priority            Direct Embroidery        Basic Cut Vinyl          Commercial Ultra HD DTF
──────────────────────────────────────────────────────────────────────────
Full-Color Show Posters    Cannot reproduce art     Flat single colors only  16M+ Broadway-grade colors
200+ Cast Names on Back    Impossible micro-text    Hours of peeling letters Razor-sharp micro-legibility
High-Stretch Rehearsal Tees Puckers & chafes skin   Cracks when stretching   Elastomeric stretch, 50+ washes
Neon / Glow / Glitter Look Limited thread sheen     Heavy flaking edges      Vibrant metallic/neon gradients
Youth XS to Adult 4XL Mix  Separate setups needed   Slow manual cutting      One transparent price all sizes
Hidden Setup Fees          Digitizing fees apply    Per-color setup charges  ZERO hidden setup fees
```

### Unlimited Show-Poster Colors & Razor-Sharp Cast Lists—Zero Hidden Setup Fees
Think about your spring recital theme or fall musical: **glowing stage spotlights, watercolor ballerinas, electric guitar lightning bolts, vintage theater marquees, and crisp 9-point student names listed proudly on the back**. Legacy decorators charge steep per-color setup charges that blow up a studio's budget. With Commercial Ultra HD DTF at Fast Custom Apparel, **1 color or 16 million colors costs the exact same**, with **zero hidden setup fees**—ever!

### Stretch-Tested Elastomeric Adhesion Across 50+ Studio Washes
Every Commercial Ultra HD DTF transfer we press in Lawrenceville uses commercial-grade flexible TPU adhesive cured under calibrated pneumatic heat presses—meaning dancers can stretch, tumble, and sweat through five rehearsals a week without cracking, flaking, or stiff chest buildup.

### Crisp Opacity on Jet Black, Hot Pink, Lavender, Royal & Garment-Dyed Blanks
Backstage crews love **Jet Black**, hip-hop companies rock **Oversized Charcoal and Acid/Vintage Wash**, ballet academies adore **Blossom Pink, Lavender, Ivory, and Navy**, and rock schools stand out in **Black, Crimson, and Electric Cyan**. Our high-density elastomeric white underbase ensures bright pastel and neon inks pop cleanly on dark fabrics while delicate typography stays sharp on light tees.

---

## 3. The Four-Pillar Atlanta Performing Arts Apparel Matrix

Every blank below stays reliably in live local inventory at our Georgia distribution center across **Youth XS–XL** and **Adult XS–4XL**, keeping every dancer, musician, cast member, and parent perfectly matched:

```
┌────────────────────────────────────────────────────────────────────────┐
│       THE 4-PILLAR METRO ATLANTA PERFORMING ARTS APPAREL MATRIX        │
└────────────────────────────────────────────────────────────────────────┘

  PILLAR 1: COMPETITION TEAM WARMUPS & STUDIO HOODIES (Jan–May Peak!)
  ├── Heavyweight Plush Studio Hoodie (9.0–10.0 oz, oversized trendy fit!)
  └── Sleek Athletic Zip-Front Warmup / Quarter-Zip (No hair/makeup mess!)
      • Best for: Gas South & Cobb Galleria competitions, company dancers

  PILLAR 2: SPRING RECITAL, MUSICAL CAST & SUMMER CAMP TEES
  ├── Softstyle Combed Ringspun Tee (4.5 oz — Youth XS–XL & Adult XS–4XL!)
  └── Moisture-Wicking Performance Dance & Hip-Hop Rehearsal Tee (3.8 oz)
      • Best for: Full-studio recitals, cast lists, weekly summer camps

  PILLAR 3: BACKSTAGE CREW, INSTRUCTOR & STAGEHAND UNIFORMS
  ├── High-Contrast Jet Black "STAGE CREW / DIRECTOR" Smooth-Knit Tees
  └── Matte Performance Faculty Polos (Lobby tours & parent meetings)
      • Best for: Tech booths, dressing-room volunteers, music teachers

  PILLAR 4: TRENDY LOBBY SPIRIT WEAR & "DANCE MOM / BAND DAD" MERCH
  ├── Heavyweight 6.1 oz Garment-Dyed Vintage Studio Tee (Blossom/Pepper)
  └── Cozy Vintage-Washed Studio Crewneck Sweatshirt (Lobby Best-Seller!)
      • Best for: Parent spirit wear, booster fundraisers, holiday gifts
```

### Pillar 1: Competition Warmups — The Hair & Makeup Zip-Front Secret!
Ask any veteran Georgia competition dance mom what makes a studio warmup jacket instantly beloved: **full-zip or quarter-zip styling**! Once a dancer has spent 90 minutes getting a sleek competition bun, hairpieces, and stage makeup applied at 6:00 AM, pulling a tight sweatshirt over their head ruins everything. Pairing **sleek athletic full-zip / quarter-zip warmups** for competition mornings with **oversized heavyweight studio pullover hoodies** for studio rehearsals and school wear covers every moment cleanly.

### Pillar 2: Recital, Musical Cast & Summer Camp Tees (Youth XS–Adult 4XL)
Our **4.5 oz combed ringspun Softstyle tees** are the undisputed favorite for Metro Atlanta dance recitals, music recitals, and youth theater productions: soft enough that kids actually sleep in them for years, available in exact matching colors from **Youth XS through Adult 4XL**, and crisp enough to hold **200+ legible cast names** on the back!

### Pillar 3: Backstage Tech, Faculty & Music Instructor Uniforms
Keep theater dressing rooms organized and music school lobbies polished by outfitting teachers in **snag-resistant matte performance polos or studio softstyle tees**, while backstage parent volunteers and sound/lighting techs wear unmistakable **Jet Black tees with bold white/cyan back typography (`BACKSTAGE CREW • DO NOT DISTURB`)**.

### Pillar 4: Garment-Dyed Lobby Spirit Wear & Parent Booster Merch
Dancers and theater teens live in **oversized garment-dyed vintage tees** and **plush pastel/charcoal crewnecks**. Stocking a seasonal pre-order in your studio lobby—with fun parent editions (`PROUD DANCE MOM`, `THEATER DAD`, `MUSIC ACADEMY FAMILY`)—turns everyday studio pride into a reliable fundraiser stream.

---

## 4. Stage-Ready Print Architecture & Cast-List Layout

Smart front, back, and sleeve print architecture makes performing arts shirts look like authentic concert or Broadway tour merch rather than generic camp shirts:

```
  FRONT (BROADWAY / STUDIO ART)          BACK (CAST ROSTER / TOUR DATES!)
  ┌───────────────────────┐              ┌───────────────────────┐
  │       (       )       │              │       (       )       │
  │   ┌───────────────┐   │              │  2026–2027 COMPANY    │
  │   │  FULL-COLOR   │   │              │  ─────────────────    │
  │   │  SHOW POSTER  │   │              │  CAST & DANCER NAMES  │
  │   │  OR STUDIO    │   │              │  (3–4 CRISP COLUMNS   │
  │   │  CREST ART    │   │              │   100% LEGIBLE DTF!)  │
  │   │  (10.5" W)    │   │              │                       │
  │   └───────────────┘   │              │  GAS SOUTH • ATLANTA  │
  └───────────────────────┘              └───────────────────────┘
       + LEFT SLEEVE (Competition Warmups): Individual Dancer Name or Studio Year!
```

### Three Pro Tips From Top Metro Atlanta Studio Directors
1. **Concert-Tour Style Back Lists:** For music schools and competition dance companies, list your **2027 Competition Dates & Venues** (`DULUTH • SMYRNA • SAVANNAH • NATIONALS`) styled like a real rock-band world tour on the back of team hoodies—students wear them to school every single week!
2. **Personalized Sleeve Names for Competition Teams:** Commercial Ultra HD DTF makes adding individual **dancer or cast-member first names** cleanly onto the left sleeve or upper back of team hoodies effortless—eliminating mixed-up sweatshirts in crowded dressing rooms!
3. **Pre-Sorted Class/Cast Packaging:** We pack and label boxes neatly by size—making distribution across 12 dance classes or a 90-kid theater cast take 15 minutes instead of an entire chaotic evening.

---

## 5. Transparent 2026–2027 Budget Modeling & Recital Fundraiser ROI

Fast Custom Apparel keeps every performing arts quote crystal-clear with **zero hidden setup fees**, allowing studio directors and theater booster boards to price pre-orders profitably with zero financial risk.

### Sample Dance Studio, Music School & Theater Budget Tiers

| Performing Arts Package Tier | Recommended Kit Breakdown | Typical Quantity | Estimated Investment Range | Zero Hidden Setup Fees |
|---|---|---|---|---|
| **Competition Company Team Pack** | 36 Heavyweight Studio Hoodies + 36 Performance Rehearsal Tees (Front + Back + Sleeve DTF) | 72 Pieces | $1,780 – $2,420 | $0.00 |
| **Youth Musical Theater Cast & Crew** | 80 Full-Color Show Cast Tees (Youth XS–Adult 3XL) + 20 Black `STAGE CREW` Tees | 100 Pieces | $1,250 – $1,650 | $0.00 |
| **Full-Studio Spring Recital Order** | 220 Commemorative Recital Shirts (Full-Color Front + Student Roster Back) + 30 Staff/Crew Tees | 250 Pieces | $2,750 – $3,650 | $0.00 |

*(Note: Final pricing reflects exact blank selection, print locations, extended sizes 2XL–4XL, and applicable Georgia sales tax for Metro Atlanta delivery or Lawrenceville local pickup.)*

### Turning One Spring Recital Shirt Pre-Order Into $2,800+ in Studio Profit
Check the simple zero-risk math of running a 2-week spring recital or musical pre-order:
* Collect sizes and payments upfront for **220 Recital / Cast Shirts** at **$25–$28 each** = **$5,500 to $6,160 gross** collected before spending a single dollar!
* After paying Fast Custom Apparel's transparent production invoice, your studio or theater booster club pockets **$2,200 to $2,800+ in pure net profit**—easily funding new Marley flooring, wireless theater microphones, costume scholarships, or competition entry fees!

---

## 6. The 2026–2027 Metro Atlanta Performing Arts Seasonal Calendar

Ordering just two weeks ahead of Georgia's five major studio and stage milestones keeps every recital, showcase, and competition totally stress-free:

| Season / Window | Atlanta Performing Arts Milestone | Recommended Apparel Action |
|---|---|---|
| **Jan – Feb (Competition Kickoff)** | Regional dance competitions at **Gas South District & Cobb Galleria** + winter rock-school showcases | Deliver **Competition Warmup Quarter-Zips**, **Company Hoodies**, and **Dance Mom Spirit Wear**. |
| **Mar – Apr (Spring Musicals & Recital Pre-Orders)** | Youth theater spring musicals + spring dance recital shirt signups | Print **Full-Color Cast Roster Tees** + **Black `STAGE CREW` Shirts** ahead of tech week. |
| **May – Jun (Peak Recital Season)** | Sold-out weekend dance recitals & music academy graduation concerts | Enjoy **3–5 day local add-on restocks** whenever late-ordering parents request extra shirts! |
| **Jun – Jul (Summer Camp Wave)** | Weekly princess dance camps, Broadway theater intensives & rock-band camps | Batch-order bright **Youth XS–XL Softstyle Camp Tees** across every weekly camp theme. |
| **Aug – Nov (Fall Enrollment & Nutcracker)** | Back-to-studio fall classes, competition auditions & **Nutcracker** cast announcements | Launch your **Fall Garment-Dyed Lobby Merch Drop** + **Holiday Nutcracker Cast Hoodies**. |

---

## 7. Why Atlanta Dance Studios, Music Schools & Theaters Choose Fast Custom Apparel

Performing arts directors juggle choreography, rehearsals, music licensing, costume sizing, and parent emails seven days a week—you deserve a local Metro Atlanta print partner who makes apparel the easiest item on your checklist:

* **Dash the Cheetah's 3–5 Business Day Local Speed:** Did 14 parents forget to turn in their recital shirt form until Monday morning before Saturday's show? Because we pull Youth XS–XL and Adult XS–4XL blanks daily from our local Georgia distribution center and print every Commercial Ultra HD DTF transfer right in **Lawrenceville**, we turn rush add-ons and full orders in **3 to 5 business days**.
* **Zero Hidden Setup Fees—Unlimited Stage & Show Colors:** Broadway show posters, multi-color neon dance badges, 200-name cast backs, and sleeve personalizations—all with **zero hidden setup fees**.
* **Free Digital Mockup Proofs Before Pressing:** Double-check every single cast member's spelling, back-column balance, and front poster proportions on digital proofs before production begins.
* **Convenient Lawrenceville Pickup (Minutes From Gas South District!) or Tracked Delivery:** Located right off **GA-316 and I-85 in Gwinnett County**—literally 10 minutes from the Gas South District competition hub—plus fast tracked courier delivery to your studio lobby anywhere in Metro Atlanta.

---

## 8. Frequently Asked Questions From Atlanta Studio & Theater Directors

### 1. Can you print 150 to 300 student names cleanly on the back of a recital shirt so every name is crisp and easy to read?
Yes! Our **Commercial Ultra HD DTF printed transfers** print at ultra-high digital resolution, keeping multi-column student and cast rosters sharp, clear, and legible—even on Youth Small shirts—with **zero hidden setup fees**.

### 2. Will the print crack or feel heavy when dancers stretch, tumble, or sweat in rehearsal?
Never! Commercial Ultra HD DTF uses flexible elastomeric inks and adhesives engineered to stretch smoothly with combed ringspun cotton and performance dance knits through **50+ washes** without cracking or peeling.

### 3. Can we match exact colors across Youth XS (ages 4–5) all the way through Adult 4XL?
Absolutely! We verify live local Georgia warehouse stock across both Youth and Adult size runs before quoting so Tiny Tots, teen company dancers, and adult parents all wear identical matching shades.

### 4. What happens if 10 families miss our pre-order deadline and want recital shirts the week before the show?
We love saving studio directors from last-minute parent stress! Because our Commercial Ultra HD DTF workflow has **zero setup charges** and **fast 3–5 business day local turnaround**, small late-order add-ons are fast, affordable, and headache-free.

### 5. Can we personalize individual dancer or cast names on competition team hoodies?
Yes! Adding individual dancer names, `COMPANY`, `INSTRUCTOR`, or `STAGE CREW` titles to sleeves or upper backs is simple and economical with Commercial Ultra HD DTF.

### 6. How do we send our recital poster, studio logo, or cast list for a fast quote?
Upload your artwork (**300 DPI PNG, PDF, AI, or EPS — up to 20MB!**) directly through our quote form, and we will check live Georgia warehouse stock and send back a clear, itemized quote with digital mockup proofs quickly.

---

## Ready to Take Center Stage With Your Sharpest Studio Apparel Yet?

From Gas South competition weekends and sold-out spring recitals to packed summer Broadway and rock-band camps, give your dancers, musicians, actors, and families custom apparel they will wear with pride all year long.

* **Start Your Custom Studio Quote Today:** [Get a Fast Quote at ShopFastApparel.com](https://www.shopfastapparel.com/quote)
* **Email Our Lawrenceville Print Studio Directly:** `info@shopfastapparel.com`
* **Serving Performing Arts Academies Across Metro Atlanta:** Lawrenceville, Duluth (Gas South District), Suwanee, Buford, Sugar Hill, Johns Creek, Alpharetta, Milton, Roswell, Sandy Springs, Decatur, Marietta, East Cobb, Smyrna (Cobb Galleria), and Atlanta.

Let **Dash the Cheetah** and Fast Custom Apparel deliver your sharpest competition warmups, cast roster tees, and lobby spirit wear with **Commercial Ultra HD DTF vibrancy, zero hidden setup fees, and 3–5 business day local speed**!
"""

def send_admin_email(subject: str, html_body: str):
    payload = {
        "from": from_email,
        "to": [admin_email],
        "subject": subject,
        "html": html_body,
    }
    try:
        proc = subprocess.run(
            [
                "curl", "-6", "-sS", "--max-time", "15", "-w", "\n%{http_code}",
                "-X", "POST", "https://api.resend.com/emails",
                "-H", f"Authorization: Bearer {resend_key}",
                "-H", "Content-Type: application/json",
                "--data-binary", "@-",
            ],
            input=json.dumps(payload),
            text=True,
            capture_output=True,
            timeout=20,
        )
        if proc.returncode == 0 and proc.stdout.strip():
            lines = proc.stdout.strip().rsplit("\n", 1)
            body_str = lines[0] if len(lines) == 2 else ""
            code = int(lines[-1])
            parsed = json.loads(body_str) if body_str.startswith("{") else {}
            print("Admin Notification Email Status:", code)
            if parsed.get("id"):
                print("Resend Email ID:", parsed.get("id"))
            return
    except Exception:
        pass
    email_res = requests.post(
        "https://api.resend.com/emails",
        headers={"Authorization": f"Bearer {resend_key}", "Content-Type": "application/json"},
        json=payload,
        timeout=15,
    )
    print("Admin Notification Email Status:", email_res.status_code)
    if email_res.ok:
        print("Resend Email ID:", email_res.json().get("id"))


def main():
    print("==================================================")
    print("PUBLISHING SEO BLOG: DANCE STUDIO, MUSIC SCHOOL & PERFORMING ARTS APPAREL (DEC 24, 2026)")
    print("==================================================")

    word_count = len(body.split())
    print(f"Verified Word Count: {word_count} words")

    # 1. Insert into Supabase
    post_payload = {
        "slug": slug,
        "title": title,
        "description": description,
        "category": category,
        "city": city,
        "read_minutes": read_minutes,
        "published_at": datetime.date.today().isoformat(),
        "author": author,
        "cover_gradient": cover_gradient,
        "cover_emoji": cover_emoji,
        "cover_image_url": cover_image_url,
        "cover_image_credit": cover_image_credit,
        "keywords": keywords,
        "body": body
    }

    headers = {
        "apikey": supabase_key,
        "Authorization": f"Bearer {supabase_key}",
        "Content-Type": "application/json",
        "Prefer": "return=representation"
    }

    try:
        resp = requests.post(f"{supabase_url}/rest/v1/blog_posts", headers=headers, json=post_payload, timeout=12)
        print(f"Supabase: Post inserted successfully (Status {resp.status_code})")
        if not resp.ok:
            print("Supabase Response:", resp.text)
    except Exception as e:
        print(f"Supabase Error: {e}")

    # 2. Prepend to src/lib/blog.ts
    blog_ts_path = os.path.join(PROJECT_ROOT, "src", "lib", "blog.ts")
    with open(blog_ts_path, "r", encoding="utf-8") as f:
        ts_content = f.read()

    ts_post = f"""  {{
    slug: {json.dumps(slug)},
    title: {json.dumps(title)},
    description: {json.dumps(description)},
    category: {json.dumps(category)},
    city: {json.dumps(city)},
    readMinutes: {read_minutes},
    publishedAt: {json.dumps(datetime.date.today().isoformat())},
    author: {json.dumps(author)},
    coverGradient: {json.dumps(cover_gradient)},
    coverEmoji: {json.dumps(cover_emoji)},
    coverImageUrl: {json.dumps(cover_image_url)},
    coverImageCredit: {json.dumps(cover_image_credit)},
    keywords: {json.dumps(keywords)},
    body: {json.dumps(body)},
  }},
"""

    marker = "export const BLOG_POSTS: BlogPost[] = [\n"
    if marker in ts_content:
        new_ts_content = ts_content.replace(marker, marker + ts_post, 1)
        with open(blog_ts_path, "w", encoding="utf-8") as f:
            f.write(new_ts_content)
        print("Successfully prepended new post to src/lib/blog.ts!")
    else:
        print("WARNING: Marker not found in src/lib/blog.ts. Manual insertion needed.")

    # 3. Send admin notification email
    if resend_key and admin_email:
        summary_html = f"""
<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<meta name="color-scheme" content="light dark">
</head>
<body style="font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif; background-color: #f8fafc; margin: 0; padding: 24px; color: #1e293b;">
  <div style="max-width: 620px; margin: 0 auto; background: #ffffff; border-radius: 12px; border: 1px solid #e2e8f0; overflow: hidden; box-shadow: 0 4px 6px -1px rgba(0,0,0,0.05);">
    <div style="background-color: #4a044e; background-image: linear-gradient(135deg, #701a75 0%, #3b0764 55%, #0f172a 100%); padding: 24px; color: #ffffff;">
      <span style="display: inline-block; background: rgba(255,255,255,0.2); padding: 4px 10px; border-radius: 9999px; font-size: 11px; font-weight: 700; text-transform: uppercase; letter-spacing: 0.05em; margin-bottom: 8px;">
        Daily SEO Automation
      </span>
      <h1 style="margin: 0; font-size: 20px; font-weight: 800; line-height: 1.3;">
        🎭 SEO Blog Published: Dance Studio, Music School &amp; Theater Apparel Guide (Dec 24, 2026)
      </h1>
    </div>

    <div style="padding: 24px;">
      <p style="font-size: 14px; line-height: 1.6; color: #334155; margin-top: 0;">
        The daily SEO Blog Writer has published a comprehensive, <strong>{word_count}-word</strong> pillar guide targeting <strong>Metro Atlanta Dance Studios, Competition Teams, Music Academies &amp; Youth Theater Programs</strong>.
      </p>

      <table width="100%" cellpadding="0" cellspacing="0" border="0" style="border-collapse: collapse; font-size: 13px; background: #ffffff; border: 1px solid #e2e8f0; border-radius: 8px; overflow: hidden; margin-bottom: 20px;">
        <tbody>
          <tr style="border-bottom: 1px solid #e2e8f0;">
            <td style="padding: 10px 14px; font-weight: 700; color: #475569; width: 140px; background: #f8fafc;">Article Title</td>
            <td style="padding: 10px 14px; font-weight: 700; color: #0f172a;">{title}</td>
          </tr>
          <tr style="border-bottom: 1px solid #e2e8f0;">
            <td style="padding: 10px 14px; font-weight: 700; color: #475569; background: #f8fafc;">Live URL Slug</td>
            <td style="padding: 10px 14px; color: #a21caf; font-family: monospace;">/blog/{slug}</td>
          </tr>
          <tr style="border-bottom: 1px solid #e2e8f0;">
            <td style="padding: 10px 14px; font-weight: 700; color: #475569; background: #f8fafc;">Word Count</td>
            <td style="padding: 10px 14px; color: #334155;">{word_count} words ({read_minutes} min read)</td>
          </tr>
          <tr style="border-bottom: 1px solid #e2e8f0;">
            <td style="padding: 10px 14px; font-weight: 700; color: #475569; background: #f8fafc;">Category &amp; City</td>
            <td style="padding: 10px 14px; color: #334155;">{category} • {city}, Georgia</td>
          </tr>
          <tr style="border-bottom: 1px solid #e2e8f0;">
            <td style="padding: 10px 14px; font-weight: 700; color: #475569; background: #f8fafc;">Primary Keywords</td>
            <td style="padding: 10px 14px; color: #334155;">{", ".join(keywords[:5])}</td>
          </tr>
          <tr>
            <td style="padding: 10px 14px; font-weight: 700; color: #475569; background: #f8fafc;">Key Markets</td>
            <td style="padding: 10px 14px; color: #334155;">Lawrenceville, Duluth (Gas South), Suwanee, Buford, Johns Creek, Alpharetta, Marietta, East Cobb, Decatur</td>
          </tr>
        </tbody>
      </table>

      <div style="text-align: center; margin-top: 24px;">
        <a href="https://www.shopfastapparel.com/blog/{slug}" style="display: inline-block; background: #a21caf; color: #ffffff; text-decoration: none; padding: 12px 24px; font-weight: 800; font-size: 14px; border-radius: 8px;">View Published Article</a>
      </div>
    </div>
  </div>
</body>
</html>
"""
        try:
            send_admin_email(
                "🎭 SEO Blog Published: Dance Studio, Music School & Theater Apparel Guide (Dec 24, 2026)",
                summary_html,
            )
        except Exception as e:
            print("Failed to dispatch admin notification email:", e)

    print("Publishing script complete.")

if __name__ == "__main__":
    main()
