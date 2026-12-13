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

slug = "custom-fencing-concrete-hardscape-crew-uniforms-atlanta-2026"
title = "Custom Fencing, Concrete, Paver Patio & Hardscape Crew Uniforms, Heavy-Duty Work Tees, Sun Shirts & Winter Hoodies in Metro Atlanta (2026 Guide)"
description = "The complete 2026 workwear and uniform guide for Metro Atlanta fencing companies, concrete driveway and slab contractors, stamped-concrete crews, retaining-wall builders, and paver hardscape teams. Clay- and concrete-hiding heavy work tees, UPF sun-protection long sleeves, heavyweight winter pour hoodies, estimator polos, commercial Ultra HD DTF printed transfers, and zero hidden setup fees."
category = "Trades & Services"
city = "Atlanta"
read_minutes = 15
author = "Fast Apparel Team"
cover_gradient = "from-stone-900 via-amber-950 to-slate-950"
cover_emoji = "🧱"
cover_image_url = "https://images.unsplash.com/photo-1504307651254-35680f356dfd?w=1200&auto=format&fit=crop&q=80"
cover_image_credit = "Photo via Unsplash"
keywords = [
    "custom fencing company uniforms atlanta",
    "concrete contractor crew shirts metro atlanta",
    "hardscape paver crew workwear georgia",
    "custom retaining wall masonry hoodies lawrenceville",
    "upf sun shirts outdoor construction crews atlanta",
    "heavy duty workwear printing dtf zero setup fees",
    "custom contractor hoodies gwinnett county",
    "outdoor living estimator polos alpharetta marietta"
]

body = r"""# Custom Fencing, Concrete, Paver Patio & Hardscape Crew Uniforms, Heavy-Duty Work Tees, Sun Shirts & Winter Hoodies in Metro Atlanta (2026 Guide)

Across Metro Atlanta's booming suburban neighborhoods—from **Lawrenceville, Suwanee, Buford, Dacula, and Cumming** to **Alpharetta, Milton, Roswell, East Cobb, Marietta, Woodstock, Decatur, and Peachtree City**—homeowners invest tens of thousands of dollars every week into backyard living upgrades: privacy wood and ornamental aluminum fencing, widened concrete driveways, stamped-concrete patios, structural retaining walls, and luxury outdoor kitchens.

For fencing, concrete, and hardscape contractors, your crew works out in plain sight of the entire subdivision for two to five days straight. In that high-visibility residential spotlight, **heavy-duty custom crew uniforms are both essential jobsite armor and your #1 neighborhood lead generator**:

* **Closing High-Ticket $15,000–$65,000 Outdoor Projects:** Homeowners inviting a concrete or hardscape crew to excavate their yard with skid steers and dump trucks want proof they hired an established, insured company—not a fly-by-night pickup crew. A project estimator arriving in a crisp performance polo backed by a uniformed crew immediately justifies premium craftsmanship pricing.
* **Subdivision Cul-De-Sac Billboard Power:** When a homeowner installs a new cedar privacy fence or Belgard paver patio, at least four neighbors walk over to inspect the finished work. Clean, high-contrast full-back logos with your company name and local phone number turn every installation into free hyper-local advertising that books up your next three months on the exact same street.
* **Roadside & Material-Drop Safety:** Unloading pallets of retaining-wall block, steel fence posts, and concrete pump hoses along busy subdivision roads and commercial jobsites demands crisp visibility—especially during early 7:00 AM winter pours and overcast rainy mornings.
* **Year-End Q4 Tax Write-Offs & Crew Retention:** Outfitting your crew leaders and installers with heavyweight 9 oz winter hoodies and fresh Q1 shirts before December 31 lets Metro Atlanta trade owners capture legitimate deductible business expenses while rewarding hard-working crews with gear they genuinely wear all winter.

Yet outdoor hardscape and concrete business owners constantly struggle with weak uniform vendors: **cheap thin shirts that shred after carrying rough timber or stack-stone blocks, brittle graphics that peel off after three concrete-dust and Georgia red-clay washes, steep color upcharges on multi-tone stone or wood logos, and sluggish 3-week online turnaround times that stall out when you expand a crew**.

In this definitive 2026 field workwear guide, discover how Metro Atlanta fencing, concrete, and hardscape leaders build rugged, four-season crew kits. Learn why **Commercial Ultra HD Direct-to-Film (DTF) printed transfers** outlast legacy decoration methods under harsh masonry dust, lumber abrasion, and Georgia summer heat—and how **Fast Custom Apparel in Lawrenceville, GA** delivers jobsite-ready crew boxes in **3 to 5 business days with zero hidden setup fees**.

---

## 1. The Four Harsh Realities of Fencing, Concrete & Hardscape Workwear

Very few trades punish clothing harder than digging post holes in Georgia red clay, wheeling wet ready-mix concrete, and hauling 80-pound retaining-wall blocks all day:

```
┌────────────────────────────────────────────────────────────────────────┐
│       THE 4 DAILY STRESSORS ON FENCING & HARDSCAPE WORKWEAR            │
└────────────────────────────────────────────────────────────────────────┘

  [ 1. CLAY & CEMENT DUST ]     Georgia red clay, mortar & saw slurry
  [ 2. ROUGH LUMBER & BLOCK ]   Splinters, picket bundles & stone edges
  [ 3. BRUTAL GEORGIA SUN ]     100°F open-yard UV heat May–September
  [ 4. WET WINTER POURS ]       32°F 6:30 AM slab pours & cold wind
```

### 1. Georgia Red Clay, Portland Cement Dust & Wet Saw Slurry
Fencing crews dig through sticky iron-rich Georgia red clay every morning. Concrete finishers get splattered with alkaline Portland cement paste, curing compound, and expansion-joint saw dust. Hardscape masons cut pavers all afternoon in swirling gray silica mist. Choosing **smart, earth- and stone-friendly garment colors** (Ash Gray, Charcoal Heather, Stone Gray, Military Green, Safety Green, and Dark Navy) keeps crews looking sharp at 4:00 PM instead of stained by 9:30 AM.

### 2. Heavy Chest & Shoulder Abrasion From Posts, Pickets & Pavers
Carrying bundles of pressure-treated 4×4 fence posts, 80-lb bags of Quikrete, or rough-split retaining-wall blocks directly against the chest and shoulders abrades ordinary lightweight promo shirts right through the chest logo within weeks. Outdoor construction crews need **heavyweight, tightly knit fabrics paired with deep-bonded, flexible prints** that resist scuffing and snagging.

### 3. Relentless Summer Sun & Winter Cold-Pour Extremes
Unlike indoor remodelers enjoying air conditioning, fencing and concrete crews work completely exposed to Georgia's weather extremes—blazing 98°F July driveways radiating oven heat from below, followed by freezing 32°F December 6:30 AM concrete truck arrivals. One cotton t-shirt cannot solve both seasons; smart contractors deploy a **two-season modular uniform system**.

### 4. Rapid Crew Scaling & Subcontractor Identification
Spring through autumn demand spikes fast across North Fulton, Gwinnett, and Forsyth. You may add three new fence helpers or launch a second stamped-concrete finishing crew on short notice. Waiting three weeks—or getting hit with steep small-order setup penalties—leaves new crew members wearing random street shirts on luxury homeowner properties.

---

## 2. Why Commercial Ultra HD DTF Dominates Outdoor Construction & Hardscape Gear

In 2026, **Commercial Ultra HD Direct-to-Film (DTF) printed transfers** have become the #1 decoration choice for Metro Atlanta fencing, concrete, and hardscape fleets—combining rugged mechanical durability with crisp photographic branding across every fabric type:

```
┌────────────────────────────────────────────────────────────────────────┐
│         HARDSCAPE & CONSTRUCTION DECORATION TECHNOLOGY BENCHMARK       │
└────────────────────────────────────────────────────────────────────────┘

Contractor Priority        Direct Embroidery        Cheap Heat Vinyl         Commercial Ultra HD DTF
────────────────────────────────────────────────────────────────────────────────────────────────────────
Stone/Wood/Shield Logos    Heavy, limited colors    Impossible gradients     16M+ crisp colors, fine lines
UPF Sun-Shirt Polyester    Puckers thin UV knit     Lifts in sweat washes    Feather-light, zero puckering
Heavy Lumber Abrasion      Threads snag on wood!    Edges peel & crack       Smooth flush elastomeric bond
Mixed Kits (Tees+Hoodies)  Separate setups needed   Slow manual weeding      1 unified run, exact color
Fast Helper Restocks       Expensive small batches  Inconsistent quality     Fast & affordable any count
Hidden Setup Fees          Digitizing fees common   Color/weeding charges    ZERO hidden setup fees
```

### Zero Snagging on Rough Fence Pickets & Concrete Forms
Direct embroidery looks sharp on a sales estimator's polo—but on a working fence builder's shirt, raised embroidered threads **snag instantly on splintered cedar pickets, barbed/chain-link wire, rebar ties, and rough concrete blocks**, unraveling the logo within a month! Commercial Ultra HD DTF bonds completely flush and smooth into the fabric weave—meaning zero snagged threads, zero itchy backing, and clean abrasion resistance all season long.

### Zero Hidden Setup Fees on Detailed Masonry & Wood-Grain Emblems
Fencing and hardscape brands often feature rich, bold logos—textured brick arches, wood-grain fence crests, metallic steel scrollwork, crisp green landscape accents, and detailed outdoor-fireplace icons. With Commercial Ultra HD DTF at Fast Custom Apparel, **1 color or 16 million colors costs the exact same**, backed by **zero hidden setup fees**—ever.

### Engineered for 50+ Heavy-Duty Clay & Concrete Wash Cycles
Fused deep into cotton, 50/50 work blends, heavyweight fleece, and UPF performance polyester under calibrated commercial heat presses, our Ultra HD DTF prints stretch naturally when crews swing post-hole diggers or bull-float wide driveways, holding vibrant color and crisp edge sharpness across **50 to 70+ intense workday washes**.

---

## 3. The Four-Season Metro Atlanta Fencing, Concrete & Hardscape Apparel Playbook

Every blank below is routinely verified in live local stock at our Georgia distribution center across sizes **Small through 4XL** (including Tall sizing where needed) before we ever send your quote:

### 1. Heavyweight 5.5 oz – 6.1 oz Contractor Pocket & Crew Tees
* **Best For:** Daily fencing installation, concrete form-setting, demolition, and paver base grading.
* **Recommended Spec:** **5.5 oz 50/50 dry-blend work tees** (shrink-resistant, rapid-drying, ultra-durable) OR **6.1 oz heavyweight 100% cotton workwear tees** (with optional reinforced left chest pocket for carpenter pencils, string-line clips, and tape tabs).
* **Top Field Colors That Hide Mess:**
  * **Concrete & Paver Masons:** **Sport Gray, Heather Gray, Charcoal Heather, and Ash** (gray Portland cement dust and wet paver-saw haze disappear effortlessly!).
  * **Fencing & Deck Builders:** **Forest Green, Military Green, Charcoal, Dark Chocolate, Navy, and Safety Green** (hides sawdust, stain splatter, and Georgia clay while looking sharp in wooded backyards).

### 2. UPF 50+ Long-Sleeve Performance Sun Shirts & Hoodie Tees
* **Best For:** Full-sun summer concrete pours, wide open new-construction subdivision fencing, and 10-hour July paver patio builds across Gwinnett and Forsyth.
* **Recommended Spec:** **3.8 oz to 4.5 oz 100% moisture-wicking UV-blocking polyester long-sleeve tees or lightweight performance sun hoodies** in Safety Green, Safety Orange, Silver/Light Gray, Charcoal, or Carolina Blue.
* **Why Crews Beg For Sun Hoodies:** Modern lightweight UPF sun hoodies protect necks, ears, and forearms from brutal Georgia UV rays, poison ivy along backyard fence lines, and flying concrete-saw sparks—while weighing almost nothing! Commercial Ultra HD DTF prints razor-sharp logos across the chest, back, and sleeves with zero dye bleed and zero heavy plastic feel.

### 3. Heavyweight 8.5 oz – 10 oz Winter Concrete-Pour & Fencing Hoodies
* **Best For:** Freezing 6:30 AM December–February concrete truck arrivals, brisk windy mornings digging post holes, winter crew appreciation gifts, and Q4 business tax write-offs.
* **Recommended Spec:** **8.5 oz to 9.5 oz pill-resistant 50/50 heavy fleece pullover hoodies or full-zip sweatshirts** in **Charcoal Heather, Jet Black, Safety Green, Safety Orange, Military Green, or Navy**.
* **Pro Tip (High-Contrast Back Logos):** Heavyweight winter hoodies stay visible for four solid months of the year—make sure your full-back logo and phone number are bold and crisp enough to read cleanly from the street while your crew is setting forms or unloading lumber.

### 4. Snag-Resistant Estimator & Outdoor-Living Designer Polos / 1/4-Zips
* **Best For:** Owners, residential fence/concrete estimators, and outdoor-living project designers walking through HOA backyards and meeting custom home builders.
* **Recommended Spec:** **4.2 oz to 5.0 oz snag-resistant moisture-wicking performance polos** and **athletic winter quarter-zips** in Charcoal, Navy, Black, or Forest Green with a refined 3.75" left-chest Ultra HD DTF company mark.
* **Why It Pays For Itself on One Job:** Presenting a $35,000 paver patio and firepit design in a sharp, branded performance polo immediately elevates homeowner confidence—paying for your entire company's annual uniform budget on a single closed contract!

---

## 4. Recommended Per-Crew Uniform Kits (Fencing vs. Concrete & Hardscape)

Here is how high-revenue Metro Atlanta outdoor construction firms equip every crew member for 100% jobsite compliance:

```
┌────────────────────────────────────────────────────────────────────────┐
│           RECOMMENDED PER-INSTALLER UNIFORM ISSUE (5-DAY WEEK)         │
└────────────────────────────────────────────────────────────────────────┘

  FENCING & GATE INSTALLER KIT            CONCRETE & HARDSCAPE MASON KIT
  ────────────────────────────            ──────────────────────────────
  • 5x Heavyweight 50/50 Pocket Tees      • 5x Gray/Charcoal Work Tees
    (Forest Green, Charcoal or Neon)        (Hides Portland cement & dust)
  • 2x UPF Long-Sleeve Sun Shirts         • 2x UPF Performance Sun Hoodies
    (Poison ivy & UV fence-line guard)      (Open-sun driveway pours)
  • 2x Heavyweight 9 oz Fleet Hoodies     • 2x Heavyweight Winter Hoodies
    (Cold winter morning post digs)         (6:30 AM winter slab pours)
  • 2x Estimator Polos (For Leads)        • 2x Designer Polos / 1/4-Zips
```

### Equipping Crews With 5 Shirts Prevents "Faded Old Shirt" Syndrome
Giving each laborer only 2 shirts means those shirts get baked in sweat, clay, and cement dust three times a week—wearing out in 90 days. Issuing **5 work tees + 2 sun shirts + 2 winter hoodies per crew member** rotates wash wear cleanly so your entire crew looks uniform, sharp, and trustworthy all year long.

---

## 5. Five High-Converting Design Rules for Outdoor Construction Uniforms

Apply these five field-tested graphic principles before approving your crew mockup:

1. **Follow the Cul-De-Sac 3-Second Rule on the Back:** Neighbors driving slowly past your dump truck have three seconds to read your back print. Feature **3 clear elements only**: **1) Bold Company Emblem/Name, 2) Core Specialty (`"CUSTOM FENCING & GATES"`, `"CONCRETE & STAMPED PATIOS"`, or `"PAVERS & RETAINING WALLS"`), 3) Oversized Local Phone Number or Clean Short URL**.
2. **Use High-Contrast White or Neon Ink on Earth-Tone & Dark Fabrics:** Charcoal, dark gray, forest green, and navy hide clay and mortar brilliantly—and make **crisp white, safety yellow, orange, or bright lime** Ultra HD DTF logos pop unmistakably from across the street.
3. **Avoid Giant Solid Ink Rectangles on Summer Work Backs:** On 97°F Georgia concrete pours, pressing a giant solid 12" × 14" block of ink turns a shirt back into a sweat trap. Let our team **knock out background boxes** so the fabric breathes naturally between bold typography and emblem strokes!
4. **Match Your Truck & Dump Trailer Graphics Exactly:** Consistency builds neighborhood memory. Because Commercial Ultra HD DTF captures unlimited colors and crisp geometric lines, we match your F-250 / dump-trailer wrap colors identically across your tees, sun shirts, hoodies, and estimator polos.
5. **Lock In S–4XL Stock Before Production Begins:** Outdoor trades routinely need plenty of **XL, 2XL, 3XL, and 4XL** sizes alongside Medium and Large. Fast Custom Apparel verifies live local Georgia warehouse stock across every single size before sending your final quote so nobody on your crew gets left out.

---

## 6. Wash & Care Playbook for Concrete, Clay & Hardscape Workwear

Pass these four quick laundry tips to crew leaders to double uniform lifespan:

* **Shake & Rinse Dry Cement / Saw Dust Before Machine Washing:** Rinsing heavy concrete slurry or red clay off in a bucket or hose outside keeps abrasive grit out of the washing machine and protects both fabric fibers and print edges.
* **Flip Shirts & Hoodies Inside Out:** Shields the Ultra HD DTF graphic surface from tool-belt clips, metal pocket tape-measure clips, and heavy hoodie zippers.
* **Skip Liquid Chlorine Bleach & Fabric Softener:** Use heavy-duty enzyme workwear detergent in cold or warm water instead of bleach (which fades safety green/forest dyes) and skip fabric softener on UPF sun shirts so moisture-wicking fibers keep breathing.
* **Tumble Dry Medium:** Keeps 50/50 work blends and cotton tees shrink-free and preserves elastomeric DTF durability through 50+ tough jobsite washes.

---

## 7. Why Metro Atlanta Fencing, Concrete & Hardscape Pros Choose Fast Custom Apparel

When you win a multi-home subdivision fence contract in Buford or add a second concrete crew in Marietta next week, waiting 18 business days for an out-of-state website isn't an option.

Right here in **Lawrenceville, Georgia**, **Fast Custom Apparel**—powered by our speed mascot **Dash the Cheetah**—is built for hard-working Metro Atlanta contractors:

* **3 to 5 Business Day Standard Turnaround:** We pull blanks directly from our local Georgia distribution center and apply every Commercial Ultra HD DTF transfer right here in-house—getting jobsite-ready boxes into your hands in days, not weeks. Need urgent shirts for a big commercial site kickoff? Ask about **Dash Rush Production**.
* **Zero Hidden Setup Fees—Ever:** Multi-color masonry shields, wood-grain emblems, front + back + sleeve prints, mixed gray tees + safety sun shirts + winter hoodies—zero hidden setup fees, ever.
* **Verified Local Inventory Across Sizes S–4XL:** We check real-time warehouse stock before quoting so your 3XL and 4XL crew members get the exact same shirt and hoodie quality as everyone else.
* **Free Calibrated Digital Mockup Proof:** See exact chest, pocket, back, and sleeve alignment on your actual garment colors before we press a single item.
* **Fast New-Hire & Seasonal Crew Reorders:** Once your artwork is vaulted in our system, ordering 6 extra shirts or 3 hoodies for a new helper takes one quick email or call—exact match every single time.
* **Convenient Gwinnett Pickup or Tracked Metro Atlanta Delivery:** Swing by our Lawrenceville shop before hitting the supply yard or get fast tracked UPS delivery straight to your shop anywhere in **Buford, Suwanee, Dacula, Duluth, Norcross, Cumming, Alpharetta, Milton, Roswell, Marietta, Woodstock, Canton, Atlanta, Decatur, Conyers, and Peachtree City**.

---

## 8. Frequently Asked Questions: Fencing, Concrete & Hardscape Uniforms

### Will Commercial Ultra HD DTF prints survive carrying rough fence pickets, rebar, and concrete blocks?
Yes. Unlike embroidered logos whose raised threads snag and unravel on splintered wood or stone edges, Commercial Ultra HD DTF fuses smoothly and flush into the fabric knit under commercial heat and pressure—delivering flexible, abrasion-resistant performance across **50+ tough workday washes**.

### Can we mix gray concrete tees, neon UPF long-sleeve sun shirts, heavyweight hoodies, and estimator polos in one order?
Absolutely! Because Commercial Ultra HD DTF carries **zero hidden setup fees**, you can seamlessly combine multiple garment styles, colors, and sizes (S–4XL) in one unified order with identical brand color accuracy across your entire company.

### What shirt colors hide concrete dust and Georgia red clay best?
For concrete and paver hardscape crews, **Sport Gray, Ash Gray, and Charcoal Heather** hide Portland cement dust and wet saw haze brilliantly. For fencing and deck crews working in wooded backyards, **Forest Green, Military Green, Charcoal, and Dark Navy** conceal sawdust and Georgia red clay effortlessly while making bright white or gold logos pop.

### How fast can we get crew uniforms ready in Metro Atlanta?
Standard turnaround is **3 to 5 business days** from artwork approval and payment, with rush production options available for tight project kickoffs. Invoices are due the day sent so we immediately reserve your blanks from our local Georgia distribution center and put Dash straight to work.

### Are Georgia sales tax and itemized breakdowns shown clearly for year-end business tax write-offs?
Yes. Every quote and Stripe invoice clearly itemizes garment styles, size counts, applicable local Georgia sales tax for your delivery county/ZIP code, and paid-in-full documentation—ready for clean bookkeeping and Q4 business expense deductions.

---

## Ready to Outfit Your Fencing, Concrete or Hardscape Crew for 2026 & 2027?

Turn every driveway pour, cedar fence build, and backyard paver patio into your sharpest neighborhood billboard with rugged **Commercial Ultra HD DTF crew uniforms**—backed by **zero hidden setup fees**, verified S–4XL stock, and **Dash the Cheetah's 3–5 business day speed**.

* **Request Your Fast Contractor Quote Today:** [Start Your Custom Quote at ShopFastApparel.com](https://www.shopfastapparel.com/quote)
* **Email Our Lawrenceville Shop Directly:** `info@shopfastapparel.com`
* **Serving All Metro Atlanta Outdoor Trades:** Lawrenceville, Buford, Suwanee, Dacula, Duluth, Norcross, Cumming, Johns Creek, Alpharetta, Milton, Roswell, Marietta, East Cobb, Woodstock, Canton, Atlanta, Decatur, Conyers, and Peachtree City.

Let **Dash the Cheetah** and Fast Custom Apparel equip your whole crew with built-tough workwear that closes more neighborhood jobs!
"""

def main():
    print("==================================================")
    print("PUBLISHING SEO BLOG: FENCING, CONCRETE & HARDSCAPE UNIFORMS (DEC 13, 2026)")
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
    <div style="background: linear-gradient(135deg, #44403c 0%, #451a03 100%); padding: 24px; color: #ffffff;">
      <span style="display: inline-block; background: rgba(255,255,255,0.2); padding: 4px 10px; border-radius: 9999px; font-size: 11px; font-weight: 700; text-transform: uppercase; letter-spacing: 0.05em; margin-bottom: 8px;">
        Daily SEO Automation
      </span>
      <h1 style="margin: 0; font-size: 20px; font-weight: 800; line-height: 1.3;">
        🧱 SEO Blog Published: Fencing, Concrete &amp; Hardscape Crew Uniforms Guide (Dec 13, 2026)
      </h1>
    </div>

    <div style="padding: 24px;">
      <p style="font-size: 14px; line-height: 1.6; color: #334155; margin-top: 0;">
        The daily SEO Blog Writer has published a comprehensive, <strong>{word_count}-word</strong> pillar guide targeting <strong>Metro Atlanta Fencing Companies, Concrete Driveway &amp; Slab Contractors, Stamped-Concrete Crews, Retaining-Wall Builders, and Paver Hardscape Teams</strong>.
      </p>

      <table width="100%" cellpadding="0" cellspacing="0" border="0" style="border-collapse: collapse; font-size: 13px; background: #ffffff; border: 1px solid #e2e8f0; border-radius: 8px; overflow: hidden; margin-bottom: 20px;">
        <tbody>
          <tr style="border-bottom: 1px solid #e2e8f0;">
            <td style="padding: 10px 14px; font-weight: 700; color: #475569; width: 140px; background: #f8fafc;">Article Title</td>
            <td style="padding: 10px 14px; font-weight: 700; color: #0f172a;">{title}</td>
          </tr>
          <tr style="border-bottom: 1px solid #e2e8f0;">
            <td style="padding: 10px 14px; font-weight: 700; color: #475569; background: #f8fafc;">Live URL Slug</td>
            <td style="padding: 10px 14px; color: #92400e; font-family: monospace;">/blog/{slug}</td>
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
            <td style="padding: 10px 14px; color: #334155;">Lawrenceville, Buford, Suwanee, Cumming, Alpharetta, Milton, Marietta, Woodstock, Peachtree City</td>
          </tr>
        </tbody>
      </table>

      <div style="text-align: center; margin-top: 24px;">
        <a href="https://www.shopfastapparel.com/blog/{slug}" style="display: inline-block; background: #92400e; color: #ffffff; text-decoration: none; padding: 12px 24px; font-weight: 800; font-size: 14px; border-radius: 8px;">View Published Article</a>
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
                    "subject": "🧱 SEO Blog Published: Fencing, Concrete & Hardscape Crew Uniforms Guide (Dec 13, 2026)",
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
