#!/usr/bin/env python3
"""Generate eritech.studio /apps/<slug>/ landing pages.

Each page is both an app landing page (ASO support — it captures "<thing> app"
searches and funnels them to the stores with tagged links) and a topic hub for
that app's subject, linking out to the free calculators on the same theme.
"""
import os, sys
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from brand import (REPO, DOMAIN, CF_SNIPPET, PALETTES, APPS, GUIDES,
                   BRAND, ORG_REF, PREMIUM_NOTE, PREMIUM_OFFER, plain_text, jsonld_script, breadcrumb,
                   play_badge, ios_badge, og_image, SITE_LASTMOD, fit_title, guide_links)

TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>@@TAB_TITLE@@</title>
<meta name="description" content="@@META_DESC@@">
<link rel="canonical" href="@@DOMAIN@@/apps/@@SLUG@@/">
<meta property="og:type" content="website">
<meta property="og:site_name" content="@@BRAND@@">
<meta property="og:title" content="@@NAME@@">
<meta property="og:description" content="@@META_DESC@@">
<meta property="og:url" content="@@DOMAIN@@/apps/@@SLUG@@/">
<meta property="og:image" content="@@DOMAIN@@/assets/og/app-@@SLUG@@.png">
<meta name="twitter:card" content="summary_large_image">
<meta name="apple-itunes-app" content="app-id=@@APPID@@, app-argument=@@DOMAIN@@/apps/@@SLUG@@/">
<link rel="icon" href="/favicon.ico" sizes="32x32">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
@@CF@@
<style>
:root{--bg:@@BG@@;--surface:@@SURFACE@@;--text:@@TEXT@@;--muted:@@MUTED@@;--accent:@@ACCENT@@;--line:@@LINE@@;--on-accent:@@ON@@}
*{box-sizing:border-box}
body{font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;background:var(--bg);color:var(--text);margin:0;line-height:1.6}
main{max-width:680px;margin:0 auto;padding:0 20px 40px}
.crumb{max-width:680px;margin:0 auto;padding:18px 20px;font-size:.9rem;color:var(--muted)}
.crumb a,.crumb a:visited{color:var(--muted);text-decoration:underline;text-underline-offset:2px;text-decoration-thickness:1px}
.crumb a:hover{color:var(--accent)}
.crumb span{margin:0 8px}
h1{font-family:Georgia,"Times New Roman",serif;font-size:2.1rem;line-height:1.2;margin:10px 0 6px}
.lede{color:var(--muted);margin:0 0 26px;font-size:1.05rem}
h2{font-family:Georgia,"Times New Roman",serif;font-size:1.3rem;margin:34px 0 10px}
p{margin:0 0 14px}
a,a:visited{color:var(--accent);text-decoration:underline;text-underline-offset:2px;text-decoration-thickness:1px}
.badges{display:flex;align-items:center;gap:6px;flex-wrap:wrap;margin:0 0 8px}
.badges a img{display:block}
.badge-appstore img{height:52px}
.badge-play img{height:78px;margin:-13px}
.feat{background:var(--surface);border:1px solid var(--line);border-radius:14px;padding:20px 24px;margin:26px 0}
.feat ul{margin:0;padding-left:20px}
.feat li{margin-bottom:9px}
.feat li:last-child{margin-bottom:0}
.tools{list-style:none;padding:0;margin:0}
.tools li{margin-bottom:9px}
.tools a{display:block;padding:12px 16px;background:var(--surface);border:1px solid var(--line);border-left:4px solid var(--accent);border-radius:10px;text-decoration:none}
.tools a:hover{border-color:var(--accent)}
.tools a{position:relative;padding-right:40px}
.tools a::after{content:"";position:absolute;right:17px;top:50%;width:7px;height:7px;border-right:2px solid var(--accent);border-bottom:2px solid var(--accent);transform:translateY(-50%) rotate(-45deg);opacity:.55;transition:transform .15s ease,opacity .15s ease}
.tools a:hover::after{transform:translate(4px,-50%) rotate(-45deg);opacity:1}
.tools strong{display:block;color:var(--text)}
.tools span{font-size:.9rem;color:var(--muted)}
.note{font-size:.88rem;color:var(--muted)}
footer{max-width:680px;margin:30px auto 0;padding:20px;border-top:1px solid var(--line);color:var(--muted);font-size:.85rem}
footer a,footer a:visited{color:var(--muted);text-decoration:underline;text-underline-offset:2px}
</style>
@@JSONLD@@
</head>
<body>
<nav class="crumb"><a href="/">@@BRAND@@</a><span>/</span><a href="/apps/">Apps</a></nav>
<main>
<h1>@@H1@@</h1>
<p class="lede">@@LEDE@@</p>
<div class="badges">@@BADGES@@</div>
<p class="note">Free to download &middot; @@PREMIUM@@</p>
@@INTRO@@
<div class="feat">
<h2 style="margin-top:0">What it does</h2>
<ul>
@@FEATURES@@
</ul>
</div>
@@BODY@@
<h2>Free tools on this theme</h2>
<ul class="tools">
@@TOOLS@@
</ul>
@@GUIDES@@<h2>Privacy</h2>
<p>Everything you enter in @@NAME@@ stays on your device, with no account and no server of ours. The only copy that leaves it is the app's backup in your own iCloud Drive or Google Drive, which we never see. Anonymous crash reports and usage statistics help us improve the app; the full <a href="/privacy-policies/@@PRIVACY@@">privacy policy</a> lists exactly what is collected.</p>
</main>
<footer>
<p><a href="/">@@BRAND@@</a> &middot; <a href="/apps/">All apps</a> &middot; <a href="/tools/">Free tools</a> &middot; <a href="/guides/">Guides</a> &middot; <a href="mailto:contact@eritech.studio">contact@eritech.studio</a></p>
<p>Google Play and the Google Play logo are trademarks of Google LLC. Apple and the Apple logo are trademarks of Apple Inc.</p>
</footer>
<script>
(function(){
var q=new URLSearchParams(location.search),src=q.get("utm_source");
if(!src)return;
var ios=document.querySelector(".badge-appstore"),play=document.querySelector(".badge-play");
var content=q.get("utm_content"),ct=content?(src+"_"+content).toLowerCase().replace(/[^a-z0-9]+/g,"_").replace(/^_+|_+$/g,""):src+"_@@SLUG_U@@";
if(ios){var a=new URL(ios.href);a.searchParams.set("ct",ct.slice(0,40));ios.href=a.href}
if(play){var p=new URL(play.href),r=new URLSearchParams();
["utm_source","utm_medium","utm_campaign","utm_content"].forEach(function(k){var v=q.get(k);if(v)r.set(k,v)});
p.searchParams.set("referrer",r.toString());play.href=p.href}
})();
</script>
</body>
</html>
"""

ITEM_LINKS = {
    "leaflet": ["plant-watering-calculator/monstera", "plant-watering-calculator/pothos", "plant-watering-calculator/snake-plant"],
    "travel-binder": ["packing-list-generator/japan-winter", "packing-list-generator/japan-spring"],
}

TOOL_META = {
    "sourdough-hydration-calculator": ("Sourdough Hydration Calculator", "Flour, water and starter in — true hydration % out."),
    "bakers-percentage-calculator": ("Baker's Percentage Calculator", "Scale any bread formula from flour or dough weight."),
    "starter-feeding-ratio-calculator": ("Starter Feeding Ratio Calculator", "1:1:1, 1:2:2, 1:5:5 — feed amounts and peak times."),
    "pizza-dough-calculator": ("Pizza Dough Calculator", "Neapolitan, New York, Roman or Detroit — exact weights."),
    "dough-temperature-calculator": ("Dough Temperature Calculator", "Hit a target dough temperature via the water."),
    "wine-cellar-value-calculator": ("Wine Cellar Value Calculator", "Count by tier — total, average, replacement figure."),
    "coffee-ratio-calculator": ("Coffee Ratio Calculator", "Coffee-to-water ratios for every brew method."),
    "espresso-ratio-calculator": ("Espresso Ratio Calculator", "Dose, yield, ratio — enter any two, solve the third."),
    "coffee-freshness-calculator": ("Coffee Freshness Calculator", "Roast date in, peak drinking window out."),
    "wine-drink-window-calculator": ("Wine Drink Window Calculator", "Style and vintage in — ageing, ready, or fading."),
    "wine-pairing": ("Wine Pairing Finder", "Pick what's for dinner — the wines that sit well with it."),
    "plant-watering-calculator": ("Plant Watering Calculator", "Watering intervals by species, season and light."),
    "uk-return-rights-checker": ("UK Return Rights Checker", "Which legal return or refund window you're in."),
    "packing-list-generator": ("Packing List Generator", "Trip length and climate in — a list with quantities."),
    "plant-watering-calculator/monstera": ("How often should I water a Monstera?", "Every 7–10 days in spring and summer, once the top 5 cm is dry."),
    "plant-watering-calculator/pothos": ("How often should I water a pothos?", "Every 7–10 days in spring and summer, once the top third is dry."),
    "plant-watering-calculator/snake-plant": ("How often should I water a snake plant?", "Every 14–21 days in spring and summer, and only when the pot is dry."),
    "packing-list-generator/japan-winter": ("Japan packing list for December", "Fourteen nights, December to February: layers, slip-off shoes, IC card and cash."),
    "packing-list-generator/japan-spring": ("Japan packing list for cherry blossom season", "Ten nights in March or April: light layers, rain cover and a pollen mask."),
    "japan-trip-cost-calculator": ("Japan Trip Cost Calculator", "Nights and style in — a line-by-line budget."),
}

CONTENT = {
"kohii": dict(
    h1="Kohii &mdash; the barista log",
    tab="Kohii — Coffee & Espresso Journal App | Eritech Studios",
    lede="A brew journal for people who dial in. Espresso, pour-over, AeroPress, moka and cold brew, all logged offline.",
    desc="Dial in faster by logging every brew. Kohii is a coffee and espresso journal app for dose, yield, time, grind and bean freshness &mdash; offline.",
    features=["Log dose, yield, time, grind and a live brew ratio for every cup",
              "Every method — espresso, V60, Chemex, AeroPress, moka, French press, cold brew",
              "Rate acidity, bitterness, sweetness and body, then one-tap &ldquo;Brew Again&rdquo; your best shot",
              "Track beans by roaster, origin and roast date, with freshness worked out for you",
              "Fully offline, no account"],
    intro="<p>Most coffee notes live in three different places at once &mdash; a note on your phone, a photo of a bag, and whatever you can remember about the grind setting you were on last week. Kohii exists because a dial-in only converges if you can see what you changed last time.</p>",
    body="""<h2>Why logging a brew changes the coffee</h2>
<p>Dialling in is a search problem. Three variables move the cup &mdash; the ratio of coffee to water, the grind, and the contact time &mdash; and each one pulls the others around. Change two at once and you learn nothing, because you cannot attribute the result. Change one, write down what you did, and taste: that is the whole method, and it works far faster than any amount of reading.</p>
<p>The awkward part is that it depends on remembering yesterday. A shot that ran sour at 18&nbsp;g in and 36&nbsp;g out over 22 seconds tells you to grind finer, but only if you can recall those numbers exactly. That is the entire reason a brew log exists, and why a bag of expensive coffee is often wasted on rediscovering something you had already worked out a fortnight earlier.</p>
<h2>Freshness is a variable too</h2>
<p>The other thing a log surfaces is that beans move under you. Coffee needs to rest after roasting &mdash; roughly ten days for espresso, less for filter &mdash; and it then holds a peak for a few weeks before the aromatics fade. A recipe that was perfect on day fourteen will taste flat on day fifty, and if you are not tracking the roast date it looks like your technique regressed. It did not; the coffee got older. Kohii tracks that from the roast date, and there is a free <a href="/tools/coffee-freshness-calculator/">coffee freshness calculator</a> here if you just want to check a bag.</p>
<h2>Offline, because a kitchen is not a spreadsheet</h2>
<p>Everything lives on your phone. No account to make, no sync to fail, nothing to lose when a service shuts down &mdash; and it works fine in a cafe basement with no signal.</p>"""),

"the-bake-log": dict(
    h1="The Bake Log &mdash; sourdough, tracked",
    tab="The Bake Log — Sourdough Starter Tracker App | Eritech Studios",
    lede="A baking journal for sourdough. Starter feedings that actually remind you, guided bakes, and a record of every loaf.",
    desc="Never miss a starter feed. The Bake Log is a sourdough starter tracker app with feeding reminders, guided bakes and a record of every loaf, offline.",
    features=["Feeding reminders that fire even when the phone is locked or has rebooted",
              "Multiple starters, each with its own schedule and feeding history",
              "Guided bakes that walk a whole day — autolyse, coil folds, bulk fermentation, shaping",
              "Log hydration, flour blend, timings and crumb against every recipe",
              "Fully offline, no account"],
    intro="<p>Sourdough runs on timing, and timing runs on memory. The Bake Log was built because a starter peaks whether or not you are paying attention, and a loaf you cannot reconstruct is a loaf you cannot repeat.</p>",
    body="""<h2>The starter is a schedule, not an ingredient</h2>
<p>A sourdough starter is a living culture on a clock. Feed it and it climbs, peaks, and falls, and the window where it is ripe enough to raise bread but not yet exhausted is a matter of hours &mdash; hours that shift with the feeding ratio and the temperature of your kitchen. Feed at 1:1:1 and it may peak in four; feed at 1:5:5 and it might take twelve. Neither is more correct, but using the wrong one for the day you have planned is why bakes fail for reasons that feel mysterious.</p>
<p>That is a reminder problem more than a baking problem, which is why feeding alerts are the core of the app rather than a feature bolted on. Work out your own ratios with the free <a href="/tools/starter-feeding-ratio-calculator/">starter feeding ratio calculator</a>.</p>
<h2>Hydration explains more failures than technique</h2>
<p>The second thing worth writing down is hydration &mdash; the water in a dough as a percentage of the flour. It is the number that decides whether a dough is firm and forgiving or slack and open, and it is also the number most often quoted wrongly, because a starter is itself flour and water and has to be counted. Two bakers following the same recipe can end up several points apart for exactly that reason. There is a free <a href="/tools/sourdough-hydration-calculator/">sourdough hydration calculator</a> that folds the starter in, and a <a href="/tools/bakers-percentage-calculator/">baker's percentage calculator</a> for scaling a formula to the tin you actually own.</p>
<h2>A record you can actually repeat</h2>
<p>The point of logging a bake is the loaf after next. Flour brand, hydration, room temperature, bulk time, how the crumb came out &mdash; kept together, those turn a good result into a repeatable one, and a bad one into information. It all stays on your device, offline, with no account.</p>"""),

"warranty-box": dict(
    h1="Warranty Box &mdash; a warranty tracker app for receipts and deadlines",
    tab="Warranty Box — Warranty & Receipt Tracker App | Eritech Studios",
    lede="A warranty tracker app for iPhone and Android &mdash; every receipt, warranty and return deadline in one place, with a reminder before the window closes.",
    desc="Never miss a return deadline or warranty expiry. Warranty Box is a warranty and receipt tracker app with reminders &mdash; offline, no account.",
    features=["Store receipts and product photos as proof of purchase",
              "Log serial numbers, retailers, purchase dates and prices",
              "Reminders before a return window or warranty period expires",
              "Group items by expiry so you can see what lapses next",
              "Fully offline, no account"],
    intro="<p>The moment you need a receipt is always months after you filed it somewhere sensible. Warranty Box exists because consumer rights are worth very little if you cannot prove when and where you bought the thing.</p>",
    body="""<h2>Your rights depend on paperwork you no longer have</h2>
<p>In the UK, the Consumer Rights Act 2015 gives you thirty days to reject a faulty item outright, and up to six years to pursue a remedy &mdash; with the burden of proof sitting on the retailer for the first six months. That is a genuinely strong position, and almost all of it rests on being able to evidence the purchase date and the seller. A faded till receipt in a drawer is the difference between a refund and a shrug.</p>
<p>Separately, buying online gives you fourteen days to change your mind under the Consumer Contracts Regulations &mdash; a right that does not exist for anything you bought in a shop, where returns are entirely the retailer's own policy. The two get conflated constantly. There is a free <a href="/tools/uk-return-rights-checker/">UK return rights checker</a> here that tells you which window a purchase is actually in.</p>
<h2>The deadline is the part that gets missed</h2>
<p>Almost nobody forgets that an appliance has a warranty. What they miss is that it ended last month. Return windows are measured in days and warranties in years, so both fail the same way &mdash; silently, with no prompt. Reminders before the window closes are the entire value, which is why the app schedules them per item.</p>
<h2>Your receipts never leave the device</h2>
<p>Receipts carry your name, your card's last digits and where you shop. That is exactly the sort of thing that should not sit on an app maker's server, so it never reaches ours: everything is stored locally, with no account, and the backup goes to your own iCloud Drive or Google Drive.</p>"""),

"cellar-book": dict(
    h1="Cellar Book &mdash; a private wine cellar tracker",
    tab="Cellar Book — Wine Cellar Tracker App | Eritech Studios",
    lede="What you own, what it is worth waiting for, and what is ready tonight.",
    desc="Know what to drink tonight and what to keep. Cellar Book is a wine cellar tracker app with drink windows, label photos and tasting notes, all offline.",
    features=["Track every bottle with vintage, producer, region and quantity",
              "Drink windows, so you can see what is ageing, ready or fading",
              "Label photos instead of a spreadsheet of names you will not recognise",
              "Tasting notes on the 100-point scale, kept per bottle",
              "An offline atlas of the regions your collection comes from",
              "Fully offline, no account"],
    intro="<p>A cellar is only an asset if you drink it at the right time. Cellar Book exists because the difference between a great bottle and an expensive disappointment is usually five years, not money.</p>",
    body="""<h2>The drink window is the whole problem</h2>
<p>Wine built for ageing follows an arc: tight and unforgiving when young, open and layered through the middle, then slowly drying out. The stretch in the middle &mdash; the drink window &mdash; is where the bottle repays what you paid for it. Miss the front of it and you waste the wine on tannin; miss the back and you are drinking the memory of fruit.</p>
<p>Structure sets that window. Tannin, acidity and sugar are preservatives, which is why a Barolo can improve for two decades while most supermarket reds are best within a year of release, and why vintage Port is barely awake at fifteen years. Producer and vintage move it further. There is a free <a href="/tools/wine-drink-window-calculator/">wine drink window calculator</a> here that gives a sensible range for a style and year.</p>
<h2>A collection outgrows memory faster than you expect</h2>
<p>Thirty bottles is roughly where a cellar stops being something you can hold in your head. After that you are guessing about what is in the back of the rack, buying duplicates of things you already have, and pulling the wrong bottle on the night it matters. A label photo solves recognition far better than a typed name, because that is how you actually remember wine.</p>
<p>If your cellar already lives in CellarTracker, it can come across in one import: <a href="/apps/cellar-book/from-cellartracker/">moving from CellarTracker to Cellar Book</a> shows how.</p>
<p>When the question is what to open with dinner, Cellar Book&rsquo;s Tonight screen narrows your own bottles to the ones that suit the dish. The same pairings are on the web in the free <a href="/tools/wine-pairing/">wine pairing finder</a>: what goes with <a href="/tools/wine-pairing/lamb/">lamb</a>, <a href="/tools/wine-pairing/fish/">fish</a>, <a href="/tools/wine-pairing/cheese/">cheese</a> or <a href="/tools/wine-pairing/spicy/">spicy food</a>.</p>
<h2>Yours alone</h2>
<p>What you own and what you paid is nobody else's business. Cellar Book keeps all of it on your device &mdash; no account, no server of ours, no marketplace quietly learning your buying habits.</p>"""),

"leaflet": dict(
    h1="Leaflet &mdash; plant care that remembers",
    tab="Leaflet — Plant Care & Watering Reminder App | Eritech Studios",
    lede="Watering and feeding schedules that actually remind you, and a photo timeline showing a year of growth in one scroll.",
    desc="Keep houseplants alive with reminders that fire. Leaflet is a plant care and watering reminder app with feeding schedules and a growth photo timeline.",
    features=["Watering and feeding schedules per plant, with reminders that fire",
              "A photo timeline per plant — a year of growth in one scroll",
              "Care history, repotting dates and adoption dates kept per plant",
              "A needs-care-today view so nothing gets quietly forgotten",
              "No AI identification — fully offline"],
    intro="<p>Houseplants rarely die of neglect in one dramatic moment. They die of a schedule that drifted. Leaflet is a care journal for people who already know what their plants are and want to keep them alive.</p>",
    body="""<h2>&ldquo;Water once a week&rdquo; kills more plants than forgetting</h2>
<p>It is the most repeated houseplant advice and the least useful, because thirst is not a property of the plant alone. It depends on light, on how warm and dry the room is, on pot size and material, and on whether the plant is growing or dormant. The same Monstera might want water every six days in a bright July window and every three weeks in a dim December corner. A fixed weekly schedule is therefore wrong for most of the year, and it is wrong in the dangerous direction &mdash; toward soil that never dries.</p>
<p>Overwatering is what actually does the damage. Most houseplants tolerate going too dry: they droop, you water, they recover. Constantly wet soil suffocates roots and invites rot, which is usually fatal by the time it is visible above the surface. There is a free <a href="/tools/plant-watering-calculator/">plant watering calculator</a> here that gives a starting interval by species, season and light &mdash; a starting point to check against the soil, not a rule.</p>
<h2>Growth is invisible day to day</h2>
<p>The other thing a journal gives you is proof that anything is happening. Plants move too slowly to notice, so a difficult year of adjusting light and watering can feel like no progress at all &mdash; until you put two photos side by side eleven months apart. That is also, in practice, the most shared thing anyone does with a plant app.</p>
<h2>No AI, deliberately</h2>
<p>Leaflet does not identify plants from a photo. It is built for people who already know what they own and want a record rather than a guess &mdash; and there is nothing to log into.</p>"""),

"travel-binder": dict(
    h1="The Travel Binder &mdash; the whole trip, offline",
    tab="The Travel Binder — Offline Trip Planner App | Eritech Studios",
    lede="Flights, hotels, bookings, documents, packing and a map of the whole trip. Works in aeroplane mode, in a country with no signal.",
    desc="Your whole trip, even with no signal. The Travel Binder is an offline trip planner app for flights, hotels, bookings, documents and packing lists.",
    features=["Every booking in one timeline — flights, trains, hotels, restaurants, activities",
              "A wishlist of places you can promote onto a day when you decide to go",
              "Packing lists and checklists with reminders before you travel",
              "Passports, insurance and rail passes kept in a document pocket",
              "Exports to PDF, Markdown, JSON and CSV — your plans are never locked in",
              "No account, works in aeroplane mode"],
    intro="<p>The moment you most need your itinerary is the moment you have no signal, no roaming and four percent battery. The Travel Binder was built out of a real trip run from a hand-made file of notes, and it assumes the network will not be there.</p>",
    body="""<h2>Offline is the feature, not a fallback</h2>
<p>Travel apps tend to treat connectivity as a given and offline as a degraded mode &mdash; and several put offline access behind a subscription, which is a strange thing to charge for at the exact moment the app is least able to help you. Landing in a new country is reliably the worst-connected hour of any trip: no local SIM yet, airport wifi behind a captive portal, and a queue where somebody wants to see your booking. Everything here is stored on the device, so the binder opens the same whether or not anything is reachable.</p>
<h2>Planning and travelling are two different jobs</h2>
<p>Before a trip you are collecting &mdash; a restaurant somebody mentioned, a shop worth the detour, a museum that needs booking a month ahead. That is a wishlist, not an itinerary, and forcing it onto a calendar too early is why plans feel brittle. Keeping candidates separate until you commit them to a day matches how people actually plan. Then, on the ground, you want the opposite: one day at a time, next thing highlighted.</p>
<h2>Your plans should outlive the app</h2>
<p>Exports run to PDF for printing, and Markdown, JSON and CSV for anything else &mdash; so an itinerary can move into Obsidian, Notion or a spreadsheet without being retyped. Two free tools here work whether or not you use the app: a <a href="/tools/packing-list-generator/">packing list generator</a> that sizes quantities to the trip, and a <a href="/tools/japan-trip-cost-calculator/">Japan trip cost calculator</a> for budgeting.</p>"""),
"the-machine": dict(
    h1="The Machine: a factory-builder that brings a dead world back",
    tab="The Machine: Factory Builder Game for iPhone & Android",
    og_title="The Machine: bring a dead world back",
    lede="Lay belts, build a factory and feed a great lantern until the world around it lives again.",
    desc="Lay belts, build a factory and feed a great lantern to bring a dead world back. An offline factory-builder for iPhone, iPad and Android.",
    note="Coming to iPhone, iPad and Android &middot; Free to play",
    features=["Lay belts and place machines, from the first gear to robots and hearts.",
              "Feed the Machine through eight stages. Each one brings a piece of the land back.",
              "House and feed your people. Every machine needs a worker.",
              "Hold the blight back with beacons, and burn it out with pyres.",
              "Fill the shelter before the storm hits.",
              "Finish the Machine to open Endless and Climb."],
    hero=("lantern.jpg", "The lit lantern between a running factory and land that has come back, with two black cats beside it"),
    shots=[("factory.jpg", "Belts carrying ore, plates and wire between smelters and assemblers on bare ground"),
           ("blight.jpg", "Purple blight spreading over the land around the lantern"),
           ("cats.jpg", "The lantern on green land, with Ash and Dust at its corners and belts running in")],
    land=("land.jpg", "The living land from above, with trees and a river"),
    world="""<h2>A world that comes back</h2>
<p>The world is ash. One light still burns: a great lantern, half-built, kept warm by two black cats. Ash watches for trouble. Dust remembers how things were. Finish a stage and the lantern lights another pane, and you ride out over the map to watch the ash lift off the land you won. First bare ground, then grass and water, then birds.</p>
<p>Pinch out and the whole land is there: your belts, your lantern, and the blight still to clear. The music is played on real instruments, and each building you place adds a note.</p>""",
    body="""<h2>Hard, never stuck</h2>
<p>Storms and blight will cost you. They won&rsquo;t end your game. The main game has no game over, only setbacks you can build your way out of, and trouble is called out before it arrives. Paying is never needed to get unstuck.</p>
<h2>Yours to put down</h2>
<p>Play offline. Nothing happens while the game is closed, and nothing makes you wait for a timer in real time. Your world can follow you to another device through iCloud or Play Games.</p>
<h2>After the Machine</h2>
<p><strong>Endless:</strong> the lantern is lit and always hungry. Keep the belts running for as long as you can.</p>
<p><strong>Climb:</strong> one land after another, each with its own goal and each harder than the last.</p>
<p>Both open when you finish the main game, and each has its own board.</p>""",
    privacy_text="There is no account to make. Your world is saved on your device, and any cloud copy is in your own iCloud or Play Games, where we can&rsquo;t see it. The game sends us crash reports and, only if you say yes, counts of what gets played, never your name or anything you type. The free game shows ads, and the companies behind them collect information of their own."),
}

# ---------------------------------------------------------------- build

os.makedirs(os.path.join(REPO, "apps"), exist_ok=True)

def guides_html(app_slug):
    mine = [g for g in GUIDES if g["app"] == app_slug]
    if not mine:
        return ""
    return ('<h2>Guides</h2>\n<ul class="tools">\n' + "\n".join(
        '<li><a href="/guides/%s/"><strong>%s</strong><span>%s</span></a></li>' % (g["slug"], g["h1"], g["blurb"])
        for g in mine) + '\n</ul>\n')


for app in (a for a in APPS if a.get("kind") != "game"):
    c = CONTENT[app["slug"]]
    pal = PALETTES[app["palette"]]
    badges = (ios_badge(app["app_id"], app["slug"].replace("-", "_"), prefix="app") +
              play_badge(app["pkg"], app["slug"].replace("-", "_"), medium="app_page"))
    feats = "\n".join("<li>%s</li>" % f for f in c["features"])
    tools = "\n".join(
        '<li><a href="/tools/%s/"><strong>%s</strong><span>%s</span></a></li>' % (t, TOOL_META[t][0], TOOL_META[t][1])
        for t in app["tools"] + ITEM_LINKS.get(app["slug"], []))

    store_urls = ["https://apps.apple.com/app/id" + app["app_id"],
                  "https://play.google.com/store/apps/details?id=" + app["pkg"]]
    page_url = DOMAIN + "/apps/" + app["slug"] + "/"
    ld = jsonld_script({"@context": "https://schema.org", "@graph": [
        {"@type": "SoftwareApplication", "name": app["name"], "applicationCategory": app["category"],
         "operatingSystem": "iOS, Android", "description": plain_text(c["desc"]), "url": page_url,
         "offers": PREMIUM_OFFER, "publisher": ORG_REF, "downloadUrl": store_urls, "sameAs": store_urls},
        breadcrumb((BRAND, DOMAIN + "/"), ("Apps", DOMAIN + "/apps/"), (app["name"], page_url))]})

    html = TEMPLATE
    for k, v in [("@@JSONLD@@", ld), ("@@BRAND@@", BRAND), ("@@PREMIUM@@", PREMIUM_NOTE),
                 ("@@TAB_TITLE@@", fit_title(c["tab"])), ("@@META_DESC@@", c["desc"]), ("@@NAME@@", app["name"]),
                 ("@@SLUG@@", app["slug"]), ("@@SLUG_U@@", app["slug"].replace("-", "_")), ("@@DOMAIN@@", DOMAIN), ("@@CF@@", CF_SNIPPET),
                 ("@@APPID@@", app["app_id"]), ("@@PKG@@", app["pkg"]), ("@@PRIVACY@@", app["privacy"]),
                 ("@@BG@@", pal["bg"]), ("@@SURFACE@@", pal["surface"]), ("@@TEXT@@", pal["text"]),
                 ("@@MUTED@@", pal["muted"]), ("@@ACCENT@@", pal["accent"]), ("@@LINE@@", pal["line"]),
                 ("@@ON@@", pal["on"]), ("@@H1@@", c["h1"]), ("@@LEDE@@", c["lede"]),
                 ("@@BADGES@@", badges), ("@@INTRO@@", c["intro"]), ("@@FEATURES@@", feats),
                 ("@@BODY@@", c["body"]), ("@@TOOLS@@", tools), ("@@GUIDES@@", guides_html(app["slug"]))]:
        html = html.replace(k, v)

    d = os.path.join(REPO, "apps", app["slug"])
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, "index.html"), "w").write(html)
    print("wrote apps/%s/index.html" % app["slug"])
    og_image("app-%s.png" % app["slug"], app["name"], pal, kicker="eritech.studio")

# ---------------------------------------------------------------- guides

STYLE = TEMPLATE[TEMPLATE.index("<style>\n"):TEMPLATE.index("</style>") + len("</style>")]

GUIDE_TEMPLATE = """<!DOCTYPE html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>@@TAB_TITLE@@</title>
<meta name="description" content="@@META_DESC@@">
<link rel="canonical" href="@@URL@@">
<meta property="og:type" content="article">
<meta property="og:site_name" content="@@BRAND@@">
<meta property="og:title" content="@@OG_TITLE@@">
<meta property="og:description" content="@@META_DESC@@">
<meta property="og:url" content="@@URL@@">
<meta property="og:image" content="@@DOMAIN@@/assets/og/@@OG@@">
<meta name="twitter:card" content="summary_large_image">
<meta name="apple-itunes-app" content="app-id=@@APPID@@, app-argument=@@URL@@">
<link rel="icon" href="/favicon.ico" sizes="32x32">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
@@CF@@
@@STYLE@@
<style>
.steps{margin:0 0 14px;padding-left:22px}
.steps li{margin-bottom:12px;padding-left:4px}
.steps li::marker{font-family:Georgia,"Times New Roman",serif;color:var(--accent)}
.path{white-space:nowrap}
.close{margin-top:34px}
</style>
@@JSONLD@@
</head>
<body>
<nav class="crumb"><a href="/">@@BRAND@@</a><span>/</span><a href="/apps/">Apps</a><span>/</span><a href="/apps/@@SLUG@@/">@@NAME@@</a></nav>
<main>
<h1>@@H1@@</h1>
<p class="lede">@@LEDE@@</p>
<div class="badges">@@BADGES@@</div>
<p class="note">@@NOTE@@</p>
@@BODY@@
</main>
<footer>
<p><a href="/">@@BRAND@@</a> &middot; <a href="/apps/">All apps</a> &middot; <a href="/tools/">Free tools</a> &middot; <a href="/guides/">Guides</a> &middot; <a href="mailto:contact@eritech.studio">contact@eritech.studio</a></p>
<p>Google Play and the Google Play logo are trademarks of Google LLC. Apple and the Apple logo are trademarks of Apple Inc.</p>
</footer>
</body>
</html>
"""

GUIDES = {
("cellar-book", "from-cellartracker"): dict(
    h1="Moving from CellarTracker to Cellar Book",
    tab="CellarTracker Import — Move Your Cellar to Cellar Book | Eritech Studios",
    lede="Your CellarTracker list comes across in one import, read on your phone, with a preview before anything is saved.",
    desc="Export your CellarTracker list as a CSV, import it into Cellar Book on your phone, and check a preview before anything is written. No account.",
    note="Free to download &middot; Import and export are part of Cellar Book Premium, a one-time purchase or a monthly subscription",
    body="""<h2>How to import a CellarTracker export</h2>
<ol class="steps">
<li><strong>Export from CellarTracker.</strong> Open My Cellar and export the list. The Export button gives a comma-separated file (CSV); the xlquery export is tab-separated. Either works.</li>
<li><strong>Get the file onto your phone.</strong> Save it to Files or Google Drive, or email it to yourself.</li>
<li><strong>Import it in Cellar Book.</strong> Go to <span class="path">Settings &rarr; Spreadsheets</span> &rarr; Import from CSV or CellarTracker, and choose the file.</li>
<li><strong>Check the preview, then tap Import.</strong> Cellar Book recognises a CellarTracker export by its columns and shows what it will do before writing anything: how many wines and lots it will add, and the rows that come in with a gap or are skipped. Nothing is written until you tap Import.</li>
</ol>
<div class="feat">
<h2 style="margin-top:0">What comes across</h2>
<ul>
<li>Producer, wine name and vintage</li>
<li>Bottle count: Quantity, or one bottle per row in the per-bottle Inventory export</li>
<li>Region (appellation, sub-region or region) and country</li>
<li>Grape and type</li>
<li>Price, in the app currency</li>
<li>Location and Bin, as the rack</li>
<li>The drink window, from BeginConsume and EndConsume</li>
<li>Purchase date, when the export has it</li>
</ul>
</div>
<h2>What stays behind</h2>
<p>Notes and community scores are not in CellarTracker&rsquo;s list export, so there is nothing to read. Photos are not in a spreadsheet either. Spirits, beer, sake, cider and other rows that are not wine are skipped, and the preview lists them.</p>
<h2>An import only adds</h2>
<p>A wine already in your cellar gains a new lot and is never rewritten, and nothing is deleted. It also means importing the same file twice adds its bottles twice, so import each file once.</p>
<h2>Read on your phone</h2>
<p>The file is read on your phone. Nothing is uploaded, and there is no account to make.</p>
<h2>Taking it back out</h2>
<p>Cellar Book exports your cellar as a spreadsheet too: <code>cellar.csv</code> and <code>tastings.csv</code> in a zip, ready to open in Numbers, Excel or Google Sheets.</p>
<p class="close">More about <a href="/apps/cellar-book/">Cellar Book</a>, the wine cellar tracker this guide is for.</p>"""),
}

for (app_slug, guide_slug), g in GUIDES.items():
    app = next(a for a in APPS if a["slug"] == app_slug)
    assert guide_slug in app.get("guides", [])
    pal = PALETTES[app["palette"]]
    app_url = DOMAIN + "/apps/" + app_slug + "/"
    url = app_url + guide_slug + "/"
    og = "app-%s-%s.png" % (app_slug, guide_slug)
    campaign = ("%s_%s" % (app_slug, guide_slug)).replace("-", "_")
    badges = ios_badge(app["app_id"], campaign, prefix="guide") + play_badge(app["pkg"], campaign, medium="guide")
    ld = jsonld_script({"@context": "https://schema.org", "@graph": [
        {"@type": "WebPage", "name": plain_text(g["h1"]), "description": g["desc"], "url": url,
         "inLanguage": "en-GB", "dateModified": SITE_LASTMOD, "publisher": ORG_REF,
         "about": {"@type": "SoftwareApplication", "name": app["name"], "url": app_url}},
        breadcrumb((BRAND, DOMAIN + "/"), ("Apps", DOMAIN + "/apps/"), (app["name"], app_url),
                   (plain_text(g["h1"]), url))]})
    style = STYLE
    for k in ("BG", "SURFACE", "TEXT", "MUTED", "ACCENT", "LINE", "ON"):
        style = style.replace("@@%s@@" % k, pal[k.lower()])
    html = GUIDE_TEMPLATE
    for k, v in [("@@STYLE@@", style), ("@@JSONLD@@", ld), ("@@CF@@", CF_SNIPPET), ("@@BRAND@@", BRAND),
                 ("@@TAB_TITLE@@", fit_title(g["tab"])), ("@@META_DESC@@", g["desc"]), ("@@OG_TITLE@@", plain_text(g["h1"])),
                 ("@@URL@@", url), ("@@DOMAIN@@", DOMAIN), ("@@OG@@", og), ("@@APPID@@", app["app_id"]),
                 ("@@SLUG@@", app_slug), ("@@NAME@@", app["name"]), ("@@H1@@", g["h1"]), ("@@LEDE@@", g["lede"]),
                 ("@@BADGES@@", badges), ("@@NOTE@@", g["note"]), ("@@BODY@@", g["body"])]:
        html = html.replace(k, v)
    assert "@@" not in html and len(g["desc"]) < 155 and "!" not in plain_text(g["body"])
    d = os.path.join(REPO, "apps", app_slug, guide_slug)
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, "index.html"), "w").write(html)
    print("wrote apps/%s/%s/index.html" % (app_slug, guide_slug))
    og_image(og, plain_text(g["h1"]), pal, kicker="Guide  ·  eritech.studio")

GAME_TEMPLATE = """<!DOCTYPE html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>@@TAB_TITLE@@</title>
<meta name="description" content="@@META_DESC@@">
<link rel="canonical" href="@@URL@@">
<meta property="og:type" content="website">
<meta property="og:site_name" content="@@BRAND@@">
<meta property="og:title" content="@@OG_TITLE@@">
<meta property="og:description" content="@@META_DESC@@">
<meta property="og:url" content="@@URL@@">
<meta property="og:image" content="@@DOMAIN@@/assets/og/app-@@SLUG@@.png">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/favicon.ico" sizes="32x32">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
@@CF@@
@@STYLE@@
<style>
.pic{display:block;width:100%;height:auto;border:1px solid var(--line);border-radius:14px}
.shots{display:grid;grid-template-columns:repeat(3,1fr);gap:12px;margin:12px 0 0}
</style>
@@JSONLD@@
</head>
<body>
<nav class="crumb"><a href="/">@@BRAND@@</a><span>/</span><a href="/apps/">Apps</a></nav>
<main>
<h1>@@H1@@</h1>
<p class="lede">@@LEDE@@</p>
<p class="note">@@NOTE@@</p>
@@HERO@@
<div class="shots">
@@SHOTS@@
</div>
<div class="feat">
<h2 style="margin-top:0">What you do</h2>
<ul>
@@FEATURES@@
</ul>
</div>
@@WORLD@@
@@LAND@@
@@BODY@@
<h2>Privacy</h2>
<p>@@PRIVACY_TEXT@@ The full <a href="/privacy-policies/@@PRIVACY@@">privacy policy</a> lists exactly what is collected.</p>
</main>
<footer>
<p><a href="/">@@BRAND@@</a> &middot; <a href="/apps/">All apps</a> &middot; <a href="/tools/">Free tools</a> &middot; <a href="/guides/">Guides</a> &middot; <a href="mailto:contact@eritech.studio">contact@eritech.studio</a></p>
</footer>
</body>
</html>
"""


def game_picture(slug, picture, lazy=True):
    name, alt = picture
    with Image.open(os.path.join(REPO, "assets", "apps", slug, name)) as image:
        width, height = image.size
    return '<img class="pic" src="/assets/apps/%s/%s" width="%d" height="%d" alt="%s"%s>' % (
        slug, name, width, height, alt, ' loading="lazy"' if lazy else "")


for app in (a for a in APPS if a.get("kind") == "game"):
    c = CONTENT[app["slug"]]
    pal = PALETTES[app["palette"]]
    page_url = DOMAIN + "/apps/" + app["slug"] + "/"
    ld = jsonld_script({"@context": "https://schema.org", "@graph": [
        {"@type": ["VideoGame", "MobileApplication"], "name": app["name"], "alternateName": app["full"],
         "applicationCategory": app["category"], "operatingSystem": "iOS, Android",
         "gamePlatform": ["iPhone", "iPad", "Android"], "genre": ["Factory builder", "Strategy", "Simulation"],
         "description": plain_text(c["desc"]), "url": page_url,
         "image": DOMAIN + "/assets/og/app-" + app["slug"] + ".png",
         "offers": {"@type": "Offer", "price": "0", "priceCurrency": "GBP"}, "publisher": ORG_REF},
        breadcrumb((BRAND, DOMAIN + "/"), ("Apps", DOMAIN + "/apps/"), (app["name"], page_url))]})
    style = STYLE
    for k in ("BG", "SURFACE", "TEXT", "MUTED", "ACCENT", "LINE", "ON"):
        style = style.replace("@@%s@@" % k, pal[k.lower()])
    html = GAME_TEMPLATE
    for k, v in [("@@STYLE@@", style), ("@@JSONLD@@", ld), ("@@CF@@", CF_SNIPPET), ("@@BRAND@@", BRAND),
                 ("@@TAB_TITLE@@", fit_title(c["tab"])), ("@@META_DESC@@", c["desc"]), ("@@OG_TITLE@@", c["og_title"]),
                 ("@@URL@@", page_url), ("@@DOMAIN@@", DOMAIN), ("@@SLUG@@", app["slug"]), ("@@H1@@", c["h1"]),
                 ("@@LEDE@@", c["lede"]), ("@@NOTE@@", c["note"]),
                 ("@@HERO@@", game_picture(app["slug"], c["hero"], lazy=False)),
                 ("@@SHOTS@@", "\n".join(game_picture(app["slug"], s) for s in c["shots"])),
                 ("@@FEATURES@@", "\n".join("<li>%s</li>" % f for f in c["features"])),
                 ("@@WORLD@@", c["world"]), ("@@LAND@@", game_picture(app["slug"], c["land"])), ("@@BODY@@", c["body"]),
                 ("@@PRIVACY_TEXT@@", c["privacy_text"]), ("@@PRIVACY@@", app["privacy"])]:
        html = html.replace(k, v)
    assert "@@" not in html
    d = os.path.join(REPO, "apps", app["slug"])
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, "index.html"), "w").write(html)
    print("wrote apps/%s/index.html" % app["slug"])

# ---------------------------------------------------------------- /apps/ index

rows = "\n".join(
    '<li style="--acc:%s"><a href="/apps/%s/"><img class="app-icon" src="/assets/app-icons/%s.png" width="52" height="52" alt="%s app icon" loading="lazy"><span class="app-text"><strong>%s</strong><span>%s</span></span></a></li>' % (
        a["web_accent"], a["slug"], a["slug"], a["name"], a["name"], CONTENT[a["slug"]]["lede"]) for a in APPS)

index = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Our Apps &mdash; Private, Offline Logbooks | Eritech Studios</title>
<meta name="description" content="Six fully offline apps for iOS and Android — coffee, sourdough, warranties, wine, plants and travel. And a factory-building game, The Machine.">
<link rel="canonical" href="@@DOMAIN@@/apps/">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Eritech Studios">
<meta property="og:title" content="Our Apps — Eritech Studios">
<meta property="og:description" content="Six fully offline logbook apps for iOS and Android, and a factory-building game.">
<meta property="og:url" content="@@DOMAIN@@/apps/">
<meta property="og:image" content="@@DOMAIN@@/assets/brand/og-default.png">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/favicon.ico" sizes="32x32">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
@@CF@@
@@ITEMLIST@@
<style>
*{box-sizing:border-box}
body{font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;line-height:1.6;color:#3B342C;max-width:680px;margin:40px auto;padding:0 20px;background:#FAF7F2}
h1{font-family:Georgia,"Times New Roman",serif;font-size:2rem;color:#1F1A15;margin-bottom:5px}
.subtitle{color:#6F6857;margin-top:0;margin-bottom:32px}
.crumb{font-size:.9rem;color:#6F6857;margin-bottom:22px}
.crumb a,.crumb a:visited{color:#6F6857;text-decoration:underline;text-underline-offset:2px}
ul{list-style:none;padding:0;margin:0}
li{margin-bottom:11px}
li a,li a:visited{display:flex;align-items:center;gap:14px;padding:14px 18px;background:#FFFDFA;border:1px solid #E9E3D9;border-left:4px solid var(--acc,#7A3B24);border-radius:10px;text-decoration:none;color:#3B342C}
li a:hover{border-color:var(--acc,#7A3B24);box-shadow:0 3px 14px rgba(60,45,30,.08)}
li a{position:relative;padding-right:40px}
.app-icon{flex:none;width:52px;height:52px;border-radius:12px;box-shadow:0 0 0 1px rgba(31,26,21,.08)}
.app-text{min-width:0}
li a::after{content:"";position:absolute;right:17px;top:50%;width:7px;height:7px;border-right:2px solid var(--acc,#7A3B24);border-bottom:2px solid var(--acc,#7A3B24);transform:translateY(-50%) rotate(-45deg);opacity:.55;transition:transform .15s ease,opacity .15s ease}
li a:hover::after{transform:translate(4px,-50%) rotate(-45deg);opacity:1}
li a strong{display:block;color:#1F1A15;font-size:1.05rem;font-family:Georgia,serif}
li a span{font-size:.92rem;color:#6F6857}
h2{font-family:Georgia,"Times New Roman",serif;font-size:1.3rem;color:#1F1A15;margin:38px 0 14px}
footer{margin-top:44px;padding-top:20px;border-top:1px solid #E9E3D9;color:#6F6857;font-size:.85rem}
footer a,footer a:visited{color:#6F6857;text-decoration:underline;text-underline-offset:2px}
</style>
</head>
<body>
<nav class="crumb"><a href="/">Eritech Studios</a> / Apps</nav>
<h1>Our Apps</h1>
<p class="subtitle">Six private logbooks for things worth keeping a record of. All fully offline. Premium your way: a subscription, or a one-time purchase that&rsquo;s yours forever.</p>
<p class="subtitle">And one game: The Machine, coming to iPhone, iPad and Android.</p>
<ul>
@@ROWS@@
</ul>
@@GUIDE_ROWS@@<footer>
<p><a href="/">Eritech Studios</a> &middot; <a href="/tools/">Free tools</a> &middot; <a href="/guides/">Guides</a> &middot; <a href="mailto:contact@eritech.studio">contact@eritech.studio</a></p>
</footer>
</body>
</html>
"""
apps_itemlist = ('<script type="application/ld+json">\n'
    '{"@context":"https://schema.org","@type":"ItemList","name":"Eritech Studios apps","itemListElement":['
    + ",".join('{"@type":"ListItem","position":%d,"name":"%s","url":"%s/apps/%s/"}' % (i + 1, a["name"], DOMAIN, a["slug"])
               for i, a in enumerate(APPS)) + ']}\n</script>')
index = (index.replace("@@DOMAIN@@", DOMAIN).replace("@@CF@@", CF_SNIPPET)
         .replace("@@ROWS@@", rows).replace("@@ITEMLIST@@", apps_itemlist)
         .replace("@@GUIDE_ROWS@@", '<h2>Guides</h2>\n<ul>\n' + "".join(
             '<li><a href="%s"><span class="app-text"><strong>%s</strong><span>%s</span></span></a></li>\n' % link
             for link in guide_links()) + '</ul>\n'))
open(os.path.join(REPO, "apps", "index.html"), "w").write(index)
print("wrote apps/index.html")
