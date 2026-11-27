#!/usr/bin/env python3
"""Render the Doppio poster (1200x675) for the make.fun bounty.

Creative decision (decided in-session):
- 1200x675 landscape: X timeline-friendly 16:9, displays large in the feed.
- Hook: the mid-sentence language switch. Headline: "Your meeting spoke
  Bangla + English. Doppio got every word." Relatable pain (mixed-language
  meetings) + surprising fact = people stop, like, repost, quote.
- Official Doppio logo rendered exactly as the RULES.txt SVG gives it:
  purple circle + coral circle + peach overlap clipped by the purple circle,
  "Doppio" wordmark in Outfit 700 with a coral "p". Light cream background,
  so #3B2C56 stays as-is (the dark-bg swap does not apply).
- Only allowed facts: 60+ languages, no bot, summary + action items right
  after, speaker labels, audio never stored (transcribed live), free 2h/month
  no card. MCP is NOT shown as free (not shown at all).
"""
import math
from PIL import Image, ImageDraw, ImageFont

W, H = 1200, 675
CREAM = (243, 238, 233)      # #F3EEE9
PURPLE = (59, 44, 86)        # #3B2C56
CORAL = (240, 102, 74)       # #F0664A
PEACH = (244, 164, 126)      # #F4A47E
WHITE = (255, 255, 255)
INK_SOFT = (90, 78, 110)
PEACH_BG = (251, 227, 216)

# --- fonts: Outfit 700 (variable font instantiated to wght 700 if possible) ---
def load_font(size, bold=False):
    try:
        from fontTools.varLib import instancer
        from fontTools.ttLib import TTFont
        import os
        if bold:
            out = "/tmp/Outfit-700.ttf"
            if not os.path.exists(out):
                f = TTFont("/tmp/Outfit-Bold.ttf")
                instancer.instantiateVariableFont(
                    f, {"wght": 700}, inplace=True)
                f.save(out)
            return ImageFont.truetype(out, size)
        return ImageFont.truetype("/tmp/Outfit-Bold.ttf", size)
    except Exception:
        pass
    try:
        return ImageFont.truetype(
            "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold
            else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", size)
    except Exception:
        return ImageFont.load_default()

F_LOGO = load_font(50, bold=True)
F_HEAD = load_font(56, bold=True)
F_HEAD_SM = load_font(66, bold=True)
F_BODY = load_font(27, bold=False)
F_BODY_B = load_font(27, bold=True)
F_SMALL = load_font(22, bold=True)
F_CARD = load_font(24, bold=False)
F_CARD_B = load_font(24, bold=True)

img = Image.new("RGB", (W, H), CREAM)
d = ImageDraw.Draw(img, "RGBA")

# --- soft decorative circles (right side, keep clear of text) ---
d.ellipse([1010, 470, 1330, 790], fill=PEACH_BG)
d.ellipse([1050, -90, 1290, 150], fill=PEACH_BG)

# --- official Doppio logo, exact SVG geometry, scaled 1.15x, at (60, 44) ---
# SVG viewBox 0 0 330 100; circles (42,46,r26) purple, (62,58,r22) coral,
# (62,58,r22) peach clipped by purple circle; text at x=100 y=68, size 50.
S = 1.15
OX, OY = 60, 44
d.ellipse([OX + (42 - 26) * S, OY + (46 - 26) * S,
           OX + (42 + 26) * S, OY + (46 + 26) * S], fill=PURPLE)
d.ellipse([OX + (62 - 22) * S, OY + (58 - 22) * S,
           OX + (62 + 22) * S, OY + (58 + 22) * S], fill=CORAL)
# peach circle, kept only where it overlaps the purple disc (SVG clipPath)
peach_disc = Image.new("RGB", (W, H), PEACH)
disc_mask = Image.new("L", (W, H), 0)
dm = ImageDraw.Draw(disc_mask)
dm.ellipse([OX + (62 - 22) * S, OY + (58 - 22) * S,
            OX + (62 + 22) * S, OY + (58 + 22) * S], fill=255)
clip = Image.new("L", (W, H), 0)
cm = ImageDraw.Draw(clip)
cm.ellipse([OX + (42 - 26) * S, OY + (46 - 26) * S,
            OX + (42 + 26) * S, OY + (46 + 26) * S], fill=255)
combined = Image.composite(disc_mask, Image.new("L", (W, H), 0), clip)
img.paste(peach_disc, (0, 0), combined)
d = ImageDraw.Draw(img, "RGBA")
# wordmark: "Dop" purple + "p" coral + "io" purple, Outfit 700, size 50*S
tx = OX + 100 * S
ty = OY + 68 * S  # baseline-ish; PIL draws from top, adjust below
# measure parts
w_dop = d.textlength("Dop", font=F_LOGO)
w_p = d.textlength("p", font=F_LOGO)
w_io = d.textlength("io", font=F_LOGO)
top = OY + int(68 * S) - 50  # approx top of 50px text
d.text((tx, top), "Dop", font=F_LOGO, fill=PURPLE)
d.text((tx + w_dop, top), "p", font=F_LOGO, fill=CORAL)
d.text((tx + w_dop + w_p, top), "io", font=F_LOGO, fill=PURPLE)

# --- headline (kept left of the transcript card: max width ~700px) ---
x = 60
y = 185
d.text((x, y), "Your meeting spoke", font=F_HEAD, fill=PURPLE)
y += 66
d.text((x, y), "Bangla + English.", font=F_HEAD, fill=CORAL)
y += 66
d.text((x, y), "Doppio got every word.", font=F_HEAD, fill=PURPLE)
# coral underline accent
d.rounded_rectangle([x, y + 70, x + 120, y + 78], radius=4, fill=CORAL)

# --- live-transcript mock card (right side) ---
cx0, cy0, cx1, cy1 = 780, 180, 1140, 430
d.rounded_rectangle([cx0, cy0, cx1, cy1], radius=22, fill=WHITE,
                    outline=(232, 220, 210), width=2)
d.ellipse([cx0 + 26, cy0 + 28, cx0 + 40, cy0 + 42], fill=CORAL)
d.text((cx0 + 50, cy0 + 22), "LIVE TRANSCRIPT", font=F_SMALL, fill=CORAL)
d.text((cx0 + 26, cy0 + 62), "Speaker 1:  Ami kalke", font=F_CARD, fill=INK_SOFT)
d.text((cx0 + 26, cy0 + 94), "meeting-e asbo…", font=F_CARD, fill=INK_SOFT)
d.text((cx0 + 26, cy0 + 132), "Speaker 2:  …switching to", font=F_CARD, fill=INK_SOFT)
d.text((cx0 + 26, cy0 + 164), "English mid-sentence ✓", font=F_CARD, fill=INK_SOFT)
d.line([cx0 + 26, cy0 + 205, cx1 - 26, cy0 + 205], fill=(232, 220, 210), width=2)
d.text((cx0 + 26, cy0 + 218), "✓ Summary ready", font=F_CARD_B, fill=PURPLE)
d.text((cx0 + 26, cy0 + 218), "✓ Summary ready", font=F_CARD_B, fill=PURPLE)

# --- bullets (left, under headline) ---
by = 470
for line in ["Summary + action items right after the meeting",
             "Speaker labels · Ask Doppio with timestamps",
             "Audio never stored — transcribed live"]:
    d.text((x, by), "✓  " + line, font=F_BODY, fill=INK_SOFT)
    by += 40

# --- bottom dark band ---
d.rectangle([0, 600, W, H], fill=PURPLE)
d.text((60, 622), "FREE · 2 hours a month, no card",
       font=F_BODY_B, fill=WHITE)
d.text((60, 622), "FREE · 2 hours a month, no card",
       font=F_BODY_B, fill=WHITE)
right = "heydoppio.com/?ref=makefun"
rw = d.textlength(right, font=F_BODY_B)
d.text((W - 60 - rw, 622), right, font=F_BODY_B, fill=(244, 164, 126))

img.save("/home/hatch/workspace/makefun/u-tarekujjaman-make-a-doppio-poster-post-it-on-x-win-2-3ed42401-bot/poster.png")
img.save("/home/hatch/workspace/makefun/u-tarekujjaman-make-a-doppio-poster-post-it-on-x-win-2-3ed42401-poster.png")
print("saved poster.png", img.size)
