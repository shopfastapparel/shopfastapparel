// Reusable Email Branding, Dash Mascot CDN Assets & Self-Hosted Animated Signature

export const DASH_AVATAR_URL = "https://dwtvfrpqizanpnvgkpux.supabase.co/storage/v1/object/public/quote_artwork/mascot/dash_avatar_circle.png";
export const DASH_THUMBS_UP_URL = "https://dwtvfrpqizanpnvgkpux.supabase.co/storage/v1/object/public/quote_artwork/mascot/dash_thumbs_up.png";
export const DASH_HOLDING_SHIRT_URL = "https://dwtvfrpqizanpnvgkpux.supabase.co/storage/v1/object/public/quote_artwork/mascot/dash_holding_shirt.png";
export const DASH_SPRINT_URL = "https://dwtvfrpqizanpnvgkpux.supabase.co/storage/v1/object/public/quote_artwork/mascot/dash_sprint.png";
export const DASH_BADGE_URL = "https://dwtvfrpqizanpnvgkpux.supabase.co/storage/v1/object/public/quote_artwork/mascot/dash_sticker_badge.png";

// 100% Self-Hosted Animated Signature Assets (Hosted on shopfastapparel.com)
export const SIGNATURE_ASSET_BASE = "https://www.shopfastapparel.com/images/signature";
export const FAST_LOGO_URL = `${SIGNATURE_ASSET_BASE}/fast-logo-animated.gif`;

export interface SignatureOptions {
  badge?: "johnson" | "dash";
  email?: string;
  includeFacebookAndEtsy?: boolean;
}

export function buildSelfHostedSignatureHtml(options: SignatureOptions = {}): string {
  const {
    badge = "johnson",
    email = "info@shopfastapparel.com",
    includeFacebookAndEtsy = false,
  } = options;

  const badgeSrc =
    badge === "dash"
      ? `${SIGNATURE_ASSET_BASE}/dash-badge-animated.gif`
      : `${SIGNATURE_ASSET_BASE}/johnson-badge-animated.gif`;

  const badgeAlt =
    badge === "dash"
      ? "Dash the Cheetah - Fast Custom Apparel"
      : "Johnson Apparel Enterprises of GA";

  const extraSocials = includeFacebookAndEtsy
    ? `<td style="padding:0 5px 0 0;"><a href="https://www.facebook.com/shopfastapparel" target="_blank" rel="noopener noreferrer" style="text-decoration:none;"><img alt="Facebook" src="${SIGNATURE_ASSET_BASE}/icon-facebook.gif" width="24" height="24" style="display:block;border:0;border-radius:6px;" /></a></td><td style="padding:0 5px 0 0;"><a href="https://fastcustomapparelga.etsy.com/" target="_blank" rel="noopener noreferrer" style="text-decoration:none;"><img alt="Etsy Shop" src="${SIGNATURE_ASSET_BASE}/icon-shop.gif" width="24" height="24" style="display:block;border:0;border-radius:6px;" /></a></td>`
    : "";

  return `<table cellpadding="0" cellspacing="0" border="0" style="margin:0;border-collapse:collapse;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,Inter,Helvetica,Arial,sans-serif;font-size:12px;line-height:1.45;color:#1E293B;">
  <tbody>
    <tr>
      <td style="padding:0;">
        <table cellpadding="0" cellspacing="0" border="0" style="border-collapse:separate;background-color:#FFFFFF;border:2px solid #E2E8F0;border-radius:8px;">
          <tbody>
            <tr>
              <td valign="top" align="left" style="padding:20px 22px;background-color:#FFFFFF;border-radius:6px;">
                <table width="100%" border="0" cellspacing="0" cellpadding="0" style="border-collapse:collapse;">
                  <tbody>
                    <tr>
                      <td valign="middle" align="center" style="padding:0 16px 0 0;">
                        <a href="https://www.shopfastapparel.com" target="_blank" rel="noopener noreferrer" style="text-decoration:none;">
                          <img src="${SIGNATURE_ASSET_BASE}/fast-logo-animated.gif" alt="Fast Custom Apparel" width="185" style="display:block;width:185px;max-width:185px;height:auto;border:0;" />
                        </a>
                      </td>
                      <td valign="top" align="left" style="border-left:3px solid #E2E8F0;padding:0 0 0 16px;">
                        <table cellpadding="0" cellspacing="0" border="0" style="border-collapse:collapse;">
                          <tbody>
                            <tr>
                              <td valign="top" align="left" style="padding:0 0 10px 0;">
                                <img src="${badgeSrc}" alt="${badgeAlt}" width="72" height="72" style="display:block;width:72px;height:72px;border:0;border-radius:${badge === "dash" ? "50%" : "4px"};" />
                              </td>
                            </tr>
                            <tr>
                              <td style="padding:0 0 6px 0;">
                                <table border="0" cellspacing="0" cellpadding="0" style="border-collapse:collapse;">
                                  <tbody>
                                    <tr>
                                      <td align="left" valign="middle">
                                        <span style="font-weight:700;color:#0F172A;font-size:16px;line-height:1.2;">Tavarus Johnson</span>
                                      </td>
                                      <td align="left" valign="middle" style="padding-left:5px;">
                                        <img src="${SIGNATURE_ASSET_BASE}/verified-badge.gif" alt="Verified" width="15" height="15" style="display:block;width:15px;height:15px;border:0;" />
                                      </td>
                                    </tr>
                                  </tbody>
                                </table>
                                <div style="font-weight:400;color:#475569;font-size:12px;margin-top:2px;">Founder + Lead Designer</div>
                              </td>
                            </tr>
                            <tr>
                              <td style="font-weight:700;color:#0F172A;font-size:12px;padding:2px 0 1px 0;">Fast Custom Apparel of GA</td>
                            </tr>
                            <tr>
                              <td style="font-weight:400;color:#475569;font-size:11.5px;padding:0 0 1px 0;">Subsidiary of Johnson Apparel Enterprises of GA</td>
                            </tr>
                            <tr>
                              <td style="font-weight:400;color:#475569;font-size:11.5px;padding:0 0 4px 0;">9AM - 8PM EST</td>
                            </tr>
                            <tr>
                              <td style="padding:0 0 1px 0;">
                                <a href="tel:+16784912655" style="text-decoration:none;color:#0F172A;font-size:12px;font-weight:500;">(678) 491-2655</a>
                              </td>
                            </tr>
                            <tr>
                              <td style="padding:0 0 10px 0;">
                                <a href="mailto:${email}" style="text-decoration:none;color:#0284C7;font-size:12px;font-weight:500;">${email}</a>
                              </td>
                            </tr>
                            <tr>
                              <td style="padding:0;">
                                <table cellpadding="0" cellspacing="0" border="0" style="border-collapse:collapse;">
                                  <tbody>
                                    <tr>
                                      <td style="padding:0 5px 0 0;">
                                        <a href="https://www.shopfastapparel.com" target="_blank" rel="noopener noreferrer" style="text-decoration:none;">
                                          <img alt="Website" src="${SIGNATURE_ASSET_BASE}/icon-web.gif" width="24" height="24" style="display:block;border:0;border-radius:6px;" />
                                        </a>
                                      </td>
                                      <td style="padding:0 5px 0 0;">
                                        <a href="https://www.instagram.com/shopfastapparel" target="_blank" rel="noopener noreferrer" style="text-decoration:none;">
                                          <img alt="Instagram" src="${SIGNATURE_ASSET_BASE}/icon-instagram.gif" width="24" height="24" style="display:block;border:0;border-radius:6px;" />
                                        </a>
                                      </td>
                                      ${extraSocials}
                                      <td style="padding:0;">
                                        <a href="https://www.shopfastapparel.com/quote" target="_blank" rel="noopener noreferrer" style="text-decoration:none;">
                                          <img alt="Get A Quote" src="${SIGNATURE_ASSET_BASE}/btn-get-a-quote.gif" width="102" height="28" style="display:block;width:102px;height:28px;border:0;" />
                                        </a>
                                      </td>
                                    </tr>
                                  </tbody>
                                </table>
                              </td>
                            </tr>
                          </tbody>
                        </table>
                      </td>
                    </tr>
                  </tbody>
                </table>
              </td>
            </tr>
          </tbody>
        </table>
      </td>
    </tr>
    <tr>
      <td align="left" valign="top" style="padding:10px 0 0 0;">
        <table border="0" cellspacing="0" cellpadding="0" style="border-collapse:collapse;">
          <tbody>
            <tr>
              <td style="padding:0 6px 0 0;">
                <a href="https://www.shopfastapparel.com/landing/bundle-deal" target="_blank" rel="noopener noreferrer" style="text-decoration:none;">
                  <img src="${SIGNATURE_ASSET_BASE}/cta-9-tee-deal.png" alt="Exclusive $9 Tee Deal!" height="24" width="162" style="display:block;height:24px;width:162px;border:0;" />
                </a>
              </td>
              <td style="padding:0 6px 0 0;">
                <a href="https://www.shopfastapparel.com/services/family-tees" target="_blank" rel="noopener noreferrer" style="text-decoration:none;">
                  <img src="${SIGNATURE_ASSET_BASE}/cta-family-reunion.png" alt="Family Reunion Deal!" height="24" width="152" style="display:block;height:24px;width:152px;border:0;" />
                </a>
              </td>
              <td style="padding:0;">
                <a href="https://www.shopfastapparel.com/quote" target="_blank" rel="noopener noreferrer" style="text-decoration:none;">
                  <img src="${SIGNATURE_ASSET_BASE}/cta-free-quotes.png" alt="Free Quotes & Mockups!" height="24" width="166" style="display:block;height:24px;width:166px;border:0;" />
                </a>
              </td>
            </tr>
          </tbody>
        </table>
      </td>
    </tr>
  </tbody>
</table>`;
}

export const ANIMATED_SIGNATURE_HTML = buildSelfHostedSignatureHtml();

export const EMAIL_FOOTER_HTML = `<div style="background-color: #0F172A; padding: 24px; text-align: center; color: #94A3B8; font-size: 13px; border-top: 1px solid #1E293B;">
  <p style="color: #CBD5E1; font-weight: 700; margin: 0 0 4px 0;">Fast Apparel of GA</p>
  <p style="color: #94A3B8; font-size: 12.5px; margin: 0 0 8px 0;">Commercial Ultra HD DTF Printing</p>
  <p style="color: #64748B; font-size: 12px; margin: 0;">
    <a href="https://www.shopfastapparel.com" style="color: #00E5FF; text-decoration: none; font-weight: 700;">www.shopfastapparel.com</a> • <a href="tel:16784912655" style="color: #CBD5E1; text-decoration: none;">(678) 491-2655</a>
  </p>
</div>`;
