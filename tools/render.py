"""Render FusionMecto Instagram posts (1080x1350 PNG) from a day's JSON file.

Usage: python3 tools/render.py content/day-001.json
Writes a carousel per post: images/day-001-<post>-<slide>.png
(slide 1 = cover, then one deep-explanation slide per item, last = recap; minimum 5 slides).

Post JSON shape:
{
  "day": 1,
  "posts": [
    {
      "slot": "morning" | "midday" | "evening",
      "label": "BASICS",                       # pill text, top right
      "layout": "grid" | "list" | "steps",
      "title": "What is [Mechatronics?]",      # [..] = blue accent; "|" = line break
      "subtitle": "One short line.",
      "items": [{"title": "...", "text": "...", "icon": "gear",
                 "detail": {"definition": "2 sentences, max ~170 chars",
                            "points": ["4 key points, max ~60 chars each"],
                            "example_label": "Example" | "Formula",
                            "example": "one concrete example or formula, max ~100 chars"}}],
      "recap": {"title": "Short|[accent]", "points": ["4-5 takeaways"], "question": "question for comments"},
      "footer": "Short closing line.",
      "cta": "SWIPE →",
      "caption": "Instagram caption with hashtags"
    }
  ]
}
grid = exactly 4 items, list = 4-5 items with icons, steps = 3-5 numbered items.
Icons: see ICONS below.
"""
import base64, html, json, os, re, sys
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
ACCENT = "#1EB4FF"
LOGO = base64.b64encode((ROOT / "assets/logo-mark.png").read_bytes()).decode()

ICONS = {
    "gear": '<circle cx="12" cy="12" r="3"/><path d="M12 2v3M12 19v3M2 12h3M19 12h3M4.9 4.9l2.1 2.1M17 17l2.1 2.1M4.9 19.1L7 17M17 7l2.1-2.1"/>',
    "bolt": '<path d="M13 2L4 14h7l-1 8 9-12h-7z"/>',
    "chip": '<rect x="6" y="6" width="12" height="12" rx="2"/><path d="M9 2v4M15 2v4M9 18v4M15 18v4M2 9h4M2 15h4M18 9h4M18 15h4"/>',
    "loop": '<path d="M3 12a9 9 0 0 1 15.5-6.2M21 12a9 9 0 0 1-15.5 6.2"/><path d="M18 2v4h-4M6 22v-4h4"/>',
    "phone": '<rect x="6" y="2" width="12" height="20" rx="2"/><path d="M11 18h2"/>',
    "door": '<path d="M4 21V4h16v17"/><path d="M12 4v17M2 21h20"/>',
    "car": '<path d="M3 16l2-6h14l2 6v3H3z"/><circle cx="7.5" cy="19" r="1.5"/><circle cx="16.5" cy="19" r="1.5"/>',
    "thermo": '<path d="M10 13.5V4a2 2 0 0 1 4 0v9.5a4 4 0 1 1-4 0z"/>',
    "rotate": '<path d="M21 12a9 9 0 1 1-3-6.7"/><path d="M21 3v6h-6"/>',
    "motor": '<circle cx="12" cy="12" r="7"/><circle cx="12" cy="12" r="2"/><path d="M12 5v5M19 12h-5"/>',
    "robot": '<rect x="5" y="8" width="14" height="11" rx="2"/><path d="M12 4v4M9 13h.01M15 13h.01M9 16h6"/>',
    "sensor": '<path d="M5 12a7 7 0 0 1 14 0M8 12a4 4 0 0 1 8 0"/><circle cx="12" cy="12" r="1"/><path d="M12 13v8"/>',
    "wave": '<path d="M2 12c2-4 4-4 6 0s4 4 6 0 4-4 6 0"/>',
    "battery": '<rect x="2" y="7" width="18" height="10" rx="2"/><path d="M22 11v2M6 10v4M10 10v4"/>',
    "code": '<path d="M8 6l-6 6 6 6M16 6l6 6-6 6"/>',
    "factory": '<path d="M2 21V10l6 4V10l6 4V6h8v15z"/><path d="M6 17h2M11 17h2M16 17h2"/>',
    "plane": '<path d="M2 16l20-8-8 14-2-6z"/>',
    "light": '<path d="M9 18h6M10 22h4M12 2a7 7 0 0 0-4 12.7V16h8v-1.3A7 7 0 0 0 12 2z"/>',
    "wrench": '<path d="M14.7 6.3a4 4 0 0 0-5.4 5.4L3 18l3 3 6.3-6.3a4 4 0 0 0 5.4-5.4l-2.6 2.6-2.4-.6-.6-2.4z"/>',
    "eye": '<path d="M2 12s4-7 10-7 10 7 10 7-4 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>',
    "cube": '<path d="M12 2l9 5v10l-9 5-9-5V7z"/><path d="M12 22V12M21 7l-9 5-9-5"/>',
    "chart": '<path d="M3 3v18h18"/><path d="M7 15l4-4 3 3 5-6"/>',
    "wifi": '<path d="M2 9a15 15 0 0 1 20 0M5 12.5a10 10 0 0 1 14 0M8.5 16a5 5 0 0 1 7 0"/><circle cx="12" cy="19" r="1"/>',
    "drop": '<path d="M12 2s7 8 7 13a7 7 0 0 1-14 0c0-5 7-13 7-13z"/>',
    "check": '<path d="M4 12l5 5L20 6"/>',
}

def icon(name, size=46):
    body = ICONS.get(name, ICONS["gear"])
    return (f'<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="{ACCENT}" '
            f'stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">{body}</svg>')

def title_html(t):
    t = html.escape(t)
    t = re.sub(r"\[(.+?)\]", rf'<span style="color:{ACCENT}">\1</span>', t)
    return t.replace("|", "<br>")

CSS = f"""
*{{box-sizing:border-box}} body{{margin:0;background:#04091C}}
.post{{width:1080px;height:1350px;padding:72px 80px;background:#04091C;color:#E8F1FF;font-family:Inter,sans-serif;display:flex;flex-direction:column;gap:38px;overflow:hidden}}
.head{{font-family:Anton,'Archivo Black',sans-serif;font-weight:400;text-transform:uppercase;letter-spacing:.5px}}
.top{{display:flex;align-items:center;justify-content:space-between}}
.brand{{display:flex;align-items:center;gap:14px;font-size:30px}}
.pill{{font-size:24px;letter-spacing:2px;color:#04091C;background:{ACCENT};padding:8px 20px;border-radius:999px}}
h1{{margin:0;font-size:{{H1}}px;line-height:1.02}}
.sub{{margin:16px 0 0;font-size:32px;line-height:1.35;color:#B8C7E0}}
.card{{border:2px solid #1A2B52;border-radius:20px;background:#08122B}}
.grid{{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:20px}}
.grid .card{{padding:26px;display:flex;flex-direction:column;gap:10px}}
.grid h2{{margin:0;font-size:36px}}
.rows{{display:flex;flex-direction:column;gap:14px}}
.rows .card{{display:flex;gap:22px;align-items:center;padding:18px 24px}}
.rows h2{{margin:0;font-size:30px;font-weight:600;font-family:Inter,sans-serif;text-transform:none;letter-spacing:0}}
p.t{{margin:0;font-size:24px;line-height:1.35;color:#9FB2D3}}
.num{{flex:none;width:60px;font-size:50px;line-height:1;color:{ACCENT}}}
.foot{{margin-top:auto;display:flex;align-items:center;justify-content:space-between;gap:24px;border-top:2px solid #1A2B52;padding-top:26px}}
.foot p{{margin:0;font-size:26px;color:#B8C7E0}}
.cta{{font-size:28px;color:{ACCENT};white-space:nowrap}}
"""

def render_post(p):
    items = p["items"]
    if p["layout"] == "grid":
        body = '<div class="grid">' + "".join(
            f'<div class="card">{icon(i.get("icon","gear"))}<h2 class="head">{html.escape(i["title"])}</h2>'
            f'<p class="t">{html.escape(i["text"])}</p></div>' for i in items) + "</div>"
    elif p["layout"] == "steps":
        body = '<div class="rows">' + "".join(
            f'<div class="card" style="align-items:flex-start"><span class="num head">{n:02d}</span>'
            f'<div><h2>{html.escape(i["title"])}</h2><p class="t">{html.escape(i["text"])}</p></div></div>'
            for n, i in enumerate(items, 1)) + "</div>"
    else:
        body = '<div class="rows">' + "".join(
            f'<div class="card"><span style="flex:none">{icon(i.get("icon","gear"),48)}</span>'
            f'<div><h2>{html.escape(i["title"])}</h2><p class="t">{html.escape(i["text"])}</p></div></div>'
            for i in items) + "</div>"
    lines = p["title"].count("|") + 1
    h1 = 108 if lines <= 2 and len(p["title"]) <= 30 else 92
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>{CSS.replace('{H1}', str(h1))}</style></head><body>
<div class="post">
 <div class="top"><div class="brand"><img src="data:image/png;base64,{LOGO}" style="width:76px;height:70px;object-fit:contain">
  <span class="head">FUSION<span style="color:{ACCENT}">MECTO</span></span></div>
  <span class="pill head">{html.escape(p.get("label",""))}</span></div>
 <div><h1 class="head">{title_html(p["title"])}</h1><p class="sub">{html.escape(p.get("subtitle",""))}</p></div>
 {body}
 <div class="foot"><p>{html.escape(p.get("footer",""))}</p><span class="cta head">{html.escape(p.get("cta","SAVE FOR LATER"))}</span></div>
</div></body></html>"""

SLIDE_CSS = f"""
.kicker{{font-size:28px;letter-spacing:3px;color:{ACCENT}}}
.term{{display:flex;align-items:center;gap:24px;margin-top:10px}}
.term h1{{font-size:84px;line-height:1.02}}
.def{{margin:0;font-size:33px;line-height:1.45;color:#E8F1FF}}
.pts{{padding:28px 32px;display:flex;flex-direction:column;gap:16px}}
.pts h3{{margin:0 0 4px;font-size:26px;letter-spacing:2px;color:{ACCENT}}}
.pt{{display:flex;gap:16px;font-size:27px;line-height:1.4;color:#C9D6EC}}
.pt svg{{flex:none;margin-top:4px}}
.ex{{border:2px solid {ACCENT};border-radius:20px;padding:24px 30px;background:#071A3A}}
.ex h3{{margin:0 0 8px;font-size:26px;letter-spacing:2px;color:{ACCENT}}}
.ex p{{margin:0;font-size:28px;line-height:1.45;color:#E8F1FF}}
.ex.formula p{{font-family:'DejaVu Sans Mono',monospace;font-size:34px}}
"""

def shell(top_right, inner, footer, cta):
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>{CSS.replace('{H1}','92')}{SLIDE_CSS}</style></head><body>
<div class="post">
 <div class="top"><div class="brand"><img src="data:image/png;base64,{LOGO}" style="width:76px;height:70px;object-fit:contain">
  <span class="head">FUSION<span style="color:{ACCENT}">MECTO</span></span></div>
  <span class="pill head">{html.escape(top_right)}</span></div>
 {inner}
 <div class="foot"><p>{html.escape(footer)}</p><span class="cta head">{html.escape(cta)}</span></div>
</div></body></html>"""

def check(size=26):
    return icon("check", size)

def render_detail(p, item, n, total):
    d = item["detail"]
    pts = "".join(f'<div class="pt">{check()}<span>{html.escape(x)}</span></div>' for x in d["points"])
    ex = ""
    if d.get("example"):
        cls = "ex formula" if d.get("example_label", "").upper() == "FORMULA" else "ex"
        ex = (f'<div class="{cls}"><h3 class="head">{html.escape(d.get("example_label","Example"))}</h3>'
              f'<p>{html.escape(d["example"])}</p></div>')
    ic = icon(item["icon"], 84) if item.get("icon") else f'<span class="num head" style="font-size:84px;width:auto">{n-1:02d}</span>'
    topic = re.sub(r"[\[\]]", "", p["title"]).replace("|", " ")
    inner = (f'<div><div class="kicker head">{html.escape(topic)}</div>'
             f'<div class="term">{ic}<h1 class="head">{html.escape(item["title"])}</h1></div></div>'
             f'<p class="def">{html.escape(d["definition"])}</p>'
             f'<div class="card pts"><h3 class="head">KEY POINTS</h3>{pts}</div>{ex}')
    return shell(f"{n}/{total}", inner, d.get("footer", "Keep swiping to learn more."), "SWIPE →")

def render_recap(p, n, total):
    r = p["recap"]
    pts = "".join(f'<div class="pt">{check(30)}<span style="font-size:31px">{html.escape(x)}</span></div>' for x in r["points"])
    inner = (f'<div><div class="kicker head">QUICK RECAP</div><h1 class="head" style="margin-top:10px">{title_html(r["title"])}</h1></div>'
             f'<div class="card pts" style="gap:22px">{pts}</div>'
             f'<div class="ex"><h3 class="head">YOUR TURN</h3><p>{html.escape(r["question"])}</p></div>')
    return shell(f"{n}/{total}", inner, "Save this post and share it with a classmate.", "FOLLOW FOR MORE")

def slides_for(p):
    """Cover, one deep-explanation slide per item, recap. Minimum 5 slides."""
    total = 1 + len(p["items"]) + 1
    out = [render_post(p)]
    for k, it in enumerate(p["items"], 2):
        out.append(render_detail(p, it, k, total))
    out.append(render_recap(p, total, total))
    return out

def main(path):
    data = json.loads(Path(path).read_text())
    stem = Path(path).stem
    out_dir = ROOT / "images"
    out_dir.mkdir(exist_ok=True)
    outs = []
    with sync_playwright() as pw:
        b = pw.chromium.launch(executable_path=os.environ.get("CHROME", "/usr/bin/google-chrome"))
        pg = b.new_page(viewport={"width": 1080, "height": 1350})
        for n, p in enumerate(data["posts"], 1):
            slides = slides_for(p)
            if len(slides) < 5:
                print(f"WARNING post {n}: only {len(slides)} slides, needs at least 5 (add items)")
            for s, page in enumerate(slides, 1):
                pg.set_content(page)
                pg.wait_for_timeout(150)
                over = pg.evaluate("() => { const e=document.querySelector('.post'); return e.scrollHeight - e.clientHeight; }")
                if over > 0:
                    print(f"WARNING post {n} slide {s}: content overflows by {over}px - shorten text")
                out = out_dir / f"{stem}-{n}-{s}.png"
                pg.screenshot(path=str(out), clip={"x": 0, "y": 0, "width": 1080, "height": 1350})
                outs.append(out)
        b.close()
    for o in outs:
        print(o.relative_to(ROOT))

if __name__ == "__main__":
    main(sys.argv[1])
