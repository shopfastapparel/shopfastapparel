import os
from dotenv import load_dotenv

PROJECT_ROOT = "/Users/tavarus/.gemini/antigravity/scratch/shopfastapparel"
load_dotenv(os.path.join(PROJECT_ROOT, ".env"))

def generate_review_followup_html(customer_name, project_name, is_draft=False):
    template_path = os.path.join(PROJECT_ROOT, "scripts", "email_template.html")
    with open(template_path, "r", encoding="utf-8") as f:
        master_template = f.read()

    draft_banner = ""
    if is_draft:
        draft_banner = """
        <div style="background-color: #FEF3C7; border: 2px solid #F59E0B; border-radius: 8px; padding: 12px 16px; margin-bottom: 24px; text-align: center;">
            <span style="color: #92400E; font-weight: 800; font-size: 13px; text-transform: uppercase; letter-spacing: 0.5px;">
                ⚠️ INTERNAL ADMIN PREVIEW DRAFT • AWAITING OWNER CHAT APPROVAL BEFORE CUSTOMER DISPATCH
            </span>
        </div>
        """

    body_html = f"""
    {draft_banner}
    <!-- Mascot Hero Card -->
    <table width="100%" cellpadding="0" cellspacing="0" border="0" style="margin-bottom: 24px; background: #0F172A; border-radius: 14px; overflow: hidden; border: 2px solid #1E293B;">
      <tr>
        <td style="padding: 24px 20px;" valign="middle">
          <div style="display: inline-block; background: #FF007F; color: #FFFFFF; font-size: 10px; font-weight: 900; text-transform: uppercase; letter-spacing: 0.6px; padding: 3px 8px; border-radius: 4px; margin-bottom: 8px;">
            ⚡ Dash's Team Check-In
          </div>
          <h2 style="font-size: 21px; font-weight: 900; color: #FFFFFF; margin: 0 0 6px 0; line-height: 1.25;">
            How Are Your Custom Shirts Feeling? 👕✨
          </h2>
          <p style="font-size: 13px; color: #94A3B8; margin: 0; line-height: 1.5;">
            Checking in on your recent order for <strong>{project_name}</strong>!
          </p>
        </td>
        <td width="125" align="center" valign="middle" style="padding: 12px 16px 12px 0;">
          <img src="https://dwtvfrpqizanpnvgkpux.supabase.co/storage/v1/object/public/quote_artwork/mascot/dash_holding_shirt.png" alt="Dash the Cheetah" width="105" style="width: 105px; max-width: 105px; display: block; border: 0; filter: drop-shadow(0 4px 10px rgba(0,0,0,0.5));">
        </td>
      </tr>
    </table>

    <p style="font-size: 16px; color: #1E293B;">Hi <strong>{customer_name}</strong>,</p>

    <p>
      We hope you, your team, and your community are loving your custom apparel for <strong>{project_name}</strong>!
    </p>

    <p>
      Our shop poured immense craft and care into printing, inspecting, and packaging your order with commercial Ultra HD DTF transfers, and nothing brings our team greater joy than seeing our shirts out in the world making an impact.
    </p>

    <!-- Google Review Callout Box -->
    <div style="background-color: #FFFBEB; border: 2px solid #F59E0B; border-radius: 14px; padding: 26px 22px; text-align: center; margin: 30px 0;">
      <div style="font-size: 24px; color: #F59E0B; margin-bottom: 8px; letter-spacing: 2px;">
        ★★★★★
      </div>
      <h3 style="margin: 0 0 10px 0; font-size: 18px; font-weight: 800; color: #92400E;">
        Would You Take 30 Seconds to Share Your Feedback?
      </h3>
      <p style="font-size: 14.5px; color: #78350F; line-height: 1.6; margin: 0 0 20px 0;">
        As a local Georgia family-owned business, your feedback means everything to our team and helps other local organizations find us!<br/><br/>
        <strong>📸 Bonus: If possible, snap a photo of you or your team wearing the gear—Dash and our crew love seeing our apparel in action!</strong>
      </p>
      <a href="https://g.page/r/CfVNMYmMVrIUEBM/review" target="_blank" style="display: inline-block; background-color: #FF007F; color: #FFFFFF !important; text-decoration: none; font-weight: 800; font-size: 15px; padding: 14px 34px; border-radius: 50px; box-shadow: 0 4px 14px rgba(255, 0, 127, 0.35);">
        Leave a Google Review with Photo &rarr;
      </a>
    </div>

    <!-- Holiday / Winter Re-order Card -->
    <div style="background-color: #F8FAFC; border: 1.5px solid #E2E8F0; border-radius: 12px; padding: 20px; margin: 24px 0;">
      <h4 style="margin: 0 0 8px 0; font-size: 15px; font-weight: 800; color: #0F172A;">
        ❄️ Need Matching Hoodies or Holiday Event Gear?
      </h4>
      <p style="font-size: 13.5px; color: #475569; margin: 0; line-height: 1.55;">
        All your approved master vector artwork, colors, and print sizing are permanently saved in our digital vault. If you need additional sizes, matching fleece hoodies, long-sleeves, or winter event gear, re-orders are ready in just 3–5 business days with <strong>zero setup fees and zero minimum order limits</strong>.
      </p>
    </div>

    <p style="font-size: 15px; color: #334155; margin-bottom: 0;">
      Thank you again for partnering with Fast Custom Apparel. If you ever need anything, please just reply directly to this email or call/text us anytime!
    </p>
    """

    final_html = master_template.replace("{{TITLE}}", f"How Are Your Custom Shirts Feeling? — {project_name}").replace("{{BODY}}", body_html)
    return final_html
