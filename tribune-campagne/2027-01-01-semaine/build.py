#!/usr/bin/env python3
"""Construit le carrousel « La semaine de La Tribune des Nations » (HTML)."""
import base64, html, json, pathlib

HERE = pathlib.Path(__file__).parent
FS = pathlib.Path(__import__("os").environ.get("FONTSOURCE", HERE / "node_modules" / "@fontsource"))

def font_face(family, path, weight):
    data = base64.b64encode((FS / path).read_bytes()).decode()
    return (f"@font-face{{font-family:'{family}';font-style:normal;font-weight:{weight};"
            f"font-display:block;src:url(data:font/woff2;base64,{data}) format('woff2');}}")

faces = []
for w in (500, 600, 700):
    for sub in ("latin", "latin-ext"):
        faces.append(font_face("Encode Sans Condensed",
                               f"encode-sans-condensed/files/encode-sans-condensed-{sub}-{w}-normal.woff2", w))
for w in (300, 400, 700):
    for sub in ("latin", "latin-ext"):
        faces.append(font_face("Oxygen", f"oxygen/files/oxygen-{sub}-{w}-normal.woff2", w))

emblem = base64.b64encode((HERE / "emblem.png").read_bytes()).decode()
EMB = f"data:image/png;base64,{emblem}"

data = json.loads((HERE / "semaine.json").read_text())
arts = data["articles"]
n = len(arts)
NB = " "

def esc(s):
    for a, b in ((" :", NB + ":"), (" ;", NB + ";"), (" ?", NB + "?"), (" !", NB + "!"), (" °C", NB + "°C"), ("1er ", "1er" + NB), ("« ", "«" + NB), (" »", NB + "»")):
        s = s.replace(a, b)
    return html.escape(s, quote=False)

pages = []
pages.append(f"""
<section class="page cover">
  <div class="cover-top"><img class="emb-big" src="{EMB}" alt=""></div>
  <div class="cover-mid">
    <div class="kicker">La semaine de</div>
    <h1 class="masthead">La Tribune<br>des Nations</h1>
    <div class="rule"></div>
    <div class="dates">{esc(data['dates_cover'])}</div>
    <div class="count">{n} analyses</div>
  </div>
  <div class="foot"><span>ltdn.org</span><span class="arrow">Faites défiler</span></div>
</section>""")

for i, a in enumerate(arts, 1):
    byline = esc(a["auteur"])
    pages.append(f"""
<section class="page art">
  <header class="art-head">
    <img class="emb-small" src="{EMB}" alt="">
    <span class="brand">La Tribune des Nations</span>
    <span class="num">{i:02d}{NB}/{NB}{n:02d}</span>
  </header>
  <div class="art-body">
    <div class="rubrique">{esc(a['rubrique'])}</div>
    <h2 class="title fit">{esc(a['titre'])}</h2>
    <div class="rule"></div>
    <div class="author">{byline}</div>
  </div>
  <div class="foot"><span>ltdn.org</span><span>La semaine de la Tribune</span></div>
</section>""")

pages.append(f"""
<section class="page final">
  <img class="emb-big" src="{EMB}" alt="">
  <div class="final-text">Toutes les analyses<br>sur <span class="site">ltdn.org</span></div>
  <div class="rule center"></div>
  <div class="final-sub">La Tribune des Nations</div>
</section>""")

css = """
:root{--navy:#14213D;--blue:#0865B7;--grey:#5b6476;--line:#d9dde5;}
@page{size:1080px 1350px;margin:0}
*{box-sizing:border-box;margin:0;padding:0}
html,body{background:#fff}
body{font-family:'Oxygen',sans-serif;color:var(--navy);-webkit-print-color-adjust:exact;print-color-adjust:exact}
.page{width:1080px;height:1350px;position:relative;overflow:hidden;background:#fff;page-break-after:always;break-after:page;padding:96px 96px 0}
.page:last-child{page-break-after:auto;break-after:auto}
.page::before{content:"";position:absolute;left:0;top:0;bottom:0;width:18px;background:var(--navy)}
.rule{width:120px;height:6px;background:var(--blue);margin:44px 0}
.rule.center{margin:48px auto}
.foot{position:absolute;left:96px;right:96px;bottom:72px;display:flex;justify-content:space-between;font-family:'Encode Sans Condensed';font-weight:600;font-size:26px;letter-spacing:.08em;text-transform:uppercase;color:var(--grey);border-top:2px solid var(--line);padding-top:28px}
.foot .arrow{color:var(--blue)}
.foot .arrow::after{content:" \\2192"}
/* couverture */
.cover-top{padding-top:40px}
.emb-big{display:block;width:300px;height:auto;margin:0 auto}
.cover .emb-big{margin:0}
.cover-mid{margin-top:84px}
.kicker{font-family:'Encode Sans Condensed';font-weight:600;font-size:40px;letter-spacing:.14em;text-transform:uppercase;color:var(--blue)}
.masthead{font-family:'Encode Sans Condensed';font-weight:700;font-size:150px;line-height:.98;letter-spacing:-.01em;margin-top:18px}
.dates{font-family:'Oxygen';font-weight:400;font-size:44px;line-height:1.3}
.count{font-family:'Encode Sans Condensed';font-weight:600;font-size:40px;margin-top:22px;color:var(--grey);letter-spacing:.04em}
/* pages article */
.art-head{display:flex;align-items:center;gap:22px;border-bottom:2px solid var(--line);padding-bottom:30px}
.emb-small{width:74px;height:auto}
.brand{font-family:'Encode Sans Condensed';font-weight:700;font-size:32px;letter-spacing:.1em;text-transform:uppercase;flex:1}
.num{font-family:'Encode Sans Condensed';font-weight:600;font-size:30px;color:var(--blue);letter-spacing:.06em}
.art-body{position:absolute;left:96px;right:96px;top:250px;bottom:190px;display:flex;flex-direction:column;justify-content:center}
.day{font-family:'Oxygen';font-weight:400;font-size:30px;color:var(--grey);margin-bottom:18px}
.rubrique{font-family:'Encode Sans Condensed';font-weight:700;font-size:36px;letter-spacing:.14em;text-transform:uppercase;color:var(--blue);margin-bottom:34px}
.title{font-family:'Encode Sans Condensed';font-weight:600;font-size:96px;line-height:1.06;letter-spacing:-.005em;max-height:660px;overflow:hidden;padding-bottom:.2em}
.author{font-family:'Oxygen';font-weight:400;font-size:38px;line-height:1.35}
/* page finale */
.final{display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center;padding:96px}
.final .emb-big{width:340px;margin-bottom:72px}
.final-text{font-family:'Encode Sans Condensed';font-weight:700;font-size:100px;line-height:1.05}
.final-text .site{color:var(--blue)}
.final-sub{font-family:'Encode Sans Condensed';font-weight:600;font-size:34px;letter-spacing:.14em;text-transform:uppercase;color:var(--grey)}
"""

fit_js = """
document.fonts.ready.then(()=>{
  document.querySelectorAll('.fit').forEach(el=>{
    let s=96; el.style.fontSize=s+'px';
    while((el.scrollHeight>660) && s>44){ s-=2; el.style.fontSize=s+'px'; }
  });
  document.body.setAttribute('data-ready','1');
});
"""

doc = f"""<!doctype html>
<html lang="fr"><head><meta charset="utf-8">
<title>La semaine de La Tribune des Nations</title>
<style>{''.join(faces)}{css}</style></head>
<body>{''.join(pages)}<script>{fit_js}</script></body></html>"""
(HERE / "semaine.html").write_text(doc, encoding="utf-8")
print("ok", n, "articles", len(doc)//1024, "Ko")
