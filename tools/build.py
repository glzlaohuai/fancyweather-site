#!/usr/bin/env python3
"""Generate the static FancyWeather site in every supported language.

Usage: python3 tools/build.py
Copy lives in tools/i18n/<lang>.json (one file per language, same structure as en.json).
English is served at /, other languages at /<slug>/; each language has /privacy/ and /support/.
No analytics, cookies or third-party requests.
"""
import html, json, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[1]
I18N = ROOT / 'tools' / 'i18n'
NAME = 'FancyWeather'
BASE = 'https://fancyweather.hiimobapps.cn/'
EMAIL = '494763134@qq.com'
UPDATED = '2026-12-06'
APP_STORE_URL = 'https://apps.apple.com/app/id6843554553'
# Language file -> URL folder. Same set as the app's localizations.
LANGS = {'en': '', 'zh-Hans': 'zh', 'zh-Hant': 'zh-hant', 'ja': 'ja', 'ko': 'ko', 'de': 'de', 'fr': 'fr', 'es': 'es'}
PAGES = {'index': '', 'privacy': 'privacy/', 'support': 'support/'}
PRESETS = ['light_snow', 'clear_night', 'snowfall', 'blizzard', 'drizzle', 'thunderstorm', 'windy_autumn']
FREE = {'light_snow', 'clear_night'}
e = html.escape
CURRENT = ' aria-current="true"'


def load():
    out = {}
    for code, slug in LANGS.items():
        t = json.loads((I18N / f'{code}.json').read_text())
        t['code'], t['slug'] = code, slug
        out[code] = t
    return out


def path(t, page):
    """Site-absolute path of a page, e.g. /de/privacy/."""
    return '/' + (t['slug'] + '/' if t['slug'] else '') + PAGES[page]


def url(t, page):
    return BASE.rstrip('/') + path(t, page)


def head(t, all_t, page, title, desc):
    lang = t['meta']['lang']
    alternates = ''.join(f'<link rel="alternate" hreflang="{o["meta"]["lang"]}" href="{url(o, page)}">\n' for o in all_t.values())
    langs = ''.join(
        f'<li><a href="{path(o, page)}" hreflang="{o["meta"]["lang"]}" lang="{o["meta"]["lang"]}"'
        f'{CURRENT if o is t else ""}>{e(o["meta"]["label"])}</a></li>' for o in all_t.values())
    ld = {'@context': 'https://schema.org', '@graph': [
        {'@type': 'WebSite', '@id': BASE + '#website', 'name': NAME, 'url': BASE, 'inLanguage': [o['meta']['lang'] for o in all_t.values()]},
        {'@type': 'WebPage', '@id': url(t, page) + '#webpage', 'url': url(t, page), 'name': title, 'description': desc, 'inLanguage': lang, 'isPartOf': {'@id': BASE + '#website'}}]}
    if page == 'index':
        ld['@graph'].append({'@type': 'SoftwareApplication', 'name': NAME, 'operatingSystem': 'macOS 15.0', 'applicationCategory': 'LifestyleApplication',
                             'offers': {'@type': 'Offer', 'price': '0', 'priceCurrency': 'USD'}, 'publisher': {'@type': 'Organization', 'name': 'hiimobapps'}})
    home = path(t, 'index')
    return f'''<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{url(t, page)}">
{alternates}<link rel="alternate" hreflang="x-default" href="{url(all_t['en'], page)}">
<link rel="icon" href="/assets/favicon.png" type="image/png">
<link rel="apple-touch-icon" href="/assets/icon.png">
<meta name="theme-color" content="#0B1026">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{NAME}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url(t, page)}">
<meta property="og:locale" content="{t['meta']['locale']}">
<meta property="og:image" content="{BASE}assets/icon.png">
<meta name="twitter:card" content="summary">
<link rel="stylesheet" href="/assets/styles.css">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
</head>
<body class="page-{page}">
<canvas id="snow" aria-hidden="true"></canvas>
<header class="bar"><div class="wrap bar-in">
<a class="brand" href="{home}"><img src="/assets/icon-256.png" alt="" width="32" height="32"><span>{NAME}</span></a>
<nav><a class="nav-feat" href="{home}#features">{e(t['nav'][0])}</a><a href="{path(t, 'support')}">{e(t['nav'][1])}</a><a href="{path(t, 'privacy')}">{e(t['nav'][2])}</a>
<details class="langs"><summary aria-label="{e(t['language_label'])}">{e(t['meta']['label'])}</summary><ul>{langs}</ul></details></nav>
</div><div class="lights" aria-hidden="true">{'<i></i>' * 28}</div></header>
'''


def foot(t):
    return f'''<footer class="foot"><div class="wrap foot-in">
<span>{e(t['foot_rights'])}</span>
<span><a href="{path(t, 'privacy')}">{e(t['nav'][2])}</a> · <a href="{path(t, 'support')}">{e(t['nav'][1])}</a> · {e(t['foot_contact'])}: <a href="mailto:{EMAIL}">{EMAIL}</a></span>
</div></footer>
<script src="/assets/snow.js" defer></script>
</body>
</html>
'''


def cta(t):
    return f'<a class="btn primary" href="{APP_STORE_URL}"><svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true"><path fill="currentColor" d="M16.4 12.6c0-2.4 2-3.6 2.1-3.6-1.1-1.7-2.9-1.9-3.5-1.9-1.5-.2-2.9.9-3.7.9-.8 0-1.9-.9-3.2-.8-1.6 0-3.1 1-4 2.4-1.7 3-.4 7.4 1.2 9.8.8 1.2 1.8 2.5 3 2.4 1.2 0 1.7-.8 3.1-.8 1.5 0 1.9.8 3.2.8 1.3 0 2.2-1.2 3-2.4.9-1.4 1.3-2.7 1.3-2.8 0 0-2.5-1-2.5-4zM14 5.4c.7-.8 1.1-1.9 1-3-1 0-2.1.7-2.8 1.5-.6.7-1.2 1.8-1 2.9 1 .1 2.1-.6 2.8-1.4z"/></svg>{e(t["cta"])}</a>'


def index(t, all_t):
    feats = ''.join(f'<article><span class="ico" aria-hidden="true">{ico}</span><h3>{e(h)}</h3><p>{e(b)}</p></article>' for ico, h, b in t['features'])
    presets = ''.join(
        f'<li class="preset p-{p}"><span class="sky" aria-hidden="true"></span><strong>{e(t["presets"][p])}</strong>'
        f'<em>{e(t["free_badge"] if p in FREE else t["iap_badge"])}</em></li>' for p in PRESETS)
    return head(t, all_t, 'index', t['title'], t['desc']) + f'''<main>
<section class="hero"><div class="wrap hero-in">
<img class="hero-icon" src="/assets/icon.png" alt="{NAME}" width="160" height="160">
<p class="kicker">{e(t['hero_kicker'])}</p>
<h1>{e(t['hero_title'])}</h1>
<p class="lead">{e(t['hero_body'])}</p>
<div class="actions">{cta(t)}<a class="btn" href="{path(t, 'support')}">{e(t['cta_support'])}</a></div>
</div>
<div class="ground" aria-hidden="true"></div></section>
<section id="features" class="wrap features"><h2>{e(t['features_title'])}</h2><div class="grid">{feats}</div></section>
<section id="weather" class="wrap weather"><h2>{e(t['presets_title'])}</h2><p class="lead">{e(t['presets_body'])}</p><ul class="presets">{presets}</ul>
<p class="fine">{e(t['presets_note'])}</p></section>
<section class="wrap private"><div class="panel"><h2>{e(t['private_title'])}</h2><p>{e(t['private_body'])}</p><a href="{path(t, 'privacy')}">{e(t['private_link'])} →</a></div></section>
</main>
''' + foot(t)


def doc(t, all_t, page, title, desc, body):
    return head(t, all_t, page, f'{title} | {NAME}', desc) + f'<main class="wrap doc"><h1>{e(title)}</h1>{body}</main>\n' + foot(t)


def privacy(t, all_t):
    mail = f'<a href="mailto:{EMAIL}">{EMAIL}</a>'
    body = f'<p class="sub">{e(t["updated_label"])} {UPDATED}</p>' + ''.join(
        f'<h2>{e(h)}</h2>' + ''.join(f'<p>{e(x).replace("{email}", mail)}</p>' for x in ps) for h, ps in t['privacy'])
    return doc(t, all_t, 'privacy', t['privacy_title'], t['privacy_desc'], body)


def support(t, all_t):
    s = t['support']
    mail = f'<a href="mailto:{EMAIL}">{EMAIL}</a>'
    faq = ''.join(f'<details><summary>{e(q)}</summary><p>{e(a).replace("{email}", mail)}</p></details>' for q, a in t['faq'])
    body = f'''<p class="lead">{e(s['intro'])}</p>
<p class="contact">{e(s['email_label'])}: <a href="mailto:{EMAIL}?subject={NAME}">{EMAIL}</a></p>
<p class="sub">{e(s['email_tip'])}</p>
<h2>{e(s['faq_title'])}</h2>{faq}
<h2>{e(s['reqs_title'])}</h2><p>{e(s['reqs'])}</p>'''
    return doc(t, all_t, 'support', t['support_title'], t['support_desc'], body)


def main():
    all_t = load()
    for t in all_t.values():
        out = ROOT / t['slug'] if t['slug'] else ROOT
        for page, fn in (('index', index), ('privacy', privacy), ('support', support)):
            d = out / PAGES[page]
            d.mkdir(parents=True, exist_ok=True)
            (d / 'index.html').write_text(fn(t, all_t))
    urls = ''
    for page in PAGES:
        links = ''.join(f'    <xhtml:link rel="alternate" hreflang="{o["meta"]["lang"]}" href="{url(o, page)}" />\n' for o in all_t.values())
        links += f'    <xhtml:link rel="alternate" hreflang="x-default" href="{url(all_t["en"], page)}" />\n'
        for t in all_t.values():
            urls += f'  <url>\n    <loc>{url(t, page)}</loc>\n    <lastmod>{UPDATED}</lastmod>\n{links}  </url>\n'
    (ROOT / 'sitemap.xml').write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n{urls}</urlset>\n')
    (ROOT / 'robots.txt').write_text(f'User-agent: *\nAllow: /\nDisallow: /tools/\n\nSitemap: {BASE}sitemap.xml\n')
    (ROOT / 'CNAME').write_text('fancyweather.hiimobapps.cn')
    (ROOT / '.nojekyll').write_text('')
    print('built', len(list(ROOT.rglob('index.html'))), 'pages in', len(all_t), 'languages')


if __name__ == '__main__':
    main()
