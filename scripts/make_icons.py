#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate the OrsayTube launcher, web and Samsung widget icons."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

NAVY = "#0A1832"
YELLOW = "#FED523"
FONT_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FONT_R = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

SS = 4  # süper örnekleme çarpanı


def draw_triangle(d, cx, cy, w, h):
    """Sarı oynat üçgeni — KÖŞE NOKTASI YOK, düz temiz poligon.
    Geometri eski ikonla birebir aynı (cx=0.54, w=0.52, h=0.40 oranı)."""
    x0 = cx - w * 0.45
    tri = [(x0, cy - h / 2), (x0, cy + h / 2), (cx + w * 0.55, cy)]
    d.polygon(tri, fill=YELLOW)


def app_icon(size):
    """Kare uygulama ikonu: koyu squircle + sarı üçgen. NOKTASIZ."""
    S = size * SS
    img = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    r = int(S * 0.22)
    d.rounded_rectangle([0, 0, S - 1, S - 1], radius=r, fill=NAVY)
    draw_triangle(d, S * 0.54, S * 0.5, S * 0.52, S * 0.40)
    return img.resize((size, size), Image.LANCZOS)


def widget_icon(w, h):
    """Samsung Orsay widget ikonu: koyu yuvarlatılmış dikdörtgen + üçgen.
    Oranlar eski ikondan ölçüldü (üçgen ~%58 genişlik, ~%44 yükseklik)."""
    W, H = w * SS, h * SS
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    r = int(min(W, H) * 0.18)
    d.rounded_rectangle([0, 0, W - 1, H - 1], radius=r, fill=NAVY)
    draw_triangle(d, W * 0.56, H * 0.50, W * 0.58, H * 0.44)
    return img.resize((w, h), Image.LANCZOS)


def tv_banner():
    """Android TV banner 320x180 — 'OrsayTube' + sarı rozet.
    Eski banner'daki sağ kenar metin taşması da giderildi."""
    W, H = 320, 180
    img = Image.new("RGB", (W, H), NAVY)
    d = ImageDraw.Draw(img)

    # sarı rozet + lacivert üçgen (eskiyle aynı konut/boyut)
    cx, cy, r = 52, 90, 34
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=YELLOW)
    d.polygon([(cx - 11, cy - 16), (cx - 11, cy + 16), (cx + 18, cy)],
              fill=NAVY)

    # başlık — 44px sığmıyorsa otomatik küçült (taşma olmasın)
    title = "OrsayTube"
    size = 44
    while size > 28:
        f1 = ImageFont.truetype(FONT_B, size)
        bb = d.textbbox((0, 0), title, font=f1)
        if 100 + (bb[2] - bb[0]) <= W - 10:
            break
        size -= 2
    d.text((100, 55), title, font=f1, fill=(244, 244, 244))

    # alt satır: sarı 'TV' + gri açıklama (sığan uzunlukta)
    f2 = ImageFont.truetype(FONT_R, 22)
    d.text((102, 110), "TV", font=f2, fill=YELLOW)
    desc = "· YouTube, telefondan"
    caption_font = ImageFont.truetype(FONT_R, 16)
    d.text((143, 114), desc, font=caption_font, fill="#a8b4c8")
    return img


def main():
    root = Path(__file__).resolve().parents[1]
    mobile = root / "mobile"
    www = mobile / "assets/www"
    sizes = {"mdpi": 48, "hdpi": 72, "xhdpi": 96, "xxhdpi": 144, "xxxhdpi": 192}
    for density, size in sizes.items():
        app_icon(size).save(mobile / "res" / ("mipmap-" + density) / "ic_launcher.png")
    app_icon(512).save(www / "img/icon-512.png")
    for w, h in [(85, 70), (95, 78), (106, 87), (115, 95)]:
        icon = widget_icon(w, h)
        for folder in [root / "samsung-widget/icon", www / "widget/_src/icon"]:
            icon.save(folder / ("icon_%d_%d.png" % (w, h)))
    out = mobile / "out"
    out.mkdir(exist_ok=True)
    tv_banner().save(out / "banner.png")


if __name__ == "__main__":
    main()
