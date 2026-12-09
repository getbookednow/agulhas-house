#!/usr/bin/env python3
"""Generates every HTML page of the Agulhas House site.

Edit the COMPANY block (or page text) below, then run:
    python3 tools/build.py
Pages are written next to this folder (index.html, terms/index.html, ...).
Payment settings live in assets/config.js, not here.
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

COMPANY = {
    "legal_name": "Agulhas House (Pty) Ltd",
    "reg_no": "2026/907401/07",
    # TODO: full street address required (ECT Act s43) before PAYMENTS_ENABLED goes true.
    "address": "Cape Town, South Africa",
    "email": "hello@agulhas-house.co.za",
    "whatsapp": "+27 61 537 6460",
    "domain": "agulhas-house.co.za",
}
# Logo D (navy badge), chosen 5 Dec 2026 (img/logo.svg) — swap the file for the final logo.
LOGO = '<img class="logo-img" src="/img/logo.svg?v=4" alt="Agulhas House logo" width="36" height="36">'
VERSION = "10"


def b(en, zh, tag="span", cls=""):
    c = f' class="{cls}"' if cls else ""
    return f'<{tag} lang="en"{c}>{en}</{tag}><{tag} lang="zh"{c}>{zh}</{tag}>'


def head(title, desc, path, noindex=False):
    robots = '<meta name="robots" content="noindex, nofollow">' if noindex else '<meta name="robots" content="index, follow">'
    canon = f'https://{COMPANY["domain"]}{path}'
    return f"""<!DOCTYPE html>
<html lang="en" data-lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
{robots}
<link rel="canonical" href="{canon}">
<meta property="og:type" content="website">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="https://{COMPANY['domain']}/img/dojo-hardwood-floor.jpg">
<meta name="theme-color" content="#0F2A3D">
<link rel="icon" href="/img/logo.svg?v=4" type="image/svg+xml">
<script>try{{var m=location.search.match(/[?&]lang=(en|zh)/);var l=m?m[1]:localStorage.getItem("ah_lang");if(l==="zh"){{document.documentElement.setAttribute("data-lang","zh");document.documentElement.lang="zh-CN"}}}}catch(e){{}}</script>
<link rel="stylesheet" href="/assets/site.css?v={VERSION}">
</head>
<body>
"""


def header(home=False):
    return f"""<header class="site-header">
  <div class="wrap">
    <a class="brand" href="/" aria-label="Agulhas House home">{LOGO}<span>Agulhas House</span></a>
    <nav class="nav" aria-label="Main">
      <a href="/#programmes">{b("Programmes", "项目")}</a>
      <a href="/photoshoot/">{b("Photoshoot", "道场写真")}</a>
      <a href="/agencies/">{b("Agencies", "经纪公司")}</a>
      <a href="/#camps">{b("Camps", "训练营")}</a>
      <a href="/#about">{b("About", "关于我们")}</a>
      <a href="#contact">{b("Contact", "联系")}</a>
    </nav>
    <button class="lang-toggle" type="button">中文</button>
  </div>
  <nav class="mobile-nav" aria-label="Main (mobile)">
    <a href="/#programmes">{b("Programmes", "项目")}</a>
    <a href="/photoshoot/">{b("Photoshoot", "道场写真")}</a>
    <a href="/agencies/">{b("Agencies", "经纪公司")}</a>
    <a href="/#camps">{b("Camps", "训练营")}</a>
    <a href="/#about">{b("About", "关于")}</a>
    <a href="#contact">{b("Contact", "联系")}</a>
  </nav>
</header>
"""


def footer():
    c = COMPANY
    return f"""<footer class="site-footer" id="contact">
  <div class="wrap">
    <div class="cols">
      <div>
        <h4>{c["legal_name"]}</h4>
        <p>{b("Registration no.", "公司注册号")}: <span{' class="ph"' if c["reg_no"].startswith("[") else ""}>{c["reg_no"]}</span></p>
        <p>{c["address"]}</p>
      </div>
      <div>
        <h4>{b("Contact", "联系我们")}</h4>
        <p>{b("Email", "邮箱")}: <a href="mailto:{c["email"]}">{c["email"]}</a></p>
        <p>WhatsApp: <a data-wa="" href="#">{c["whatsapp"]}</a></p>
      </div>
      <div>
        <h4>{b("Legal", "法律信息")}</h4>
        <p><a href="/terms/">{b("Booking Terms", "预订条款")}</a></p>
        <p><a href="/privacy/">{b("Privacy Policy", "隐私政策")}</a></p>
        <p><a href="/photo-consent/">{b("Photo Consent", "肖像授权")}</a></p>
      </div>
    </div>
    <p class="copy">© 2026 {c["legal_name"]}. {b("All prices in ZAR. Payments processed securely by PayFast.", "所有价格以南非兰特计价。付款由PayFast安全处理。")}</p>
  </div>
</footer>
<script src="/assets/config.js?v={VERSION}"></script>
<script src="/assets/site.js?v={VERSION}"></script>
</body>
</html>
"""


def book_btn(key, cls="btn block"):
    return (f'<button type="button" class="{cls}" data-book="{key}">'
            f'<span data-on>{b("Book &amp; pay", "预订并付款")}</span>'
            f'<span data-off hidden>{b("Opening soon — register interest", "即将开放 — 登记意向")}</span>'
            f'</button>')


def li(en, zh):
    return f"<li>{b(en, zh)}</li>"


# ------------------------------------------------------------------ PHOTOSHOOT
def photoshoot():
    c = COMPANY
    camp_wa = "Hi, I'm interested in the Camp Group Shoot"
    return head("Agulhas House — Dojo Photoshoot in Cape Town",
                "Professional karate portraits in a 40+-year-old Cape Town dojo, directed by a fashion model with 10 years in front of the camera. Book and pay online in ZAR.",
                "/photoshoot/") + header() + f"""
<main>
<section class="hero hero-sub" aria-label="Dojo Photoshoot">
  <img src="/img/dojo-hardwood-floor.jpg" alt="Long dojo hall in Cape Town with polished hardwood floor, timber walls and a bamboo ceiling" width="1200" height="800" fetchpriority="high">
  <div class="wrap">
    <div class="eyebrow on-dark">{b("Agulhas House · Programme", "Agulhas House · 项目")}</div>
    {b("Dojo Photoshoot: your karate, captured in Cape Town", "道场写真：在开普敦，留下你的空手道瞬间", "h1")}
    {b("Professional portraits in a 40+-year-old dojo, directed by a fashion model with 10 years in front of the camera.", "在一所逾40年历史的道场拍摄专业写真，由拥有十年经验的职业模特亲自指导。", "p")}
    <p style="margin-top:26px"><a class="btn gold" href="#packages">{b("See packages", "查看套餐")}</a></p>
  </div>
</section>

<section id="how">
  <div class="wrap">
    <div class="feature-grid">
      <div>
        <div class="eyebrow">{b("How it works", "拍摄流程")}</div>
        {b("A real dojo, a real team", "真正的道场，专业的团队", "h2")}
        {b("You train in the gi you already own. We bring the photographer, the direction and an instructor's eye, so every stance and strike in your photos is technically right.", "穿上你自己的道服即可。我们提供摄影师、造型指导与教练把关，确保照片中的每个架势与动作都标准到位。", "p", "lead")}
      </div>
      <div class="photo-stack">
        <img class="tall" src="/img/dojo-shrine.jpg" alt="Wooden shrine niche in the dojo with a carved fist emblem above a smooth river stone" width="800" height="1200" loading="lazy">
        <img class="wide" src="/img/dojo-mats.jpg" alt="Dojo training floor laid with blue and red mats, mirrored walls and a high timber ceiling" width="1200" height="800" loading="lazy">
        <img class="wide" src="/img/dojo-main.jpg" alt="Empty dojo with gleaming hardwood floor, mirrors and framed portraits of past masters on the walls" width="1200" height="800" loading="lazy">
      </div>
    </div>

    <ol class="steps">
      <li><span class="n">01</span>
        {b("Expert team on set", "专业团队现场把关", "h3")}
        {b("A professional photographer shoots, Luca directs the poses, and a senior instructor checks every technique.", "专业摄影师掌镜，Luca亲自指导姿势，资深教练逐一检查每个技术动作。", "p")}</li>
      <li><span class="n">02</span>
        {b("Choose your looks", "选择你的造型", "h3")}
        {b("White gi portrait, kata in motion, black-belt power shots.", "白色道服肖像、动态型（Kata）、黑带力量特写。", "p")}</li>
      <li><span class="n">03</span>
        {b("Delivered online", "线上交付", "h3")}
        {b("Your edited photos arrive in a private online gallery, ready to download and share.", "精修照片通过私人在线相册交付，随时下载与分享。", "p")}</li>
    </ol>
  </div>
</section>

<section id="packages" class="section-alt">
  <div class="wrap">
    <div class="eyebrow">{b("Packages", "套餐")}</div>
    {b("Choose your shoot", "选择你的拍摄套餐", "h2")}

    <div class="banner" data-launch>
      {b("<strong>Launch shoot:</strong> Saturday 12 December 2026 · Limited places at R1,800 for the Dojo Portrait",
         "<strong>首场拍摄：</strong>2026年12月12日（周六）· 道场肖像首发价R1,800，名额有限", "p")}
      {book_btn("launch", "btn gold").replace('预订并付款', '首发价预订').replace('Book &amp; pay', 'Launch price · R1,800')}
    </div>

    <div class="cards">
      <article class="card">
        {b("Dojo Portrait", "道场肖像", "h3")}
        {b("1 hour · dojo", "1小时 · 道场", "p", "meta")}
        <ul>
          {li("2 looks", "2套造型")}
          {li("15 edited photos", "15张精修照片")}
          {li("Delivered in 7 days", "7天内交付")}
        </ul>
        <p class="price">R2,500</p>
        <p class="price-sub">≈ ¥1,000</p>
        {book_btn("portrait")}
      </article>

      <article class="card featured">
        {b("Cape Town Warrior", "开普敦武者", "h3")}
        {b("Half day · dojo + sunrise beach + one outdoor location", "半天 · 道场 + 日出海滩 + 一处户外取景地", "p", "meta")}
        <ul>
          {li("3 looks", "3套造型")}
          {li("30 edited photos", "30张精修照片")}
          {li("Delivered in 10 days", "10天内交付")}
        </ul>
        <p class="price">R6,500</p>
        <p class="price-sub">≈ ¥2,600</p>
        {book_btn("warrior")}
      </article>

      <article class="card">
        <span class="badge">{b("Coming with our 2027 camps", "2027训练营推出")}</span>
        {b("Camp Group Shoot", "训练营团体拍摄", "h3")}
        {b("Add-on for camp groups", "训练营团体附加项目", "p", "meta")}
        <ul>
          {li("10 photos per person", "每人10张照片")}
          {li("3 group photos", "3张团体合影")}
        </ul>
        <p class="price">R1,200 <small>{b("per person", "/人")}</small></p>
        <p class="price-sub">≈ ¥500</p>
        <a class="btn ghost block" data-wa="{camp_wa}" href="#">{b("Register interest", "登记意向")}</a>
      </article>
    </div>
    {b("All prices in South African rand (ZAR). Yuan amounts are approximate. International cards accepted.",
       "价格以南非兰特计价，人民币金额仅供参考。接受国际银行卡。", "p", "note")}
  </div>
</section>

<section class="agency-band">
  <div class="wrap">
    {b("<strong>Model agency?</strong> Book a fitness portfolio day with a slot for each of your models.", "<strong>模特经纪公司？</strong>预约健身作品集拍摄日，为每位模特安排独立时段。", "p")}
    <a class="btn ghost" href="/agencies/">{b("For model agencies", "经纪公司合作")}</a>
  </div>
</section>

<section class="camps">
  <div class="wrap">
    <div>
      <div class="eyebrow">{b("Also from Agulhas House", "Agulhas House 其他项目")}</div>
      {b("Karate training camps in Cape Town — 2027.", "2027开普敦空手道训练营", "h2")}
      {b("Small groups, senior instructors, Table Mountain and safari.", "小班教学、资深教练，桌山与野生动物之旅。", "p", "lead")}
    </div>
    <div><a class="btn gold" href="/#camps">{b("About the camps", "了解训练营")}</a></div>
  </div>
</section>
</main>

<dialog id="booking" aria-labelledby="bk-heading">
  <div class="dlg-head">
    <div>
      <h3 id="bk-heading"><span lang="en" id="bk-title-en"></span><span lang="zh" id="bk-title-zh"></span></h3>
      {b("A few details, then you'll pay securely on PayFast.", "填写几项信息后，将跳转至PayFast安全付款。", "p", "sub")}
    </div>
    <button class="dlg-close" type="button" data-close aria-label="Close">×</button>
  </div>
  <form id="booking-form" class="dlg-body" novalidate>
    <div class="field"><label for="bk-name">{b("Full name", "姓名")}</label>
      <input id="bk-name" name="name" autocomplete="name" required></div>
    <div class="two">
      <div class="field"><label for="bk-email">{b("Email", "邮箱")}</label>
        <input id="bk-email" name="email" type="email" autocomplete="email" required></div>
      <div class="field"><label for="bk-phone">{b("WhatsApp number", "WhatsApp号码")}</label>
        <input id="bk-phone" name="phone" type="tel" autocomplete="tel" data-ph-en="+852 9123 4567" data-ph-zh="+852 9123 4567" required></div>
    </div>
    <div class="two">
      <div class="field"><label for="bk-date">{b("Preferred date", "首选日期")}</label>
        <input id="bk-date" name="date" type="date" required></div>
      <div class="field"><label for="bk-belt">{b("Grade / belt", "级别 / 腰带")}</label>
        <select id="bk-belt" name="belt" required>
          <option value="">—</option>
          <option value="Kyu (coloured belt)">Kyu · 级位（彩带）</option>
          <option value="Brown belt">Brown · 茶带</option>
          <option value="1st Dan">1st Dan · 初段</option>
          <option value="2nd Dan">2nd Dan · 二段</option>
          <option value="3rd Dan">3rd Dan · 三段</option>
          <option value="4th Dan+">4th Dan+ · 四段以上</option>
          <option value="No grade / other">Other · 其他</option>
        </select></div>
    </div>
    <div class="field" id="bk-people"><label for="bk-ppl">{b("Number of people", "人数")}</label>
      <select id="bk-ppl" name="people"><option>1</option><option>2</option><option>3</option><option>4</option></select></div>
    <label class="check"><input type="checkbox" name="agree" required>
      <span>{b('I agree to the <a href="/terms/" target="_blank">Booking Terms</a> and the <a href="/photo-consent/" target="_blank">Photo Consent</a>.',
               '我同意<a href="/terms/" target="_blank">预订条款</a>及<a href="/photo-consent/" target="_blank">肖像授权</a>。')}</span></label>
    <div class="total"><span>{b("Total (ZAR)", "合计（南非兰特）")}</span><span id="bk-total"></span></div>
    <p class="err" id="bk-err" role="alert"></p>
    <button class="btn gold block" id="bk-submit" type="submit">{b("Continue to secure payment", "前往安全付款")}</button>
    {b("You'll be redirected to PayFast. Card details never touch our site.", "您将跳转至PayFast付款，我们的网站不会接触您的银行卡信息。", "p", "secure")}
  </form>
</dialog>
""" + footer()


# ------------------------------------------------------------------ HOME
def ocean_art():
    """Two sets of ocean lines (Atlantic, Indian) converging at Cape Agulhas. Drawn, not a photo."""
    cx, cy = 820, 430
    lines = []
    for i in range(11):
        o = (i - 5)
        y0 = cy + o * 34
        ym = cy + o * 4
        lines.append(f'<path d="M-40 {y0} C 240 {y0 - 40}, 460 {y0 + 30}, 640 {ym + o*6} S {cx - 40} {cy + o*1.5}, {cx} {cy}" stroke="rgba(250,248,244,{0.10 + 0.02*(5-abs(o))})"/>')
        lines.append(f'<path d="M1240 {y0} C 1150 {y0 - 30}, 1060 {y0 + 20}, 980 {ym + o*5} S {cx + 40} {cy + o*1.5}, {cx} {cy}" stroke="rgba(201,163,91,{0.22 + 0.05*(5-abs(o))})"/>')
    return f"""<svg class="hero-art" viewBox="0 0 1200 760" preserveAspectRatio="xMidYMid slice" aria-hidden="true" fill="none" stroke-width="1.6">
    {''.join(lines)}
    <path d="M{cx} {cy - 210} L{cx + 13} {cy - 18} L{cx - 13} {cy - 18} Z" fill="#C9A35B" stroke="none"/>
    <path d="M{cx - 13} {cy - 18} L{cx + 13} {cy - 18} L{cx} {cy} Z" fill="#FAF8F4" stroke="none" opacity=".85"/>
    <circle cx="{cx}" cy="{cy}" r="4" fill="#FAF8F4" stroke="none"/>
    <text x="{cx - 250}" y="{cy + 230}" class="art-label">ATLANTIC</text>
    <text x="{cx + 140}" y="{cy + 230}" class="art-label gold">INDIAN</text>
    <text x="{cx}" y="{cy + 44}" text-anchor="middle" class="art-coord">34°49′S · 20°00′E</text>
  </svg>"""


def home():
    c = COMPANY
    jsonld = f"""<script type="application/ld+json">{{"@context":"https://schema.org","@type":"Organization","name":"Agulhas House","legalName":"{c['legal_name']}","url":"https://{c['domain']}/","email":"{c['email']}","logo":"https://{c['domain']}/img/logo.svg","address":{{"@type":"PostalAddress","addressLocality":"Cape Town","addressCountry":"ZA"}}}}</script>
"""
    return head("Agulhas House — Hosted programmes in Cape Town",
                "Agulhas House designs and hosts small-group programmes in Cape Town, where two oceans meet: dojo photoshoots, karate training camps and tailored group experiences.",
                "/") + jsonld + header() + f"""
<main>
<section class="hero hero-home" aria-label="Introduction">
  {ocean_art()}
  <div class="wrap">
    <div class="rule"></div>
    <h1>Agulhas House</h1>
    {b("Hosted programmes in Cape Town, where two oceans meet.", "在开普敦，两洋交汇之处，为您定制团体体验。", "p")}
    <div class="contact-row">
      <a class="btn gold" href="#programmes">{b("Explore programmes", "浏览项目")}</a>
      <a class="btn ghost-light" data-wa="Hi Agulhas House, I'd like to know more about your programmes" href="#">WhatsApp</a>
    </div>
  </div>
</section>

<section id="what">
  <div class="wrap">
    <div class="eyebrow">{b("What we do", "我们做什么")}</div>
    {b("Cape Town, hosted properly", "用心接待，尽享开普敦", "h2")}
    {b("We design and run small-group programmes in Cape Town for visitors from Asia and beyond — built around a real purpose, with every detail taken care of.",
       "我们为来自亚洲及世界各地的访客，在开普敦设计并运营小团体项目——目标明确，细节周全。", "p", "lead")}
    <ol class="steps">
      <li><span class="n">01</span>
        {b("Built around a purpose", "以目的为核心", "h3")}
        {b("Training, a photoshoot, a team trip — each programme starts with what your group came to do.", "训练、拍摄、团队出行——每个项目都从您的目的出发。", "p")}</li>
      <li><span class="n">02</span>
        {b("The right people", "专业的人", "h3")}
        {b("Senior instructors, professional photographers and trusted local partners, chosen for each programme.", "资深教练、专业摄影师与可靠的本地合作伙伴，按项目精心挑选。", "p")}</li>
      <li><span class="n">03</span>
        {b("East meets West", "连接东西方", "h3")}
        {b("We work in English and Chinese, so planning is clear from the first message to the last day.", "我们使用中英文沟通，从第一条消息到最后一天都清晰顺畅。", "p")}</li>
    </ol>
  </div>
</section>

<section id="programmes" class="section-alt">
  <div class="wrap">
    <div class="eyebrow">{b("Programmes", "项目")}</div>
    {b("Our programmes", "我们的项目", "h2")}
    <div class="cards prog-cards">
      <article class="card prog">
        <img src="/img/dojo-main.jpg" alt="Empty dojo with gleaming hardwood floor, mirrors and framed portraits of past masters on the walls" width="1200" height="800" loading="lazy">
        <div class="prog-body">
          <span class="tag live">{b("Booking now", "现已开放")}</span>
          {b("Dojo Photoshoot", "道场写真", "h3")}
          {b("Professional karate portraits in a 40+-year-old Cape Town dojo. From R2,500.", "在开普敦逾40年历史的道场拍摄专业空手道写真。R2,500起。", "p")}
          <a class="btn block" href="/photoshoot/">{b("View packages", "查看套餐")}</a>
        </div>
      </article>
      <article class="card prog">
        <img src="/img/dojo-mats.jpg" alt="Dojo training floor laid with blue and red mats, mirrored walls and a high timber ceiling" width="1200" height="800" loading="lazy">
        <div class="prog-body">
          <span class="tag">{b("2027", "2027")}</span>
          {b("Karate Training Camps", "空手道训练营", "h3")}
          {b("Small-group camps with senior instructors, plus Table Mountain and safari.", "小班训练营，资深教练授课，另含桌山与野生动物之旅。", "p")}
          <a class="btn ghost block" href="#camps">{b("Learn more", "了解更多")}</a>
        </div>
      </article>
      <article class="card prog">
        <img src="/img/dojo-hardwood-floor.jpg" alt="Long dojo hall in Cape Town with polished hardwood floor, timber walls and a bamboo ceiling" width="1200" height="800" loading="lazy">
        <div class="prog-body">
          <span class="tag live">{b("For agencies", "面向经纪公司")}</span>
          {b("Fitness Portfolio Days", "健身作品集拍摄日", "h3")}
          {b("A reserved date for your agency, a slot for each model — athletic imagery for health, fitness and sportswear castings.", "为经纪公司预留专属日期，每位模特独立时段——为健康、健身与运动服饰选角打造运动形象。", "p")}
          <a class="btn block" href="/agencies/">{b("For model agencies", "经纪公司合作")}</a>
        </div>
      </article>
      <article class="card prog prog-dark">
        <div class="prog-body">
          <img class="prog-logo" src="/img/logo.svg?v={VERSION}" alt="" width="56" height="56">
          <span class="tag">{b("On request", "按需定制")}</span>
          {b("Your group's programme", "为您的团体定制", "h3")}
          {b("Other sports, retreats or a company trip? Tell us what your group has in mind and we'll design it.", "其他运动、静修或公司出行？告诉我们您的想法，我们为您设计。", "p")}
          <a class="btn gold block" data-wa="Hi Agulhas House, I'd like to plan a programme for my group" href="#">{b("Tell us about your group", "告诉我们您的团体")}</a>
        </div>
      </article>
    </div>
  </div>
</section>

<section id="camps" class="camps">
  <div class="wrap">
    <div>
      <div class="eyebrow">{b("Camps · 2027", "训练营 · 2027")}</div>
      {b("Karate training camps in Cape Town — 2027.", "2027开普敦空手道训练营", "h2")}
      {b("Small groups, senior instructors, Table Mountain and safari.", "小班教学、资深教练，桌山与野生动物之旅。", "p", "lead")}
    </div>
    <div><a class="btn gold" data-wa="Hi, I'm interested in the 2027 karate camps in Cape Town" href="#">{b("Register interest", "登记意向")}</a></div>
  </div>
</section>

<section id="about">
  <div class="wrap">
    <div class="eyebrow">{b("About", "关于我们")}</div>
    {b("Where two oceans meet", "两洋交汇之处", "h2")}
    <ul class="about-lines">
      <li>{b("Agulhas House designs hosted group programmes in Cape Town — small, well-run and personal.",
              "Agulhas House 在开普敦设计并接待团体项目——小而精，用心安排每个细节。")}</li>
      <li>{b("Cape Agulhas is where the Indian and Atlantic Oceans meet — we bring East and West together in Cape Town.",
              "厄加勒斯角是印度洋与大西洋的交汇点——我们在开普敦连接东方与西方。")}</li>
      <li>{b("Founded by Luca Bold, a model with 10 years in front of the camera across 7 markets.",
              "创始人 Luca Bold，职业模特，拥有十年镜头前经验，足迹遍及7个市场。")}</li>
    </ul>
    <div class="contact-row">
      <a class="btn" data-wa="Hi Agulhas House, I have a question" href="#">WhatsApp</a>
      <a class="btn ghost" href="mailto:{c['email']}">{b("Email us", "发送邮件")}</a>
    </div>
  </div>
</section>
</main>
""" + footer()


# ------------------------------------------------------------------ AGENCIES
def agencies():
    c = COMPANY
    wa = "Hi Agulhas House, I'm from a model agency and would like to book a fitness portfolio day for our models"
    mail = f"mailto:{c['email']}?subject=Agency%20fitness%20portfolio%20day"
    return head("Fitness Portfolio Days for Model Agencies — Agulhas House",
                "Book a fitness portfolio day for your agency's models in a 40+-year-old Cape Town dojo: activewear, movement and strength imagery for health, fitness and sportswear castings.",
                "/agencies/") + header() + f"""
<main>
<section class="hero hero-sub" aria-label="For model agencies">
  <img src="/img/dojo-main.jpg" alt="Empty dojo with gleaming hardwood floor, mirrors and framed portraits of past masters on the walls" width="1200" height="800" fetchpriority="high">
  <div class="wrap">
    <div class="eyebrow on-dark">{b("For model agencies", "面向模特经纪公司")}</div>
    {b("Fitness portfolio days for your models", "为旗下模特打造健身作品集", "h1")}
    {b("Give your board the athletic, health and sportswear imagery clients cast from — shot in a real dojo, directed by a working model.",
       "为您的模特拍摄健康、健身与运动服饰品牌选角所需的专业运动形象——在真正的道场拍摄，由职业模特亲自指导。", "p")}
    <div class="contact-row">
      <a class="btn gold" data-wa="{wa}" href="#">{b("Request agency dates", "预约档期")}</a>
      <a class="btn ghost-light" href="{mail}">{b("Email us", "发送邮件")}</a>
    </div>
  </div>
</section>

<section id="why">
  <div class="wrap">
    <div class="feature-grid">
      <div>
        <div class="eyebrow">{b("Why it works", "为何有效")}</div>
        {b("Most portfolios have no fitness work", "大多数作品集缺少运动类作品", "h2")}
        {b("Health, fitness, wellness and sportswear clients want to see a model move with strength and control. A few strong athletic images can open a whole category of castings.",
           "健康、健身、养生与运动服饰品牌希望看到模特展现力量与控制力。几张出色的运动形象，就能为模特打开一整类选角机会。", "p", "lead")}
        {b("Luca has 10 years in front of the camera across 7 markets, so he directs your models the way clients will expect them to perform on set.",
           "Luca 拥有十年镜头前经验，足迹遍及7个市场，他会按照客户在片场的期待来指导您的模特。", "p")}
      </div>
      <div class="photo-stack">
        <img class="tall" src="/img/dojo-warrior-statue.jpg" alt="Bronze warrior statue on a wooden shelf above a woven basket in the dojo" width="800" height="1200" loading="lazy">
        <img class="wide" src="/img/dojo-mats.jpg" alt="Dojo training floor laid with blue and red mats, mirrored walls and a high timber ceiling" width="1200" height="800" loading="lazy">
        <img class="wide" src="/img/dojo-hardwood-floor.jpg" alt="Long dojo hall in Cape Town with polished hardwood floor, timber walls and a bamboo ceiling" width="1200" height="800" loading="lazy">
      </div>
    </div>
    <ol class="steps">
      <li><span class="n">01</span>
        {b("Activewear portraits", "运动服肖像", "h3")}
        {b("Clean, strong portraits in activewear against warm timber and hardwood.", "在温暖木质背景前，身着运动服的干净有力肖像。", "p")}</li>
      <li><span class="n">02</span>
        {b("Movement &amp; strength", "动态与力量", "h3")}
        {b("Stretching, training and martial-arts-inspired action, coached so it looks real.", "拉伸、训练及武术风格动作，经专业指导，真实自然。", "p")}</li>
      <li><span class="n">03</span>
        {b("Wellness &amp; lifestyle", "健康生活方式", "h3")}
        {b("Calm, considered frames for wellness, health and lifestyle clients.", "适合健康与生活方式品牌的沉静质感画面。", "p")}</li>
    </ol>
  </div>
</section>

<section id="how-agency" class="section-alt">
  <div class="wrap">
    <div class="eyebrow">{b("How it works", "合作方式")}</div>
    {b("One date for your agency, a slot for each model", "为贵公司预留专属日期，每位模特独立时段", "h2")}
    <div class="cards">
      <article class="card">
        {b("Half-day block", "半天档期", "h3")}
        {b("Up to 5 models", "最多5位模特", "p", "meta")}
        <ul>
          {li("45 minutes per model", "每位模特45分钟")}
          {li("2 looks per model", "每位模特2套造型")}
          {li("10 edited images per model", "每位模特10张精修照片")}
        </ul>
      </article>
      <article class="card featured">
        {b("Full-day block", "全天档期", "h3")}
        {b("Up to 10 models", "最多10位模特", "p", "meta")}
        <ul>
          {li("45 minutes per model", "每位模特45分钟")}
          {li("2 looks per model", "每位模特2套造型")}
          {li("10 edited images per model", "每位模特10张精修照片")}
        </ul>
      </article>
      <article class="card">
        {b("What's included", "包含内容", "h3")}
        {b("Every block", "所有档期", "p", "meta")}
        <ul>
          {li("Professional photographer + Luca directing", "专业摄影师 + Luca 现场指导")}
          {li("Exclusive use of the dojo for your slot", "拍摄时段内独享道场")}
          {li("Images delivered per model within 7 days", "7天内按模特分别交付")}
          {li("Web-ready for profiles and comp cards", "适用于官网档案与模特卡")}
        </ul>
      </article>
    </div>
    {b("Agency rates on request — quoted per block and invoiced to the agency. Models bring their own activewear; we send a short brief before the day. Models under 18 need a parent or guardian's signed consent.",
       "经纪公司价格按需报价——按档期报价并开具发票给经纪公司。模特请自备运动服，我们会在拍摄前发送简要说明。未满18岁的模特须提供父母或监护人签署的同意书。", "p", "note")}
    <div class="contact-row">
      <a class="btn gold" data-wa="{wa}" href="#">{b("Request agency dates", "预约档期")}</a>
      <a class="btn ghost" href="{mail}">{b("Email us", "发送邮件")}</a>
    </div>
  </div>
</section>

<section class="camps">
  <div class="wrap">
    <div>
      <div class="eyebrow">{b("Individual karate practitioners", "个人空手道练习者")}</div>
      {b("Looking for the Dojo Photoshoot?", "在找道场写真？", "h2")}
      {b("Portrait packages for karateka, bookable and payable online.", "面向空手道练习者的写真套餐，可在线预订付款。", "p", "lead")}
    </div>
    <div><a class="btn gold" href="/photoshoot/">{b("View packages", "查看套餐")}</a></div>
  </div>
</section>
</main>
""" + footer()


# ------------------------------------------------------------------ SIMPLE PAGES
def status_page(path, title, mark, en_h, zh_h, en_p, zh_p, wa_text):
    return head(f"{title} — Agulhas House", title, path, noindex=True) + header() + f"""
<main class="center-page">
  <div>
    <div class="mark">{mark}</div>
    {b(en_h, zh_h, "h1")}
    {b(en_p, zh_p, "p", "lead")}
    <div class="contact-row" style="justify-content:center">
      <a class="btn" href="/">{b("Back to home", "返回首页")}</a>
      <a class="btn ghost" data-wa="{wa_text}" href="#">WhatsApp</a>
    </div>
  </div>
</main>
""" + footer()


def legal_page(path, title_en, title_zh, desc, body_en, body_zh, extra=""):
    return head(f"{title_en} — Agulhas House", desc, path) + header() + f"""
<main class="page">
  <div class="wrap">
    <div class="draft">{b("DRAFT — to be reviewed", "草稿 — 待审核")}</div>
    {b(title_en, title_zh, "h1")}
    <div lang="en">{body_en}</div>
    <div lang="zh">{body_zh}</div>
    {extra}
  </div>
</main>
""" + footer()


c = COMPANY
TERMS_EN = f"""
<p>These terms apply to photoshoots booked with {c['legal_name']} (registration no. {c['reg_no']}) ("Agulhas House", "we"). By booking you agree to them.</p>
<h2>1. What's included</h2>
<ul>
<li><strong>Dojo Portrait</strong> — 1 hour in the dojo, 2 looks, 15 edited photos.</li>
<li><strong>Cape Town Warrior</strong> — half day, 3 looks, dojo + sunrise beach + one outdoor location, 30 edited photos.</li>
<li><strong>Camp Group Shoot</strong> — add-on for camp groups, 10 photos per person + 3 group photos.</li>
<li>Every shoot includes a professional photographer, pose direction by Luca, and technique checks by a senior instructor. Bring your own gi and belt. Transport to outdoor locations is not included unless agreed in writing.</li>
</ul>
<h2>2. Delivery</h2>
<p>Edited photos are delivered through a private online gallery within 7 days (Dojo Portrait) or 10 days (Cape Town Warrior) after the shoot. We choose and edit the final selection.</p>
<h2>3. Payment</h2>
<p>Prices are in South African rand (ZAR). Yuan amounts on our site are approximate. Payment is made in full when you book, through PayFast. We never see or store your card details. Your bank may charge a currency-conversion fee.</p>
<h2>4. Weather</h2>
<p>If weather makes an outdoor location unsafe or unsuitable, we will reschedule that part of the shoot at no cost.</p>
<h2>5. Rescheduling and cancellation</h2>
<ul>
<li>You may reschedule free of charge up to 48 hours before your shoot.</li>
<li>Cancelled more than 7 days before: full refund minus payment-processing fees.</li>
<li>Cancelled 2–7 days before: 50% refund.</li>
<li>Cancelled within 48 hours, or no-show: no refund — except for illness or hospitalisation with proof (such as a doctor's note), in which case we give a full refund with no fee deducted, or a free reschedule.</li>
<li>If we must cancel, you get a full refund or a new date of your choice.</li>
</ul>
<p>Nothing in these terms limits your rights under the Consumer Protection Act 68 of 2008 or the Electronic Communications and Transactions Act 25 of 2002.</p>
<h2>6. Photo rights</h2>
<ul>
<li>You may use your photos for personal use and on your own social media. Please credit Agulhas House where possible.</li>
<li>Commercial use (advertising, sponsorship, selling products or services) needs our written permission. Ask us.</li>
<li>Agulhas House keeps copyright. We may use your photos in our marketing only if you have signed the <a href="/photo-consent/">Photo Consent</a> allowing it.</li>
</ul>
<h2>7. Under-18s</h2>
<p>Participants under 18 need a parent or guardian to sign the booking and the Photo Consent, and a parent or guardian must be present at the shoot.</p>
<h2>8. Safety</h2>
<p>Participants must follow the instructor's safety guidance at all times and tell us about any injury or medical condition before the shoot. We may pause or adapt a technique for safety.</p>
<h2>9. Agency bookings</h2>
<p>Fitness portfolio days booked by a model agency are quoted per block and invoiced to the agency; payment, scheduling and cancellation terms are set out in that quote. The agency confirms that each model (and a parent or guardian for under-18s) has agreed to these terms and the Photo Consent. Models and their agency may use the images for portfolios, agency profiles, comp cards and self-promotion; other commercial use needs our written permission.</p>
<h2>10. Complaints</h2>
<p>Please contact us first at <a href="mailto:{c['email']}">{c['email']}</a> or WhatsApp {c['whatsapp']}. We reply within 2 working days and aim to resolve every complaint within 10 working days.</p>
<h2>11. Company details</h2>
<p>{c['legal_name']} · Registration no. {c['reg_no']} · {c['address']} · {c['email']}</p>
"""
TERMS_ZH = f"""
<p>本条款适用于向 {c['legal_name']}（注册号 {c['reg_no']}，以下简称“Agulhas House”或“我们”）预订的拍摄服务。预订即表示您同意本条款。</p>
<h2>1. 服务内容</h2>
<ul>
<li><strong>道场肖像</strong>——道场内拍摄1小时，2套造型，15张精修照片。</li>
<li><strong>开普敦武者</strong>——半天，3套造型，道场+日出海滩+一处户外取景地，30张精修照片。</li>
<li><strong>训练营团体拍摄</strong>——训练营附加项目，每人10张照片+3张团体合影。</li>
<li>每次拍摄均含专业摄影师、Luca的姿势指导及资深教练的技术把关。请自备道服与腰带。除非书面约定，否则不含往返户外取景地的交通。</li>
</ul>
<h2>2. 交付</h2>
<p>精修照片将在拍摄后7天（道场肖像）或10天（开普敦武者）内通过私人在线相册交付。最终选片与修图由我们完成。</p>
<h2>3. 付款</h2>
<p>价格以南非兰特（ZAR）计价，网站上的人民币金额仅供参考。预订时通过PayFast全额付款，我们不会看到或保存您的银行卡信息。您的银行可能收取货币兑换费。</p>
<h2>4. 天气</h2>
<p>如天气导致户外拍摄不安全或不适宜，我们将免费改期该部分拍摄。</p>
<h2>5. 改期与取消</h2>
<ul>
<li>拍摄前48小时以上可免费改期。</li>
<li>拍摄前7天以上取消：全额退款，扣除支付手续费。</li>
<li>拍摄前2–7天取消：退款50%。</li>
<li>拍摄前48小时内取消或未到场：不予退款——但因病或住院并提供证明（如医生证明）的除外，此情况下全额退款且不扣手续费，或免费改期。</li>
<li>如由我们取消，您可选择全额退款或改至您选择的新日期。</li>
</ul>
<p>本条款不限制您依据南非《2008年第68号消费者保护法》及《2002年第25号电子通信与交易法》享有的权利。</p>
<h2>6. 照片权利</h2>
<ul>
<li>您可将照片用于个人用途及个人社交媒体，欢迎注明Agulhas House。</li>
<li>商业用途（广告、赞助、销售产品或服务）须经我们书面许可，请联系我们。</li>
<li>照片版权归Agulhas House所有。仅在您签署允许营销使用的<a href="/photo-consent/">肖像授权</a>后，我们才会将您的照片用于宣传。</li>
</ul>
<h2>7. 未满18岁</h2>
<p>未满18岁的参与者须由父母或监护人签署预订及肖像授权，且拍摄时须有父母或监护人在场。</p>
<h2>8. 安全</h2>
<p>参与者须始终遵守教练的安全指导，并在拍摄前告知任何伤病情况。出于安全考虑，我们可能暂停或调整某些动作。</p>
<h2>9. 经纪公司预订</h2>
<p>模特经纪公司预订的健身作品集拍摄日按档期报价，并开具发票给经纪公司；付款、排期及取消条款以报价单为准。经纪公司确认每位模特（未满18岁者须由父母或监护人）已同意本条款及肖像授权。模特及其经纪公司可将照片用于作品集、公司官网档案、模特卡及自我推广；其他商业用途须经我们书面许可。</p>
<h2>10. 投诉</h2>
<p>请先通过 <a href="mailto:{c['email']}">{c['email']}</a> 或WhatsApp {c['whatsapp']} 联系我们。我们将在2个工作日内回复，并力求在10个工作日内解决。</p>
<h2>11. 公司信息</h2>
<p>{c['legal_name']} · 注册号 {c['reg_no']} · {c['address']} · {c['email']}</p>
<p><em>如中英文版本有歧义，以英文版本为准。</em></p>
"""

PRIV_EN = f"""
<p>{c['legal_name']} ("we") respects your privacy and processes personal information in line with the Protection of Personal Information Act 4 of 2013 (POPIA).</p>
<h2>What we collect</h2>
<ul><li>Your name, email address and phone/WhatsApp number.</li>
<li>Booking details: package, preferred date, grade/belt, number of people, and any notes you send us.</li>
<li>Photos taken at your shoot.</li></ul>
<h2>Why we collect it</h2>
<ul><li>To confirm, run and deliver your booking, and to contact you about it.</li>
<li>To meet our legal, tax and accounting obligations.</li>
<li>To send you news about future programmes — only if you ask us to, and you can stop at any time.</li></ul>
<h2>Payments</h2>
<p>Payments are processed by PayFast (Pty) Ltd. You enter your card details on PayFast's secure site, not ours, and PayFast handles them under its own privacy policy. We receive only a payment confirmation (name, email, amount, reference).</p>
<h2>Who we share it with</h2>
<p>Only the people needed to deliver your shoot (the photographer and instructor), PayFast, and our accountant or authorities where the law requires. We do not sell your information. Our website uses no advertising or tracking cookies; it stores only your language choice in your browser.</p>
<h2>How long we keep it</h2>
<p>Booking and payment records: 5 years (tax law). Photos: delivered galleries stay online for 12 months; we keep archive copies unless you ask us to delete them. Interest enquiries: 24 months, then deleted.</p>
<h2>Your rights</h2>
<p>You may ask to see, correct or delete your personal information, or object to how we use it. Email <a href="mailto:{c['email']}">{c['email']}</a> and we will respond within 30 days. If you're unhappy, you may complain to the Information Regulator (South Africa) at inforeg.org.za.</p>
<h2>Contact</h2>
<p>Information Officer: Luca Bold · {c['legal_name']} · {c['address']} · <a href="mailto:{c['email']}">{c['email']}</a></p>
"""
PRIV_ZH = f"""
<p>{c['legal_name']}（“我们”）尊重您的隐私，并依据南非《2013年第4号个人信息保护法》（POPIA）处理个人信息。</p>
<h2>我们收集的信息</h2>
<ul><li>您的姓名、电子邮箱及电话/WhatsApp号码。</li>
<li>预订信息：套餐、首选日期、级别/腰带、人数及您发送的备注。</li>
<li>拍摄中产生的照片。</li></ul>
<h2>收集目的</h2>
<ul><li>确认、执行并交付您的预订，并就此与您联系。</li>
<li>履行法律、税务及会计义务。</li>
<li>向您发送未来项目资讯——仅在您要求时，且可随时退订。</li></ul>
<h2>付款</h2>
<p>付款由PayFast (Pty) Ltd处理。您在PayFast安全网站而非我们的网站输入银行卡信息，PayFast按其隐私政策处理。我们仅收到付款确认（姓名、邮箱、金额、参考号）。</p>
<h2>信息共享</h2>
<p>仅与交付拍摄所需人员（摄影师与教练）、PayFast，以及法律要求时的会计师或主管机关共享。我们不会出售您的信息。本网站不使用广告或追踪Cookie，仅在您的浏览器中保存语言偏好。</p>
<h2>保存期限</h2>
<p>预订与付款记录：5年（税法要求）。照片：在线相册保留12个月；除非您要求删除，我们会保留存档副本。意向登记：24个月后删除。</p>
<h2>您的权利</h2>
<p>您可要求查阅、更正或删除您的个人信息，或反对我们的使用方式。请发送邮件至 <a href="mailto:{c['email']}">{c['email']}</a>，我们将在30天内回复。如不满意，可向南非信息监管机构（inforeg.org.za）投诉。</p>
<h2>联系方式</h2>
<p>信息官：Luca Bold · {c['legal_name']} · {c['address']} · <a href="mailto:{c['email']}">{c['email']}</a></p>
"""

CONSENT_EN = f"""
<p>This release is between {c['legal_name']} (registration no. {c['reg_no']}) ("Agulhas House") and the participant named below.</p>
<h2>1. Permission to photograph</h2>
<p>I agree to be photographed and filmed during my Agulhas House shoot.</p>
<h2>2. My use</h2>
<p>I may use the delivered photos for personal use and on my own social media. Commercial use needs written permission from Agulhas House.</p>
<h2>3. Agulhas House marketing use (optional — tick one)</h2>
<p>☐ <strong>Yes</strong> — Agulhas House may use my photos on its website, social media and printed marketing, without payment to me.<br>
☐ <strong>No</strong> — my photos are for my own use only.</p>
<p>I may withdraw a "Yes" at any time by email; Agulhas House will stop new uses within 14 days (material already printed or published cannot always be recalled).</p>
<h2>4. Safety</h2>
<p>I will follow the instructor's safety guidance and have told Agulhas House about any injury or medical condition.</p>
"""
CONSENT_ZH = f"""
<p>本授权书由 {c['legal_name']}（注册号 {c['reg_no']}，“Agulhas House”）与下方签名的参与者订立。</p>
<h2>1. 拍摄许可</h2>
<p>我同意在Agulhas House拍摄期间被拍照及录像。</p>
<h2>2. 本人使用</h2>
<p>我可将交付的照片用于个人用途及个人社交媒体。商业用途须经Agulhas House书面许可。</p>
<h2>3. Agulhas House宣传使用（可选——请勾选其一）</h2>
<p>☐ <strong>同意</strong>——Agulhas House可在其网站、社交媒体及印刷宣传品中使用我的照片，无需向我付费。<br>
☐ <strong>不同意</strong>——照片仅供本人使用。</p>
<p>我可随时通过邮件撤回“同意”；Agulhas House将在14天内停止新的使用（已印刷或发布的材料未必能全部撤回）。</p>
<h2>4. 安全</h2>
<p>我将遵守教练的安全指导，并已告知Agulhas House任何伤病情况。</p>
<p><em>如中英文版本有歧义，以英文版本为准。</em></p>
"""
CONSENT_SIGN = f"""
<div class="sign">
  <div>{b("Participant full name", "参与者姓名")}</div>
  <div>{b("Signature", "签名")}</div>
  <div>{b("Date", "日期")}</div>
  <div>{b("Parent / guardian name (if participant is under 18)", "父母/监护人姓名（参与者未满18岁时填写）")}</div>
  <div>{b("Parent / guardian signature", "父母/监护人签名")}</div>
</div>
<p class="no-print" style="margin-top:28px"><button class="btn" type="button" onclick="window.print()">{b("Print or save as PDF", "打印或保存为PDF")}</button></p>
"""

PAGES = {
    "index.html": home(),
    "photoshoot/index.html": photoshoot(),
    "agencies/index.html": agencies(),
    "thank-you/index.html": status_page("/thank-you/", "Thank you", "✓",
        "Thank you — your booking is in", "谢谢——您的预订已提交",
        "PayFast will email your payment receipt. We'll WhatsApp you within 24 hours to confirm your date and looks.",
        "PayFast将通过邮件发送付款收据。我们将在24小时内通过WhatsApp与您确认日期与造型。",
        "Hi, I've just booked a Dojo Photoshoot"),
    "payment-cancelled/index.html": status_page("/payment-cancelled/", "Payment cancelled", "–",
        "Payment cancelled", "付款已取消",
        "No money was taken. You can try again any time, or message us on WhatsApp if something went wrong.",
        "未扣除任何款项。您可随时重新预订；如遇问题，请通过WhatsApp联系我们。",
        "Hi, I tried to book a Dojo Photoshoot but the payment didn't go through"),
    "terms/index.html": legal_page("/terms/", "Booking Terms", "预订条款",
        "Booking terms for Agulhas House photoshoots: inclusions, delivery, payment, cancellation and photo rights.", TERMS_EN, TERMS_ZH),
    "privacy/index.html": legal_page("/privacy/", "Privacy Policy", "隐私政策",
        "How Agulhas House collects, uses and protects your personal information under POPIA.", PRIV_EN, PRIV_ZH),
    "photo-consent/index.html": legal_page("/photo-consent/", "Photo Consent &amp; Release", "肖像授权与许可",
        "Photo consent and release form for Agulhas House photoshoots.", CONSENT_EN, CONSENT_ZH, CONSENT_SIGN),
}

for rel, html in PAGES.items():
    out = ROOT / rel
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html, encoding="utf-8")
    print("wrote", rel)

(ROOT / "robots.txt").write_text(
    f"User-agent: *\nAllow: /\n\nSitemap: https://{c['domain']}/sitemap.xml\n")
urls = ["/", "/photoshoot/", "/agencies/", "/terms/", "/privacy/", "/photo-consent/"]
(ROOT / "sitemap.xml").write_text(
    '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    + "".join(f"  <url><loc>https://{c['domain']}{u}</loc></url>\n" for u in urls) + "</urlset>\n")
print("wrote robots.txt, sitemap.xml")
