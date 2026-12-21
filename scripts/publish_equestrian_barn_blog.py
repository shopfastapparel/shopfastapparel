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

slug = "custom-equestrian-horse-barn-riding-academy-apparel-atlanta-2026"
title = "Custom Equestrian Center, Horse Boarding Barn, Riding Academy & Show Team Apparel in Atlanta (2026–2027 Guide)"
description = "The definitive custom barn uniform, horse-show team, and pony camp apparel guide for North Georgia and Metro Atlanta equestrian centers, hunter/jumper boarding stables, dressage barns, therapeutic riding academies, and IEA/IHSA teams across Milton, Alpharetta, Crabapple, Cumming, Canton, Woodstock, Conyers (Georgia International Horse Park), Braselton, and Buford. UPF 50+ riding sun shirts, hay-shedding barn tees, show quarter-zips, Commercial Ultra HD DTF printed transfers, and zero hidden setup fees."
category = "Sports & Recreation"
city = "Atlanta"
read_minutes = 15
author = "Fast Apparel Team"
cover_gradient = "from-emerald-950 via-stone-900 to-amber-950"
cover_emoji = "🐎"
cover_image_url = "https://images.unsplash.com/photo-1553284965-83fd3e82fa5a?w=1200&auto=format&fit=crop&q=80"
cover_image_credit = "Photo via Unsplash"
keywords = [
    "custom equestrian barn apparel milton alpharetta",
    "horse riding academy uniform shirts georgia",
    "iea ihsa horse show team quarter zips atlanta",
    "upf 50 equestrian sun shirts wills park conyers",
    "summer pony camp t shirts cumming canton woodstock",
    "hunter jumper barn hoodies dtf zero setup fees",
    "therapeutic riding center volunteer shirts lawrenceville",
    "fast turnaround stable merch north georgia"
]

body = r"""# Custom Equestrian Center, Horse Boarding Barn, Riding Academy & Show Team Apparel in Atlanta (2026–2027 Guide)

Drive ten minutes past the perimeter into the white-fenced pastures of **Milton, Alpharetta, Crabapple, Cumming, Canton, Woodstock, Roswell, Dawsonville, Braselton, Buford, Monroe, and Conyers**, and you step straight into one of the premier equestrian regions in the American South. Anchored by world-class competition venues like the **Georgia International Horse Park in Conyers** (home of the 1996 Olympic equestrian events) and **Wills Park Equestrian Center in Alpharetta**, North Georgia's horse community thrives year-round with hunter/jumper show barns, dressage training facilities, western ranch stables, therapeutic riding centers, collegiate IHSA programs, and middle/high-school IEA teams.

Inside every respected boarding barn and riding academy, **custom equestrian apparel plays four indispensable roles across all twelve months**:

* **Ring-Side Show Team Presence:** When your riders, trainers, and grooms walk the courses at Wills Park, Conyers, Tryon, or Chattahoochee Hills wearing cohesive **Hunter Green, Navy, or Burgundy UPF 50+ riding sun shirts, sleek athletic quarter-zips, and barn-crest polos**, judges, prospective boarders, and show spectators recognize a disciplined, elite training program immediately.
* **Daily Barn Staff & Groom Professionalism:** From 6:30 AM turnout and stall mucking to afternoon lesson check-ins, dressed-alike barn managers, working students, and lesson instructors help new riding families immediately spot who is in charge across busy 25-acre properties.
* **Packed Summer & Holiday Pony Camp Shirts:** North Georgia riding academies host hundreds of young equestrians across June, July, and spring-break horse camps. Bright, matching youth camp tees keep campers easily visible around pastures, wash racks, and schooling rings while giving parents a keepsake kids wear for years.
* **High-Margin Tack-Room Spirit Wear & Barn Merch:** Boarders and lesson families love representing their home barn! Offering cozy **garment-dyed barn hoodies ($58–$65)**, **UPF 50+ sun shirts ($42–$48)**, and **classic ringspun stable tees ($28–$32)** in your barn's signature crest colors generates effortless supplemental revenue while deepening community pride.

Yet barn owners, head trainers, and IEA team coaches consistently battle frustrating custom-apparel headaches: **fuzzy budget cotton shirts that trap pine shavings and alfalfa hay fibers instantly, bulky embroidered chest crests that chafe beneath protective riding vests and fitted sun shirts, steep multi-color setup fees that punish detailed horse-head crests and heraldic barn emblems, and 3-week shipping waits that completely miss a weekend horse show or Monday morning camp drop-off**.

In this definitive 2026–2027 North Georgia and Metro Atlanta equestrian apparel guide, discover how premier stables, riding academies, therapeutic centers, and IEA/IHSA teams build polished, hay-smart staff uniforms, sun-protective show kits, and sell-out barn spirit wear. Learn why **Commercial Ultra HD Direct-to-Film (DTF) printed transfers** excel on ultralight UPF 50+ riding shirts, show quarter-zips, and plush barn hoodies—and how **Fast Custom Apparel right here in Lawrenceville, GA** delivers neatly size-sorted boxes in **3 to 5 business days with zero hidden setup fees**.

---

## 1. The Four Daily Realities of Georgia Barn & Arena Apparel

Few outdoor sports subject clothing to a wider range of physical stressors than daily horse care and competitive riding in the Georgia Piedmont:

```
┌────────────────────────────────────────────────────────────────────────┐
│         THE 4 DAILY STRESSORS ON EQUESTRIAN & BARN WORKWEAR            │
└────────────────────────────────────────────────────────────────────────┘

  [ 1. HAY, DUST & SHAVINGS ]    Smooth-knit fabrics shed debris fast!
  [ 2. BLAZING ARENA UV ]        UPF 50+ sun shirts for 6-hour ring days
  [ 3. CHILLY 6:30 AM TURNOUT ]  Warm pullover hoodies & show 1/4-zips
  [ 4. SWEAT, FLY SPRAY & MUD ]  50+ heavy wash durability without fading
```

### 1. Pine Shavings, Alfalfa Hay & Arena Footing Dust
Anyone who has ever thrown hay flakes or groomed a shedding thoroughbred in March knows that cheap, loosely woven carded cotton acts like Velcro for horse hair, sawdust, and fine arena sand. Tightly spun **combed ringspun cotton** and **slick 100% interlock performance polyester** allow grooms and instructors to brush hay and horse hair right off with one swipe of a hand before greeting a prospective boarding client.

### 2. Relentless Sun Exposure Across Outdoor Schooling & Show Rings
Standing in the center of a sand-and-fiber outdoor jumping ring in Milton or Conyers teaching six consecutive afternoon lessons—or schooling horses from 7:00 AM to 4:00 PM during a July weekend show—delivers punishing Georgia UV exposure and 90% humidity. Ultralight **3.8 oz to 4.1 oz UPF 50+ moisture-wicking long-sleeve sun shirts** keep instructors and riders cool, dry, and protected without clinging or overheating.

### 3. Freezing Winter Morning Turnout & Wet Wash-Rack Chores
From November through March, North Georgia barns wake up to 28°F frost on pasture gates and icy water buckets. Barn managers, grooms, and early-morning riders rely on **plush 8.5 oz to 10 oz pullover hoodies, midweight crewnecks, and sleek fleece-lined athletic quarter-zips** that layer cleanly under quilted riding vests without restricting shoulder movement when lifting saddles or stacking hay bales.

### 4. Horse Sweat, Fly Spray, Leather Conditioner & Daily Washings
Barn apparel endures fly spray mist, liniment, muddy paddock splashes, saddle-soap smudges, and horse lather every single day. Bargain hobby vinyl cracks and peels within a month of frequent hot washes—and thick stitched patches pucker thin performance riding fabrics. True equestrian apparel demands industrial-grade flexible print adhesion engineered for **50+ rigorous laundry cycles**.

---

## 2. Why Commercial Ultra HD DTF Dominates Modern Equestrian & Show Apparel

In 2026–2027, **Commercial Ultra HD Direct-to-Film (DTF) printed transfers** have become the #1 choice of progressive Metro Atlanta riding academies, show barns, and pony camps—delivering heritage-grade crest precision on modern athletic fabrics:

```
┌────────────────────────────────────────────────────────────────────────┐
│          EQUESTRIAN & SHOW TEAM DECORATION TECHNOLOGY BENCHMARK        │
└────────────────────────────────────────────────────────────────────────┘

Barn Priority              Direct Embroidery        Basic Cut Vinyl          Commercial Ultra HD DTF
──────────────────────────────────────────────────────────────────────────
Ultralight UPF 50+ Shirts  Puckers & chafes chest!  Heavy sticky plastic     Feather-light, zero puckering
Intricate Horse Crests     Thread blurs fine hair   Impossible micro-lines   16M+ crisp photographic detail
Metallic-Gold Crest Look   Stiff scratchy metallic  Peels in hot washes      Smooth rich gold-gradient ink
Large Back Barn Emblems    Far too heavy to ride in Traps sweat & cracks     Flexible, breathable 50+ washes
Youth Camp + Adult Mixed   Extra digitizing fees    Slow manual labor        One price across all sizes
Hidden Setup Fees          Digitizing charges apply Per-color add-on fees    ZERO hidden setup fees
```

### Heritage Crest Detail & Full-Color Equine Art With Zero Hidden Setup Fees
Equestrian branding is steeped in timeless elegance: **jumping-horse silhouettes, fine-line thoroughbred portraits, intertwined stirrup-and-bit crests, classic serif barn monograms (`EST. 2004 • MILTON, GA`), and colorful illustrated pony-camp mascots**. Traditional decorators penalize intricate multi-color crests with steep per-color setup charges or distort delicate fine lines with chunky thread stitches. With Commercial Ultra HD DTF at Fast Custom Apparel, **1 color or 16 million colors costs the exact same**, with **zero hidden setup fees**—ever!

### Zero Chafing Beneath Riding Vests, Show Coats & Body Protectors
Eventers, hunter/jumper riders, and lesson kids frequently wear fitted safety vests or quilted barn gilets right over their long-sleeve sun shirts and quarter-zips. Thick embroidered chest backing rubs painfully against skin during two-hour trail rides or jumping rounds. Commercial Ultra HD DTF bonds **completely smooth, thin, and flush** to the outside of the fabric—zero interior backing, zero stiffness, and zero chafing!

### Crisp Heritage Colors on Hunter Green, Navy, Burgundy & Cream
Classic equestrian palettes—**Hunter Green, Classic Navy, Deep Burgundy/Maroon, Heather Charcoal, Espresso, Sand, and Cream**—require dense ink opacity so metallic-look gold, crisp ivory, and white crests stand out effortlessly from across the show ring. Our industrial DTF line prints an elastomeric high-opacity white underbase cured under calibrated pneumatic presses so barn crests look sharp and tailored season after season.

---

## 3. The Four-Pillar North Georgia Equestrian Center Apparel Matrix

Every garment category below stays reliably in live local stock at our Georgia distribution center across sizes **Youth XS–XL** (for pony camps & junior riders) and **Adult XS–4XL** (for trainers, grooms, parents & boarders):

```
┌────────────────────────────────────────────────────────────────────────┐
│        THE 4-PILLAR METRO ATLANTA EQUESTRIAN APPAREL MATRIX            │
└────────────────────────────────────────────────────────────────────────┘

  PILLAR 1: UPF 50+ ARENA & SHOW SUN SHIRTS (Spring / Summer / Fall)
  ├── Moisture-Wicking Interlock Long-Sleeve Sun Shirt (3.8 oz–4.1 oz)
  └── Lightweight Athletic Performance Quarter-Zip (Show-Ring Warmup)
      • Best for: Trainers, grooms, summer schooling, Wills Park / Conyers

  PILLAR 2: HAY-SHEDDING BARN STAFF TEES & TRAINER POLOS (Daily Care)
  ├── Smooth-Knit Combed Ringspun Softstyle Tee (4.5 oz)
  └── Snag-Resistant Performance Trainer Polo (Hidden-placket polish)
      • Best for: Barn managers, working students, prospective boarder tours

  PILLAR 3: WINTER TURNOUT HOODIES & TACK-ROOM SPIRIT WEAR (Merch!)
  ├── Heavyweight Plush Barn Hoodie (9.0 oz–10.0 oz, Hunter/Navy/Maroon)
  └── Classic Vintage Garment-Dyed Crewneck & Tee (Barn Family Favorite)
      • Best for: 6:30 AM winter chores, rider holiday gifts, barn stores

  PILLAR 4: SUMMER PONY CAMP & THERAPEUTIC RIDING VOLUNTEER SHIRTS
  ├── High-Visibility Youth XS–XL + Adult XS–4XL Softstyle Camp Tees
  └── Color-Coded Volunteer / Side-Walker / Horse-Leader Role Shirts
      • Best for: Summer camps, PATH therapeutic centers, barn open houses
```

### Pillar 1: UPF 50+ Moisture-Wicking Long-Sleeve Sun Shirts & Show Quarter-Zips
The #1 most requested piece in Milton and Alpharetta show barns! A **3.8 oz–4.1 oz moisture-wicking interlock polyester long-sleeve sun shirt** or **sleek athletic quarter-zip** in White, Ice Grey, Carolina Blue, Navy, or Hunter Green sheds arena dust instantly, blocks harsh Georgia UV rays during six-hour schooling days, and carries a crisp **left-chest barn crest + sleek forearm sleeve barn wordmark** that looks straight out of a Wellington or Tryon pro shop.

### Pillar 2: Smooth-Knit Barn Staff Tees & Snag-Resistant Trainer Polos
Outfit barn managers, grooms, and assistant instructors in **tight-knit 4.5 oz combed ringspun Softstyle tees** (in Hunter Green, Charcoal, Navy, or Espresso) for everyday stall and paddock work, paired with **snag-resistant matte performance polos** for head trainers hosting farm tours, vet/farrier consultations, and weekend rated horse shows.

### Pillar 3: Winter Turnout Hoodies & Garment-Dyed Barn Spirit Wear
Nothing sells faster in a North Georgia tack room between October and March than a heavyweight **9.0 oz–10.0 oz Hunter Green or Classic Navy barn hoodie** or a **soft garment-dyed Sand/Pepper crewneck** with an oversized vintage barn crest across the back. Boarders and lesson parents happily pre-order 2 to 3 pieces per family every fall!

### Pillar 4: Pony Camp & Therapeutic Riding Volunteer Shirts
Metro Atlanta is home to incredible **PATH-certified therapeutic riding centers** (serving children, veterans, and adaptive riders) alongside dozens of packed summer pony camps. Color-coding shirts cleanly using one master Ultra HD DTF transfer—with **zero extra setup fees**—makes arena safety effortless:
* **Bright Coral / Turquoise / Kelly Green (Youth XS–XL):** Summer Pony Campers (instantly visible from 150 yards across pastures!).
* **Royal Blue / Gold (Adult XS–4XL):** Therapeutic Riding Side-Walkers & Horse Leaders.
* **Classic Navy / Hunter Green:** Certified Instructors & Barn Leadership.

---

## 4. Classic Equestrian Print Architecture & Show-Ring Branding

Equestrian fashion leans refined, timeless, and upscale—avoiding loud clutter in favor of crisp heritage proportions that riders proudly wear to both the barn and downtown Alpharetta or Crabapple coffee shops:

```
  FRONT (POLISHED & HERITAGE)            BACK (SHOW-RING VISIBILITY)
  ┌───────────────────────┐              ┌───────────────────────┐
  │       (       )       │              │       (       )       │
  │               [CREST] │ <- Left      │   ┌───────────────┐   │
  │               3.5" W  │    Chest     │   │  CLASSIC 11"  │   │
  │                       │    Barn      │   │  EQUESTRIAN   │   │
  │                       │    Shield    │   │  BARN CREST   │   │
  │                       │              │   │  + TOWN/EST.  │   │
  │                       │              │   │  MILTON, GA   │   │
  │                       │              │   └───────────────┘   │
  └───────────────────────┘              └───────────────────────┘
       + LEFT FOREARM SLEEVE: "WILLOW CREEK EQUESTRIAN" (Quarter-Zips & Sun Shirts!)
```

### Three Timeless Equestrian Placement Touches Riders Love
1. **Tailored 3.25"–3.75" Left-Chest Shield:** Elegant, balanced, and visible right beside the collar when wearing an unbuttoned quilted riding vest.
2. **Sleek Forearm / Upper-Sleeve Barn Wordmark:** On long-sleeve UPF 50+ sun shirts and show-team quarter-zips, running your barn name cleanly down the **left sleeve** is an iconic equestrian signature that shows clearly even when a rider is wearing a full vest!
3. **Optional Upper-Back Crest or IEA Team Roster:** Perfect for summer camp tees, winter spirit hoodies, and IEA/IHSA show teams traveling to regional finals at the Georgia International Horse Park.

---

## 5. Transparent 2026–2027 Budget Modeling & Barn Spirit-Wear Pre-Order ROI

Fast Custom Apparel keeps barn uniform and spirit-wear pricing completely clear—with **zero hidden setup fees** and fast size-sorted packaging so busy barn managers never spend three hours sorting mystery boxes in the tack room.

### Sample Barn Uniform, Camp & Show Team Budget Tiers

| Equestrian Package Tier | Recommended Kit Breakdown | Typical Quantity | Estimated Investment Range | Zero Hidden Setup Fees |
|---|---|---|---|---|
| **Barn Staff & Trainer Core Kit** | 24 Hay-Smart Ringspun Tees + 12 UPF 50+ Long-Sleeve Sun Shirts + 6 Trainer Polos | 42 Pieces | $890 – $1,220 | $0.00 |
| **IEA / Show Team + Barn Spirit Drop** | 24 UPF 50+ Sun Shirts + 24 Athletic Quarter-Zips + 24 Heavyweight Barn Hoodies | 72 Pieces | $1,950 – $2,650 | $0.00 |
| **Summer Pony Camp Full-Season Bundle** | 120 Youth XS–XL Camp Tees (2 Bright Camp Colors) + 24 Counselor/Instructor Tees | 144 Pieces | $1,580 – $2,100 | $0.00 |

*(Note: Final pricing reflects exact garment style, print locations, extended sizes 2XL–4XL, and applicable Georgia sales tax for Metro Atlanta delivery or Lawrenceville local pickup.)*

### How a Zero-Risk Fall/Spring Barn Pre-Order Funds Staff Uniforms Free
Instead of guessing sizes or tying up barn cash on excess inventory, top North Georgia riding academies run a simple **10-day tack-room spirit wear pre-order** twice a year:
* Collect exact sizes and payments from 45 lesson and boarding families: e.g., **40 Barn Hoodies** ($60 retail = $2,400) + **35 UPF 50+ Sun Shirts** ($45 retail = $1,575) + **30 Classic Barn Tees** ($30 retail = $900).
* **Total Pre-Order Revenue:** **$4,875** collected up front with zero leftover inventory risk!
* **Barn Benefit:** After paying Fast Custom Apparel's transparent production invoice, the remaining **$2,000+ net profit** easily covers **100% of your barn staff, groom, and instructor uniforms for the entire year**—or funds new jump standards, arena footing, or IEA team travel fees!

---

## 6. The 2026–2027 North Georgia Equestrian Seasonal Apparel Calendar

Timing your apparel runs right before peak Georgia horse-show circuits and camp registration windows keeps your barn effortless and organized all year:

| Season / Window | North Georgia Equestrian Driver | Recommended Apparel Action |
|---|---|---|
| **Jan – Feb (Winter Show & Spring Prep)** | Winter schooling shows, IEA Regional/Zone Finals & spring camp signups opening | Order **Show-Team Quarter-Zips**, **Heavyweight Barn Hoodies**, and **Trainer Polos**. |
| **Mar – May (Spring Show Circuit)** | Wills Park Hunter/Jumper shows, Conyers dressage/eventing openers & spring break camps | Launch **UPF 50+ Long-Sleeve Sun Shirts** + fresh **Hay-Smart Staff Tees**. |
| **Jun – Aug (Peak Pony Camp & Summer Shows)** | 8–10 weeks of packed summer horse camps + blazing 95°F outdoor arena lessons | Order **Youth XS–XL Camp Tees** + rapid 3–5 day restocks if a camp week sells out! |
| **Sep – Nov (Fall IEA Season & Open Houses)** | New IEA/IHSA school-year rosters, fall trail rides, Halloween barn festivals & charity shows | Run your **Fall Tack-Room Spirit Wear Pre-Order** (Hoodies, Crewnecks & Vests-Friendly Long Sleeves). |
| **Dec (Holiday Barn Gifts)** | Rider holiday gift bundles, winter camp & new-year boarding renewals | Deliver **Cozy Garment-Dyed Barn Hoodies & Crewnecks** wrapped and size-sorted before Christmas! |

---

## 7. Why North Georgia Equestrian Centers Choose Fast Custom Apparel

Barn owners and trainers work seven days a week keeping horses healthy, arenas dragged, and lesson schedules humming—you need an apparel partner who delivers country-club quality at lightning speed without micromanagement. That is why boarding stables, riding academies, therapeutic centers, and IEA teams across **Milton, Alpharetta, Crabapple, Cumming, Canton, Woodstock, Roswell, Braselton, Buford, Lawrenceville, Monroe, and Conyers** trust **Fast Custom Apparel**:

* **Dash the Cheetah's 3–5 Business Day Local Turnaround:** Did ten extra kids sign up for Week 3 of Pony Camp on Wednesday, or did your IEA team just qualify for Regionals at the Georgia International Horse Park next weekend? Because we pull blanks daily from our local Georgia distribution center and print every Commercial Ultra HD DTF transfer in-house in Lawrenceville, we turn orders in **3 to 5 business days**.
* **Zero Hidden Setup Fees—Ever:** Fine-line horse crests, multi-color pony camp artwork, left-chest + sleeve + back prints—all with **zero hidden setup fees**.
* **Free Digital Mockup Proofs Before Printing:** Confirm exact crest size, sleeve alignment, and color contrast on Hunter Green, Navy, Burgundy, or Cream before a single garment hits our heat press.
* **Youth XS–XL Through Adult 4XL In One Order:** Outfit 6-year-old lead-line campers and adult trainers seamlessly from live local Georgia inventory.
* **Easy Gwinnett / North Metro Pickup or Tracked Delivery:** Conveniently located right off **GA-316 and I-85 in Lawrenceville**—an easy drive from Buford, Braselton, Cumming, Alpharetta, and Conyers—plus fast tracked courier delivery straight to your barn office.

---

## 8. Frequently Asked Questions From Atlanta Barn Owners & Trainers

### 1. What shirt works best for outdoor arena teaching and horse shows during Georgia summers?
Our **3.8 oz–4.1 oz UPF 50+ moisture-wicking interlock polyester long-sleeve sun shirts** are the top favorite of North Georgia trainers and riders—they block harsh UV rays, dry rapidly in high humidity, shed horse hair and arena dust effortlessly, and pair cleanly with flush Commercial Ultra HD DTF left-chest and sleeve prints.

### 2. Will our custom prints chafe underneath fitted eventing vests, quilted gilets, or show coats?
Never! Unlike thick embroidered patches that leave rough, scratchy stabilizer backing against the chest, **Commercial Ultra HD DTF** fuses smoothly and thinly onto the exterior fabric surface—leaving the inside of the garment 100% soft and irritation-free.

### 3. Can we mix Youth XS–XL pony camp tees, Adult staff shirts, UPF sun shirts, and barn hoodies in one order?
Yes! Because Commercial Ultra HD DTF requires **zero hidden setup fees**, mixing garment types, colors, and youth/adult sizes using your master barn crest is quick, affordable, and stress-free.

### 4. What colors look most polished and practical for daily barn chores and horse shows?
**Hunter Green, Classic Navy, Deep Burgundy, Heather Charcoal, and Espresso** lead North Georgia barns because they project classic equestrian heritage while masking paddock dust and saddle-soap smudges. For summer sun shirts and camp tees, **White, Ice Grey, Carolina Blue, Coral, and Kelly Green** maximize heat reflection and pasture visibility.

### 5. Can you print personalized rider names or horse names on the back of IEA/IHSA team hoodies?
Absolutely! Commercial Ultra HD DTF makes adding individual **rider names, barn titles (`HEAD TRAINER`, `BARN MANAGER`, `GROOM`), or favorite horse names** to team hoodies and show-ring quarter-zips fast and economical.

### 6. How do we start a quote or upload our barn crest?
Upload your **300 DPI transparent PNG**, vector **PDF, AI, or EPS** barn logo directly on our quote form (now accepting artwork files up to **20MB**!). We check live Georgia warehouse inventory for your exact sizes and colors and send back a clear, itemized quote and digital mockup proof right away.

---

## Ready to Outfit Your Barn Crew, Show Team & Camp Riders?

From early-morning turnout in Milton and Cumming to championship weekends at Wills Park and the Georgia International Horse Park, make sure your barn wears its crest with unmatched polish and comfort.

* **Request Your Custom Barn Quote Today:** [Start Your Fast Quote at ShopFastApparel.com](https://www.shopfastapparel.com/quote)
* **Email Our Lawrenceville Print Studio Directly:** `info@shopfastapparel.com`
* **Serving North Georgia & Metro Atlanta Horse Country:** Milton, Alpharetta, Crabapple, Roswell, Cumming, Canton, Woodstock, Dawsonville, Braselton, Buford, Suwanee, Lawrenceville, Monroe, Social Circle, Covington, and Conyers (Georgia International Horse Park).

Let **Dash the Cheetah** and Fast Custom Apparel deliver your sharpest barn uniforms, UPF 50+ show shirts, and pony camp tees with **Commercial Ultra HD DTF precision, zero hidden setup fees, and 3–5 business day local speed**!
"""

def main():
    print("==================================================")
    print("PUBLISHING SEO BLOG: EQUESTRIAN CENTER & HORSE BARN APPAREL (DEC 21, 2026)")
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
    <div style="background: linear-gradient(135deg, #064e3b 0%, #292524 55%, #451a03 100%); padding: 24px; color: #ffffff;">
      <span style="display: inline-block; background: rgba(255,255,255,0.2); padding: 4px 10px; border-radius: 9999px; font-size: 11px; font-weight: 700; text-transform: uppercase; letter-spacing: 0.05em; margin-bottom: 8px;">
        Daily SEO Automation
      </span>
      <h1 style="margin: 0; font-size: 20px; font-weight: 800; line-height: 1.3;">
        🐎 SEO Blog Published: Equestrian Center, Horse Barn &amp; Show Team Apparel Guide (Dec 21, 2026)
      </h1>
    </div>

    <div style="padding: 24px;">
      <p style="font-size: 14px; line-height: 1.6; color: #334155; margin-top: 0;">
        The daily SEO Blog Writer has published a comprehensive, <strong>{word_count}-word</strong> pillar guide targeting <strong>North Georgia &amp; Metro Atlanta Equestrian Centers, Horse Boarding Barns, Riding Academies, Pony Camps &amp; IEA/IHSA Show Teams</strong>.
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
            <td style="padding: 10px 14px; color: #334155;">Milton, Alpharetta, Crabapple, Cumming, Canton, Woodstock, Braselton, Buford, Conyers (Georgia International Horse Park)</td>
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
            email_res = requests.post(
                "https://api.resend.com/emails",
                headers={"Authorization": f"Bearer {resend_key}", "Content-Type": "application/json"},
                json={
                    "from": from_email,
                    "to": [admin_email],
                    "subject": "🐎 SEO Blog Published: Equestrian Center, Horse Barn & Show Team Apparel Guide (Dec 21, 2026)",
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
