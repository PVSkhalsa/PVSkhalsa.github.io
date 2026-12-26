#!/usr/bin/env python3
"""Generate the pvskhalsa.in/gurbani pages for PVS Gurbani Search share links.

Reads the Gurbani Soul API (the same one the app uses) and writes one static
page per reference:

    /gurbani/ang/<1-1430>
    /gurbani/shabad/<comp_id>?ang=<n>   (page at /gurbani/shabad/<comp_id>)
    /gurbani/panna/<n>                  (Sri Dasam Granth, as the app shows it)
    /gurbani/paath/<key>                (the 11 paath in the app)

GitHub Pages has no rewrite rules, so every reference needs its own file;
otherwise the link returns 404. The pages are plain HTML: no JavaScript is
needed to read them, and every Gurbani line is its own paragraph.

Usage:  python3 gen_gurbani.py --out /path/to/repo [--angs CACHE_DIR] [--no-fetch]
"""

import argparse
import html
import tempfile
import json
import os
import time
import urllib.error
import urllib.request

BASE = "https://gurbanisoul.com/api/v1"
UA = "PVS-Khalsa-site-generator/1.0 (+https://pvskhalsa.in/gurbani/)"
PLAY = "https://play.google.com/store/apps/details?id=gurshabad.awaaz"
SITE = "https://pvskhalsa.in"

# The 11 paath on the app's Home tab, in the app's order and wording.
PAATH = [
    ("japji", "Japji Sahib"),
    ("jaap", "Jaap Sahib"),
    ("savaiye", "Tav Prasad Savaiye"),
    ("chaupai", "Chaupai Sahib"),
    ("anand", "Anand Sahib"),
    ("asa_di_vaar", "Asa di Var"),
    ("sukhmani", "Sukhmani Sahib"),
    ("rehras", "Rehras Sahib"),
    ("sohila", "Sohila Sahib"),
    ("aarti", "Aarti"),
    ("ardaas", "Ardas"),
]

# Banis that carry the Sri Dasam Granth layer, used for the panna pages.
DASAM_KEYS = ["jaap", "savaiye", "rehras", "shabad_hazare_p10", "savaiye_deenan", "ardaas", "aarti"]


def api_get(path, tries=5):
    last = None
    for i in range(tries):
        try:
            req = urllib.request.Request(BASE + path, headers={"User-Agent": UA, "Accept": "application/json"})
            with urllib.request.urlopen(req, timeout=40) as r:
                return json.loads(r.read().decode("utf-8"))
        except urllib.error.HTTPError as e:
            if e.code == 404:
                raise
            last = e
            time.sleep(2 + i * 3)
        except Exception as e:  # network hiccup
            last = e
            time.sleep(2 + i * 3)
    raise last


def bani_path(key):
    # Rehras and Chaupai use the Damdami Taksal text, as the app does.
    if key in ("rehras", "chaupai"):
        return "/bani/rehras?variant=taksal"
    return "/bani/" + key


def fetch_angs(cache):
    os.makedirs(cache, exist_ok=True)
    angs = {}
    for n in range(1, 1431):
        p = os.path.join(cache, "%d.json" % n)
        if os.path.exists(p) and os.path.getsize(p) > 100:
            with open(p, encoding="utf-8") as f:
                angs[n] = json.load(f)
            continue
        data = api_get("/ang/%d" % n)
        tmp = p + ".tmp"
        with open(tmp, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False)
        os.replace(tmp, p)
        angs[n] = data
        time.sleep(0.15)
    return angs


def sggs_line(o):
    return {
        "id": o.get("id", 0),
        "ang": o.get("ang", 0),
        "gurmukhi": o.get("gurmukhi", ""),
        "translit": o.get("translit", "") or "",
        "is_header": bool(o.get("is_header")),
        "is_rahao": bool(o.get("is_rahao")),
        "source": "sggs",
        "panna": 0,
    }


def extra_line(o, source):
    return {
        "id": o.get("seq", 0),
        "ang": 0,
        "gurmukhi": o.get("gurmukhi", ""),
        "translit": o.get("translit", "") or "",
        "is_header": bool(o.get("is_header")),
        "is_rahao": bool(o.get("is_rahao")),
        "source": source,
        "panna": o.get("panna") or 0,
    }


def bani_lines(key):
    data = api_get(bani_path(key))
    out = []
    groups = {4, 5, 6, 7, 8, 9, 10, 18}
    for o in data.get("lines", []):
        src = o.get("source", "sggs")
        if key == "chaupai":
            # Standalone Benti Chaupai: the Taksal groups through stanza 405,
            # without the printed colophon line (same rule as the app).
            if o.get("line_group", 0) not in groups:
                continue
            if o.get("seq", 0) == 291 or "ਅਫਜੰੂ" in (o.get("gurmukhi") or ""):
                continue
        out.append(sggs_line(o) if src == "sggs" else extra_line(o, src))
    return out


# ---------------------------------------------------------------- page shell

HEADER = """<a class='skip-link' href='#main'>Skip to main content</a>
<header class='site-header'>
  <div class='header-inner'>
    <a class='brand' href='/index.html'><span class='mark' aria-hidden='true'>PVS</span><span>PVS Khalsa</span></a>
    <button class='menu-toggle' type='button' aria-expanded='false' aria-controls='primary-menu'>
      <span class='bars' aria-hidden='true'>&#9776;</span> Menu
    </button>
    <nav class='primary-nav' aria-label='Primary'>
      <ul id='primary-menu'>
        <li><a href='/index.html'>Home</a></li>
        <li><a href='/about/'>About</a></li>
        <li><a href='/#apps'>Our Apps</a></li>
        <li><a href='/#contact'>Contact</a></li>
      </ul>
    </nav>
  </div>
</header>"""

FOOTER = """<footer class='site-footer'>
  <div class='footer-inner'>
    <section aria-labelledby='f-about'>
      <h2 id='f-about'>PVS Khalsa</h2>
      <p>Accessible apps for the blind and visually impaired community, and Gurbani apps for everyone. Built by the PVS Khalsa team in Punjab, India.</p>
    </section>
    <nav aria-labelledby='f-nav'>
      <h2 id='f-nav'>Site</h2>
      <ul class='footer-nav'>
        <li><a href='/index.html'>Home</a></li>
        <li><a href='/about/'>About</a></li>
        <li><a href='/#apps'>Our Apps</a></li>
      </ul>
    </nav>
    <nav aria-labelledby='f-policies'>
      <h2 id='f-policies'>Legal</h2>
      <ul class='footer-nav'>
        <li><a href='/privacy-policy/'>Privacy Policy</a></li>
        <li><a href='/terms-and-conditions/'>Terms and Conditions</a></li>
        <li><a href='/license/'>App License</a></li>
        <li><a href='/refund-policy'>Refund Policy</a></li>
        <li><a href='/accessibility-policy'>Accessibility Policy</a></li>
      </ul>
    </nav>
    <section aria-labelledby='f-social'>
      <h2 id='f-social'>Follow us</h2>
      <ul class='social-list'>
        <li><a href='https://www.youtube.com/@accessibleblindcafe' rel='noopener'><span class='icon' aria-hidden='true'>&#9654;</span> YouTube &ndash; Accessible Blind Cafe</a></li>
        <li><a href='https://t.me/accessibleblindcafe' rel='noopener'><span class='icon' aria-hidden='true'>&#9992;</span> Telegram &ndash; PVS Khalsa Official</a></li>
      </ul>
    </section>
    <section aria-labelledby='f-contact'>
      <h2 id='f-contact'>Contact</h2>
      <address>
        <p>Email: <a href='mailto:support@pvskhalsa.in'>support@pvskhalsa.in</a></p>
        <p>Punjab, India</p>
      </address>
    </section>
  </div>
  <p class='footer-bottom'>&copy; 2025&ndash;2026 PVS Khalsa. All rights reserved.</p>
</footer>"""

def esc(s):
    return html.escape(s, quote=False)


def page(title, canonical, body, h1, sub=None):
    subtxt = "<p class='g-sub'>%s</p>\n" % esc(sub) if sub else ""
    return """<!DOCTYPE html>
<html lang='en'>
<head>
<meta charset='utf-8'>
<meta name='viewport' content='width=device-width, initial-scale=1'>
<title>%s | PVS Khalsa</title>
<meta name='robots' content='noindex'>
<link rel='canonical' href='%s'>
<link rel='stylesheet' href='/styles.css'>
<link rel='stylesheet' href='/gurbani/gurbani.css'>
</head>
<body>
%s
<main id='main'>
  <div class='g-head'>
    <h1>%s</h1>
    %s
    <p class='g-open'><a class='cta' id='open-app' href='%s'>Open in the PVS Gurbani Search app</a></p>
    <p class='g-note'>The text is on this page. On an Android phone with the app installed, the button above opens the same place in the app.</p>
  </div>
%s
  <section aria-labelledby='get-app'>
    <h2 id='get-app'>Get PVS Gurbani Search</h2>
    <p>Search Gurbani and read it Ang by Ang, free on Google Play.</p>
    <p><a class='button-link' href='%s'>Get it on Google Play</a></p>
    <p><a href='/gurbani/'>More about PVS Gurbani Search</a></p>
    <p class='g-note'>Gurbani text from the Gurbani Soul API. Transliteration is a reading aid, not scripture.</p>
  </section>
</main>
%s
<script src='/site.js'></script>
</body>
</html>
""" % (esc(title), canonical, HEADER, esc(h1), subtxt, canonical, body, PLAY, FOOTER)


def render_lines(lines, start_heading=None):
    """One <p> per Gurbani line; an <h2> whenever the citation changes."""
    out = []
    current = start_heading
    for ln in lines:
        cite = None
        if ln["source"] == "sggs" and ln["ang"] > 0:
            cite = "Sri Guru Granth Sahib Ji · Ang %d" % ln["ang"]
        elif ln["source"] == "dasam" and ln["panna"] > 0:
            cite = "Sri Dasam Granth Sahib Ji · Ang %d" % ln["panna"]
        if cite and cite != current:
            if out:
                out.append("</div>")
            out.append("<h2 class='g-cite'>%s</h2>" % esc(cite))
            out.append("<div class='g-block'>")
            current = cite
        if not out:
            out.append("<div class='g-block'>")
        parts = ["<p class='gline'>"]
        parts.append("<span class='gm' lang='pa-Guru'>%s</span>" % esc(ln["gurmukhi"]))
        if ln["translit"].strip():
            parts.append("<span class='tr'>%s</span>" % esc(ln["translit"]))
        if ln["is_rahao"]:
            parts.append("<span class='rahao'>Rahao</span>")
        parts.append("</p>")
        out.append("".join(parts))
    if out:
        out.append("</div>")
    return "\n    ".join(out)


def write(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True, help="repository root to write into")
    ap.add_argument("--angs", default=None, help="cache directory for Ang JSON")
    ap.add_argument("--no-fetch", action="store_true", help="use the cache only")
    args = ap.parse_args()

    cache = args.angs or os.path.join(tempfile.gettempdir(), "gurbani-angs")
    if args.no_fetch and not os.path.isdir(cache):
        raise SystemExit("no cache at " + cache)
    angs = fetch_angs(cache)

    # All SGGS lines, in corpus order, and the compositions they belong to.
    all_lines = []
    comps = {}
    for n in range(1, 1431):
        for o in angs[n].get("lines", []):
            ln = sggs_line(o)
            all_lines.append(ln)
            comps.setdefault(o.get("comp_id", 0), []).append(ln)

    # Sri Dasam Granth lines, grouped by Ang as the app's panna pages do.
    dasam = []
    seen = set()
    for key in DASAM_KEYS:
        for o in api_get(bani_path(key)).get("lines", []):
            src = o.get("source", "sggs")
            if src == "sggs":
                continue
            sig = (src, o.get("panna") or 0, o.get("gurmukhi", ""))
            if sig in seen:
                continue
            seen.add(sig)
            dasam.append(extra_line(o, src))
    pannas = {}
    for ln in dasam:
        if ln["source"] == "dasam" and ln["panna"] > 0:
            pannas.setdefault(ln["panna"], []).append(ln)

    root = args.out
    written = 0

    # Ang pages
    for n in range(1, 1431):
        lines = [sggs_line(o) for o in angs[n].get("lines", [])]
        body = render_lines(lines, start_heading="Sri Guru Granth Sahib Ji · Ang %d" % n)
        url = "%s/gurbani/ang/%d" % (SITE, n)
        write(os.path.join(root, "gurbani", "ang", str(n), "index.html"),
              page("Sri Guru Granth Sahib Ji · Ang %d" % n, url,
                   "  <section aria-label='Gurbani text'>\n    " + body + "\n  </section>",
                   "Sri Guru Granth Sahib Ji · Ang %d" % n,
                   sub="Ang %d of 1,430. %d lines." % (n, len(lines))))
        written += 1

    # Shabad pages, one per composition
    for comp_id, lines in sorted(comps.items()):
        if not comp_id:
            continue
        lines = sorted(lines, key=lambda x: x["id"])
        first_ang = lines[0]["ang"]
        last_ang = lines[-1]["ang"]
        if first_ang == last_ang:
            cite = "Sri Guru Granth Sahib Ji · Ang %d" % first_ang
        else:
            cite = "Sri Guru Granth Sahib Ji · Angs %d to %d" % (first_ang, last_ang)
        body = render_lines(lines)
        # A shabad has no name of its own, so the sub-line carries its opening
        # line, exactly as the API returns it.
        first_text = next(ln["gurmukhi"].strip() for ln in lines if ln["gurmukhi"].strip())
        url = "%s/gurbani/shabad/%d?ang=%d" % (SITE, comp_id, first_ang)
        write(os.path.join(root, "gurbani", "shabad", str(comp_id), "index.html"),
              page(cite, url,
                   "  <section aria-label='Gurbani text'>\n    " + body + "\n  </section>",
                   cite, sub="%d lines. Opening line: %s" % (len(lines), first_text)))
        written += 1

    # Sri Dasam Granth Ang pages (the app calls these panna)
    for panna, lines in sorted(pannas.items()):
        body = render_lines(lines, start_heading="Sri Dasam Granth Sahib Ji · Ang %d" % panna)
        url = "%s/gurbani/panna/%d" % (SITE, panna)
        write(os.path.join(root, "gurbani", "panna", str(panna), "index.html"),
              page("Sri Dasam Granth Sahib Ji · Ang %d" % panna, url,
                   "  <section aria-label='Gurbani text'>\n    " + body + "\n  </section>",
                   "Sri Dasam Granth Sahib Ji · Ang %d" % panna,
                   sub="Sri Dasam Granth Sahib Ji. %d lines." % len(lines)))
        written += 1

    # Paath pages
    for key, title in PAATH:
        lines = bani_lines(key)
        body = render_lines(lines)
        url = "%s/gurbani/paath/%s" % (SITE, key)
        write(os.path.join(root, "gurbani", "paath", key, "index.html"),
              page(title, url,
                   "  <section aria-label='Gurbani text'>\n    " + body + "\n  </section>",
                   title, sub="Paath. %d lines." % len(lines)))
        written += 1

    print("pages written: %d (angs 1430, shabads %d, pannas %d, paaths %d)"
          % (written, len(comps), len(pannas), len(PAATH)))
    print("lines: sggs %d, dasam %d" % (len(all_lines), len(dasam)))


if __name__ == "__main__":
    main()
