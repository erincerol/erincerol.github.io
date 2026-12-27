#!/usr/bin/env python3
"""Shared studio constants and helpers for the eritech.studio generators.

Imported by gen_tools.py (calculators) and gen_apps.py (app landing pages) so the
palettes, store-link tagging and OG rendering can never drift apart between them.
"""
import html
import json
import os
import re

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOMAIN = "https://eritech.studio"

BRAND = "Eritech Studios"
ORG_ID = DOMAIN + "/#organization"
ORG_REF = {"@type": "Organization", "@id": ORG_ID, "name": BRAND, "url": DOMAIN + "/"}
SITE_LASTMOD = "2026-10-28"

PREMIUM_NOTE = "Premium your way: a subscription, or a one-time purchase that&rsquo;s yours forever"
PREMIUM_OFFER = {"@type": "Offer", "price": "0", "priceCurrency": "GBP",
                 "description": "Free to download. Premium is available as a subscription or a one-time purchase."}


TITLE_LIMIT = 65
TITLE_SUFFIX = " | " + BRAND


def fit_title(title):
    if title.endswith(TITLE_SUFFIX) and len(html.unescape(title)) > TITLE_LIMIT:
        return title[:-len(TITLE_SUFFIX)]
    return title


def plain_text(fragment):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", fragment))).strip()


def jsonld_script(data):
    body = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
    return '<script type="application/ld+json">\n' + body + '\n</script>'


def breadcrumb(*trail):
    return {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": name, "item": url}
        for i, (name, url) in enumerate(trail)]}

CF_SNIPPET = """<!-- Cloudflare Web Analytics --><script type='module' src='https://static.cloudflareinsights.com/beacon.min.js' data-cf-beacon='{"token": "438cd0e70d5a4d39a4ec168956408116"}'></script><!-- End Cloudflare Web Analytics -->"""

# Per-app palettes. These are the APPS' own colours, not the studio brand —
# the studio accent (#7A3B24) never appears here.
PALETTES = {
    "bakelog":   dict(bg="#FDFBF7", surface="#FFFFFF", text="#2C2523", muted="#7A716B", accent="#A4552F", line="#E5E0D8", on="#FFFFFF"),
    "kohii":     dict(bg="#FAF7F2", surface="#FFFFFF", text="#4A2C1A", muted="#7A6A5A", accent="#8F5E1B", line="#E0D5C5", on="#FFFFFF"),
    "cellar":    dict(bg="#15171A", surface="#1E2126", text="#EDEDED", muted="#8E97A0", accent="#D4B595", line="#2A2E35", on="#15171A"),
    "leaflet":   dict(bg="#0D1F0F", surface="#142B16", text="#F1F8F1", muted="#8FAF8F", accent="#4CAF50", line="#1E3320", on="#0D1F0F"),
    "warranty":  dict(bg="#10161D", surface="#18202A", text="#E8EDF2", muted="#8A97A6", accent="#5FA8D3", line="#232E3B", on="#10161D"),
    # Travel Binder: Paper/Kraft/Ink Navy/Stamp Red per ASSETS_BRIEF §2. `muted` is Faded Ink
    # darkened (#8A8273 -> #6F6857) to clear WCAG AA on Paper; app tokens are unaffected.
    "travelbinder": dict(bg="#F7F3EB", surface="#EDE3D2", text="#22314A", muted="#6F6857", accent="#C2442D", line="#D9CDB8", on="#F7F3EB"),
    "themachine": dict(bg="#1A1816", surface="#25221F", text="#E9E1D2", muted="#B3A998", accent="#B8925A", line="#3B3631", on="#1A1816"),
}

# ---------------------------------------------------------------- store links

APPSTORE_BADGE_IMG = "https://tools.applemediaservices.com/api/badges/download-on-the-app-store/black/en-us"
PLAY_BADGE_IMG = "https://play.google.com/intl/en_us/badges/static/images/badges/en_badge_web_generic.png"
APPLE_PROVIDER_TOKEN = "129172097"  # account-wide, from App Analytics campaign link generator

def play_badge(pkg, campaign, medium="calculator"):
    return ('<a class="badge-play" href="https://play.google.com/store/apps/details?id=' + pkg +
            '&amp;referrer=utm_source%3Dsite%26utm_medium%3D' + medium + '%26utm_campaign%3D' + campaign +
            '" rel="noopener"><img src="' + PLAY_BADGE_IMG + '" alt="Get it on Google Play"></a>')

def ios_badge(app_id, campaign, prefix="calc", ppid=None):
    cpp = ('ppid=' + ppid + '&amp;') if ppid else ''
    return ('<a class="badge-appstore" href="https://apps.apple.com/app/id' + app_id +
            '?' + cpp + 'pt=' + APPLE_PROVIDER_TOKEN + '&amp;ct=' + prefix + '_' + campaign +
            '&amp;mt=8" rel="noopener"><img src="' + APPSTORE_BADGE_IMG +
            '" alt="Download on the App Store"></a>')

# ---------------------------------------------------------------- OG images

from PIL import Image, ImageDraw, ImageFont

OG_DIR = os.path.join(REPO, "assets", "og")
os.makedirs(OG_DIR, exist_ok=True)
TITLE_FONT = ImageFont.truetype("/System/Library/Fonts/Supplemental/Georgia Bold.ttf", 78)
SUB_FONT = ImageFont.truetype("/System/Library/Fonts/Supplemental/Georgia.ttf", 34)
WHISPER_FONT = ImageFont.truetype("/System/Library/Fonts/Supplemental/Georgia Italic.ttf", 44)

def _wrap(d, text, font):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) > 1010:
            lines.append(cur); cur = w
        else:
            cur = t
    lines.append(cur)
    return lines

def og_image(fname, title, pal, kicker="Free tool  ·  eritech.studio/tools", sub=None, bar=True, rule=False):
    img = Image.new("RGB", (1200, 630), pal["bg"])
    d = ImageDraw.Draw(img)
    if bar:
        d.rectangle([0, 0, 22, 630], fill=pal["accent"])
    if rule:
        d.rectangle([90, 490, 1110, 491], fill=pal["line"])
    lines = _wrap(d, title, TITLE_FONT)
    sub_lines = _wrap(d, sub, WHISPER_FONT) if sub else []
    y = 315 - (len(lines) * 96 + len(sub_lines) * 58 + (24 if sub_lines else 0)) // 2 - 40
    for ln in lines:
        d.text((90, y), ln, font=TITLE_FONT, fill=pal["text"])
        y += 96
    y += 24
    for ln in sub_lines:
        d.text((90, y), ln, font=WHISPER_FONT, fill=pal["accent"])
        y += 58
    d.text((90, 520), kicker, font=SUB_FONT, fill=pal["muted"])
    img.save(os.path.join(OG_DIR, fname), "PNG")
    print("wrote assets/og/" + fname)

# ---------------------------------------------------------------- the apps

# Single source of truth for app identity, used by both generators and the sitemap.
# `web_accent` is the app's colour as used on cream site chrome (index cards, group
# markers) — darker than some in-app accents so it holds contrast on #FAF7F2.
APPS = [
    dict(slug="travel-binder", web_accent="#22314A", name="The Travel Binder", full="The Travel Binder: Trip Planner", palette="travelbinder",
         app_id="6797601401", pkg="com.eritech.travelbinder", privacy="travel-binder.html", category="TravelApplication",
         tools=["packing-list-generator", "japan-trip-cost-calculator"]),
    dict(slug="the-bake-log", web_accent="#A4552F", name="The Bake Log", full="The Bake Log: Sourdough Baker", palette="bakelog",
         app_id="6790971986", pkg="com.eritech.thebakelog", privacy="the-bake-log.html", category="LifestyleApplication",
         tools=["sourdough-hydration-calculator", "bakers-percentage-calculator", "starter-feeding-ratio-calculator", "dough-temperature-calculator", "pizza-dough-calculator"]),
    dict(slug="kohii", web_accent="#8F5E1B", name="Kohii", full="Kohii — The Barista Log", palette="kohii",
         app_id="6790972283", pkg="com.eritech.kohii", privacy="kohii.html", category="LifestyleApplication",
         tools=["coffee-ratio-calculator", "espresso-ratio-calculator", "coffee-freshness-calculator"]),
    dict(slug="cellar-book", web_accent="#722F37", name="Cellar Book", full="Cellar Book: Wine Cellar Log", palette="cellar",
         app_id="6796370046", pkg="com.eritech.cellarbook", privacy="cellar-book.html", category="LifestyleApplication",
         tools=["wine-drink-window-calculator", "wine-cellar-value-calculator", "wine-pairing"],
         guides=["from-cellartracker"]),
    dict(slug="leaflet", web_accent="#2E7D32", name="Leaflet", full="Leaflet: Plant Care & Watering", palette="leaflet",
         app_id="6796375617", pkg="com.eritech.leaflet", privacy="leaflet.html", category="LifestyleApplication",
         tools=["plant-watering-calculator"]),
    dict(slug="warranty-box", web_accent="#2F6E9E", name="Warranty Box", full="Warranty Box — Track Expiry", palette="warranty",
         app_id="6790972644", pkg="com.eritech.warrantybox", privacy="warranty-box.html", category="UtilitiesApplication",
         tools=["uk-return-rights-checker"]),
    dict(slug="the-machine", kind="game", web_accent="#8A5F1F", name="The Machine", full="The Machine: Factory Builder", palette="themachine",
         app_id="6839635236", pkg="com.eritech.themachine", privacy="the-machine.html", category="GameApplication",
         tools=[]),
]

ACCENT_BY_APP = {a["name"]: a["web_accent"] for a in APPS}

GUIDES = [
    dict(slug="dial-in-espresso", app="kohii", published="2026-10-28",
         h1="How to dial in espresso: sour, bitter, and what to change",
         blurb="Sour, bitter or thin &mdash; what each taste means and which one thing to change next.",
         tools=["espresso-ratio-calculator", "coffee-ratio-calculator", "coffee-freshness-calculator"]),
    dict(slug="return-windows", app="warranty-box", published="2026-10-28",
         h1="How long do you have to return something? Return windows by retailer (UK &amp; US)",
         tab="How long do you have to return something? UK & US by retailer",
         blurb="The legal baseline in the UK and US, and each big retailer&rsquo;s own window, with sources.",
         tools=["uk-return-rights-checker"]),
]


APP_GUIDES = {
    ("cellar-book", "from-cellartracker"): ("Moving from CellarTracker to Cellar Book",
                                            "Bring your CellarTracker list across in one import, with a preview first."),
}


def guide_links():
    links = [("/guides/%s/" % g["slug"], g["h1"], g["blurb"]) for g in GUIDES]
    links += [("/apps/%s/%s/" % key, title, blurb) for key, (title, blurb) in APP_GUIDES.items()]
    return links
