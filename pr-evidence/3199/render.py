#!/usr/bin/env python3
"""Render before/after /link screenshots for feed#3199 from real screen strings
(AuthScreens.tsx LinkScreen/DeviceApproveForm @ f265b8c) and real helper outputs
(probe.mjs). Code-driven render, labelled as such on the image."""
import json
from PIL import Image, ImageDraw, ImageFont

probe = json.load(open("probe-output.json"))
F = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FM = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"
W, H = 880, 620
BG, CARD, BORDER, FG, MUTED, ERR_BG, ERR_FG, OK_FG, BTN = (
    (245, 245, 245), (255, 255, 255), (210, 210, 210), (20, 20, 20),
    (110, 110, 110), (254, 242, 242), (185, 28, 28), (22, 101, 52), (20, 20, 20))


def font(p, s):
    return ImageFont.truetype(p, s)


def wrap(d, text, f, maxw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=f) <= maxw:
            cur = t
        else:
            lines.append(cur); cur = w
    if cur:
        lines.append(cur)
    return lines


def panel(mode):
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, 53], fill=CARD)
    d.line([0, 53, W, 53], fill=BORDER)
    d.text((24, 16), "Pair AI Agent", font=font(FB, 17), fill=FG)
    d.text((W - 330, 18), f"/link  ·  {mode.upper()}  ·  pending code ABCD-EFGH",
           font=font(FM, 12), fill=MUTED)
    x0, y0, x1 = 190, 90, 690
    d.rounded_rectangle([x0, y0, x1, H - 60], radius=12, fill=CARD, outline=BORDER)
    x, y = x0 + 24, y0 + 22
    d.text((x, y), "Pair your AI agent", font=font(FB, 17), fill=FG); y += 30
    for ln in wrap(d, "Enter the pairing code displayed by your agent to inspect its name and requested permissions before approving.", font(F, 13), x1 - x0 - 48):
        d.text((x, y), ln, font=font(F, 13), fill=MUTED); y += 19
    y += 10
    if mode == "before":
        d.rounded_rectangle([x, y, x1 - 24, y + 34], radius=8, fill=ERR_BG, outline=(254, 202, 202))
        d.text((x + 12, y + 9), "Pairing code not found or expired.", font=font(F, 13), fill=ERR_FG)
        y += 48
    d.text((x, y), "Pairing code", font=font(FB, 13), fill=FG); y += 22
    d.rounded_rectangle([x, y, x1 - 140, y + 38], radius=8, fill=CARD, outline=BORDER)
    d.text((x + 12, y + 10), "ABCDEFGH", font=font(FM, 15), fill=FG)
    d.rounded_rectangle([x1 - 128, y, x1 - 24, y + 38], radius=8, fill=CARD, outline=BORDER)
    d.text((x1 - 108, y + 10), "Look up", font=font(F, 13), fill=FG)
    y += 56
    if mode == "before":
        d.text((x, y), "lookup query sent: ABCDEFGH  ->  no exact match", font=font(FM, 12), fill=ERR_FG)
    else:
        d.line([x, y, x1 - 24, y], fill=BORDER); y += 16
        d.text((x, y), "Example Agent", font=font(FB, 14), fill=FG)
        d.rounded_rectangle([x1 - 140, y - 2, x1 - 24, y + 20], radius=6, outline=BORDER)
        d.text((x1 - 132, y + 2), "Single agent", font=font(F, 11), fill=MUTED)
        y += 24
        d.text((x, y), "Code ABCD-EFGH", font=font(FM, 12), fill=MUTED); y += 30
        d.text((x, y), "lookup query sent: ABCD-EFGH  ->  pending code resolved", font=font(FM, 12), fill=OK_FG)
        y += 26
        d.rounded_rectangle([x, y, x + 150, y + 38], radius=8, fill=BTN)
        d.text((x + 18, y + 10), "Approve agent", font=font(F, 13), fill=(255, 255, 255))
        d.rounded_rectangle([x + 162, y, x + 230, y + 38], radius=8, outline=BORDER)
        d.text((x + 182, y + 10), "Deny", font=font(F, 13), fill=FG)
    d.text((24, H - 34), "Code-driven render: real LinkScreen strings + real canonicalDeviceUserCode output (probe.mjs). Not a live-app capture.",
           font=font(F, 11), fill=MUTED)
    return img


before, after = panel("before"), panel("after")
before.save("link-before.png"); after.save("link-after.png")
both = Image.new("RGB", (W * 2 + 12, H), (255, 255, 255))
both.paste(before, (0, 0)); both.paste(after, (W + 12, 0))
both.save("link-before-after.png")
print("saved link-before.png link-after.png link-before-after.png")
print(json.dumps(probe))
