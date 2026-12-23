import os
import re
import sys
import json
import time
import uuid
import argparse
import datetime
import subprocess
import requests
from dotenv import load_dotenv

PROJECT_ROOT = "/Users/tavarus/.gemini/antigravity/scratch/shopfastapparel"
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

load_dotenv(os.path.join(PROJECT_ROOT, ".env"))

SUPABASE_URL = os.environ.get("VITE_SUPABASE_URL")
SUPABASE_KEY = os.environ.get("SUPABASE_SERVICE_ROLE_KEY")
STRIPE_KEY = os.environ.get("STRIPE_SECRET_KEY")
RESEND_KEY = os.environ.get("RESEND_API_KEY")
ADMIN_EMAIL = "shopfastapparel@gmail.com"
FROM_EMAIL = "Tavarus from Fast Apparel <info@shopfastapparel.com>"
REPLY_TO = "info@shopfastapparel.com"

TEMPLATE_PATH = os.path.join(PROJECT_ROOT, "scripts", "email_template_happy_holidays_2026.html")
MANIFEST_PATH = os.path.join(PROJECT_ROOT, "scripts", "holiday_rollout_2026_manifest.json")
STATE_PATH = os.path.join(PROJECT_ROOT, "scripts", "holiday_rollout_2026_state.json")

EMAIL_RE = re.compile(r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$")
VALID_TLDS = {
    "com", "org", "net", "edu", "gov", "io", "co", "us", "biz", "info",
    "me", "tv", "ai", "app", "shop", "store", "agency", "studio", "church",
    "design", "llc", "ga"
}
BLOCKED_EMAILS = {
    "shopfastapparel@gmail.com",
    "info@shopfastapparel.com",
    "tavarus@shopfastapparel.com",
    "tavarusdesigns@gmail.com",
    "system@shopfastapparel.com",
    "test-img@shopfastapparel.com",
    "test-img3@shopfastapparel.com",
}


def clean_email(raw: str):
    if not raw or not isinstance(raw, str):
        return None
    e = raw.strip().lower()
    if not EMAIL_RE.match(e):
        return None
    if e in BLOCKED_EMAILS or "example.com" in e or "test.com" in e or e.startswith("test@"):
        return None
    if "shopfastapparel.com" in e or "tavarus" in e:
        return None
    local = e.split("@")[0]
    if local.count(".") >= 4:
        return None
    tld = e.split(".")[-1]
    if tld not in VALID_TLDS:
        return None
    return e


def extract_first_name(raw_name: str) -> str:
    if not raw_name or not isinstance(raw_name, str):
        return ""
    cleaned = raw_name.strip()
    if not cleaned or "@" in cleaned:
        return ""
    first = cleaned.split()[0].strip(",.!?;:\"'()[]{}")
    if len(first) < 2 or len(first) > 20 or not first[0].isalpha():
        return ""
    # Avoid generic business prefixes as first names
    if first.lower() in {"the", "admin", "info", "sales", "support", "contact", "team", "test", "hello"}:
        return ""
    return first.capitalize()


def fetch_supabase_all(table: str):
    headers = {"apikey": SUPABASE_KEY, "Authorization": f"Bearer {SUPABASE_KEY}"}
    rows = []
    offset = 0
    while True:
        h = dict(headers, Range=f"{offset}-{offset+999}")
        r = requests.get(f"{SUPABASE_URL}/rest/v1/{table}?select=*&order=created_at.desc", headers=h, timeout=15)
        batch = r.json() if r.ok else []
        if not isinstance(batch, list) or not batch:
            break
        rows.extend(batch)
        if len(batch) < 1000:
            break
        offset += 1000
    return rows


def build_option_a_manifest():
    """
    Builds Option A (all clean, deduplicated Warm Customers & VIP Subscribers):
    Priority order:
      1. Stripe Paying Customers + Shipped Orders
      2. Quote Request Customers (newest first)
      3. VIP Newsletter Subscribers
    Split cleanly into Batch 1 (50), Batch 2 (50), Batch 3 (remaining ~47).
    """
    contacts = {}

    def upsert(email, name, tier, source):
        em = clean_email(email)
        if not em:
            return
        first = extract_first_name(name)
        if em not in contacts:
            contacts[em] = {
                "email": em,
                "name": (name or "").strip(),
                "first_name": first,
                "priority_tier": tier,
                "sources": [source],
            }
        else:
            if tier < contacts[em]["priority_tier"]:
                contacts[em]["priority_tier"] = tier
            if not contacts[em]["first_name"] and first:
                contacts[em]["first_name"] = first
                contacts[em]["name"] = (name or "").strip()
            if source not in contacts[em]["sources"]:
                contacts[em]["sources"].append(source)

    # 1. Stripe Customers (Tier 1)
    if STRIPE_KEY:
        starting_after = None
        while True:
            params = {"limit": 100}
            if starting_after:
                params["starting_after"] = starting_after
            r = requests.get("https://api.stripe.com/v1/customers", auth=(STRIPE_KEY, ""), params=params, timeout=15)
            data = r.json() if r.ok else {}
            for c in data.get("data", []):
                upsert(c.get("email"), c.get("name"), 1, "stripe_customer")
            if not data.get("has_more"):
                break
            starting_after = data["data"][-1]["id"]

    # 2. Shipped Orders Tracking (Tier 1)
    shipped_path = os.path.join(PROJECT_ROOT, "scripts", "SHIPPED_ORDERS_TRACKING.json")
    if os.path.exists(shipped_path):
        with open(shipped_path, "r", encoding="utf-8") as f:
            shipped = json.load(f)
        items = shipped.values() if isinstance(shipped, dict) else shipped
        for o in items:
            if isinstance(o, dict):
                upsert(o.get("customer_email") or o.get("email"), o.get("customer_name") or o.get("name"), 1, "shipped_order")

    # 3. Quote Requests (Tier 2 — newest first)
    quotes = fetch_supabase_all("quote_requests")
    for q in quotes:
        upsert(
            q.get("email") or q.get("customer_email"),
            q.get("name") or q.get("full_name") or q.get("customer_name"),
            2,
            "quote_request",
        )

    # 4. VIP Newsletter Subscribers (Tier 3)
    subs = fetch_supabase_all("newsletter_subscribers")
    for s in subs:
        upsert(s.get("email"), s.get("name"), 3, "newsletter_subscriber")

    # Sort deterministically by priority_tier then insertion order
    ordered = sorted(contacts.values(), key=lambda x: x["priority_tier"])

    batch_1 = ordered[0:50]
    batch_2 = ordered[50:100]
    batch_3 = ordered[100:]

    manifest = {
        "campaign": "Happy Holidays 2026 — Option A (All Warm Customers & VIP Subscribers)",
        "generated_at": datetime.datetime.now().isoformat(),
        "total_recipients": len(ordered),
        "batches": {
            "1": batch_1,
            "2": batch_2,
            "3": batch_3,
        },
        "counts": {
            "batch_1": len(batch_1),
            "batch_2": len(batch_2),
            "batch_3": len(batch_3),
        },
    }

    with open(MANIFEST_PATH, "w", encoding="utf-8") as f:
        json.dump(manifest, f, indent=2)

    print(f"✅ Built Option A manifest: {len(ordered)} total clean recipients")
    print(f"   • Batch 1: {len(batch_1)} (Stripe/Shipped + newest Quote Customers)")
    print(f"   • Batch 2: {len(batch_2)} (Quote Request Customers)")
    print(f"   • Batch 3: {len(batch_3)} (Remaining Quote Customers + VIP Subscribers)")
    print(f"   • Saved to: {MANIFEST_PATH}")
    return manifest


def render_holiday_email(first_name: str = ""):
    with open(TEMPLATE_PATH, "r", encoding="utf-8") as f:
        html_tpl = f.read()

    greeting = f"Hi {first_name}," if first_name else "Hi there,"
    html_body = html_tpl.replace("{{GREETING_LINE}}", greeting)

    text_body = f"""{greeting}

As 2026 wraps up, I wanted to personally reach out and say a heartfelt thank you for trusting Fast Custom Apparel with your custom shirts, team gear, and projects this year. Being part of your events, businesses, and milestones means the world to our local Lawrenceville shop.

From our entire family — and Dash the Cheetah — we wish you, your loved ones, and your team a joyful, restful Holiday Season and a prosperous 2027!

HOLIDAY SEASON PRODUCTION SCHEDULE:
- Reduced Holiday Production: We are operating on reduced production in observance of the holidays.
- Quotes Remain Open 24/7: We are still accepting all quote requests for future orders right through the holidays — send your ideas anytime to lock in pricing, free digital mockups, and your priority spot in line.
- Order Completion Pause: No orders will be completed until after the New Year Holiday.
- Full Production Returns: Normal full-speed Commercial Ultra HD DTF production returns Monday, January 4, 2027.

Planning January or 2027 custom apparel? Submit your quote anytime with zero hidden setup fees:
https://www.shopfastapparel.com/quote

Warmly,
Tavarus Johnson
Owner, Fast Custom Apparel (Lawrenceville, GA)
ShopFastApparel.com | info@shopfastapparel.com | 678-491-2655

(Reply "unsubscribe" anytime if you'd prefer not to receive seasonal updates from us.)
"""
    return html_body, text_body


RESEND_SESSION = requests.Session()
RESEND_SESSION.headers.update({
    "Authorization": f"Bearer {RESEND_KEY}",
    "Content-Type": "application/json",
})


def send_single_email(to_email: str, subject: str, html_body: str, text_body: str, entity_ref: str):
    payload = {
        "from": FROM_EMAIL,
        "to": [to_email],
        "reply_to": REPLY_TO,
        "subject": subject,
        "html": html_body,
        "text": text_body,
        "headers": {
            "X-Entity-Ref-ID": entity_ref,
        },
    }
    # Use curl with IPv6/Happy-Eyeballs fast fallback so stalled Cloudflare IPv4 routes never hang
    try:
        proc = subprocess.run(
            [
                "curl",
                "-6",
                "-sS",
                "--max-time", "15",
                "-w", "\n%{http_code}",
                "-X", "POST",
                "https://api.resend.com/emails",
                "-H", f"Authorization: Bearer {RESEND_KEY}",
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
            parsed = json.loads(body_str) if body_str.startswith("{") else {"raw": body_str}
            return code, parsed
    except Exception:
        pass

    # Fallback to persistent requests.Session()
    resp = RESEND_SESSION.post(
        "https://api.resend.com/emails",
        json=payload,
        timeout=15,
    )
    return resp.status_code, resp.json() if resp.content else {}


def dispatch_admin_preview():
    html_body, text_body = render_holiday_email(first_name="Tavarus")
    subject = "[ADMIN PREVIEW] Happy Holidays from Tavarus & Dash at Fast Apparel"
    entity_ref = f"holiday-2026-preview-{uuid.uuid4().hex[:10]}"
    status, data = send_single_email(ADMIN_EMAIL, subject, html_body, text_body, entity_ref)
    print(f"📬 Admin Draft Preview dispatched strictly to {ADMIN_EMAIL}!")
    print(f"   Status: {status} | Response: {data}")
    return status, data


def load_state():
    if os.path.exists(STATE_PATH):
        with open(STATE_PATH, "r", encoding="utf-8") as f:
            return json.load(f)
    return {"sent_emails": {}, "batch_runs": []}


def save_state(state):
    with open(STATE_PATH, "w", encoding="utf-8") as f:
        json.dump(state, f, indent=2)


def dispatch_batch(batch_num: str):
    if not os.path.exists(MANIFEST_PATH):
        raise FileNotFoundError("Manifest not found. Run --build-manifest first.")
    with open(MANIFEST_PATH, "r", encoding="utf-8") as f:
        manifest = json.load(f)

    recipients = manifest["batches"].get(str(batch_num), [])
    if not recipients:
        print(f"No recipients found in Batch {batch_num}.")
        return

    state = load_state()
    already_sent = state.get("sent_emails", {})

    print("==================================================")
    print(f"HAPPY HOLIDAYS 2026 ROLLOUT — BATCH {batch_num} ({len(recipients)} recipients)")
    print("==================================================")

    sent_now = []
    skipped = []
    failed = []
    subject = "Happy Holidays from Tavarus & Dash at Fast Apparel"

    for idx, rec in enumerate(recipients, 1):
        em = rec["email"]
        first = rec.get("first_name", "")
        if em in already_sent:
            print(f"[{idx}/{len(recipients)}] ⏭️ Already sent previously: {em} (skipping)")
            skipped.append(em)
            continue

        html_body, text_body = render_holiday_email(first_name=first)
        entity_ref = f"holiday-2026-b{batch_num}-{uuid.uuid4().hex[:10]}"
        try:
            status, data = send_single_email(em, subject, html_body, text_body, entity_ref)
            if status in (200, 201):
                rid = data.get("id", "N/A")
                print(f"[{idx}/{len(recipients)}] ✅ Sent to {em} ({first or 'Friend'}) | Resend ID: {rid}")
                already_sent[em] = {
                    "batch": str(batch_num),
                    "sent_at": datetime.datetime.now().isoformat(),
                    "resend_id": rid,
                }
                sent_now.append({"email": em, "first_name": first, "resend_id": rid})
                save_state(state)
            else:
                print(f"[{idx}/{len(recipients)}] ❌ Failed {em}: HTTP {status} {data}")
                failed.append({"email": em, "status": status, "error": data})
        except Exception as e:
            print(f"[{idx}/{len(recipients)}] ❌ Exception {em}: {e}")
            failed.append({"email": em, "error": str(e)})
        time.sleep(1.2)

    state["sent_emails"] = already_sent
    state["batch_runs"].append({
        "batch": str(batch_num),
        "timestamp": datetime.datetime.now().isoformat(),
        "sent_count": len(sent_now),
        "skipped_count": len(skipped),
        "failed_count": len(failed),
    })
    save_state(state)

    # Send 1 consolidated Batch Summary Report to Admin (saves 49 Resend BCC credits!)
    summary_html = f"""
    <div style="font-family:-apple-system,Segoe UI,Roboto,sans-serif; max-width:600px; margin:0 auto; padding:24px; border:1px solid #e2e8f0; border-radius:12px;">
      <h2 style="margin-top:0; color:#064e3b;">&#10052; Happy Holidays 2026 — Batch {batch_num} Dispatch Report</h2>
      <p style="font-size:14px; color:#334155;">
        <strong>Batch {batch_num}</strong> completed cleanly:
      </p>
      <ul style="font-size:14px; color:#1e293b; line-height:1.7;">
        <li><strong>Sent in Batch {batch_num}:</strong> {len(sent_now)}</li>
        <li><strong>Skipped (already sent):</strong> {len(skipped)}</li>
        <li><strong>Failed:</strong> {len(failed)}</li>
        <li><strong>Total Sent Across Rollout So Far:</strong> {len(already_sent)} / {manifest['total_recipients']}</li>
      </ul>
    </div>
    """
    send_single_email(
        ADMIN_EMAIL,
        f"Holiday Rollout Batch {batch_num} Complete — {len(sent_now)} Sent ({len(already_sent)}/{manifest['total_recipients']} Total)",
        summary_html,
        f"Happy Holidays 2026 Batch {batch_num} Complete: {len(sent_now)} sent, {len(skipped)} skipped, {len(failed)} failed. Total sent so far: {len(already_sent)}/{manifest['total_recipients']}.",
        f"holiday-2026-report-b{batch_num}-{uuid.uuid4().hex[:8]}",
    )

    print("==================================================")
    print(f"🏁 BATCH {batch_num} COMPLETE: {len(sent_now)} sent | {len(skipped)} skipped | {len(failed)} failed")
    print("==================================================")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--build-manifest", action="store_true")
    parser.add_argument("--preview", action="store_true")
    parser.add_argument("--batch", type=str, choices=["1", "2", "3"])
    args = parser.parse_args()

    if args.build_manifest:
        build_option_a_manifest()
    if args.preview:
        dispatch_admin_preview()
    if args.batch:
        dispatch_batch(args.batch)


if __name__ == "__main__":
    main()
