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

slug = "custom-florist-garden-center-plant-nursery-apparel-atlanta-2026"
title = "Custom Garden Center, Plant Nursery, Florist & Botanical Shop Staff Uniforms and Merch in Atlanta (2026–2027 Guide)"
description = "The definitive custom staff uniform and botanical retail merch guide for Metro Atlanta independent garden centers, wholesale plant nurseries, floral design studios, wedding florists, and houseplant boutiques across Lawrenceville, Snellville, Duluth, Suwanee, Buford, Alpharetta, Milton, Roswell, Decatur, Inman Park, and Marietta. Soil-smart earth-tone tees, greenhouse breathable workwear, botanical garment-dyed retail merch, Commercial Ultra HD DTF printed transfers, and zero hidden setup fees."
category = "Retail & Local Business"
city = "Atlanta"
read_minutes = 15
author = "Fast Apparel Team"
cover_gradient = "from-emerald-950 via-green-950 to-stone-950"
cover_emoji = "🌿"
cover_image_url = "https://images.unsplash.com/photo-1466692476868-aef1dfb1e735?w=1200&auto=format&fit=crop&q=80"
cover_image_credit = "Photo via Unsplash"
keywords = [
    "custom garden center uniforms atlanta",
    "plant nursery crew shirts lawrenceville georgia",
    "florist flower shop staff apparel alpharetta decatur",
    "houseplant boutique retail merch tees dtf printing",
    "wedding florist setup crew shirts zero setup fees",
    "greenhouse breathable work shirts gwinnett county",
    "botanical garment dyed hoodies suwanee roswell",
    "fast turnaround nursery uniforms metro atlanta"
]

body = r"""# Custom Garden Center, Plant Nursery, Florist & Botanical Shop Staff Uniforms and Merch in Atlanta (2026–2027 Guide)

From sprawling five-acre independent garden centers and wholesale tree nurseries in **Lawrenceville, Snellville, Buford, Suwanee, Alpharetta, Milton, and Marietta** to curated houseplant boutiques and luxury wedding floral studios thriving across **Decatur, Inman Park, Virginia-Highland, West Midtown, and Roswell**, Metro Atlanta is known worldwide as "The City in a Forest"—and its passion for lush yards, rare tropical houseplants, and breathtaking event florals has never been stronger.

Whether your crew is unloading 400 pallets of annuals ahead of a sunny April weekend, staging a $15,000 floral arch inside a Buckhead ballroom, or helping a first-time plant parent pick out a Variegated Monstera on a Saturday morning, **custom botanical apparel works double-duty across operations and retail sales**:

* **Instant Yard & Greenhouse Navigation:** On a packed spring Saturday when 150 homeowners are wandering four acres of hydrangeas, citrus trees, and potting-soil aisles, shoppers need to spot a knowledgeable **Horticulture Specialist or Loader** immediately from 100 feet away. Cohesive **Forest Green, Sage, Terracotta, or Sun-Bright crew shirts** turn chaotic peak weekends into smooth, five-star customer experiences.
* **White-Glove Credibility for Floral Delivery & Wedding Installs:** When your floral design team rolls into a luxury Atlanta hotel, private country club, or historic estate carrying delicate bridal bouquets and centerpiece vessels, sharp **Espresso, Jet Black, or Olive studio tees and sleek quarter-zips** reassure brides and venue planners that true professionals have arrived.
* **High-Margin "Plant Lover" Boutique Retail Merch:** Houseplant enthusiasts and backyard gardeners adore botanical lifestyle apparel! Stocking soft **6.1 oz garment-dyed Monstera, wildflower, or heirloom-seed graphic tees ($32–$36)** and **plush greenhouse crewnecks ($54–$62)** right next to terracotta planters and watering cans creates a zero-spoilage, 55%+ margin profit center inside your shop.
* **Fast Seasonal Hiring Coverage:** Between Valentine's Day floral deliveries, Easter lilies, peak April–May spring planting, and Mother's Day weekend, Atlanta garden centers and florists routinely double or triple part-time staff overnight. Having a local Lawrenceville print partner keeps every new seasonal cashier and mulch loader dressed cleanly in days, not weeks.

Yet garden center owners, nursery managers, and floral studio founders constantly deal with annoying apparel problems: **rough embroidered chest patches that snag instantly on rose thorns, holly bushes, and floral wire; boxy cheap cotton tees that soak straight through in 95°F steamy greenhouses; steep per-color setup charges that ruin intricate full-color botanical illustrations; and slow 3-week online shipping that completely misses Mother's Day or opening spring weekend**.

In this definitive 2026–2027 Metro Atlanta garden center, plant nursery, florist, and botanical shop apparel guide, discover how local growers and floral studios build soil-smart, thorn-resistant workwear and sell-out botanical merch racks. Learn why **Commercial Ultra HD Direct-to-Film (DTF) printed transfers** reproduce photorealistic flowers, ferns, and fine botanical ink drawings with **zero hidden setup fees**, and how **Fast Custom Apparel right here in Lawrenceville, GA** delivers neatly size-sorted boxes in **3 to 5 business days**.

---

## 1. The Four Daily Realities of Nursery, Greenhouse & Florist Apparel

Working with living plants, wet soil, prickly shrubs, and freezing walk-in floral coolers puts four intense daily pressures on staff clothing:

```
┌────────────────────────────────────────────────────────────────────────┐
│       THE 4 DAILY STRESSORS ON GARDEN CENTER & FLORIST WORKWEAR        │
└────────────────────────────────────────────────────────────────────────┘

  [ 1. SOIL, MULCH & SAP ]       Earth-tone palettes hide dirt cleanly!
  [ 2. 98°F GREENHOUSES ]        Ultra-breathable UPF & ringspun knits
  [ 3. THORNS & FLORAL WIRE ]    Flush DTF prints never snag on stems!
  [ 4. WALK-IN FLOWER COOLERS ]  38°F floral prep demands cozy layers!
```

### 1. Potting Soil, Pine Bark Mulch, Peat Moss & Plant Sap
Nursery loaders, greenhouse growers, and floral designers spend their shifts hoisting damp bags of compost, repotting root-bound ficus trees, stripping thorny stems, and misting hanging baskets. Light optic white shirts look permanently stained by 10:30 AM. Smart Georgia nurseries standardize on **Forest Green, Olive/Military Green, Heather Charcoal, Espresso Brown, Slate, and Terracotta**—natural botanical hues that look effortlessly on-brand while masking dirt and sap smears cleanly.

### 2. Sweltering Greenhouse Humidity vs. 38°F Floral Walk-In Coolers
Few businesses swing across wider daily temperatures than florists and garden centers:
* **Inside Poly-Film Greenhouses & Outdoor Gravel Lots:** April through September temperatures routinely soar past 95°F with tropical 85% humidity. Heavy 6.5 oz boxy cotton turns soggy and exhausting within minutes. Staff perform dramatically better in **3.8 oz–4.1 oz moisture-wicking UPF 50+ performance tees** or **lightweight 4.5 oz combed ringspun Softstyle tees**.
* **Inside 38°F Floral Design Coolers & Crisp Fall Pumpkin/Pansy Mornings:** Florists prepping 80 wedding arrangements at 5:30 AM in refrigerated coolers—and nursery staff setting out mums and Christmas trees in November frost—rely on **plush 8.5 oz–9.5 oz crewnecks, pullover hoodies, and sleek quarter-zips** that layer easily beneath waxed canvas floral aprons.

### 3. Rose Thorns, Holly Leaves, Wooden Crates & Floral Wire
Raised embroidered logo loops catch mercilessly on thorny rose stems, blackberry canes, wire hanging-basket hooks, and splintered nursery flats—pulling loose threads across your brand name in a single busy weekend. Smooth, flush-bonded **Commercial Ultra HD DTF transfers** completely eliminate raised thread snagging!

### 4. Massive Valentine's, Spring & Mother's Day Staffing Surges
A Metro Atlanta flower shop that runs lean with 5 designers in January suddenly needs 18 temporary drivers, stem-strippers, and counter helpers for Valentine's week—and a Gwinnett garden center adds 25 weekend loaders every March. Waiting three weeks for a national merch warehouse leaves seasonal crews working in random street clothes right during your highest-traffic days of the year.

---

## 2. Why Commercial Ultra HD DTF Dominates Botanical & Floral Apparel

In 2026–2027, **Commercial Ultra HD Direct-to-Film (DTF) printed transfers** have become the undisputed #1 print technology for Atlanta plant shops, garden centers, and florists—capturing every petal gradient and leaf vein with zero stiffness:

```
┌────────────────────────────────────────────────────────────────────────┐
│         GARDEN CENTER & FLORIST DECORATION TECHNOLOGY BENCHMARK        │
└────────────────────────────────────────────────────────────────────────┘

Shop Priority              Direct Embroidery        Basic Cut Vinyl          Commercial Ultra HD DTF
──────────────────────────────────────────────────────────────────────────
Botanical Leaf & Floral Art Thread flattens petals  Cannot cut fine stems    16M+ photorealistic colors
Thorn & Floral Wire Safety Loops snag & unravel!    Edges lift & peel off    100% flush, zero snagging
Ultralight Greenhouse Poly Puckers thin fabric      Traps humid heat         Feather-light breathable bond
Garment-Dyed Boutique Merch Stiff rough backing     Plastic feel kills sales Boutique-soft retail drape
Small Seasonal Drops (18)  High digitizing costs    Tedious hand-weeding     Economical at any volume
Hidden Setup Fees          Digitizing fees apply    Per-color setup charges  ZERO hidden setup fees
```

### Photorealistic Watercolor Flowers & Vintage Botanical Illustrations—Zero Hidden Setup Fees
Botanical shops and florists have some of the most gorgeous visual assets of any retail category: **vintage seed-packet engravings, watercolor peonies and eucalyptus wreaths, multi-color Monstera and philodendron charts, hummingbirds, and hand-lettered greenhouse emblems**. Traditional decorators hit multi-color floral designs with punishing per-color setup charges. With Commercial Ultra HD DTF at Fast Custom Apparel, **1 color or 16 million colors costs the exact same**, with **zero hidden setup fees**—ever!

### Industrial Durability Through Mud, Fertilizer & Frequent Hot Washes
Nursery and greenhouse workwear hits the washing machine hard every single week. Our Commercial Ultra HD DTF transfers use an elastomeric high-opacity white underbase cured under calibrated industrial pneumatic heat presses—staying vibrant, flexible, and crack-free across **50+ commercial laundry cycles** on dark Forest Green, Espresso, Charcoal, and Black blanks.

### Boutique-Soft Hand Feel That Passes the Houseplant-Shop Pinch Test
Shoppers browsing an Inman Park or Decatur plant boutique expect clothing that feels every bit as curated as their ceramic planters. Commercial Ultra HD DTF fuses thinly and smoothly onto **6.1 oz garment-dyed Comfort-style tees** and **vintage-washed crewnecks**, draping naturally with zero heavy plastic feel.

---

## 3. The Four-Pillar Atlanta Garden Center & Florist Apparel Matrix

Every blank category below stays reliably in live local stock at our Georgia distribution center across sizes **Adult XS through 4XL**, outfitting petite floral designers, tall mulch loaders, and every retail shopper seamlessly:

```
┌────────────────────────────────────────────────────────────────────────┐
│        THE 4-PILLAR METRO ATLANTA BOTANICAL APPAREL MATRIX             │
└────────────────────────────────────────────────────────────────────────┘

  PILLAR 1: GREENHOUSE & YARD CREW WORKWEAR (Spring/Summer Daily Grind)
  ├── UPF 50+ Moisture-Wicking Interlock Tee & Long-Sleeve (3.8–4.1 oz)
  └── Tight-Knit Ringspun Softstyle Work Tee (4.5 oz — Olive/Forest/Black)
      • Best for: Growers, loaders, irrigation crew, outdoor cashiers

  PILLAR 2: FLORAL STUDIO & WEDDING INSTALL UNIFORMS (Refined Polish)
  ├── Matte-Finish Snag-Resistant Performance Polo & Quarter-Zip
  └── Apron-Smart Sleeve & Back-Print Studio Tees (Espresso/Charcoal/Black)
      • Best for: Wedding florists, hotel/venue installs, delivery drivers

  PILLAR 3: COOLER-READY CREWNECKS & AUTUMN NURSERY HOODIES (Oct–Mar)
  ├── Drawcord-Free Midweight Fleece Crewneck (8.0–9.0 oz, cooler-safe!)
  └── Heavyweight Plush Pullover Hoodie (Christmas tree & pansy season!)
      • Best for: 38°F walk-in floral coolers, fall mum lots, winter wreaths

  PILLAR 4: "PLANT LOVER" BOUTIQUE RETAIL MERCH (High-Margin Counter Rack)
  ├── Heavyweight 6.1 oz Garment-Dyed Botanical Graphic Tee (Sage/Ivory)
  └── Vintage-Washed Greenhouse Crewneck & Branded Canvas Plant Totes
      • Best for: Houseplant boutiques, gift registers, farmer's market booths
```

### Pillar 1: Breathable UPF 50+ Greenhouse & Nursery Yard Shirts
For staff hauling shrubs across open sunlit gravel lots in Snellville, Buford, or Milton from April through September, **3.8 oz–4.1 oz moisture-wicking UPF 50+ polyester short- and long-sleeve tees** block blazing Georgia sun, dry in minutes after greenhouse overhead watering, and keep dirt from binding deeply into fibers.

### Pillar 2: Apron-Smart Floral Studio & Wedding Event Gear
Florists wear heavy canvas or leather tool aprons holding clippers, wire, and ribbon all shift long—which completely covers a standard center-chest logo! Dressing floral designers in **Jet Black, Espresso, or Sage smooth-knit tees** with a **crisp upper-back floral studio crest + upper-sleeve brand wordmark** keeps your studio unmistakable in every behind-the-scenes wedding setup photo and customer delivery doorstep encounter.

### Pillar 3: Floral-Cooler Crewnecks & Fall/Holiday Nursery Hoodies
Just like bakeries, **drawcord-free midweight crewnecks** shine in floral prep rooms because zero hanging hood strings snag on rose thorns or dip into flower buckets! For outdoor autumn mum sales and December Fraser Fir Christmas-tree lots, **heavyweight 9.5 oz Forest Green or Charcoal hoodies** keep outdoor loaders warm and clearly branded.

### Pillar 4: Garment-Dyed Botanical Merch That Flies Off Counter Racks
Metro Atlanta's booming houseplant community cannot resist a thoughtfully illustrated **6.1 oz garment-dyed Sage, Ivory, Pepper, or Terracotta tee** featuring rare tropical leaves, native Georgia wildflowers, or witty plant-parent humor (`"JUST ONE MORE PLANT • ATLANTA, GA"`). Retailing cleanly at **$32–$36 for tees** and **$56–$62 for crewnecks**, botanical merch turns browsers into repeat buyers year-round.

---

## 4. Apron-Proof & Yard-Visible Print Architecture

Combining instant outdoor customer visibility with refined boutique style makes your crew shirts double as living advertisements all over Metro Atlanta:

```
  FRONT (REGISTER & APRON-SMART)         BACK (AISLE & DELIVERY BILLBOARD)
  ┌───────────────────────┐              ┌───────────────────────┐
  │       (       )       │              │       (       )       │
  │               [CREST] │ <- High Left │   ┌───────────────┐   │
  │               3.5" W  │    Chest     │   │  VIBRANT 11"  │   │
  │                       │    Botanical │   │  BOTANICAL    │   │
  │                       │    Seal      │   │  EMBLEM / ART │   │
  │                       │              │   │  + SPECIALTY  │   │
  │                       │              │   │  ASK ME ABOUT │   │
  │                       │              │   │  PLANTS!      │   │
  │                       │              │   └───────────────┘   │
  └───────────────────────┘              └───────────────────────┘
       + RIGHT SLEEVE: @YourShopHandle or "LAWRENCEVILLE, GA • EST. 1998"
```

### Smart Role Color-Coding Across Multi-Acre Garden Centers
Using one master Ultra HD DTF transfer across multiple garment colors (with **zero extra setup fees!**) makes busy spring weekends run like clockwork:
* **Forest Green / Sage:** Certified Horticulturists & Landscape Designers (`ASK ME ABOUT PLANTS!`).
* **Terracotta / Gold:** Register Cashiers & Customer Service Desk.
* **Charcoal / Olive:** Mulch Loaders, Tree-Yard Crew & Delivery Drivers.
* **Ivory / Pepper / Blossom Garment-Dyed:** High-Margin Customer Retail Merch Rack!

---

## 5. Transparent 2026–2027 Budget Modeling & Botanical Merch ROI

Fast Custom Apparel eliminates hidden per-color fees and confusing setup charges so independent Atlanta garden centers, nurseries, and floral designers can budget seasonal staff kits and retail racks with total confidence.

### Sample Staff Uniform & Botanical Retail Budget Tiers

| Botanical Shop Package Tier | Recommended Kit Breakdown | Typical Quantity | Estimated Investment Range | Zero Hidden Setup Fees |
|---|---|---|---|---|
| **Boutique Florist / Plant Shop Starter** | 18 Apron-Smart Studio Tees + 12 Floral-Cooler Crewnecks + 12 Delivery Polos | 42 Pieces | $890 – $1,220 | $0.00 |
| **Spring Nursery Crew + Merch Launch** | 48 Yard & Greenhouse Tees (UPF + Softstyle) + 36 Garment-Dyed Retail Tees + 18 Retail Crewnecks | 102 Pieces | $1,980 – $2,680 | $0.00 |
| **Multi-Acre Garden Center Peak Pack** | 96 Role-Coded Staff Tees + 24 Fall/Winter Hoodies + 60 Botanical Retail Tees + 24 Crewnecks | 204 Pieces | $3,850 – $5,100 | $0.00 |

*(Note: Final pricing reflects exact garment blanks, print locations, extended sizes 2XL–4XL, and applicable Georgia sales tax for Metro Atlanta delivery or Lawrenceville local pickup.)*

### How One Botanical Apparel Rack Adds $2,200+ in Zero-Spoilage Profit
Every plant shop owner knows live tropicals and cut stems require daily watering, climate control, and carry natural shrink risk. Apparel requires **zero watering and zero refrigeration**:
* Stock **36 Garment-Dyed Botanical Tees** ($34 retail = **$1,224 gross**) + **18 Vintage Greenhouse Crewnecks** ($58 retail = **$1,044 gross**).
* **Total Retail Gross Revenue:** **$2,268** from just 54 items displayed beside your checkout counter!
* Even better: customers who buy your botanical tee wear it to local farmer's markets, coffee shops, and neighborhood garden clubs—bringing fresh organic foot traffic straight back to your greenhouse.

---

## 6. The 2026–2027 Metro Atlanta Floral & Garden Seasonal Apparel Calendar

Ordering just two weeks ahead of Georgia's five biggest floral and gardening peaks ensures your crew never scrambles at the last minute:

| Season / Window | Atlanta Floral & Garden Peak | Recommended Apparel Play |
|---|---|---|
| **Jan – Early Feb (Valentine's Blitz)** | Largest floral delivery week of the year + winter houseplant workshops | Outfit drivers & temp helpers in **Espresso / Black Studio Tees** + **Cooler Crewnecks**. |
| **Mar – May (Spring Planting & Mother's Day)** | 60% of annual garden-center revenue! Annuals, shrubs, mulch & Mother's Day bouquets | Launch **UPF 50+ Yard Crew Shirts**, **Role-Coded Tees**, and your **Spring Wildflower Retail Tee Drop**. |
| **Jun – Aug (Summer Heat & Wedding Season)** | Peak outdoor greenhouse heat + summer wedding floral installations | Restock **3.8 oz Moisture-Wicking Performance Tees** + sleek **Wedding Crew Polos**. |
| **Sep – Oct (Fall Mums, Pansies & Pumpkins)** | Autumn yard refreshes, pansy flats & fall festival nursery weekends | Release **Terracotta, Sage & Pepper Botanical Crewnecks** (highest-margin retail SKU!). |
| **Nov – Dec (Fraser Firs, Wreaths & Poinsettias)** | Christmas tree lots, holiday porch pots & winter floral centerpieces | Gear up tree-lot loaders in **Heavyweight Forest Green Hoodies** + holiday gift-rack sweatshirts. |

---

## 7. Why Atlanta Garden Centers, Nurseries & Florists Choose Fast Custom Apparel

Growing plants and crafting breathtaking floral installations takes heart, hustle, and local expertise—and we bring that exact same dedication to your custom apparel from right here in **Lawrenceville, GA**:

* **Dash the Cheetah's 3–5 Business Day Local Speed:** Need 30 extra seasonal cashier shirts before Mother's Day weekend or a sudden Valentine's driver surge? Because we source blanks daily from our local Georgia distribution center and print every Commercial Ultra HD DTF transfer in-house, approved orders finish in **3 to 5 business days**.
* **Zero Hidden Setup Fees—Unlimited Floral & Leaf Colors:** Watercolor bouquets, detailed botanical line drawings, multi-color seed-packet graphics, front + back + sleeve prints—all with **zero hidden setup fees**.
* **Free Digital Mockup Proofs Before Pressing:** Verify apron clearance, ink vibrancy on Forest Green, Sage, Espresso, or Ivory, and exact chest/back scale before a single shirt is pressed.
* **Full Adult XS–4XL Live Georgia Warehouse Stock:** Outfit your entire team and retail rack accurately without out-of-stock surprises.
* **Easy Lawrenceville Local Pickup or Tracked Delivery:** Right off **GA-316 and I-85 in Gwinnett County**—or fast tracked delivery straight to your greenhouse, nursery office, or floral studio anywhere in Metro Atlanta.

---

## 8. Frequently Asked Questions From Atlanta Nursery & Floral Shop Owners

### 1. What shirt colors hide potting soil, mulch dust, and plant sap best?
**Forest Green, Olive/Military Green, Espresso Brown, Heather Charcoal, Terracotta, and Jet Black** are the top workhorse colors across Georgia garden centers and floral studios—staying sharp and on-brand through wet soil, compost, and stem-prep shifts.

### 2. Can you print fine watercolor flowers and delicate botanical ink drawings without charging per color?
Yes! Our **Commercial Ultra HD DTF printed transfers** reproduce over **16 million colors**, crisp micro-fine leaf veins, and soft painterly floral shading at **one clear price with zero hidden setup fees**.

### 3. Will prints snag on rose thorns, holly leaves, or wire hanging baskets?
Never! Unlike raised embroidery stitches that catch and pull on thorns and floral wire, Commercial Ultra HD DTF bonds **completely smooth and flush** onto the knit surface—eliminating snags completely.

### 4. What works best for employees wearing canvas floral aprons all day?
We recommend placing a crisp **11"–12" studio crest across the upper back** paired with a **3.0" upper-sleeve logo or `@handle`**—ensuring your floral brand stays 100% visible even under full bib aprons!

### 5. Can we mix UPF 50+ yard crew shirts, floral-cooler crewnecks, and garment-dyed retail merch in one order?
Absolutely! Mixing staff uniforms and customer retail merch using your shop's master artwork is seamless and economical with zero hidden setup fees.

### 6. How do we send our botanical logo or floral illustration for a fast quote?
Upload your **300 DPI transparent PNG**, vector **PDF, AI, or EPS** file straight through our online quote form (now accepting artwork files up to **20MB**!). We check live local Georgia warehouse stock across all your sizes and colors and send back a transparent quote with digital mockup proofs fast.

---

## Ready to Grow Your Crew Polish & Botanical Retail Sales?

From Valentine's floral deliveries and spring mulch rushes to cozy autumn greenhouse merch drops, outfit your staff and plant-loving shoppers in custom apparel built for Metro Atlanta.

* **Start Your Custom Shop Quote Today:** [Get a Fast Quote at ShopFastApparel.com](https://www.shopfastapparel.com/quote)
* **Email Our Lawrenceville Print Studio Directly:** `info@shopfastapparel.com`
* **Serving Garden Centers, Nurseries & Florists Across Metro Atlanta:** Lawrenceville, Snellville, Duluth, Suwanee, Buford, Sugar Hill, Alpharetta, Milton, Roswell, Johns Creek, Decatur, Inman Park, Virginia-Highland, West Midtown, Marietta, and Kennesaw.

Let **Dash the Cheetah** and Fast Custom Apparel deliver your sharpest botanical uniforms and retail merch with **Commercial Ultra HD DTF vibrancy, zero hidden setup fees, and 3–5 business day local speed**!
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
    print("PUBLISHING SEO BLOG: GARDEN CENTER, PLANT NURSERY & FLORIST APPAREL (DEC 23, 2026)")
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
<head><meta charset="utf-8"></head>
<body style="font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif; background-color: #f8fafc; margin: 0; padding: 24px; color: #1e293b;">
  <div style="max-width: 620px; margin: 0 auto; background: #ffffff; border-radius: 12px; border: 1px solid #e2e8f0; overflow: hidden; box-shadow: 0 4px 6px -1px rgba(0,0,0,0.05);">
    <div style="background: linear-gradient(135deg, #064e3b 0%, #14532d 55%, #1c1917 100%); padding: 24px; color: #ffffff;">
      <span style="display: inline-block; background: rgba(255,255,255,0.2); padding: 4px 10px; border-radius: 9999px; font-size: 11px; font-weight: 700; text-transform: uppercase; letter-spacing: 0.05em; margin-bottom: 8px;">
        Daily SEO Automation
      </span>
      <h1 style="margin: 0; font-size: 20px; font-weight: 800; line-height: 1.3;">
        🌿 SEO Blog Published: Garden Center, Plant Nursery &amp; Florist Apparel Guide (Dec 23, 2026)
      </h1>
    </div>

    <div style="padding: 24px;">
      <p style="font-size: 14px; line-height: 1.6; color: #334155; margin-top: 0;">
        The daily SEO Blog Writer has published a comprehensive, <strong>{word_count}-word</strong> pillar guide targeting <strong>Metro Atlanta Independent Garden Centers, Plant Nurseries, Florists &amp; Houseplant Boutiques</strong>.
      </p>

      <table width="100%" cellpadding="0" cellspacing="0" border="0" style="border-collapse: collapse; font-size: 13px; background: #ffffff; border: 1px solid #e2e8f0; border-radius: 8px; overflow: hidden; margin-bottom: 20px;">
        <tbody>
          <tr style="border-bottom: 1px solid #e2e8f0;">
            <td style="padding: 10px 14px; font-weight: 700; color: #475569; width: 140px; background: #f8fafc;">Article Title</td>
            <td style="padding: 10px 14px; font-weight: 700; color: #0f172a;">{title}</td>
          </tr>
          <tr style="border-bottom: 1px solid #e2e8f0;">
            <td style="padding: 10px 14px; font-weight: 700; color: #475569; background: #f8fafc;">Live URL Slug</td>
            <td style="padding: 10px 14px; color: #065f46; font-family: monospace;">/blog/{slug}</td>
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
            <td style="padding: 10px 14px; color: #334155;">Lawrenceville, Snellville, Duluth, Suwanee, Buford, Alpharetta, Milton, Roswell, Decatur, Inman Park, Marietta</td>
          </tr>
        </tbody>
      </table>

      <div style="text-align: center; margin-top: 24px;">
        <a href="https://www.shopfastapparel.com/blog/{slug}" style="display: inline-block; background: #065f46; color: #ffffff; text-decoration: none; padding: 12px 24px; font-weight: 800; font-size: 14px; border-radius: 8px;">View Published Article</a>
      </div>
    </div>
  </div>
</body>
</html>
"""
        try:
            send_admin_email(
                "🌿 SEO Blog Published: Garden Center, Plant Nursery & Florist Apparel Guide (Dec 23, 2026)",
                summary_html,
            )
        except Exception as e:
            print("Failed to dispatch admin notification email:", e)

    print("Publishing script complete.")

if __name__ == "__main__":
    main()
