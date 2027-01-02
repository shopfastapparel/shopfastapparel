import os
import math
from PIL import Image, ImageDraw, ImageFont, ImageChops, ImageFilter, ImageEnhance

PROJECT_ROOT = "/Users/tavarus/.gemini/antigravity/scratch/shopfastapparel"
OUT_DIR = os.path.join(PROJECT_ROOT, "public", "images", "signature")
INSPECT_DIR = "/Users/tavarus/.gemini/antigravity/brain/cf55fa11-5b7a-4177-94a0-c97b3fb39087/scratch/sig_inspect"
os.makedirs(OUT_DIR, exist_ok=True)

FONT_BOLD = "/System/Library/Fonts/Supplemental/Arial Bold.ttf"
FONT_REG = "/System/Library/Fonts/SFNS.ttf"

WHITE = (255, 255, 255)
INK = (15, 23, 42)
DARK_BTN = (24, 24, 27)
CYAN = (0, 194, 255)
MAGENTA = (236, 45, 137)
YELLOW = (250, 204, 21)
BLUE_VERIFY = (29, 155, 240)
BORDER_LIGHT = (226, 232, 240)


def ease_out_cubic(t: float) -> float:
    return 1.0 - (1.0 - max(0.0, min(1.0, t))) ** 3


def ease_out_back(t: float) -> float:
    t = max(0.0, min(1.0, t))
    c1 = 1.70158
    c3 = c1 + 1
    return 1 + c3 * ((t - 1) ** 3) + c1 * ((t - 1) ** 2)


def add_diagonal_sheen(img_rgb: Image.Image, progress: float, intensity: float = 0.55, band_width: float = 0.24) -> Image.Image:
    """Sweeps a smooth diagonal glossy sheen across an RGB image (progress in -0.4..1.4)."""
    w, h = img_rgb.size
    overlay = Image.new("RGBA", (w, h), (255, 255, 255, 0))
    px = overlay.load()
    # Diagonal coordinate u = (x / w) * 0.8 + (y / h) * 0.35
    for y in range(h):
        yn = (y / max(1, h - 1)) * 0.35
        for x in range(w):
            u = (x / max(1, w - 1)) * 0.85 + yn
            dist = abs(u - progress)
            if dist < band_width:
                val = math.cos((dist / band_width) * (math.pi / 2)) ** 2
                a = int(255 * intensity * val)
                px[x, y] = (255, 255, 255, a)
    base = img_rgb.convert("RGBA")
    return Image.alpha_composite(base, overlay).convert("RGB")


def save_gif(frames, durations, out_path, colors=256):
    pal_frames = []
    for f in frames:
        rgb = f.convert("RGB")
        pal_frames.append(rgb.quantize(colors=colors, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.FLOYDSTEINBERG))
    pal_frames[0].save(
        out_path,
        save_all=True,
        append_images=pal_frames[1:],
        duration=durations,
        loop=0,
        optimize=True,
        disposal=2,
    )
    kb = os.path.getsize(out_path) / 1024
    print(f"  Saved {os.path.basename(out_path):30s} | {frames[0].size} | {len(frames)} frames | {kb:.1f} KB")


def build_fast_logo_gif():
    """Recreates the Fast Apparel animated logo (370x150 @ 2x retina -> displayed 185px wide)."""
    src = Image.open(os.path.join(PROJECT_ROOT, "cropped_official_logo.png")).convert("RGBA")
    W, H = 370, 150
    # Fit logo cleanly with padding
    logo_w = 342
    logo_h = int(src.height * (logo_w / src.width))
    logo = src.resize((logo_w, logo_h), Image.Resampling.LANCZOS)
    target_x = (W - logo_w) // 2
    target_y = (H - logo_h) // 2

    # Build static final frame on white
    static_frame = Image.new("RGBA", (W, H), (*WHITE, 255))
    static_frame.alpha_composite(logo, (target_x, target_y))
    static_rgb = static_frame.convert("RGB")

    frames = []
    durations = []

    # Phase 1: Sprint slide-in + fade from left (16 frames @ 35ms = 0.56s)
    for i in range(16):
        t = ease_out_cubic(i / 15.0)
        canvas = Image.new("RGBA", (W, H), (*WHITE, 255))
        x_off = int(-W * 0.55 * (1.0 - t))
        # Fade alpha smoothly
        alpha_mult = min(1.0, (i + 2) / 10.0)
        fr_logo = logo.copy()
        a = fr_logo.getchannel("A").point(lambda p: int(p * alpha_mult))
        fr_logo.putalpha(a)
        # Subtle motion echo behind runner during first half
        if i < 11:
            echo = logo.copy()
            ea = echo.getchannel("A").point(lambda p: int(p * 0.16 * (1.0 - t)))
            echo.putalpha(ea)
            canvas.alpha_composite(echo, (target_x + x_off - 22, target_y))
        canvas.alpha_composite(fr_logo, (target_x + x_off, target_y))
        frames.append(canvas.convert("RGB"))
        durations.append(35)

    # Hold clean logo briefly (1 frame @ 650ms)
    frames.append(static_rgb)
    durations.append(650)

    # Phase 2: Sleek glossy sheen sweep across CMYK letters (14 frames @ 40ms)
    for i in range(14):
        prog = -0.25 + (i / 13.0) * 1.55
        sheened = add_diagonal_sheen(static_rgb, prog, intensity=0.62, band_width=0.20)
        frames.append(sheened)
        durations.append(40)

    # Phase 3: Clean crisp hold (1 frame @ 3400ms so it feels calm & professional!)
    frames.append(static_rgb)
    durations.append(3400)

    # Phase 4: Smooth quick sprint exit right (6 frames @ 35ms)
    for i in range(1, 7):
        t = (i / 6.0) ** 2
        canvas = Image.new("RGBA", (W, H), (*WHITE, 255))
        x_off = int(W * 0.65 * t)
        fr_logo = logo.copy()
        a = fr_logo.getchannel("A").point(lambda p: int(p * (1.0 - t)))
        fr_logo.putalpha(a)
        canvas.alpha_composite(fr_logo, (target_x + x_off, target_y))
        frames.append(canvas.convert("RGB"))
        durations.append(35)

    save_gif(frames, durations, os.path.join(OUT_DIR, "fast-logo-animated.gif"), colors=128)


def build_johnson_badge_gif():
    """Optimizes & self-hosts Tavarus's Johnson Apparel Enterprises of GA animated badge (160x160 @ 2x -> 72px display)."""
    src_gif = os.path.join(INSPECT_DIR, "profile.gif")
    im = Image.open(src_gif)
    W, H = 160, 160
    frames = []
    durations = []
    # Sample every 2nd frame for ultra-smooth, lightweight loop (31 frames instead of 62!)
    for i in range(0, im.n_frames, 2):
        im.seek(i)
        rgba = im.convert("RGBA").resize((W, H), Image.Resampling.LANCZOS)
        bg = Image.new("RGBA", (W, H), (*WHITE, 255))
        bg.alpha_composite(rgba, (0, 0))
        frames.append(bg.convert("RGB"))
        dur = im.info.get("duration", 50) * 2
        # Hold the peak fully-revealed frame a touch longer
        if i == 36:
            dur = 1800
        durations.append(max(50, dur))
    save_gif(frames, durations, os.path.join(OUT_DIR, "johnson-badge-animated.gif"), colors=128)


def build_dash_badge_gif():
    """Creates an optional Dash the Cheetah animated avatar badge with rotating CMYK neon ring (160x160 @ 2x -> 72px display)."""
    dash_path = os.path.join(PROJECT_ROOT, "public", "images", "mascot", "dash_avatar_circle.webp")
    dash_raw = Image.open(dash_path).convert("RGBA")
    # Trim 4% outer border of avatar so our animated CMYK ring hugs the dark navy inner portrait cleanly
    dw, dh = dash_raw.size
    m = int(dw * 0.045)
    dash = dash_raw.crop((m, m, dw - m, dh - m))
    S = 160
    inner = 138
    dash = dash.resize((inner, inner), Image.Resampling.LANCZOS)
    # Circular mask for Dash
    mask = Image.new("L", (inner, inner), 0)
    ImageDraw.Draw(mask).ellipse((0, 0, inner - 1, inner - 1), fill=255)

    frames = []
    durations = []
    n_rot = 24
    # Pre-render colorful conic-style ring on 2x supersample
    SS = S * 2
    cx = cy = SS / 2
    r_outer = SS / 2 - 4
    r_inner = (inner / 2) * 2 - 6

    def make_ring(angle_offset_deg):
        ring = Image.new("RGBA", (SS, SS), (*WHITE, 255))
        px = ring.load()
        for y in range(SS):
            dy = y - cy
            for x in range(SS):
                dx = x - cx
                dist = math.hypot(dx, dy)
                if r_inner <= dist <= r_outer:
                    ang = (math.degrees(math.atan2(dy, dx)) + angle_offset_deg) % 360
                    # Smooth Cyan -> Magenta -> Yellow -> Cyan gradient
                    if ang < 120:
                        t = ang / 120.0
                        c = tuple(int(CYAN[k] * (1 - t) + MAGENTA[k] * t) for k in range(3))
                    elif ang < 240:
                        t = (ang - 120) / 120.0
                        c = tuple(int(MAGENTA[k] * (1 - t) + YELLOW[k] * t) for k in range(3))
                    else:
                        t = (ang - 240) / 120.0
                        c = tuple(int(YELLOW[k] * (1 - t) + CYAN[k] * t) for k in range(3))
                    px[x, y] = (*c, 255)
        return ring.resize((S, S), Image.Resampling.LANCZOS)

    for i in range(n_rot):
        bg = make_ring(i * (360.0 / n_rot))
        off = (S - inner) // 2
        bg.paste(dash, (off, off), mask)
        frames.append(bg.convert("RGB"))
        durations.append(75)

    save_gif(frames, durations, os.path.join(OUT_DIR, "dash-badge-animated.gif"), colors=128)


def build_verified_badge_gif():
    """Creates a crisp scalloped blue verified badge with sweeping diagonal shine (48x48 @ 3x -> 15x15 display)."""
    SS = 192
    S = 48
    base = Image.new("RGBA", (SS, SS), (*WHITE, 255))
    draw = ImageDraw.Draw(base)
    cx = cy = SS / 2

    # Draw 10-point scalloped verified star polygon
    pts = []
    n_lobes = 10
    for i in range(n_lobes * 6):
        ang = (i / (n_lobes * 6)) * 2 * math.pi
        r = 76 + 11 * math.cos(n_lobes * ang)
        pts.append((cx + r * math.cos(ang), cy + r * math.sin(ang)))
    draw.polygon(pts, fill=BLUE_VERIFY)

    # Crisp white checkmark
    check_pts = [(cx - 34, cy + 2), (cx - 10, cy + 26), (cx + 38, cy - 24)]
    draw.line(check_pts, fill=WHITE, width=18, joint="curve")
    # Rounded caps on checkmark endpoints
    for px_pt in check_pts:
        draw.ellipse((px_pt[0] - 9, px_pt[1] - 9, px_pt[0] + 9, px_pt[1] + 9), fill=WHITE)

    base_sm = base.resize((S, S), Image.Resampling.LANCZOS).convert("RGB")
    frames = []
    durations = []

    # Hold clean (2200ms)
    frames.append(base_sm)
    durations.append(2200)

    # Sweep diagonal white shine (12 frames @ 45ms)
    for i in range(12):
        prog = -0.25 + (i / 11.0) * 1.6
        fr = add_diagonal_sheen(base_sm, prog, intensity=0.75, band_width=0.25)
        frames.append(fr)
        durations.append(45)

    # Hold clean again (800ms)
    frames.append(base_sm)
    durations.append(800)

    save_gif(frames, durations, os.path.join(OUT_DIR, "verified-badge.gif"), colors=64)


def draw_social_tile(kind: str, scale: float = 1.0) -> Image.Image:
    """Draws a crisp 4x supersampled rounded icon tile (downsampled to 72x72 for 24x24 display)."""
    SS = 288
    S = 72
    canvas = Image.new("RGBA", (SS, SS), (*WHITE, 255))
    icon_layer = Image.new("RGBA", (SS, SS), (0, 0, 0, 0))
    d = ImageDraw.Draw(icon_layer)

    # Clean rounded square tile with subtle light gray border
    pad = 16
    d.rounded_rectangle((pad, pad, SS - pad, SS - pad), radius=54, fill=(248, 250, 252, 255), outline=(203, 213, 225, 255), width=8)

    cx = cy = SS // 2
    stroke = 14
    col = INK

    if kind == "web":
        r = 68
        d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=col, width=stroke)
        d.ellipse((cx - int(r * 0.48), cy - r, cx + int(r * 0.48), cy + r), outline=col, width=stroke - 2)
        d.line((cx - r, cy, cx + r, cy), fill=col, width=stroke - 2)
        d.arc((cx - r, cy - int(r * 0.85), cx + r, cy - int(r * 0.15)), start=15, end=165, fill=col, width=stroke - 3)
        d.arc((cx - r, cy + int(r * 0.15), cx + r, cy + int(r * 0.85)), start=195, end=345, fill=col, width=stroke - 3)
    elif kind == "instagram":
        r = 66
        d.rounded_rectangle((cx - r, cy - r, cx + r, cy + r), radius=34, outline=col, width=stroke)
        d.ellipse((cx - 32, cy - 32, cx + 32, cy + 32), outline=col, width=stroke)
        d.ellipse((cx + 28, cy - 46, cx + 46, cy - 28), fill=col)
    elif kind == "facebook":
        # Crisp bold geometric 'f'
        fnt = ImageFont.truetype(FONT_BOLD, 175)
        bbox = d.textbbox((0, 0), "f", font=fnt)
        tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
        d.text((cx - tw // 2 - bbox[0], cy - th // 2 - bbox[1] + 6), "f", fill=col, font=fnt)
    elif kind == "shop":
        # Crisp shopping bag
        d.rounded_rectangle((cx - 56, cy - 24, cx + 56, cy + 68), radius=14, outline=col, width=stroke)
        d.arc((cx - 32, cy - 68, cx + 32, cy + 4), start=180, end=360, fill=col, width=stroke)

    if abs(scale - 1.0) > 0.005:
        nw = max(1, int(SS * scale))
        nh = max(1, int(SS * scale))
        scaled = icon_layer.resize((nw, nh), Image.Resampling.LANCZOS)
        canvas.alpha_composite(scaled, ((SS - nw) // 2, (SS - nh) // 2))
    else:
        canvas.alpha_composite(icon_layer, (0, 0))

    return canvas.resize((S, S), Image.Resampling.LANCZOS).convert("RGB")


def build_social_icon_gifs():
    for idx, kind in enumerate(["web", "instagram", "facebook", "shop"]):
        base = draw_social_tile(kind, 1.0)
        frames = []
        durations = []
        # Staggered subtle entrance pop + calm hold + sheen
        lead_ms = 200 + idx * 180
        frames.append(base)
        durations.append(lead_ms)

        # Gentle pulse pop (8 frames)
        scales = [1.0, 1.06, 1.10, 1.07, 1.02, 0.98, 1.0, 1.0]
        for s in scales:
            frames.append(draw_social_tile(kind, s))
            durations.append(45)

        # Glossy sheen across tile (8 frames)
        for i in range(8):
            prog = -0.2 + (i / 7.0) * 1.5
            frames.append(add_diagonal_sheen(base, prog, intensity=0.55, band_width=0.28))
            durations.append(45)

        # Calm hold so loop feels clean
        frames.append(base)
        durations.append(3400 - idx * 180)

        save_gif(frames, durations, os.path.join(OUT_DIR, f"icon-{kind}.gif"), colors=64)


def build_get_a_quote_gif():
    """Creates sleek animated 'Get A Quote' dark pill button (306x84 @ 3x -> displayed 102x28)."""
    W, H = 306, 84
    base = Image.new("RGBA", (W, H), (*WHITE, 255))
    d = ImageDraw.Draw(base)
    d.rounded_rectangle((2, 2, W - 3, H - 3), radius=18, fill=DARK_BTN)
    # Subtle CMYK 3-color accent bar along bottom inner edge
    bar_y = H - 10
    d.rectangle((22, bar_y, 112, bar_y + 4), fill=CYAN)
    d.rectangle((112, bar_y, 202, bar_y + 4), fill=MAGENTA)
    d.rectangle((202, bar_y, W - 22, bar_y + 4), fill=YELLOW)

    fnt = ImageFont.truetype(FONT_BOLD, 38)
    label = "Get A Quote"
    bbox = d.textbbox((0, 0), label, font=fnt)
    tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
    d.text(((W - tw) // 2 - bbox[0], (H - th) // 2 - bbox[1] - 3), label, fill=WHITE, font=fnt)
    static_rgb = base.convert("RGB")

    frames = []
    durations = []

    # Smooth rise-in reveal (10 frames)
    for i in range(10):
        t = ease_out_cubic(i / 9.0)
        fr = Image.new("RGB", (W, H), WHITE)
        y_off = int((1.0 - t) * H * 0.65)
        fr.paste(static_rgb, (0, y_off))
        frames.append(fr)
        durations.append(35)

    # Hold crisp (1800ms)
    frames.append(static_rgb)
    durations.append(1800)

    # Glossy white sheen sweep across dark button (12 frames)
    for i in range(12):
        prog = -0.25 + (i / 11.0) * 1.55
        frames.append(add_diagonal_sheen(static_rgb, prog, intensity=0.45, band_width=0.22))
        durations.append(40)

    # Hold crisp (2600ms)
    frames.append(static_rgb)
    durations.append(2600)

    save_gif(frames, durations, os.path.join(OUT_DIR, "btn-get-a-quote.gif"), colors=64)


def build_cta_pill_pngs():
    """Creates 3 crisp 3x-retina rounded pill CTA PNGs matching Tavarus's exact signature buttons."""
    pills = [
        ("cta-9-tee-deal.png", "Exclusive $9 Tee Deal!", (233, 53, 120), WHITE, 486, 72),
        ("cta-family-reunion.png", "Family Reunion Deal!", (59, 157, 248), WHITE, 456, 72),
        ("cta-free-quotes.png", "Free Quotes & Mockups!", (250, 204, 21), INK, 498, 72),
    ]
    fnt = ImageFont.truetype(FONT_BOLD, 34)
    for fname, text, bg_col, txt_col, W, H in pills:
        img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        d = ImageDraw.Draw(img)
        d.rounded_rectangle((2, 2, W - 3, H - 3), radius=H // 2, fill=(*bg_col, 255))
        bbox = d.textbbox((0, 0), text, font=fnt)
        tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
        d.text(((W - tw) // 2 - bbox[0], (H - th) // 2 - bbox[1] - 1), text, fill=(*txt_col, 255), font=fnt)
        out_p = os.path.join(OUT_DIR, fname)
        img.save(out_p, optimize=True)
        kb = os.path.getsize(out_p) / 1024
        print(f"  Saved {fname:30s} | {img.size} | PNG | {kb:.1f} KB")


def main():
    print("===========================================================")
    print("GENERATING 100% SELF-HOSTED ANIMATED SIGNATURE ASSETS")
    print(f"Output Directory: {OUT_DIR}")
    print("===========================================================")
    build_fast_logo_gif()
    build_johnson_badge_gif()
    build_dash_badge_gif()
    build_verified_badge_gif()
    build_social_icon_gifs()
    build_get_a_quote_gif()
    build_cta_pill_pngs()
    print("===========================================================")
    print("ALL SELF-HOSTED SIGNATURE ASSETS GENERATED SUCCESSFULLY!")
    print("===========================================================")


if __name__ == "__main__":
    main()
