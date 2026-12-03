"""Bilgilen kaydırmalı post üretici.

Kullanım:  python3 carousel.py spec.json cikti_klasoru
spec.json örneği:
{
  "badge": "TEST ZAMANI",
  "cover_title": "6 kelime.\nKaçını doğru yazıyorsun?",
  "cover_sub": "Cevabını aklında tut, sonda bak.",
  "questions": [
    {"q": "Hangisi doğru?", "a": "herkes", "b": "herkez", "correct": "A", "note": ""}
  ],
  "outro_title": "Kaç tanesini\nbildin?",
  "outro_sub": "Puanını yorumlara yaz."
}
En fazla 7 soru (kapak + sorular + cevaplar + kapanış <= 10 sayfa).

Test dışı türler için "type": "cards" (kapak + 3-8 kart + kapanış <= 10 sayfa):
{
  "type": "cards",
  "badge": "BUNU BİLİYOR MUYDUN?",
  "cover_title": "...", "cover_sub": "...",
  "cards": [
    {"kicker": "BİLGİ 1", "title": "Kısa başlık", "body": "2-4 cümlelik açıklama"},
    {"kicker": "HATA 2", "wrong": "herkez", "right": "herkes", "body": "Neden?"}
  ],
  "outro_title": "Kaydet,\nsınavdan önce bak.",
  "outro_sub": "Bir arkadaşına gönder."
}
"wrong"/"right" alanları olan kart yanlış-doğru karşılaştırması olarak çizilir.
"""
import json, os, sys
from PIL import Image, ImageDraw, ImageFont

W, H = 1080, 1350
GRAPHITE = (38, 40, 44)
YELLOW = (245, 197, 24)
CREAM = (247, 243, 233)
GREY = (150, 152, 158)

def _find(cands):
    for c in cands:
        if os.path.exists(c):
            return c
    raise SystemExit("Font bulunamadı: " + ", ".join(cands))

FB = _find(["/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf",
            "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"])
FR = _find(["/usr/share/fonts/truetype/google-fonts/Poppins-Regular.ttf",
            "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"])

def font(size, bold=True):
    return ImageFont.truetype(FB if bold else FR, size)

def wrap(d, text, f, maxw):
    out = []
    for para in text.split("\n"):
        cur = ""
        for w in para.split(" "):
            t = (cur + " " + w).strip()
            if d.textlength(t, font=f) <= maxw:
                cur = t
            else:
                out.append(cur); cur = w
        out.append(cur)
    return out

def block(d, text, f, y, color, maxw=900, gap=1.2, center=True):
    for line in wrap(d, text, f, maxw):
        x = (W - d.textlength(line, font=f)) / 2 if center else 90
        d.text((x, y), line, font=f, fill=color)
        y += int(f.size * gap)
    return y

def fit(d, text, maxw, start, minimum, bold=True, lines=3):
    size = start
    while size > minimum:
        f = font(size, bold)
        if len(wrap(d, text, f, maxw)) <= lines:
            return f
        size -= 4
    return font(minimum, bold)

def logo(d, dark=True):
    d.rounded_rectangle((90, 80, 140, 120), 8, outline=GREY, width=4)
    d.rounded_rectangle((100, 70, 150, 110), 8, fill=YELLOW)
    d.text((170, 66), "bilgilen", font=font(44), fill=CREAM if dark else GRAPHITE)

def footer(d, i, n):
    f = font(34, False)
    d.text((90, H - 110), "@bilgilen.app", font=f, fill=GREY)
    s = f"{i}/{n}"
    d.text((W - 90 - d.textlength(s, font=f), H - 110), s, font=f, fill=GREY)

def cover(spec, i, n):
    im = Image.new("RGB", (W, H), GRAPHITE); d = ImageDraw.Draw(im)
    logo(d)
    badge = spec.get("badge", "TEST ZAMANI")
    bw = d.textlength(badge, font=font(36))
    d.rounded_rectangle((90, 300, 90 + bw + 60, 370), 35, fill=YELLOW)
    d.text((120, 306), badge, font=font(36), fill=GRAPHITE)
    f = fit(d, spec["cover_title"], 900, 96, 64, lines=4)
    y = block(d, spec["cover_title"], f, 430, CREAM, center=False, gap=1.15)
    if spec.get("cover_sub"):
        block(d, spec["cover_sub"], font(44, False), y + 40, YELLOW, center=False)
    d.text((90, H - 230), "Kaydır  >>", font=font(48), fill=CREAM)
    footer(d, i, n); return im

def question(no, item, i, n):
    im = Image.new("RGB", (W, H), CREAM); d = ImageDraw.Draw(im)
    logo(d, dark=False)
    d.text((90, 250), f"SORU {no}", font=font(44), fill=GREY)
    f = fit(d, item["q"], 900, 70, 46, lines=4)
    y = block(d, item["q"], f, 330, GRAPHITE, center=False)
    y = max(y + 80, 650)
    for letter in ("A", "B"):
        opt = item[letter.lower()]
        d.rounded_rectangle((90, y, W - 90, y + 170), 30, fill=GRAPHITE)
        d.ellipse((130, y + 40, 220, y + 130), fill=YELLOW)
        d.text((175 - d.textlength(letter, font=font(56)) / 2, y + 42), letter, font=font(56), fill=GRAPHITE)
        of = fit(d, opt, 700, 64, 36, lines=1)
        d.text((260, y + 85 - of.size * 0.62), opt, font=of, fill=CREAM)
        y += 210
    footer(d, i, n); return im

def answers(qs, i, n):
    im = Image.new("RGB", (W, H), GRAPHITE); d = ImageDraw.Draw(im)
    logo(d)
    d.text((90, 230), "CEVAPLAR", font=font(80), fill=YELLOW)
    y = 380
    step_note = 150 if len(qs) <= 6 else 128
    for k, it in enumerate(qs, 1):
        c = it["correct"].upper()
        d.text((90, y), f"{k}.", font=font(50), fill=GREY)
        d.text((180, y), f"{c} · {it[c.lower()]}", font=font(50), fill=CREAM)
        if it.get("note"):
            d.text((180, y + 64), it["note"], font=font(34, False), fill=GREY)
            y += step_note
        else:
            y += 105
    footer(d, i, n); return im

def card(item, i, n):
    im = Image.new("RGB", (W, H), CREAM); d = ImageDraw.Draw(im)
    logo(d, dark=False)
    d.text((90, 250), item.get("kicker", ""), font=font(44), fill=GREY)
    y = 340
    if "wrong" in item:
        for label, text, bg, fg in (("YANLIŞ", item["wrong"], (225, 221, 211), GREY),
                                     ("DOĞRU", item["right"], GRAPHITE, CREAM)):
            d.rounded_rectangle((90, y, W - 90, y + 190), 30, fill=bg)
            d.text((130, y + 22), label, font=font(34), fill=YELLOW if label == "DOĞRU" else GREY)
            of = fit(d, text, 820, 64, 36, lines=1)
            ty = y + 120 - of.size * 0.62
            d.text((130, ty), text, font=of, fill=fg)
            if label == "YANLIŞ":
                tw = d.textlength(text, font=of)
                my = int(ty + of.size * 0.62)
                d.line((125, my, 135 + tw, my), fill=GREY, width=6)
            y += 220
        y += 30
    else:
        f = fit(d, item["title"], 900, 76, 48, lines=3)
        y = block(d, item["title"], f, y, GRAPHITE, center=False, gap=1.15) + 40
        d.rectangle((90, y, 190, y + 10), fill=YELLOW); y += 60
    body = item.get("body", "")
    if body:
        room = H - 160 - y
        size = 48
        while size > 32:
            bf = font(size, False)
            if len(wrap(d, body, bf, 900)) * int(size * 1.35) <= room:
                break
            size -= 2
        block(d, body, font(size, False), y, GRAPHITE, center=False, gap=1.35)
    footer(d, i, n); return im

def outro(spec):
    im = Image.new("RGB", (W, H), YELLOW); d = ImageDraw.Draw(im)
    y = block(d, spec["outro_title"], font(84), 380, GRAPHITE, gap=1.15)
    block(d, spec.get("outro_sub", ""), font(46, False), y + 50, GRAPHITE)
    d.rounded_rectangle((200, 1000, W - 200, 1110), 55, fill=GRAPHITE)
    t = "Bilgilen yakında"
    d.text(((W - d.textlength(t, font=font(46))) / 2, 1022), t, font=font(46), fill=YELLOW)
    t2 = "App Store ve Google Play'de"
    d.text(((W - d.textlength(t2, font=font(36, False))) / 2, 1140), t2, font=font(36, False), fill=GRAPHITE)
    return im

def build(spec, out):
    if spec.get("type") == "cards":
        cs = spec["cards"]
        if not 3 <= len(cs) <= 8:
            raise SystemExit("3-8 kart olmalı")
        n = len(cs) + 2
        slides = [cover(spec, 1, n)] + [card(c, k + 2, n) for k, c in enumerate(cs)] + [outro(spec)]
        os.makedirs(out, exist_ok=True)
        for k, im in enumerate(slides, 1):
            im.save(os.path.join(out, f"{k:02d}.jpg"), "JPEG", quality=90)
        print(f"{len(slides)} sayfa -> {out}"); return
    qs = spec["questions"]
    if not 2 <= len(qs) <= 7:
        raise SystemExit("2-7 soru olmalı")
    n = len(qs) + 3
    slides = [cover(spec, 1, n)]
    slides += [question(k, q, k + 1, n) for k, q in enumerate(qs, 1)]
    slides.append(answers(qs, n - 1, n))
    slides.append(outro(spec))
    os.makedirs(out, exist_ok=True)
    for k, im in enumerate(slides, 1):
        im.save(os.path.join(out, f"{k:02d}.jpg"), "JPEG", quality=90)
    print(f"{len(slides)} sayfa -> {out}")

if __name__ == "__main__":
    build(json.load(open(sys.argv[1], encoding="utf-8")), sys.argv[2])
