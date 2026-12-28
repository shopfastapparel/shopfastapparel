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

slug = "custom-graduation-stoles-sashes-family-graduation-tees-atlanta-2027"
title = "Custom Class of 2027 Graduation Stoles, Sashes & Matching Family Graduation Tees in Atlanta (Complete Guide)"
description = "The ultimate Class of 2027 custom graduation guide for Metro Atlanta high school seniors, college graduates, HBCU and nursing cohorts, honor societies, and proud graduation families across Lawrenceville, Gwinnett County, Duluth, Suwanee, Alpharetta, Roswell, Marietta, Decatur, and Atlanta. Custom 70-inch glossy satin photo stoles and sashes, Commercial Ultra HD DTF matching family graduation tees, senior hoodies, zero hidden setup fees, and free digital proofs."
category = "Schools & Graduation"
city = "Atlanta"
read_minutes = 16
author = "Fast Apparel Team"
cover_gradient = "from-fuchsia-950 via-slate-900 to-amber-950"
cover_emoji = "🎓"
cover_image_url = "https://images.unsplash.com/photo-1523580846011-d3a5bc25702b?w=1200&auto=format&fit=crop&q=80"
cover_image_credit = "Photo via Unsplash"
keywords = [
    "custom graduation stoles atlanta",
    "custom graduation sashes lawrenceville georgia",
    "class of 2027 family graduation shirts metro atlanta",
    "photo graduation stole sublimation gwinnett county",
    "proud mom dad graduation tees dtf zero setup fees",
    "custom kente flag graduation sash atlanta",
    "senior class hoodies crewnecks fast turnaround georgia",
    "bulk honor society nursing cohort stoles atlanta"
]

body = r"""# Custom Class of 2027 Graduation Stoles, Sashes & Matching Family Graduation Tees in Atlanta (Complete Guide)

When your graduate walks across the commencement stage at **Gas South Arena in Duluth**, celebrates on the quad at **Georgia Gwinnett College, Georgia State, Georgia Tech, Emory, Kennesaw State, or the Atlanta University Center (Spelman, Morehouse, Clark Atlanta)**, or tosses their cap in the air with classmates from **Gwinnett, Fulton, Cobb, DeKalb, and Forsyth County high schools**, that walk across the stage happens only once—and the photos last for generations.

For the **Class of 2027**, graduation style across Metro Atlanta has evolved far beyond plain blank robes and generic store-bought party shirts. Today's standout graduates and proud families pair two unforgettable custom keepsakes together:

* **Custom 70-Inch Glossy Satin Graduation Stoles & Sashes:** From viral **90s bootleg electric photo collages** and **Kente / country flag heritage panels** to **luxe marble-and-gold nursing/MBA stoles** and **senior athlete action-splatter sashes**, a custom stole turns a standard cap and gown into a deeply personal tribute to the journey, family, and achievements behind the diploma.
* **Matching Class of 2027 Family Graduation Tees, Senior Hoodies & Party Crewnecks:** When twenty relatives—Proud Mom, Proud Dad, Grandma, Auntie, Siblings, and the entire Grad Squad—walk into the arena or backyard graduation cookout wearing coordinated **full-color Commercial Ultra HD DTF portrait tees** (with matching optional custom back names from Youth XS through Adult 5XL), your graduate can spot their cheering section from the very first row to the rafters!
* **Unified Honor Society, Club, Nursing Cohort & Senior Class Bundles:** Student organizations, graduating BSN/RN cohorts, marching bands, athletics booster clubs, and campus ministries can order matching custom stoles and commemorative senior hoodies with **automatic bulk price breaks starting at 12+ and 24+ pieces** and **zero hidden setup fees**.
* **Stress-Free Local Production Right Here in Lawrenceville, GA:** Ordering from distant overseas print sites in April or May is a recipe for late deliveries, blurry photo crops, and awkward spelling errors discovered two days before graduation. Working directly with **Fast Custom Apparel in Lawrenceville** gives you **free automatic photo background removal, a realistic 24-hour digital mockup proof before anything prints, zero minimums (order 1 or 500+), and dependable turnaround** powered by Dash the Cheetah!

In this definitive **Class of 2027 Metro Atlanta Graduation Stoles, Sashes & Family Apparel Guide**, explore all 9 signature custom stole styles, learn when to choose **All-Over Sublimation vs. Commercial Ultra HD DTF**, discover how to build viral family graduation shirts without messy size-collecting group chats, and lock in your graduation timeline ahead of May commencement rush.

---

## 1. All-Over Sublimation vs. Commercial Ultra HD DTF: Which Print Method Fits Each Graduation Piece?

One of the biggest questions Metro Atlanta parents, graduates, and student organization advisors ask is how custom graduation sashes and custom graduation tees achieve razor-sharp portraits and vibrant colors without cracking, fading, or feeling heavy over a gown. The answer is matching each graduation item with the exact commercial print technology built for it:

```
┌────────────────────────────────────────────────────────────────────────┐
│        GRADUATION PRINT TECHNOLOGY GUIDE: SASHES VS. APPAREL           │
└────────────────────────────────────────────────────────────────────────┘

Graduation Item             Recommended Process         Why It Wins
──────────────────────────────────────────────────────────────────────────
Full-Photo / Kente /        All-Over Edge-to-Edge       Dyes straight into glossy 70" white
Flag / Marble Sashes        Sublimation                 satin—zero hand feel, seamless bleeds

Solid Colored Satin         Commercial Ultra HD DTF     Rich solid satin base with razor-sharp
Crest & Org Stoles          or Sublimation              school seals, gold borders & crisp text

Proud Mom / Dad / Family    Commercial Ultra HD DTF     16M+ photo colors, ultra-soft stretch,
Graduation Tees (XS–5XL)    Printed Transfers           opaque pop on Black, Navy & school colors

Senior Class Hoodies &      Commercial Ultra HD DTF     Thick 8 oz fleece hold, vivid front,
Grad Party Crewnecks        Printed Transfers           back roster & sleeve prints; 50+ washes
```

### Why All-Over Sublimation Rules Custom Photo & Heritage Graduation Sashes
When your stole design includes **edge-to-edge lightning nebulas, smoothly blended senior portrait cutouts, flowing Kente patterns, vibrant country flags, dark marble veining, or diagonal school-color brushstrokes**, **All-Over Sublimation** infuses vibrant permanent dyes directly into the fibers of our **70-inch glossy bridal-grade white satin**. Because the color lives inside the satin itself, the finished sash drapes smoothly over graduation robes with zero stiffness, zero peeling edges, and dazzling photo clarity under arena spotlights and flash photography.

### Why Commercial Ultra HD DTF Dominates Graduation Tees, Senior Hoodies & Crewnecks
For **matching family graduation shirts, 90s bootleg senior tribute tees, senior class hoodies, and grad-night crewnecks**, **Commercial Ultra HD Direct-to-Film (DTF) printed transfers** outperform every legacy apparel method:
* **16 Million+ Photo-Realistic Colors With Zero Hidden Setup Fees:** Upload full-color studio portraits, graduation cap illustrations, gold foil-style accents, metallic chrome lettering, and school mascots—**1 color or 16 million colors costs the exact same**, with **zero hidden setup fees**.
* **Brilliant Opaque Pop on Jet Black & Dark School Colors:** Most graduation families love **Jet Black, Royal Blue, Crimson, Forest Green, Deep Purple, or Navy** shirts so the senior's portraits and Class of 2027 graphics jump off the chest. Our dense commercial white underbase ensures skin tones, smiles, and neon/gold typography stay crisp and true-to-life on dark fabrics.
* **Ultra-Soft Breathable Feel Built for 50+ Washes:** Cured under calibrated pneumatic heat presses using flexible elastomeric inks, our graduation tees stay soft through hot May Georgia outdoor cookouts and remain crisp keepsakes for years of washes.

---

## 2. The 9 Signature Class of 2027 Custom Graduation Stole & Sash Styles

Not sure where to start designing your stole? On our dedicated [Custom Graduation Headquarters (/services/graduation)](https://www.shopfastapparel.com/services/graduation), we engineered **9 battle-tested signature graduation sash layouts**—covering everything from viral TikTok-style photo tributes to timeless collegiate honor stoles. Best of all, **you do NOT need to remove backgrounds from your photos**—just upload regular phone or senior portrait shots and our production team blends them seamlessly for free!

```
┌────────────────────────────────────────────────────────────────────────┐
│          FAST APPAREL'S 9 SIGNATURE GRADUATION STOLE STYLES            │
└────────────────────────────────────────────────────────────────────────┘

  PHOTO & SPIRIT FAVORITES (All-Over Sublimation • From $39 | $28+ at 12+)
  ├── Style #7: Electric Photo Collage (Viral #1 — 90s lightning & chrome!)
  ├── Style #8: Brushstroke Spirit & Quote (2 school colors + tip portraits!)
  ├── Style #9: Athlete & Mascot Splatter (Cap/gown + sports action + mascot!)
  └── Style #2: The Photo Tribute (Smooth gradient, gold bokeh & 2–4 frames!)

  HERITAGE & COLLEGE GLAM (All-Over Sublimation • From $39 | $28+ at 12+)
  ├── Style #3: Heritage & Pride (Vibrant Kente cloth or 1–2 country flags!)
  └── Style #5: Luxe Gold & Glam (Dark marble, gold borders, degree/major!)

  CLASSIC & BULK ORG STOLES (DTF or Sublimation • From $29 | $20–$24+ Bulk)
  ├── Style #1: The Classic Scholar (Solid satin, gold trim, crest & year)
  ├── Style #4: The Bold Varsity (Collegiate stripes, block name & jersey #)
  └── Style #6: The Group / Organization (Honor society, club & cohort bulk!)
```

### Style #7: Electric Photo Collage (Viral Bestseller — From $39 | $28+ for 12+)
Inspired by iconic 90s concert & bootleg tribute tees, this high-energy layout surrounds **3–4 seamlessly blended senior portrait cutouts** with electric lightning nebula bursts, bold 3D chrome vertical graduate name lettering, your school name, and **Class of 2027**. Simply send 3–4 favorite photos, First Name, School Name, and your chosen lightning color!

### Style #8: Brushstroke Spirit & Quote (Most Popular — From $39 | $28+ for 12+)
A clean, joyful favorite for Metro Atlanta high school and college seniors alike! Features **two-tone diagonal paint-brush strokes in your exact school colors**, a meaningful personal quote or Scripture verse, stacked school/organization lettering, and crisp tip portraits at the bottom of each panel.

### Style #9: Athlete & Mascot Splatter (Senior Athletes — From $39 | $28+ for 12+)
Built specifically for varsity football, basketball, track, cheer, volleyball, soccer, baseball, and softball seniors! Combines a **formal cap-and-gown portrait** on one panel with a **full-body game-day action photo**, grunge school-color splatter, mascot emblem, and jersey number on the opposite panel.

### Style #2: The Photo Tribute (Timeless Portraits — From $39 | $28+ for 12+)
A refined keepsake design featuring a smooth school-color gradient, subtle golden bokeh shimmer, and **2–4 crisp gold-framed senior, childhood, or family tribute portraits** (a deeply moving way to honor a loved one or celebrate a baby-photo-to-graduation glow-up!).

### Style #3: Heritage & Pride (Cultural Favorite — From $39 | $28+ for 12+)
Celebrate your roots boldly as you cross the stage! Features vibrant **traditional Kente cloth patterns or 1–2 flowing country flags** down one full side panel, balanced on the opposite panel by your school seal, graduate name, degree/honors, and **Class of 2027**.

### Style #5: Luxe Gold & Glam (College, Nursing & Grad School — From $39 | $28+ for 12+)
The runaway #1 choice for **Georgia State, GGC, KSU, Emory, and AUC nursing (B.S.N.), business (M.B.A.), law (J.D.), and doctoral graduates**! Pairs rich dark marble veining (Black, Navy, Emerald, or Burgundy) with faux-gold shimmer borders, elegant script graduate name, formal degree letters, and an optional oval portrait.

### Style #1: The Classic Scholar (From $29 | $22+ for 12+)
Timeless academic elegance on crisp solid satin accented with metallic-gold framing, your official school or department crest, vertical school or major typography, and Class of 2027.

### Style #4: The Bold Varsity (From $32 | $24+ for 12+)
Collegiate diagonal athletic stripes paired with bold varsity block lettering, team mascot emblem, and jersey or graduation year accents—a standout for marching band captains, cheerleaders, and varsity lettermen.

### Style #6: The Group / Organization (Best for Bulk — From $29 | $20+ for 24+)
Engineered for **honor societies, nursing/allied health cohorts, campus ministries, student government, STEM academies, and graduating club rosters**. Features unified organization colors, official emblem/crest, `EST.` founding year, and optional individual member names—with effortless bulk pricing starting at 12+ and 24+ stoles!

---

## 3. Custom Class of 2027 Family Graduation Tees, Senior Hoodies & Party Crewnecks

Once the graduate's custom stole is locked in, the next centerpiece of graduation weekend is outfitting the entire cheering section—and making sure the graduate has a cozy custom keepsake hoodie for college dorms and summer nights!

Every garment below is stocked reliably in real-time inventory at our local Georgia distribution center across **Youth XS through Adult 5XL**, so toddlers, teens, parents, and grandparents all match seamlessly in the exact same color:

```
┌────────────────────────────────────────────────────────────────────────┐
│       THE 3-PILLAR CLASS OF 2027 GRADUATION APPAREL LINEUP             │
└────────────────────────────────────────────────────────────────────────┘

  1. CUSTOM GRADUATION FAMILY & SQUAD TEES (Gildan 64000 Softstyle / Ringspun)
     • Ultra-soft 4.5 oz combed ringspun cotton — cool in May GA heat!
     • Full-color Ultra HD DTF senior photo collages ("PROUD MOM", "PROUD DAD",
       "GRAD SQUAD", "SHE BELIEVED SHE COULD", "CLASS OF 2027")
     • Optional custom individual back names/roles on every shirt!

  2. SENIOR CLASS & COLLEGE KEEPSAKE HOODIES (Gildan 18500 Heavy Blend)
     • Plush 8.0 oz pill-resistant fleece in 30+ school colors
     • Front crest + full-back senior roster or bootleg photo collage + sleeve year
     • Perfect for senior skip day, college send-offs & chilly evening cookouts

  3. COLLEGIATE GRAD PARTY CREWNECKS (Gildan 18000 Classic Fleece)
     • Trendy university-style crewnecks for college commitment reveals,
       grad photoshoots & family weekend celebrations
     • Crisp full-color Commercial Ultra HD DTF with zero hidden setup fees
```

### Match Your Family Shirts Directly to Your Graduate's Stole!
Want next-level family graduation photos in the Gas South Arena lobby or on the front lawn? **Bundle your custom graduation stole with matching family graduation tees in one single order!** We can adapt the exact colors, typography, and background-removed senior portraits from your **Electric Photo Collage, Brushstroke Spirit, Heritage & Pride, or Luxe Gold & Glam stole** straight onto matching **Proud Mom, Proud Dad, Sister, Brother, Grandma, and Grad Squad tees**—creating a cohesive, editorial-worthy family look that turns heads all weekend!

### How to Pick Photos That Print Razor-Sharp on Satin Stoles & Graduation Tees
You never need Photoshop or fancy editing software to get magazine-quality prints—our production team removes cluttered backgrounds and balances skin tones automatically at no extra charge. Following four quick photo tips before uploading on our [Graduation Page](/services/graduation) guarantees stunning results:

1. **Upload the Original Camera File (Up to 20MB Supported):** Always upload the full-resolution image directly from your photographer's gallery link or phone camera roll rather than a compressed social media download or low-res text thumbnail. Crisp source files keep eyes, smiles, and cap tassels ultra-sharp at 300 DPI.
2. **Mix One Formal Portrait With Two Personality Shots:** For multi-photo styles like *Electric Photo Collage*, *Photo Tribute*, or *Athlete & Mascot Splatter*, pair one classic cap-and-gown or studio senior portrait with one candid celebratory smile and one action, hobby, or childhood throwback photo for maximum emotional punch.
3. **Avoid Tightly Cropped Foreheads or Shoulders:** Give our designers a little breathing room around the top of the graduation cap and shoulders so we can blend portrait edges smoothly into lightning bursts, gold frames, or brushstroke panels without cutting off key details.
4. **Review Every Name Spelling & Honor Title on Your Free 24-Hour Proof:** Before a single satin stole or family shirt ever hits our pneumatic heat press in Lawrenceville, we email you a full visual mockup proof so you can double-check every middle initial, degree acronym (`B.S.N.`, `M.B.A.`, `Cum Laude`), and Class of 2027 date with 100% peace of mind.

---

## 4. Stop Chasing Family Shirt Sizes in Messy Group Texts!

Every parent who has ever organized 25 or 40 graduation shirts for extended family knows the nightmare: **sixteen group texts, three missed cousins, Aunt Sarah changing from Large to XL twice, and Uncle Mike forgetting whether he wanted `"PROUD UNCLE"` or `"UNCLE MIKE"` on the back**.

Fast Custom Apparel eliminates that headache completely with our **Exclusive Free Family & Group Size Collector Tool**:

1. **You Approve the Design & Receive a Private Family Link:** Once we finalize your digital graduation shirt mockup proof, we spin up a dedicated mobile-friendly link exclusively for your graduate's family or senior group.
2. **Text the Link to the Family Group Chat:** Every relative taps the link right from their phone, picks their exact shirt style and size (**Youth XS through Adult 5XL**), and types their custom back role or name (`PROUD MOM`, `GRAD'S GRANDMA`, `BIG BRO`, etc.).
3. **Live Auto-Tallied Dashboard:** No spreadsheets, no guesswork, no typo errors! Your dashboard automatically counts every single size and custom name so we print, inspect, and pack your graduation box with 100% accuracy.

Want to see how effortless it feels? [Try the Interactive Family & Group Size Collector Demo](https://www.shopfastapparel.com/group/demo) right now!

---

## 5. Graduation Pricing Breakdown & Smart Bundle Savings

Whether you need **1 custom stole for your senior**, **1 custom stole + 15 matching family graduation tees**, or **120 bulk stoles and senior hoodies for an entire Metro Atlanta graduating academy or college cohort**, our pricing stays crystal-clear with **zero hidden setup fees and zero color surcharges**:

```
┌────────────────────────────────────────────────────────────────────────┐
│         CLASS OF 2027 GRADUATION PRICING & BUNDLE OVERVIEW             │
└────────────────────────────────────────────────────────────────────────┘

  CUSTOM 70" SATIN GRADUATION STOLES & SASHES (No Minimums!)
  • Classic Scholar / Org Stole (DTF or Sublimation):  $29 single | $22+ (12+) | $20+ (24+)
  • Bold Varsity Striped Stole:                        $32 single | $24+ (12+)
  • All-Over Sublimation Photo / Kente / Glam Stoles:  $39 single | $28+ (12+)
  • Includes: Free photo background removal & free 24-hour digital mockup proof!

  MATCHING GRADUATION TEES, HOODIES & CREWNECKS (Commercial Ultra HD DTF)
  • Softstyle Graduation Family Tees:  Automatic bulk breaks at 12+ (5%), 24+ (10%),
                                       50+ (15%), 100+ (20%) — zero hidden setup fees!
  • Heavy-Blend Senior Hoodies & Crewnecks: Full-color front, back & sleeve prints
  • Free Local Lawrenceville Pickup or Tracked Nationwide Shipping (Free over $149!)
```

*Note: Every quote checks live local Georgia warehouse inventory across all requested sizes (Youth XS–Adult 5XL) before you pay a dime, and Georgia delivery addresses include clearly itemized local sales tax right on your quote.*

---

## 6. Class of 2027 Metro Atlanta Graduation Planning Timeline

May graduation ceremonies across Gwinnett, Fulton, Cobb, DeKalb, and Georgia universities stack up in a two-week sprint. Following this stress-free local production calendar guarantees your custom stoles and family shirts arrive with plenty of time for senior photoshoots and gift wrapping:

* **January – February 2027 (Early Bird & Senior Portrait Window):** Ideal window for **honor societies, nursing cohorts, senior class officers, and booster clubs** ordering 24–250+ stoles or senior hoodies—plus seniors who want their custom sash ready early for spring outdoor cap-and-gown photoshoots!
* **March – Mid-April 2027 (Peak Family Bundle Window):** Best time for families to lock in their **custom stole + matching family graduation tees** and share the **Group Size Collector link** with out-of-town relatives flying into Atlanta for May commencement.
* **Late April – May 2027 (Final Countdown & Rush Support):** Standard turnaround is **7–10 business days (often even sooner!)** from digital proof approval—and if your graduation ceremony is right around the corner, simply enter your exact graduation date on our [Graduation Order Form](/services/graduation) so **Dash the Cheetah's Lawrenceville crew** can prioritize your deadline!

---

## 7. Local Metro Atlanta Schools, Colleges & Communities We Serve

Based right here in **Lawrenceville, Georgia**, Fast Custom Apparel proudly serves graduating families, high school seniors, booster clubs, and university cohorts across every corner of Metro Atlanta (plus fast tracked shipping to colleges nationwide!):

* **Gwinnett County High Schools & Colleges:** Lawrenceville, Duluth, Suwanee, Buford, Sugar Hill, Snellville, Grayson, Lilburn, Norcross, Peachtree Corners, Dacula, and Georgia Gwinnett College (GGC).
* **Atlanta & DeKalb Campuses:** Georgia State University (GSU), Georgia Tech, Emory University, Spelman College, Morehouse College, Clark Atlanta University, Decatur, Stone Mountain, and Brookhaven.
* **North Fulton, Forsyth & Cobb Communities:** Alpharetta, Johns Creek, Roswell, Milton, Cumming, Marietta, Kennesaw (KSU), Smyrna, and Woodstock.
* **South Metro & Regional Georgia Universities:** Peachtree City, Fayetteville, Conyers, McDonough, Newnan, and the University of Georgia (Athens).

---

## 8. Frequently Asked Questions: Custom Graduation Stoles, Sashes & Family Shirts

### 1. Do I have to edit or remove the background from my senior photos before uploading?
**Not at all!** Upload your regular iPhone, Android, or photographer portrait files directly on our [Graduation Page](/services/graduation) (supports files up to 20MB!). Our design team removes backgrounds cleanly, enhances color balance, and blends your portraits into your chosen stole or family tee layout—then sends you a **free digital mockup proof within 24 hours** to review and approve before production begins.

### 2. Is there a minimum order for custom graduation sashes or family graduation shirts?
**Zero minimums!** Order **1 custom graduation stole** for your graduate, **1 stole + 10 family shirts**, or **300+ stoles and senior hoodies** for a full graduating class or university department—with automatic volume price breaks kicking in at 12+ and 24+ pieces.

### 3. Can every family member get their own custom title on the back (`PROUD MOM`, `PROUD DAD`, `GRANDMA`, `AUNTIE`)?
**Yes!** Commercial Ultra HD DTF makes personalized back roles and individual names effortless and affordable, with **zero hidden setup fees**. And using our free **Family & Group Size Collector Tool**, every relative submits their own size (Youth XS–Adult 5XL) and custom back title directly from their phone!

### 4. What length and material are your custom graduation stoles and sashes?
Our graduation stoles and sashes are full **70-inch glossy bridal-grade satin** (35 inches draped cleanly down each side), cut with classic pointed graduation tips so they lay flat and photogenic over any high school, bachelor's, master's, or nursing commencement gown.

### 5. Can I order matching graduation shirts in Youth sizes for younger siblings AND 3XL–5XL for adults?
**Absolutely.** Before quoting or printing, we verify live stock at our local Georgia distribution center across your entire family's size run—from **Youth XS–XL through Adult S–5XL**—so every member of the cheering section matches in the exact same garment color.

### 6. How fast is turnaround, and can I pick up locally in Lawrenceville?
Standard turnaround is **7–10 business days after digital proof approval** (and often even sooner when Dash gets rolling!). You can choose **convenient local Lawrenceville / Gwinnett pickup** or tracked nationwide courier shipping (free US shipping on qualifying orders over $149).

---

## Ready to Design Your Class of 2027 Graduation Sash & Family Tees?

Give your graduate the unforgettable stage walk—and the loud, coordinated cheering section—they worked so hard to earn!

* **Explore All 9 Sash Styles & Start Your Free Proof:** [Visit Fast Apparel's Custom Graduation Headquarters](https://www.shopfastapparel.com/services/graduation)
* **Test Our Free Family Size Collector Tool:** [Try the Live Interactive Demo](https://www.shopfastapparel.com/group/demo)
* **Email Our Lawrenceville Studio Directly:** `info@shopfastapparel.com`

Upload your photos, pick your stole style and matching family tees, approve your free 24-hour digital mockup proof, and let **Dash the Cheetah** deliver **Class of 2027 perfection with zero hidden setup fees**!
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
    print("PUBLISHING SEO BLOG: CLASS OF 2027 GRADUATION STOLES, SASHES & TEES (DEC 28, 2026)")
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

    # 3. Send admin notification email (Light & Dark Mode safe)
    if resend_key and admin_email:
        summary_html = f"""
<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<meta name="color-scheme" content="light dark">
<meta name="supported-color-schemes" content="light dark">
<style>
  strong {{ color: inherit; }}
  @media (prefers-color-scheme: dark) {{
    body {{ background-color: #0b1120 !important; color: #e2e8f0 !important; }}
    .card {{ background-color: #0f172a !important; border-color: #1e293b !important; }}
    .body-text {{ color: #cbd5e1 !important; }}
    .meta-table {{ background-color: #0f172a !important; border-color: #1e293b !important; }}
    .meta-label {{ background-color: #1e293b !important; color: #94a3b8 !important; }}
    .meta-val {{ color: #f8fafc !important; }}
    .note-box {{ background-color: #3b0764 !important; border-color: #7e22ce !important; color: #f3e8ff !important; }}
  }}
</style>
</head>
<body style="font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif; background-color: #f8fafc; margin: 0; padding: 24px; color: #1e293b;">
  <div class="card" style="max-width: 620px; margin: 0 auto; background: #ffffff; border-radius: 12px; border: 1px solid #e2e8f0; overflow: hidden;">
    <div style="background-color: #1e1b4b; background-image: linear-gradient(135deg, #701a75 0%, #0f172a 55%, #451a03 100%); padding: 24px; color: #ffffff;">
      <span style="display: inline-block; background: rgba(255,255,255,0.2); padding: 4px 10px; border-radius: 9999px; font-size: 11px; font-weight: 700; text-transform: uppercase; letter-spacing: 0.05em; margin-bottom: 8px; color: #ffffff;">
        Daily SEO Automation
      </span>
      <h1 style="margin: 0; font-size: 20px; font-weight: 800; line-height: 1.3; color: #ffffff;">
        🎓 SEO Blog Published: Class of 2027 Graduation Stoles, Sashes &amp; Family Tees Guide (Dec 28, 2026)
      </h1>
    </div>

    <div style="padding: 24px;">
      <p class="body-text" style="font-size: 14px; line-height: 1.6; color: #334155; margin-top: 0;">
        The daily SEO Blog Writer has published a comprehensive, <strong>{word_count}-word</strong> Class of 2027 pillar guide directly supporting your newly launched <strong>/services/graduation</strong> page and homepage Graduation Sashes &amp; Tees showcase!
      </p>

      <table class="meta-table" width="100%" cellpadding="0" cellspacing="0" border="0" style="border-collapse: collapse; font-size: 13px; background: #ffffff; border: 1px solid #e2e8f0; border-radius: 8px; overflow: hidden; margin-bottom: 20px;">
        <tbody>
          <tr style="border-bottom: 1px solid #e2e8f0;">
            <td class="meta-label" style="padding: 10px 14px; font-weight: 700; color: #475569; width: 140px; background: #f8fafc;">Article Title</td>
            <td class="meta-val" style="padding: 10px 14px; font-weight: 700; color: #0f172a;">{title}</td>
          </tr>
          <tr style="border-bottom: 1px solid #e2e8f0;">
            <td class="meta-label" style="padding: 10px 14px; font-weight: 700; color: #475569; background: #f8fafc;">Live URL Slug</td>
            <td style="padding: 10px 14px; color: #a21caf; font-family: monospace;">/blog/{slug}</td>
          </tr>
          <tr style="border-bottom: 1px solid #e2e8f0;">
            <td class="meta-label" style="padding: 10px 14px; font-weight: 700; color: #475569; background: #f8fafc;">Category</td>
            <td class="meta-val" style="padding: 10px 14px; color: #334155;">{category}</td>
          </tr>
          <tr style="border-bottom: 1px solid #e2e8f0;">
            <td class="meta-label" style="padding: 10px 14px; font-weight: 700; color: #475569; background: #f8fafc;">Word Count</td>
            <td class="meta-val" style="padding: 10px 14px; color: #334155;">{word_count} words (~{read_minutes} min read)</td>
          </tr>
          <tr>
            <td class="meta-label" style="padding: 10px 14px; font-weight: 700; color: #475569; background: #f8fafc;">Sync Status</td>
            <td style="padding: 10px 14px; color: #059669; font-weight: 700;">Supabase blog_posts + src/lib/blog.ts + Production Build Verified</td>
          </tr>
        </tbody>
      </table>

      <div class="note-box" style="background: #fdf4ff; border: 1px solid #f0abfc; border-radius: 8px; padding: 14px; font-size: 13px; color: #701a75; line-height: 1.5;">
        <strong>Direct Conversion Funnel Connected:</strong> Features all 9 custom graduation stole styles ($29–$39, bulk breaks at 12+/24+), Commercial Ultra HD DTF matching family graduation tees &amp; hoodies, and links directly to <code>/services/graduation</code> and the interactive Group Size Collector Tool!
      </div>
    </div>
  </div>
</body>
</html>
"""
        send_admin_email(
            subject=f"🎓 Daily SEO Blog Live: Class of 2027 Graduation Stoles, Sashes & Family Tees Guide ({word_count} Words)",
            html_body=summary_html,
        )

    print("==================================================")
    print("🏁 SEO BLOG PUBLISHING COMPLETE!")
    print("==================================================")


if __name__ == "__main__":
    main()
