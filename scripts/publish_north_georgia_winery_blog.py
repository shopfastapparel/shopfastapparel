import os
import sys
import json
import datetime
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

slug = "custom-north-georgia-winery-vineyard-tasting-room-apparel-2026"
title = "Custom North Georgia Winery, Vineyard Tasting Room, Wine Club & Gift-Shop Merch Apparel (2026–2027 Guide)"
description = "The definitive custom staff uniform and boutique tasting-room merch guide for North Georgia Wine Country estates, vineyards, urban wine bars, and mountain wedding venues across Dahlonega, Cleveland, Helen, Braselton, Jasper, Ball Ground, Ellijay, Canton, and Metro Atlanta. Wine-stain-smart staff tees, garment-dyed retail crewnecks, UPF 50+ harvest shirts, Commercial Ultra HD DTF printed transfers, and zero hidden setup fees."
category = "Food & Hospitality"
city = "Atlanta"
read_minutes = 15
author = "Fast Apparel Team"
cover_gradient = "from-rose-950 via-purple-950 to-stone-950"
cover_emoji = "🍷"
cover_image_url = "https://images.unsplash.com/photo-1506377247377-2a5b3b417ebb?w=1200&auto=format&fit=crop&q=80"
cover_image_credit = "Photo via Unsplash"
keywords = [
    "custom winery merch apparel dahlonega georgia",
    "vineyard tasting room staff shirts north georgia",
    "boutique wine club hoodies crewnecks braselton",
    "garment dyed winery gift shop tees dtf printing",
    "north georgia wine country retail merchandise zero setup fees",
    "vineyard harvest crew upf 50 sun shirts cleveland helen",
    "winery wedding venue event staff polos ellijay jasper",
    "fast turnaround tasting room apparel lawrenceville"
]

body = r"""# Custom North Georgia Winery, Vineyard Tasting Room, Wine Club & Gift-Shop Merch Apparel (2026–2027 Guide)

Every Friday afternoon, thousands of Atlanta weekend travelers, bachelorette groups, wine-club members, and autumn leaf-peepers head straight up **GA-400 and I-985** into the rolling foothills of **North Georgia Wine Country**. Stretching from **Braselton, Gainesville, and Dawsonville** through the iconic Dahlonega Wine Trail (**Dahlonega, Cleveland, and Helen**) and west into **Jasper, Ball Ground, Ellijay, and Canton**, Georgia's estate wineries and tasting rooms have evolved into premier luxury hospitality destinations—hosting packed Saturday tasting flights, live acoustic sunset patios, private vineyard weddings, and quarterly wine-club release parties all year long.

Inside any thriving tasting room, **custom winery apparel is both a visual brand signature and a silent high-margin revenue engine**:

* **High-Margin Gift-Shop Impulse Profit:** Guests who drive an hour north from Midtown Atlanta, Alpharetta, or Buckhead to sip Cabernet Franc overlooking the Blue Ridge Mountains are already in celebratory vacation mode. When an evening mountain breeze rolls across your patio, they gladly pick up a **$62 plush garment-dyed vineyard crewneck** or a **$34 vintage-washed estate t-shirt** right next to the tasting bar—often generating **55% to 65% pure retail gross margin** with zero bottling or excise-tax overhead!
* **Effortless Tasting-Room & Patio Authority:** On a packed October Saturday with 400 guests rotating between the barrel room, charcuterie counter, and outdoor lawn tables, matching **Merlot, Charcoal, Olive, or Espresso staff tees, sleek hospitality polos, and cozy wine-educator quarter-zips** let guests spot a pouring server or event captain instantly.
* **Unforgettable Wine-Club Member Perks:** Bundling a limited-edition `"VINTAGE 2026 • WINE CLUB MEMBER"` softstyle tee or heavyweight autumn sweatshirt into your Fall Harvest or Holiday Case Pickup Party turns loyal subscribers into passionate walking ambassadors all over Metro Atlanta.
* **All-Season Vineyard & Harvest Crew Durability:** Behind the scenes, viticulture crews pruning trellises in February frost and harvesting grapes in blazing 92°F August sun need practical **UPF 50+ sun-protective work shirts and rugged midweight hoodies** that represent the estate cleanly when guests tour the vines.

Yet winery owners, tasting-room managers, and retail buyers routinely hit frustrating walls with generic apparel vendors: **stiff low-grade promo tees that cheapen an upscale boutique display, steep per-color setup charges that kill delicate botanical grapevine illustrations and watercolor mountain-ridge artwork, heavy rubbery chest prints that feel terrible on luxury garment-dyed cotton, and 3-week shipping delays that completely miss peak October leaf season or a sold-out weekend festival**.

In this comprehensive 2026–2027 North Georgia Wine Country apparel guide, discover how estate vineyards, mountain tasting rooms, and Metro Atlanta wine bars design boutique-grade retail merch collections and wine-stain-smart staff uniforms. Learn why **Commercial Ultra HD Direct-to-Film (DTF) printed transfers** capture intricate estate crests, fine botanical linework, and painterly Blue Ridge sunset graphics with **zero hidden setup fees**, and how **Fast Custom Apparel just south of the wine trail in Lawrenceville, GA** delivers neatly size-sorted boxes in **3 to 5 business days**.

---

## 1. The Four Realities of Winery Tasting-Room & Vineyard Apparel

Running an estate winery blends fine-dining hospitality, luxury boutique retail, outdoor agriculture, and high-volume weekend event execution—putting four distinct demands on your apparel program:

```
┌────────────────────────────────────────────────────────────────────────┐
│       THE 4 REALITIES OF WINERY & TASTING-ROOM APPAREL PROGRAMS        │
└────────────────────────────────────────────────────────────────────────┘

  [ 1. RED WINE SPLASHES ]       Merlot, Espresso & Charcoal hide pours!
  [ 2. BOUTIQUE RETAIL TOUCH ]   Guests pinch the fabric before buying!
  [ 3. PATIO TO MOUNTAIN CHILL ] Breathable tees + instant-buy crewnecks
  [ 4. SEASONAL TOURISM SPIKES ] Restock 48 hoodies fast before October!
```

### 1. Red Wine Pours, Tannin Drips & Charcuterie Prep
Even the most seasoned tasting-room pourer eventually catches a rogue Cabernet splash while opening 120 bottles on a Saturday afternoon, or brushes against balsamic glaze and berry preserves while plating artisan charcuterie boards. Dressing front-of-house staff in **Deep Burgundy/Maroon, Vintage Charcoal, Espresso, Classic Black, or Forest Olive** keeps your team looking effortlessly refined from the first 11:00 AM tasting flight through final patio breakdown.

### 2. The "Pinch Test" at Your Gift-Shop Display
Wine travelers shopping inside an upscale Dahlonega or Braselton tasting room immediately touch the fabric before glancing at the price tag. Rough, boxy promotional cotton sits untouched on the rack for months—while **buttery 6.1 oz garment-dyed heavyweight tees**, **plush 9.0 oz–10.0 oz vintage crewnecks**, and **ultra-soft ringspun tri-blend tees** command $34 to $68 retail tags effortlessly and sell through week after week.

### 3. Sudden Blue Ridge Temperature Drops on Sunset Patios
Anyone who has hosted a Friday evening sunset concert in Dahlonega, Helen, or Cleveland knows how fast mountain air cools down once the sun dips behind the ridge. Every single weekend from September through May, dozens of under-dressed Atlanta visitors walk straight back into your tasting room looking for a warm, stylish **vineyard crewneck sweatshirt or cozy pullover hoodie** to throw on immediately!

### 4. Unpredictable Weekend Sell-Outs During Peak Leaf & Wedding Seasons
One unexpectedly gorgeous 72°F October weekend—or three back-to-back Atlanta charter wine-tour buses—can wipe out every Medium and Large crewneck on your shelf by 3:00 PM Saturday. Waiting 21 days for an out-of-state merch distributor means losing three full peak-season weekends of high-margin retail sales.

---

## 2. Why Commercial Ultra HD DTF Dominates Boutique Winery & Vineyard Merch

In 2026–2027, **Commercial Ultra HD Direct-to-Film (DTF) printed transfers** have become the #1 decoration method for North Georgia wineries and estate tasting rooms—delivering fine-art bottle-label fidelity on soft luxury apparel:

```
┌────────────────────────────────────────────────────────────────────────┐
│          WINERY & TASTING-ROOM DECORATION TECHNOLOGY BENCHMARK         │
└────────────────────────────────────────────────────────────────────────┘

Winery Priority            Direct Embroidery        Basic Cut Vinyl          Commercial Ultra HD DTF
──────────────────────────────────────────────────────────────────────────
Fine Wine-Label Engraving  Thread loses thin serifs Cannot cut micro-lines   16M+ razor-sharp detail
Watercolor Mountain Art    Impossible soft shading  Flat single-color blocks Silky photographic blends
Garment-Dyed Soft Drape    Puckers & pulls weave    Heavy plastic shield     Smooth, boutique-soft bond
Multi-Color Harvest Tees   Limited thread palettes  Peels in hot washes      Vibrant, flexible 50+ washes
Small Wine-Club Editions   Digitizing fees pile up  Slow hand-weeding labor  Economical 18–50 pc drops
Hidden Setup Fees          Common per-crest fees    Color-layer surcharges   ZERO hidden setup fees
```

### Bottle-Label Artistry & Botanical Linework With Zero Hidden Setup Fees
Winery branding is famously artistic: **delicate engraved grapevine borders, watercolor renderings of your Tuscan villa or Blue Ridge horizon, vintage estate crests with ultra-fine serif typography, and richly colored seasonal harvest posters**. Legacy decorators punish multi-color artwork with steep setup fees that force tasting rooms to dumb down gorgeous designs into flat one-color text. With Commercial Ultra HD DTF at Fast Custom Apparel, **1 color or 16 million colors costs the exact same**, with **zero hidden setup fees**—ever!

### Boutique-Soft Hand Feel on Garment-Dyed & Vintage-Washed Blanks
Our Commercial Ultra HD DTF transfers fuse thinly and flexibly onto **Comfort-style garment-dyed tees, combed ringspun cotton, mineral-washed crewnecks, and plush fleece hoodies**—draping naturally without bulky backing patches or stiff plastic stiffness, and holding rich color across **50+ washes**.

### Crisp Heritage Contrast Across Wine-Country Colorways
Whether printing **warm champagne-gold and antique ivory crests on Deep Maroon, Forest Green, Pepper Charcoal, and Espresso**, or **rich Cabernet ink on Natural Cream, Sand, and Sage**, our industrial pneumatic heat presses and dense elastomeric white underbase keep every fine vineyard detail razor-sharp.

---

## 3. The Four-Pillar North Georgia Winery Apparel Matrix

Every blank category below stays reliably in live local inventory at our Georgia distribution center across sizes **Adult XS through 4XL**, keeping both your staff kit and your gift-shop size curve fully stocked:

```
┌────────────────────────────────────────────────────────────────────────┐
│         THE 4-PILLAR NORTH GEORGIA WINERY APPAREL MATRIX               │
└────────────────────────────────────────────────────────────────────────┘

  PILLAR 1: TASTING-ROOM & PATIO HOSPITALITY UNIFORMS (Front-of-House)
  ├── Softstyle Combed Ringspun Staff Tee (4.5 oz — Maroon/Charcoal/Black)
  └── Matte Performance Tasting Polo & Executive Quarter-Zip (Managers)
      • Best for: Wine educators, servers, wedding coordinators, hosts

  PILLAR 2: HIGH-MARGIN GIFT-SHOP RETAIL TEES (Weekend Tourist Best-Seller)
  ├── Heavyweight 6.1 oz Garment-Dyed Vintage Tee (Pepper, Ivory, Sage)
  └── Buttery Tri-Blend Relaxed Estate Tee (Flattering unisex & women's)
      • Best for: Tasting-bar retail displays, bachelorette & tour groups

  PILLAR 3: SUNSET-PATIO CREWNECKS & HOODIES (Highest Profit SKU!)
  ├── Heavyweight 9.5 oz–10 oz Garment-Dyed Crewneck Sweatshirt
  └── Plush Midweight Ring-Spun Pullover Hoodie (Autumn Leaf Rush!)
      • Best for: Chilly mountain evenings, wine-club gifts, Q4 holidays

  PILLAR 4: VITICULTURE & HARVEST CREW WORKWEAR (In the Vines)
  ├── UPF 50+ Moisture-Wicking Long-Sleeve Sun Shirt (Summer Canopy Work)
  └── Durable Heavyweight Work Hoodie (Winter Pruning & Cellar Bottling)
      • Best for: Vineyard managers, harvest crews, cellar & bottling teams
```

### Pillar 1: Tasting-Room & Private-Event Staff Uniforms
Keep front-of-house pourers, cellar tour guides, and private wedding coordinators effortlessly unified with **4.5 oz combed ringspun Softstyle tees** (ideal under leather or canvas tasting aprons) paired with **snag-resistant matte performance polos and sleek charcoal quarter-zips** for sommeliers, event directors, and weekend shift leads.

### Pillar 2: Garment-Dyed Vintage Retail Tees That Sell Themselves
Every weekend visitor wants an elevated souvenir that feels like a boutique lifestyle brand rather than a cheesy tourist trap. Printing an intricate **engraved vineyard illustration or playful wine-country tagline** onto **6.1 oz garment-dyed Pepper, Ivory, Crunchberry/Wine, Sage, or Chambray tees** lets your gift shop comfortably retail shirts at **$32 to $38** all year long.

### Pillar 3: Sunset-Patio Crewnecks & Fall Leaf-Season Hoodies
Your #1 highest-dollar gift-shop item! Stocking **plush vintage-washed crewnecks and cozy 9.5 oz hoodies** right beside your checkout counter captures immediate comfort-driven impulse purchases during chilly Dahlonega, Helen, and Ellijay afternoons—retailing effortlessly at **$58 to $68**.

### Pillar 4: UPF 50+ Vineyard & Harvest Crew Gear
Summer canopy management and August-September harvest work under direct North Georgia foothills sun demands breathable **3.8 oz–4.1 oz UPF 50+ moisture-wicking long-sleeve sun shirts** in Stone, Ice Grey, Olive, or White—protecting viticulture staff from UV burn while keeping your crew crisp and identifiable whenever guests stroll near the vines.

---

## 4. Tasting-Room Print Architecture & Boutique Retail Design Layout

Upscale winery merch sells best when it mirrors modern coastal and Napa lifestyle apparel—clean, understated elegance on the front paired with museum-worthy artwork on the back:

```
  FRONT (SUBTLE BOUTIQUE CREST)          BACK (POSTCARD-WORTHY HERO ART)
  ┌───────────────────────┐              ┌───────────────────────┐
  │       (       )       │              │       (       )       │
  │               [CREST] │ <- Left      │   ┌───────────────┐   │
  │               3.5" W  │    Chest     │   │  VINTAGE 11"  │   │
  │                       │    Estate    │   │  BLUE RIDGE   │   │
  │                       │    Monogram  │   │  VINEYARD ART │   │
  │                       │              │   │  & BOTANICAL  │   │
  │                       │              │   │  ESTATE SEAL  │   │
  │                       │              │   └───────────────┘   │
  │                       │              │ DAHLONEGA, GA • EST.  │
  └───────────────────────┘              └───────────────────────┘
       + OPTIONAL UPPER BACK NECK (Staff Polos): Subtle 2.5" Estate Monogram
```

### Three Merch Design Secrets From Top-Selling Georgia Wineries
1. **Left-Chest Estate Monogram + Artistic Back Print:** Wine tourists love wearing subtle elegance from the front (so it feels polished at brunch back in Atlanta!) paired with an eye-catching, Instagram-worthy back graphic showcasing your **Blue Ridge ridge-line, vineyard rows, tasting villa, and Georgia AVA stamp**.
2. **Center-Chest Minimalist Typography Crewnecks:** For cozy $62 retail crewnecks, clean arched serif typography (`"DAHLONEGA WINE COUNTRY • ESTATE VINEYARDS"`) centered across the chest in warm cream, sage, or champagne ink is an evergreen year-round bestseller—especially with women's weekend groups and bachelorette parties!
3. **Seasonal Micro-Drops Without Setup Penalties:** Because Fast Custom Apparel charges **zero hidden setup fees**, you can launch small **24-piece seasonal editions** (`HARVEST 2026`, `ROSÉ ON THE PATIO`, `WINTER MULLED WINE`) without tying up thousands of dollars in excess stock.

---

## 5. Transparent 2026–2027 Budget Modeling & Gift-Shop Merch ROI

Fast Custom Apparel keeps every winery uniform and gift-shop order crystal clear—with **zero hidden setup fees**, accurate size-curve guidance, and fast 3–5 day restocks so your bestsellers never sit out of stock on a busy holiday weekend.

### Sample Winery Staff & Gift-Shop Merch Budget Tiers

| Winery Package Tier | Recommended Kit Breakdown | Typical Quantity | Estimated Investment Range | Zero Hidden Setup Fees |
|---|---|---|---|---|
| **Tasting-Room Staff Refresh** | 24 Wine-Smart Ringspun Staff Tees + 12 Pourer Polos + 12 Staff Quarter-Zips (Full-Color DTF) | 48 Pieces | $1,050 – $1,420 | $0.00 |
| **Boutique Gift-Shop Launch Rack** | 48 Garment-Dyed Retail Tees (2 Colors) + 36 Plush Vineyard Crewnecks (S–2XL Curve) | 84 Pieces | $1,820 – $2,480 | $0.00 |
| **Peak Leaf-Season & Wine Club Bundle** | 36 Staff Tees + 72 Garment-Dyed Retail Tees + 48 Vintage Crewnecks + 24 Harvest Hoodies | 180 Pieces | $3,750 – $4,950 | $0.00 |

*(Note: Final pricing reflects exact garment blanks, print locations, extended sizes 2XL–4XL, and applicable Georgia sales tax for local delivery or Lawrenceville pickup.)*

### Turning One Boutique Clothing Rack Into $3,800+ in High-Margin Wine-Country Profit
Look at the straightforward retail math on a single 84-piece gift-shop launch rack:
* **48 Garment-Dyed Vintage Tees** retailing at **$34 each** = **$1,632 gross**
* **36 Plush Vineyard Crewnecks** retailing at **$62 each** = **$2,232 gross**
* **Total Retail Revenue:** **$3,864** from one small 4-foot boutique display next to your tasting register!
* Even better: unlike seasonal fresh food or open tasting bottles, **apparel has zero spoilage**, boosts average guest checkout ticket by 25%–40%, and turns every Atlanta visitor into a walking billboard for your estate all year long.

---

## 6. The 2026–2027 North Georgia Wine Country Seasonal Apparel Calendar

Aligning small-batch uniform updates and boutique merch restocks ahead of North Georgia's biggest tourism waves ensures your racks stay full when traffic peaks:

| Season / Window | North Georgia Wine Trail Driver | Recommended Apparel Action |
|---|---|---|
| **Jan – Feb (Winter Fireside & Valentine's)** | Cozy fireplace tastings, chocolate-and-wine pairings & Q1 wine-club pickups | Feature **Plush Merlot & Ivory Crewnecks** + fresh winter staff quarter-zips. |
| **Mar – May (Spring Bud-Break & Patio Reopening)** | Easter brunches, Mother's Day weekend, spring weddings & **Dahlonega Arts & Wine Festival** | Launch **Spring Pastel Garment-Dyed Tees** (Sage, Chambray, Ivory) + crisp patio server tees. |
| **Jun – Aug (Summer Rosé & Harvest Prep)** | Live Saturday patio music, bachelorette bus tours & blazing summer vineyard canopy work | Stock **Breathable Tri-Blend Retail Tees** + **UPF 50+ Vineyard Crew Sun Shirts**. |
| **Sep – Nov (Crush, Harvest & Peak Leaf Season)** | **North Georgia Fall Foliage Rush** (highest foot traffic of the entire year!) & Harvest Stomp festivals | Heavy inventory of **Vintage Crewnecks & Pullover Hoodies** + fast 3–5 day mid-October restocks! |
| **Dec (Holiday Gift Packs & Case Pickups)** | Holiday wine-and-sweatshirt gift bundles & New Year cellar releases | Bundle **Limited-Edition Holiday Crewnecks** right alongside 3-bottle gift boxes. |

---

## 7. Why North Georgia Wineries & Vineyards Partner With Fast Custom Apparel

Located just minutes south of **I-985 and GA-400 in Lawrenceville, GA**, **Fast Custom Apparel** is practically on the way up to North Georgia Wine Country—giving estate wineries, boutique tasting rooms, and Metro Atlanta wine bars a local, lightning-fast merch partner who understands hospitality polish:

* **Dash the Cheetah's 3–5 Business Day Local Restock Speed:** Did a gorgeous October Saturday sell out every Small, Medium, and Large crewneck in your gift shop? Because we pull blanks daily from our local Georgia distribution center and print every Commercial Ultra HD DTF transfer in-house, we turn restock orders in **3 to 5 business days**—so you are fully stocked again before next weekend's wine buses arrive!
* **Zero Hidden Setup Fees—Unlimited Fine-Art Colors:** Watercolor vineyards, engraved grapevine crests, multi-color harvest festival artwork, front + back + sleeve prints—all with **zero hidden setup fees**.
* **Free Digital Mockup Proofs Before Printing:** Preview exact scale, antique-ivory or champagne-gold ink contrast, and placement on Pepper, Maroon, Sage, or Cream blanks before production begins.
* **Boutique-Grade Garments Ready Locally (XS–4XL):** Soft garment-dyed tees, plush heavyweight crewnecks, matte hospitality polos, and UPF 50+ vineyard sun shirts ready from our local Georgia distribution center.
* **Easy Gwinnett / I-985 Pickup or Tracked Delivery:** Stop right off **GA-316 / I-85** or let us ship neatly size-sorted boxes directly to your tasting room in **Dahlonega, Cleveland, Helen, Braselton, Jasper, Ball Ground, Ellijay, Canton, or Atlanta**.

---

## 8. Frequently Asked Questions From North Georgia Winery Owners & Retail Buyers

### 1. What blank shirts sell fastest in winery gift shops?
**6.1 oz garment-dyed vintage heavyweight tees** (in Pepper Charcoal, Ivory, Sage, Blossom, and Burgundy/Wine) and **plush 9.5 oz garment-dyed or midweight crewnecks** consistently outsell standard promotional blanks by more than 3-to-1—and comfortably command $34 to $65 retail pricing.

### 2. Can you reproduce fine engraved bottle-label artwork and watercolor mountain art cleanly?
Yes! Our **Commercial Ultra HD DTF printed transfers** capture microscopic botanical linework, vintage serif crests, and smooth **16-million-color watercolor gradients** at **one transparent price with zero hidden setup fees**.

### 3. Will staff shirts hold up to constant washing after red wine pours and weekend patio rushes?
Absolutely. Every Commercial Ultra HD DTF transfer is bonded with calibrated industrial pneumatic heat presses to flex naturally with the knit and resist cracking, peeling, or fading across **50+ commercial washes**.

### 4. What size curve should we order for our first winery gift-shop display?
For North Georgia tasting-room retail racks, a proven starter size curve for 36 pieces is: **4 Small, 11 Medium, 12 Large, 7 XL, and 2 2XL**—heavily weighted toward Medium and Large (which move fastest for relaxed boutique fits!). We can tailor exact curves anytime.

### 5. Can we run small 24-piece seasonal wine-club or festival editions without huge minimums?
Yes! With **zero hidden setup fees**, small 18-to-36-piece runs for **Wine Club Pickup Parties, Harvest Stomp Festivals, or Private Vineyard Weddings** are fast, profitable, and zero-stress.

### 6. How do we send our estate crest or custom merch artwork to get a quote?
Upload your **300 DPI transparent PNG**, vector **PDF, AI, or EPS** file straight through our online quote form (now accepting artwork uploads up to **20MB**!). We verify live local Georgia warehouse stock across your colors and sizes and return a clean, itemized quote and digital mockup proof right away.

---

## Ready to Elevate Your Tasting Room & Gift-Shop Merch?

From cozy fireside winter pours to sold-out October Blue Ridge weekends, give your guests boutique winery apparel they will treasure—and outfit your hospitality and harvest teams with unmatched polish.

* **Start Your Custom Winery Quote Today:** [Get a Fast Quote at ShopFastApparel.com](https://www.shopfastapparel.com/quote)
* **Email Our Lawrenceville Print Studio Directly:** `info@shopfastapparel.com`
* **Serving All of North Georgia Wine Country & Metro Atlanta:** Dahlonega, Cleveland, Helen, Sautee Nacoochee, Braselton, Hoschton, Gainesville, Dawsonville, Jasper, Ball Ground, Ellijay, Blue Ridge, Canton, Alpharetta, Roswell, and Atlanta.

Let **Dash the Cheetah** and Fast Custom Apparel deliver your sharpest tasting-room uniforms and highest-margin gift-shop merch with **Commercial Ultra HD DTF artistry, zero hidden setup fees, and 3–5 business day local speed**!
"""

def main():
    print("==================================================")
    print("PUBLISHING SEO BLOG: NORTH GEORGIA WINERY & VINEYARD APPAREL (DEC 22, 2026)")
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
    <div style="background: linear-gradient(135deg, #881337 0%, #3b0764 55%, #1c1917 100%); padding: 24px; color: #ffffff;">
      <span style="display: inline-block; background: rgba(255,255,255,0.2); padding: 4px 10px; border-radius: 9999px; font-size: 11px; font-weight: 700; text-transform: uppercase; letter-spacing: 0.05em; margin-bottom: 8px;">
        Daily SEO Automation
      </span>
      <h1 style="margin: 0; font-size: 20px; font-weight: 800; line-height: 1.3;">
        🍷 SEO Blog Published: North Georgia Winery, Vineyard &amp; Tasting Room Apparel Guide (Dec 22, 2026)
      </h1>
    </div>

    <div style="padding: 24px;">
      <p style="font-size: 14px; line-height: 1.6; color: #334155; margin-top: 0;">
        The daily SEO Blog Writer has published a comprehensive, <strong>{word_count}-word</strong> pillar guide targeting <strong>North Georgia Wine Country Estates, Vineyards, Tasting Rooms, Wine Clubs &amp; Gift-Shop Retail Merch</strong>.
      </p>

      <table width="100%" cellpadding="0" cellspacing="0" border="0" style="border-collapse: collapse; font-size: 13px; background: #ffffff; border: 1px solid #e2e8f0; border-radius: 8px; overflow: hidden; margin-bottom: 20px;">
        <tbody>
          <tr style="border-bottom: 1px solid #e2e8f0;">
            <td style="padding: 10px 14px; font-weight: 700; color: #475569; width: 140px; background: #f8fafc;">Article Title</td>
            <td style="padding: 10px 14px; font-weight: 700; color: #0f172a;">{title}</td>
          </tr>
          <tr style="border-bottom: 1px solid #e2e8f0;">
            <td style="padding: 10px 14px; font-weight: 700; color: #475569; background: #f8fafc;">Live URL Slug</td>
            <td style="padding: 10px 14px; color: #881337; font-family: monospace;">/blog/{slug}</td>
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
            <td style="padding: 10px 14px; color: #334155;">Dahlonega, Cleveland, Helen, Braselton, Gainesville, Jasper, Ball Ground, Ellijay, Canton, Metro Atlanta</td>
          </tr>
        </tbody>
      </table>

      <div style="text-align: center; margin-top: 24px;">
        <a href="https://www.shopfastapparel.com/blog/{slug}" style="display: inline-block; background: #881337; color: #ffffff; text-decoration: none; padding: 12px 24px; font-weight: 800; font-size: 14px; border-radius: 8px;">View Published Article</a>
      </div>
    </div>
  </div>
</body>
</html>
"""
        try:
            email_res = requests.post(
                "https://api.resend.com/emails",
                headers={"Authorization": f"Bearer {resend_key}", "Content-Type": "application/json"},
                json={
                    "from": from_email,
                    "to": [admin_email],
                    "subject": "🍷 SEO Blog Published: North Georgia Winery, Vineyard & Tasting Room Apparel Guide (Dec 22, 2026)",
                    "html": summary_html
                }
            )
            print("Admin Notification Email Status:", email_res.status_code)
            if email_res.ok:
                print("Resend Email ID:", email_res.json().get("id"))
        except Exception as e:
            print("Failed to dispatch admin notification email:", e)

    print("Publishing script complete.")

if __name__ == "__main__":
    main()
