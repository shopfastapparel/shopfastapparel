import os
import re
import json
import base64
import subprocess
import shutil
import urllib.request
import datetime
from dotenv import load_dotenv

load_dotenv("/Users/tavarus/.gemini/antigravity/scratch/shopfastapparel/.env")
load_dotenv()

SCRATCH_DIR = "/Users/tavarus/.gemini/antigravity/scratch/shopfastapparel"
ASSETS_DIR = os.path.join(SCRATCH_DIR, "public/images/mascot")
LOGO_PATH = os.path.join(SCRATCH_DIR, "src/assets/logo.png")
CHROME_PATH = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

RESEND_API_KEY = os.environ.get("RESEND_API_KEY")
ADMIN_EMAIL = os.environ.get("RESEND_TO_EMAIL", "shopfastapparel@gmail.com")
FROM_EMAIL = os.environ.get("RESEND_FROM_EMAIL", "Tavarus from Fast Apparel <info@shopfastapparel.com>")

DASH_URLS = {
    "avatar": "https://dwtvfrpqizanpnvgkpux.supabase.co/storage/v1/object/public/quote_artwork/mascot/dash_avatar_circle.png",
    "holding_shirt": "https://dwtvfrpqizanpnvgkpux.supabase.co/storage/v1/object/public/quote_artwork/mascot/dash_holding_shirt.png",
    "thumbs_up": "https://dwtvfrpqizanpnvgkpux.supabase.co/storage/v1/object/public/quote_artwork/mascot/dash_thumbs_up.png",
    "badge": "https://dwtvfrpqizanpnvgkpux.supabase.co/storage/v1/object/public/quote_artwork/mascot/dash_sticker_badge.png"
}

def get_base64_data_uri(filepath, mime_type="image/png"):
    if not os.path.exists(filepath):
        return ""
    with open(filepath, "rb") as f:
        encoded = base64.b64encode(f.read()).decode("utf-8")
    return f"data:{mime_type};base64,{encoded}"

def build_packing_slip_html(order_data):
    """
    Builds the official 1-page Fast Custom Apparel packing slip HTML.
    Engineered to strictly fit on 1 standard US Letter page in portrait.
    """
    logo_uri = get_base64_data_uri(LOGO_PATH, "image/png")
    dash_avatar_uri = get_base64_data_uri(os.path.join(ASSETS_DIR, "dash_avatar_circle.png"), "image/png")
    dash_badge_uri = get_base64_data_uri(os.path.join(ASSETS_DIR, "dash_sticker_badge.png"), "image/png")

    customer_name = order_data.get("customer_name", "Valued Customer")
    company = order_data.get("company", "")
    customer_email = order_data.get("customer_email", "")
    customer_phone = order_data.get("customer_phone", "")
    shipping_address = order_data.get("shipping_address", "")
    invoice_number = order_data.get("invoice_number", "INV-0001")
    slip_number = order_data.get("slip_number", f"PK-{invoice_number.split()[0]}")
    order_date = order_data.get("order_date", datetime.datetime.now().strftime("%B %d, %Y"))
    packing_date = order_data.get("packing_date", datetime.datetime.now().strftime("%B %d, %Y"))
    payment_status = order_data.get("payment_status", "Paid in Full via Stripe")
    amount_paid = order_data.get("amount_paid", "")
    carrier_service = order_data.get("carrier_service", "Tracked Carrier Ground Delivery")
    special_note = order_data.get("special_note", "")

    garment_styles = order_data.get("garment_styles", "Commercial Custom Apparel")
    fabric_attributes = order_data.get("fabric_attributes", "Premium Ringspun Cotton / Performance Blend")
    print_technology = order_data.get("print_technology", "Commercial Ultra HD DTF (1440 DPI)")
    placements = order_data.get("placements", "Custom Front & Back Placements")

    def resolve_proof_uri(proof_obj):
        if not proof_obj or not isinstance(proof_obj, dict):
            return ""
        uri = proof_obj.get("uri") or proof_obj.get("image_src") or proof_obj.get("image_url") or proof_obj.get("path") or proof_obj.get("url") or ""
        if uri and os.path.exists(uri):
            ext = os.path.splitext(uri)[1].lower()
            mime = "image/jpeg" if ext in [".jpg", ".jpeg"] else "image/png"
            return get_base64_data_uri(uri, mime)
        return uri

    proof_1 = dict(order_data.get("proof_1", {}))
    proof_2 = dict(order_data.get("proof_2", {}))
    proof_1["uri"] = resolve_proof_uri(proof_1)
    proof_2["uri"] = resolve_proof_uri(proof_2)
    if "label" in proof_1 and "header" not in proof_1:
        proof_1["header"] = proof_1["label"]
    if "label" in proof_2 and "header" not in proof_2:
        proof_2["header"] = proof_2["label"]

    manifest_lines = order_data.get("manifest_lines", [])
    total_ordered = order_data.get("total_ordered", sum(item.get("ordered", 1) for item in manifest_lines))
    total_packed = order_data.get("total_packed", total_ordered)

    closing_footer_note = order_data.get("closing_footer_note", f"Thank you for your business, {customer_name}! We appreciate partnering with you!")

    manifest_rows_html = ""
    for idx, item in enumerate(manifest_lines, 1):
        line_no = item.get("line", idx)
        desc = item.get("description", "")
        sub = item.get("subtitle", "")
        color = item.get("color", "")
        size = item.get("size", "")
        ordered = item.get("ordered", 1)
        packed = item.get("packed", ordered)
        custom_badge = item.get("custom_badge", "")
        
        custom_badge_html = f'<br><span style="display:inline-block; background:#ede9fe; color:#6d28d9; font-weight:800; font-size:8.5px; padding:1px 5px; border-radius:3px; margin-top:2px;">{custom_badge}</span>' if custom_badge else ""
        sub_html = f'<br><span style="font-size: 8.5px; color: #64748b;">{sub}</span>' if sub else ""

        manifest_rows_html += f"""
        <tr>
          <td style="text-align: center; font-weight: 700;">{line_no}</td>
          <td><strong>{desc}</strong>{custom_badge_html}{sub_html}</td>
          <td style="text-align: center;">{color}</td>
          <td style="text-align: center;"><span class="size-badge">{size}</span></td>
          <td style="text-align: center; font-weight: 700;">{ordered}</td>
          <td style="text-align: center; font-weight: 700; color: #059669;">{packed}</td>
          <td style="text-align: center;"><span class="check-box">✓</span></td>
        </tr>
        """

    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>Packing List — {customer_name} ({invoice_number}) | Fast Custom Apparel</title>
  <style>
    @page {{
      size: letter portrait;
      margin: 0.24in 0.34in;
    }}
    * {{
      box-sizing: border-box;
      -webkit-print-color-adjust: exact !important;
      print-color-adjust: exact !important;
    }}
    html, body {{
      margin: 0;
      padding: 0;
      background: #f1f5f9;
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
      color: #0f172a;
      font-size: 10px;
      line-height: 1.3;
    }}
    .packing-slip-wrapper {{
      width: 100%;
      max-width: 8.0in;
      margin: 8px auto;
      background: #ffffff;
      border: 1px solid #cbd5e1;
      border-radius: 8px;
      padding: 13px 17px;
      box-shadow: 0 4px 14px rgba(0,0,0,0.06);
    }}
    .header {{
      display: flex;
      justify-content: space-between;
      align-items: center;
      border-bottom: 2px solid #0f172a;
      padding-bottom: 8px;
      margin-bottom: 9px;
    }}
    .header-left {{
      display: flex;
      align-items: center;
      gap: 11px;
    }}
    .company-logo {{
      height: 40px;
      width: auto;
      display: block;
    }}
    .company-details {{
      font-size: 9.5px;
      color: #475569;
      line-height: 1.25;
    }}
    .company-details strong {{
      color: #0f172a;
      font-size: 12px;
      display: block;
      margin-bottom: 1px;
    }}
    .header-right {{
      text-align: right;
    }}
    .doc-badge {{
      display: inline-block;
      background: #0f172a;
      color: #ffffff;
      font-size: 13px;
      font-weight: 800;
      padding: 3px 11px;
      border-radius: 4px;
      letter-spacing: 0.8px;
      text-transform: uppercase;
      margin-bottom: 2px;
    }}
    .doc-meta {{
      font-size: 9px;
      color: #334155;
      line-height: 1.25;
    }}
    .doc-meta strong {{
      color: #0f172a;
    }}
    .grid-info {{
      display: grid;
      grid-template-columns: 1fr 1.05fr 1.25fr;
      gap: 8px;
      margin-bottom: 9px;
    }}
    .info-card {{
      background: #f8fafc;
      border: 1px solid #e2e8f0;
      border-radius: 5px;
      padding: 6px 9px;
    }}
    .info-card h4 {{
      margin: 0 0 2px 0;
      font-size: 9px;
      text-transform: uppercase;
      letter-spacing: 0.5px;
      color: #64748b;
      font-weight: 800;
      border-bottom: 1px solid #e2e8f0;
      padding-bottom: 2px;
      display: flex;
      align-items: center;
      justify-content: space-between;
    }}
    .info-card p {{
      margin: 0;
      font-size: 9.5px;
      color: #1e293b;
      line-height: 1.25;
    }}
    .badge-paid {{
      background: #ecfdf5;
      color: #059669;
      font-weight: 800;
      font-size: 8.5px;
      padding: 1px 5px;
      border-radius: 3px;
      border: 1px solid #a7f3d0;
    }}
    .specs-bar {{
      background: #0f172a;
      color: #ffffff;
      border-radius: 5px;
      padding: 6px 11px;
      margin-bottom: 9px;
      display: flex;
      justify-content: space-between;
      align-items: center;
    }}
    .spec-item {{
      font-size: 9px;
      line-height: 1.2;
    }}
    .spec-item .label {{
      color: #94a3b8;
      font-size: 7.5px;
      text-transform: uppercase;
      letter-spacing: 0.5px;
      display: block;
      font-weight: 700;
    }}
    .spec-item .val {{
      color: #ffffff;
      font-weight: 700;
      font-size: 9.5px;
    }}
    .visuals-section {{
      display: grid;
      grid-template-columns: 1.15fr 0.85fr;
      gap: 8px;
      margin-bottom: 9px;
    }}
    .proof-card {{
      background: #ffffff;
      border: 1px solid #cbd5e1;
      border-radius: 5px;
      overflow: hidden;
      text-align: center;
    }}
    .proof-header {{
      background: #f1f5f9;
      padding: 3px 6px;
      font-size: 9px;
      font-weight: 700;
      color: #334155;
      border-bottom: 1px solid #cbd5e1;
      display: flex;
      justify-content: space-between;
      align-items: center;
    }}
    .proof-header span.tag {{
      background: #dbeafe;
      color: #1d4ed8;
      font-size: 7.5px;
      font-weight: 800;
      padding: 1px 4px;
      border-radius: 3px;
    }}
    .proof-img {{
      width: 100%;
      height: 110px;
      object-fit: contain;
      background: #ffffff;
      display: block;
      padding: 3px;
    }}
    .proof-caption {{
      font-size: 8px;
      color: #64748b;
      padding: 2px 4px;
      background: #f8fafc;
      border-top: 1px solid #f1f5f9;
    }}
    .table-container {{
      margin-bottom: 9px;
    }}
    .manifest-table {{
      width: 100%;
      border-collapse: collapse;
      font-size: 9.5px;
      border: 1px solid #cbd5e1;
      border-radius: 5px;
      overflow: hidden;
    }}
    .manifest-table th {{
      background: #0f172a;
      color: #ffffff;
      font-weight: 700;
      text-align: left;
      padding: 4px 7px;
      font-size: 8.5px;
      text-transform: uppercase;
      letter-spacing: 0.4px;
    }}
    .manifest-table td {{
      padding: 4px 7px;
      border-bottom: 1px solid #e2e8f0;
      color: #1e293b;
    }}
    .manifest-table tr:nth-child(even) {{
      background: #f8fafc;
    }}
    .manifest-table tr.total-row td {{
      background: #f1f5f9;
      font-weight: 800;
      border-top: 1.5px solid #0f172a;
      border-bottom: none;
      color: #0f172a;
      font-size: 9.5px;
    }}
    .size-badge {{
      display: inline-block;
      background: #0f172a;
      color: #ffffff;
      font-weight: 800;
      font-size: 9px;
      padding: 1px 5px;
      border-radius: 3px;
      min-width: 20px;
      text-align: center;
    }}
    .check-box {{
      display: inline-flex;
      align-items: center;
      justify-content: center;
      width: 14px;
      height: 14px;
      border: 1.2px solid #059669;
      border-radius: 3px;
      background: #ecfdf5;
      color: #059669;
      font-weight: 900;
      font-size: 9.5px;
    }}
    .status-pill {{
      display: inline-block;
      background: #ecfdf5;
      color: #065f46;
      border: 1px solid #a7f3d0;
      padding: 1px 5px;
      border-radius: 8px;
      font-size: 8.5px;
      font-weight: 700;
    }}
    .bottom-section {{
      display: grid;
      grid-template-columns: 1.4fr 0.95fr;
      gap: 8px;
      align-items: center;
      background: #fdfdfd;
      border: 1.5px dashed #cbd5e1;
      border-radius: 5px;
      padding: 6px 10px;
      margin-bottom: 6px;
    }}
    .qa-box {{
      display: flex;
      align-items: center;
      gap: 10px;
    }}
    .mascot-seal {{
      height: 54px;
      width: auto;
      flex-shrink: 0;
      filter: drop-shadow(0 2px 4px rgba(0,0,0,0.12));
    }}
    .qa-details h4 {{
      margin: 0 0 2px 0;
      font-size: 10px;
      font-weight: 800;
      color: #0f172a;
    }}
    .qa-checklist {{
      margin: 0;
      padding: 0;
      list-style: none;
      font-size: 8.5px;
      color: #334155;
      line-height: 1.32;
    }}
    .qa-checklist li {{
      display: flex;
      align-items: center;
      gap: 3px;
    }}
    .qa-checklist li span.chk {{
      color: #059669;
      font-weight: 900;
    }}
    .signoff-card {{
      border-left: 1.5px solid #e2e8f0;
      padding-left: 9px;
      font-size: 8.5px;
      color: #475569;
      line-height: 1.25;
    }}
    .signoff-line {{
      margin-top: 3px;
      border-bottom: 1px solid #94a3b8;
      width: 105px;
      display: inline-block;
    }}
    .care-instructions {{
      background: #f1f5f9;
      border: 1px solid #e2e8f0;
      border-radius: 4px;
      padding: 4px 8px;
      font-size: 8.5px;
      color: #475569;
      display: flex;
      align-items: center;
      justify-content: space-between;
    }}
    .care-title {{
      font-weight: 800;
      color: #0f172a;
      font-size: 8.5px;
      display: flex;
      align-items: center;
      gap: 4px;
    }}
    .care-items {{
      display: flex;
      gap: 9px;
    }}
    .care-item {{
      display: flex;
      align-items: center;
      gap: 3px;
    }}
    .slip-footer {{
      margin-top: 5px;
      font-size: 8px;
      color: #64748b;
      border-top: 1px solid #e2e8f0;
      padding-top: 4px;
      display: flex;
      justify-content: space-between;
      align-items: center;
    }}
    .slip-footer strong {{
      color: #0f172a;
    }}
    .footer-dash {{
      display: flex;
      align-items: center;
      gap: 5px;
    }}
    .dash-mini-avatar {{
      height: 15px;
      width: 15px;
      border-radius: 50%;
    }}
    @media print {{
      body {{
        background: #ffffff !important;
        padding: 0 !important;
      }}
      .packing-slip-wrapper {{
        border: none !important;
        box-shadow: none !important;
        padding: 0 !important;
        margin: 0 !important;
        max-width: 100% !important;
      }}
    }}
  </style>
</head>
<body>

<div class="packing-slip-wrapper">
  <!-- 1. HEADER -->
  <div class="header">
    <div class="header-left">
      <img src="{logo_uri}" alt="Fast Custom Apparel" class="company-logo">
      <div class="company-details">
        <strong>FAST CUSTOM APPAREL OF GA</strong>
        <span>Commercial Ultra HD DTF Printing &amp; Custom Merch</span><br>
        <span>Metro Atlanta, GA • Direct: (678) 491-2655</span><br>
        <span>info@shopfastapparel.com • www.shopfastapparel.com</span>
      </div>
    </div>
    <div class="header-right">
      <div class="doc-badge">PACKING LIST</div>
      <div class="doc-meta">
        <strong>Packing Slip #:</strong> {slip_number}<br>
        <strong>Invoice #:</strong> {invoice_number}<br>
        <strong>Order Date:</strong> {order_date}<br>
        <strong>Packing Date:</strong> {packing_date}
      </div>
    </div>
  </div>

  <!-- 2. RECIPIENT & METADATA GRID -->
  <div class="grid-info">
    <div class="info-card">
      <h4>CUSTOMER / BILL TO</h4>
      <p>
        <strong>{customer_name}</strong><br>
        {f'{company}<br>' if company else ''}
        {f'{customer_email}<br>' if customer_email else ''}
        {customer_phone}
      </p>
    </div>
    <div class="info-card">
      <h4>SHIP TO DESTINATION</h4>
      <p>
        <strong>{customer_name}</strong><br>
        {f'{company}<br>' if company else ''}
        {shipping_address}
      </p>
    </div>
    <div class="info-card">
      <h4>ORDER STATUS &amp; DISPATCH <span class="badge-paid">PAID IN FULL</span></h4>
      <p>
        <strong>Payment Status:</strong> {payment_status} {f'({amount_paid})' if amount_paid else ''}<br>
        <strong>Carrier / Service:</strong> {carrier_service}<br>
        {f'<strong>Note / Special:</strong> {special_note}<br>' if special_note else ''}
      </p>
    </div>
  </div>

  <!-- 3. GARMENT & PRINT SPECS -->
  <div class="specs-bar">
    <div class="spec-item">
      <span class="label">Garment Style</span>
      <span class="val">{garment_styles}</span>
    </div>
    <div class="spec-item">
      <span class="label">Fabric Attributes</span>
      <span class="val">{fabric_attributes}</span>
    </div>
    <div class="spec-item">
      <span class="label">Print Technology</span>
      <span class="val">{print_technology}</span>
    </div>
    <div class="spec-item">
      <span class="label">Placements</span>
      <span class="val">{placements}</span>
    </div>
  </div>

  <!-- 4. VISUAL MOCKUP CARDS -->
  <div class="visuals-section">
    <div class="proof-card">
      <div class="proof-header">
        <span>👕 {proof_1.get('header', 'Approved Production Mockup')}</span>
        <span class="tag">{proof_1.get('tag', 'Master Proof')}</span>
      </div>
      <img src="{proof_1.get('uri', '')}" alt="Production Proof 1" class="proof-img">
      <div class="proof-caption">{proof_1.get('caption', 'Master Production Proof Sheet')}</div>
    </div>
    <div class="proof-card">
      <div class="proof-header">
        <span>🎨 {proof_2.get('header', 'Color & Garment Construction Proof')}</span>
        <span class="tag">{proof_2.get('tag', 'Commercial DTF')}</span>
      </div>
      <img src="{proof_2.get('uri', '')}" alt="Production Proof 2" class="proof-img">
      <div class="proof-caption">{proof_2.get('caption', 'High-Definition Ultra HD DTF Detail')}</div>
    </div>
  </div>

  <!-- 5. MANIFEST TABLE -->
  <div class="table-container">
    <table class="manifest-table">
      <thead>
        <tr>
          <th style="width: 5%; text-align: center;">Line</th>
          <th style="width: 44%;">Item Description &amp; Specifications</th>
          <th style="width: 15%; text-align: center;">Color</th>
          <th style="width: 11%; text-align: center;">Size</th>
          <th style="width: 8%; text-align: center;">Ordered</th>
          <th style="width: 8%; text-align: center;">Packed</th>
          <th style="width: 9%; text-align: center;">Inspected</th>
        </tr>
      </thead>
      <tbody>
        {manifest_rows_html}
        <tr class="total-row">
          <td colspan="4" style="text-align: right; padding-right: 12px;">TOTAL FULFILLMENT SUMMARY:</td>
          <td style="text-align: center;">{total_ordered}</td>
          <td style="text-align: center; color: #059669;">{total_packed}</td>
          <td style="text-align: center;"><span class="status-pill">100% Complete</span></td>
        </tr>
      </tbody>
    </table>
  </div>

  <!-- 6. QUALITY ASSURANCE & DASH CERTIFICATION -->
  <div class="bottom-section">
    <div class="qa-box">
      <img src="{dash_badge_uri}" alt="Dash 100% Quality Inspection Badge" class="mascot-seal">
      <div class="qa-details">
        <h4>⚡ DASH QUALITY INSPECTION &amp; PACKING SEAL</h4>
        <ul class="qa-checklist">
          <li><span class="chk">✓</span> <strong>DTF Adhesion &amp; Stretch Tested:</strong> 100% elastomeric bond cured at 305°F.</li>
          <li><span class="chk">✓</span> <strong>Piece Count &amp; Sizing Verified:</strong> Complete {total_ordered}-unit manifest verified against invoice.</li>
          <li><span class="chk">✓</span> <strong>Commercial Print Clarity:</strong> Crisp lettering &amp; high-density vibrant color laydown.</li>
          <li><span class="chk">✓</span> <strong>Carefully Packaged:</strong> Individually inspected, folded, and bundled ready for boxing.</li>
        </ul>
      </div>
    </div>
    <div class="signoff-card">
      <div><strong>Inspected &amp; Packed By:</strong> Fast Apparel QA Team</div>
      <div style="margin-top: 1px;"><strong>Lead Inspector:</strong> Tavarus Johnson</div>
      <div style="margin-top: 3px;">
        <strong>Signature:</strong> <span class="signoff-line"></span>
      </div>
      <div style="margin-top: 2px;"><strong>Verification Date:</strong> {packing_date}</div>
    </div>
  </div>

  <!-- 7. GARMENT CARE -->
  <div class="care-instructions">
    <div class="care-title">
      <span>🧺</span> GARMENT CARE GUIDE (Commercial DTF Print)
    </div>
    <div class="care-items">
      <div class="care-item"><span>❄️</span> Machine wash cold, inside out</div>
      <div class="care-item"><span>🚫</span> No bleach or fabric softeners</div>
      <div class="care-item"><span>💨</span> Tumble dry low or hang dry</div>
      <div class="care-item"><span>⚡</span> Do not iron directly on decoration</div>
    </div>
  </div>

  <!-- 8. FOOTER -->
  <div class="slip-footer">
    <div class="footer-dash">
      <img src="{dash_avatar_uri}" alt="Dash Mascot" class="dash-mini-avatar">
      <span>{closing_footer_note}</span>
    </div>
    <div>
      <strong>Fast Custom Apparel</strong> • (678) 491-2655 • info@shopfastapparel.com
    </div>
  </div>
</div>

</body>
</html>
"""
    return html

def render_packing_slip_pdf(html_path, pdf_path, png_path=None):
    """Renders HTML packing slip to 1-page PDF (and optional PNG) via headless Chrome."""
    pdf_cmd = [
        CHROME_PATH,
        "--headless=new",
        "--disable-gpu",
        "--no-sandbox",
        f"--print-to-pdf={pdf_path}",
        html_path
    ]
    subprocess.run(pdf_cmd, capture_output=True, text=True, check=True)

    # Verify single page
    with open(pdf_path, 'rb') as f:
        pdf_bytes = f.read()
    pages = re.findall(rb'/Type\s*/Page\b', pdf_bytes)
    page_count = len(pages)

    if png_path:
        png_cmd = [
            CHROME_PATH,
            "--headless=new",
            "--disable-gpu",
            "--no-sandbox",
            "--window-size=850,1100",
            f"--screenshot={png_path}",
            html_path
        ]
        subprocess.run(png_cmd, capture_output=True, text=True, check=True)

    return page_count

def send_packing_slip_to_owner(order_data, pdf_path):
    """Dispatches the packing slip PDF directly to shopfastapparel@gmail.com with Dash template."""
    if not os.path.exists(pdf_path):
        raise FileNotFoundError(f"PDF not found at {pdf_path}")
    
    with open(pdf_path, "rb") as f:
        pdf_base64 = base64.b64encode(f.read()).decode("utf-8")

    customer_name = order_data.get("customer_name", "Customer")
    company = order_data.get("company", "")
    invoice_number = order_data.get("invoice_number", "")
    total_qty = order_data.get("total_ordered", "")
    mockup_url = order_data.get("mockup_url", "")
    pdf_filename = f"Packing_List_{invoice_number.split()[0]}_{customer_name.replace(' ', '_')}.pdf"

    html_body = f"""<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Packing List: {customer_name} ({invoice_number})</title>
<style>
  body {{ font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif; background-color: #0B0F19; margin: 0; padding: 24px 12px; color: #1E293B; }}
  .wrapper {{ max-width: 640px; margin: 0 auto; background-color: #FFFFFF; border-radius: 16px; overflow: hidden; box-shadow: 0 10px 30px rgba(0,0,0,0.3); border: 1px solid #1E293B; }}
  .header {{ background-color: #0F172A; padding: 22px 26px; border-bottom: 3px solid #FF007F; }}
  .content {{ padding: 30px 26px; }}
  strong {{ color: #0F172A; font-weight: 700; }}
</style>
</head>
<body>
  <div class="wrapper">
    <!-- HEADER -->
    <table width="100%" cellpadding="0" cellspacing="0" border="0" class="header">
      <tr>
        <td align="left" valign="middle">
          <a href="https://www.shopfastapparel.com" target="_blank" style="text-decoration: none;">
            <img src="https://www.shopfastapparel.com/images/signature/fast-logo-animated.gif" alt="Fast Custom Apparel" height="34" style="height: 34px; max-width: 170px; display: block; border: 0;">
          </a>
        </td>
        <td align="right" valign="middle">
          <table cellpadding="0" cellspacing="0" border="0">
            <tr>
              <td align="right" style="padding-right: 10px;">
                <span style="font-size: 11px; font-weight: 800; color: #00E5FF; text-transform: uppercase; letter-spacing: 1px; display: block;">Production &amp; Fulfillment</span>
                <span style="font-size: 13px; font-weight: 700; color: #FFFFFF;">Packing Slip Ready</span>
              </td>
              <td>
                <img src="{DASH_URLS['avatar']}" alt="Dash" width="36" height="36" style="border-radius: 50%; display: block; border: 2px solid #00E5FF;">
              </td>
            </tr>
          </table>
        </td>
      </tr>
    </table>

    <div class="content">
      <!-- HERO BADGE -->
      <table width="100%" cellpadding="0" cellspacing="0" border="0" style="background: linear-gradient(135deg, #0F172A 0%, #1E293B 100%); border-radius: 12px; margin-bottom: 24px; border: 1px solid #334155;">
        <tr>
          <td style="padding: 20px 22px;">
            <table width="100%" cellpadding="0" cellspacing="0" border="0">
              <tr>
                <td valign="middle" align="left">
                  <span style="background: rgba(0,229,255,0.15); color: #00E5FF; font-size: 10.5px; font-weight: 800; padding: 4px 10px; border-radius: 20px; text-transform: uppercase; letter-spacing: 0.8px; display: inline-block; margin-bottom: 8px;">
                    ⚡ Ready to Print &amp; Pack
                  </span>
                  <div style="font-size: 20px; font-weight: 800; color: #FFFFFF; line-height: 1.25; margin-bottom: 4px;">
                    {customer_name} Packing List
                  </div>
                  <div style="font-size: 13px; color: #94A3B8;">
                    {f'{company} • ' if company else ''}Invoice <strong>#{invoice_number}</strong>
                  </div>
                </td>
                <td width="90" align="right" valign="middle" style="padding-left: 12px;">
                  <img src="{DASH_URLS['holding_shirt']}" alt="Dash Holding Custom Merch" width="85" style="width: 85px; max-width: 85px; display: block; border: 0;">
                </td>
              </tr>
            </table>
          </td>
        </tr>
      </table>

      <p style="font-size: 14.5px; line-height: 1.6; color: #334155; margin: 0 0 16px 0;">Hey Tavarus,</p>
      
      <p style="font-size: 14.5px; line-height: 1.6; color: #334155; margin: 0 0 16px 0;">
        Payment has been confirmed for <strong>{customer_name}{f' ({company})' if company else ''}</strong>! Attached is the official <strong>print-ready 1-page PDF packing list</strong> ready to print and add directly to our production queue.
      </p>

      <!-- ATTACHMENT CALLOUT BOX -->
      <table width="100%" cellpadding="0" cellspacing="0" border="0" style="background-color: #ECFDF5; border: 1.5px solid #10B981; border-radius: 10px; margin-bottom: 22px;">
        <tr>
          <td style="padding: 14px 18px;">
            <table width="100%" cellpadding="0" cellspacing="0" border="0">
              <tr>
                <td width="42" valign="middle" align="center">
                  <span style="font-size: 26px;">📎</span>
                </td>
                <td valign="middle" style="padding-left: 10px;">
                  <strong style="color: #065F46; font-size: 14px; display: block;">Attached PDF Document:</strong>
                  <span style="font-size: 12.5px; color: #047857; font-family: monospace;">{pdf_filename}</span>
                  <span style="font-size: 11px; color: #059669; display: block; margin-top: 2px;">Exact 1-Page US Letter format with full vector graphics &amp; Dash inspection seal</span>
                </td>
              </tr>
            </table>
          </td>
        </tr>
      </table>

      <!-- ORDER DETAILS -->
      <table width="100%" cellpadding="0" cellspacing="0" border="0" style="background-color: #F8FAFC; border: 1px solid #E2E8F0; border-radius: 12px; margin-bottom: 22px; overflow: hidden;">
        <tr>
          <td style="background-color: #0F172A; padding: 10px 16px; color: #FFFFFF; font-size: 12px; font-weight: 800; letter-spacing: 0.5px; text-transform: uppercase;">
            📋 Packing Slip Breakdown
          </td>
        </tr>
        <tr>
          <td style="padding: 16px 18px;">
            <table width="100%" cellpadding="6" cellspacing="0" border="0" style="font-size: 13px;">
              <tr style="border-bottom: 1px solid #E2E8F0;">
                <td style="color: #64748B; width: 35%;"><strong>Customer:</strong></td>
                <td style="color: #0F172A;">{customer_name} {f'({company})' if company else ''}</td>
              </tr>
              <tr style="border-bottom: 1px solid #E2E8F0;">
                <td style="color: #64748B;"><strong>Shipping Address:</strong></td>
                <td style="color: #0F172A;">{order_data.get('shipping_address', 'On file')}</td>
              </tr>
              <tr style="border-bottom: 1px solid #E2E8F0;">
                <td style="color: #64748B;"><strong>Payment Status:</strong></td>
                <td style="color: #059669; font-weight: 800;">{order_data.get('payment_status', 'Paid in Full')}</td>
              </tr>
              <tr style="border-bottom: 1px solid #E2E8F0;">
                <td style="color: #64748B;"><strong>Garment Blank(s):</strong></td>
                <td style="color: #0F172A;">{order_data.get('garment_styles', '')}</td>
              </tr>
              <tr style="border-bottom: 1px solid #E2E8F0;">
                <td style="color: #64748B;"><strong>Print Tech:</strong></td>
                <td style="color: #0F172A;">{order_data.get('print_technology', 'Commercial Ultra HD DTF')}</td>
              </tr>
              <tr>
                <td style="color: #64748B;"><strong>Total Units:</strong></td>
                <td style="color: #0F172A;"><strong>{total_qty} Pieces</strong></td>
              </tr>
            </table>
          </td>
        </tr>
      </table>

      {f'''<!-- MOCKUP CARD -->
      <table width="100%" cellpadding="0" cellspacing="0" border="0" style="background-color: #F8FAFC; border: 1px solid #E2E8F0; border-radius: 12px; margin-bottom: 22px; text-align: center; overflow: hidden;">
        <tr>
          <td style="padding: 14px;">
            <span style="font-size: 12px; font-weight: 700; color: #475569; display: block; margin-bottom: 8px;">Approved Production Mockup Reference:</span>
            <img src="{mockup_url}" alt="Production Mockup" style="max-width: 320px; width: 100%; border-radius: 8px; border: 1px solid #CBD5E1; display: block; margin: 0 auto;">
          </td>
        </tr>
      </table>''' if mockup_url else ''}

      <!-- DASH QUALITY CHECKLIST -->
      <table width="100%" cellpadding="0" cellspacing="0" border="0" style="background-color: #F1F5F9; border-radius: 10px; border-left: 4px solid #00E5FF; margin-bottom: 22px;">
        <tr>
          <td style="padding: 14px 16px;">
            <table width="100%" cellpadding="0" cellspacing="0" border="0">
              <tr>
                <td width="55" valign="middle">
                  <img src="{DASH_URLS['badge']}" alt="Dash 100% Quality Badge" width="48" style="width: 48px; display: block;">
                </td>
                <td valign="middle" style="padding-left: 10px; font-size: 12.5px; color: #334155; line-height: 1.45;">
                  <strong style="color: #0F172A; display: block; font-size: 13px;">⚡ Dash Quality Inspection Certified:</strong>
                  Order has been queued for production. Once printed and cured, verify all {total_qty} units against the manifest before packing and sealing.
                </td>
              </tr>
            </table>
          </td>
        </tr>
      </table>

      <!-- SIGNOFF -->
      <table width="100%" cellpadding="0" cellspacing="0" border="0" style="border-top: 1px solid #E2E8F0; padding-top: 18px; margin-top: 10px;">
        <tr>
          <td align="left" valign="middle">
            <strong style="font-size: 14px; color: #0F172A; display: block;">Fast Custom Apparel Production System</strong>
            <span style="font-size: 12px; color: #64748B;">Automated Fulfillment Assistant • Metro Atlanta, GA</span>
          </td>
          <td align="right" valign="middle">
            <img src="{DASH_URLS['thumbs_up']}" alt="Dash Thumbs Up" width="44" style="width: 44px; display: block;">
          </td>
        </tr>
      </table>
    </div>
  </div>
</body>
</html>
"""

    payload = {
        "from": FROM_EMAIL,
        "to": [ADMIN_EMAIL],
        "subject": f"📦 Packing List Attached: {customer_name}{f' — {company}' if company else ''} (Invoice #{invoice_number} • {total_qty} Pieces)",
        "html": html_body,
        "attachments": [
            {
                "filename": pdf_filename,
                "content": pdf_base64
            }
        ]
    }

    req = urllib.request.Request(
        "https://api.resend.com/emails",
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Authorization": f"Bearer {RESEND_API_KEY}",
            "Content-Type": "application/json",
            "User-Agent": "FastApparel/1.0"
        },
        method="POST"
    )

    with urllib.request.urlopen(req) as resp:
        res = json.loads(resp.read().decode())
        email_id = res.get("id")
        print(f"Dispatched packing slip to owner for {customer_name}. Resend ID: {email_id}")
        return email_id

def generate_and_email_packing_slip(order_data, output_dir=None):
    """
    Complete end-to-end flow:
    1. Generates 1-page HTML packing slip
    2. Compiles to PDF via headless Google Chrome
    3. Verifies 1-page fit
    4. Automatically emails PDF to owner (shopfastapparel@gmail.com)
    """
    if output_dir is None:
        output_dir = SCRATCH_DIR
    
    inv_slug = order_data.get("invoice_number", "INV").split()[0].replace("#", "").replace("-", "_")
    name_slug = order_data.get("customer_name", "customer").lower().replace(" ", "_")
    base_name = f"packing_list_{inv_slug}_{name_slug}"
    
    html_path = os.path.join(output_dir, f"{base_name}.html")
    pdf_path = os.path.join(output_dir, f"{base_name}.pdf")
    png_path = os.path.join(output_dir, f"{base_name}.png")

    html_content = build_packing_slip_html(order_data)
    with open(html_path, "w", encoding="utf-8") as f:
        f.write(html_content)

    pages = render_packing_slip_pdf(html_path, pdf_path, png_path)
    print(f"Generated packing slip PDF ({pages} page(s)): {pdf_path}")

    email_id = send_packing_slip_to_owner(order_data, pdf_path)

    return {
        "html_path": html_path,
        "pdf_path": pdf_path,
        "png_path": png_path,
        "page_count": pages,
        "email_id": email_id
    }
