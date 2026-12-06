"""Render a FusionMecto Instagram reel (1080x1920 MP4, ~20-30 s) from a day's JSON file.

Usage: python3 tools/reel.py content/day-002.json   ->  videos/day-002-reel.mp4

The day JSON needs a "reel" block:
"reel": {
  "hook": "Why birds don't get [shocked]",      # [..] = blue accent, | = line break. Max ~40 chars.
  "sub": "on power lines",                       # optional small line under the hook
  "scenes": [                                    # 3-5 scenes, ~4 s each
    {"title": "Short title", "text": "One or two short sentences, max ~110 chars.",
     "icon": "bolt", "formula": "optional V = I × R"}
  ],
  "end": "Follow for daily AI, electronics, robotics and mechanical lessons",
  "caption": "Instagram caption with hashtags"
}
Music: an original synth background track generated in this script (no copyrighted audio).
"""
import json, math, os, subprocess, sys, tempfile, wave
from pathlib import Path
import numpy as np
from playwright.sync_api import sync_playwright

sys.path.insert(0, str(Path(__file__).resolve().parent))
from render import ACCENT, LOGO, icon, title_html, html  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
W, H, FPS = 1080, 1920, 30
HOOK_S, SCENE_S, END_S, FADE = 2.8, 4.2, 3.0, 0.35

BASE = f"""<!doctype html><html><head><meta charset="utf-8"><style>
*{{box-sizing:border-box}}body{{margin:0;background:#04091C}}
.f{{width:{W}px;height:{H}px;padding:120px 90px 160px;background:radial-gradient(circle at 50% 30%,#0B1A3D 0%,#04091C 70%);
color:#E8F1FF;font-family:Inter,sans-serif;display:flex;flex-direction:column;gap:44px;overflow:hidden}}
.head{{font-family:Anton,'Archivo Black',sans-serif;text-transform:uppercase;letter-spacing:.5px}}
.brand{{display:flex;align-items:center;gap:16px;font-size:38px}}
.mid{{flex:1;display:flex;flex-direction:column;justify-content:center;gap:44px}}
.hook{{margin:0;font-size:140px;line-height:1.02}}
.sub{{margin:0;font-size:52px;color:#B8C7E0}}
.badge{{align-self:flex-start;font-size:34px;letter-spacing:2px;color:#04091C;background:{ACCENT};padding:10px 26px;border-radius:999px}}
.st{{margin:0;font-size:104px;line-height:1.04}}
.tx{{margin:0;font-size:54px;line-height:1.4;color:#DCE6F7}}
.fx{{border:3px solid {ACCENT};border-radius:28px;padding:34px 40px;background:#071A3A;font-family:'DejaVu Sans Mono',monospace;font-size:56px;color:#E8F1FF}}
.bar{{height:10px;border-radius:5px;background:#1A2B52;overflow:hidden}}
.bar i{{display:block;height:100%;background:{ACCENT}}}
</style></head><body>"""

def brand():
    return (f'<div class="brand"><img src="data:image/png;base64,{LOGO}" style="width:96px;height:88px;object-fit:contain">'
            f'<span class="head">FUSION<span style="color:{ACCENT}">MECTO</span></span></div>')

def hook_scene(r):
    sub = f'<p class="sub">{html.escape(r["sub"])}</p>' if r.get("sub") else ""
    return BASE + f'<div class="f">{brand()}<div class="mid"><h1 class="hook head">{title_html(r["hook"])}</h1>{sub}</div></div></body></html>'

def content_scene(s, n, total):
    ic = f'<div>{icon(s["icon"], 150)}</div>' if s.get("icon") else ""
    fx = f'<div class="fx">{html.escape(s["formula"])}</div>' if s.get("formula") else ""
    pct = int(100 * n / total)
    return BASE + (f'<div class="f">{brand()}<div class="mid"><span class="badge head">{n}/{total}</span>{ic}'
                   f'<h2 class="st head">{html.escape(s["title"])}</h2><p class="tx">{html.escape(s["text"])}</p>{fx}</div>'
                   f'<div class="bar"><i style="width:{pct}%"></i></div></div></body></html>')

def end_scene(r):
    return BASE + (f'<div class="f" style="background:#04091C"><div class="mid" style="align-items:center;text-align:center">'
                   f'<img src="data:image/png;base64,{LOGO}" style="width:420px;height:386px;object-fit:contain">'
                   f'<h2 class="st head">FOLLOW <span style="color:{ACCENT}">@FUSIONMECTO</span></h2>'
                   f'<p class="tx">{html.escape(r.get("end","Daily AI, electronics, robotics and mechanical lessons"))}</p>'
                   f'<p class="sub">Save this reel for your exams</p></div></div></body></html>')

def music(path, seconds, sr=44100):
    """Original calm electronic pad + soft beat, 96 bpm."""
    t = np.arange(int(seconds * sr)) / sr
    out = np.zeros_like(t)
    chords = [[57, 60, 64], [53, 57, 60], [48, 52, 55], [55, 59, 62]]  # Am F C G
    bar = 60 / 96 * 4
    for i, ch in enumerate(chords * int(seconds // (bar * 4) + 1)):
        s, e = int(i * bar * sr), int((i + 1) * bar * sr)
        if s >= len(t): break
        seg = t[s:e] - t[s]
        env = np.minimum(1, seg / 0.6) * np.minimum(1, (bar - seg) / 0.6)
        for m in ch:
            f = 440 * 2 ** ((m - 69) / 12)
            out[s:e] += 0.05 * env * (np.sin(2 * math.pi * f * seg) + 0.3 * np.sin(2 * math.pi * 2 * f * seg))
    beat = 60 / 96
    for k in range(int(seconds / beat)):
        s = int(k * beat * sr); n = int(0.18 * sr)
        if s + n > len(t): break
        seg = np.arange(n) / sr
        out[s:s + n] += 0.35 * np.sin(2 * math.pi * (55 + 60 * np.exp(-seg * 30)) * seg) * np.exp(-seg * 18)
        if k % 2 == 1:
            out[s:s + n] += 0.04 * np.random.uniform(-1, 1, n) * np.exp(-seg * 40)
    out *= np.minimum(1, t / 1.0) * np.minimum(1, (seconds - t) / 1.5)
    out = np.int16(np.clip(out / max(1e-9, np.abs(out).max()) * 0.6, -1, 1) * 32767)
    with wave.open(str(path), "w") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes(out.tobytes())

def main(path):
    data = json.loads(Path(path).read_text())
    r = data["reel"]
    stem = Path(path).stem
    out_dir = ROOT / "videos"; out_dir.mkdir(exist_ok=True)
    out = out_dir / f"{stem}-reel.mp4"
    tmp = Path(tempfile.mkdtemp())
    scenes = [(hook_scene(r), HOOK_S)]
    total = len(r["scenes"])
    scenes += [(content_scene(s, i, total), SCENE_S) for i, s in enumerate(r["scenes"], 1)]
    scenes.append((end_scene(r), END_S))
    with sync_playwright() as pw:
        b = pw.chromium.launch(executable_path=os.environ.get("CHROME", "/usr/bin/google-chrome"))
        pg = b.new_page(viewport={"width": W, "height": H})
        for i, (page, _) in enumerate(scenes):
            pg.set_content(page); pg.wait_for_timeout(150)
            over = pg.evaluate("() => { const e=document.querySelector('.f'); return e.scrollHeight - e.clientHeight; }")
            if over > 0:
                print(f"WARNING reel scene {i+1}: content overflows by {over}px - shorten text")
            pg.screenshot(path=str(tmp / f"s{i}.png"))
        b.close()
    clips = []
    for i, (_, dur) in enumerate(scenes):
        c = tmp / f"c{i}.mp4"
        frames = int(dur * FPS)
        vf = (f"scale={W*2}:{H*2},zoompan=z='1+0.035*on/{frames}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)'"
              f":d={frames}:s={W}x{H}:fps={FPS},format=yuv420p")
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-loop", "1", "-i", str(tmp / f"s{i}.png"),
                        "-vf", vf, "-t", str(dur), "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", str(c)], check=True)
        clips.append((c, dur))
    # crossfade chain
    inputs, filt, last, offset = [], [], "0:v", 0.0
    for c, _ in clips:
        inputs += ["-i", str(c)]
    for i in range(1, len(clips)):
        offset += clips[i - 1][1] - FADE
        lbl = f"v{i}"
        filt.append(f"[{last}][{i}:v]xfade=transition=fade:duration={FADE}:offset={offset:.2f}[{lbl}]")
        last = lbl
    total_s = sum(d for _, d in clips) - FADE * (len(clips) - 1)
    wav = tmp / "music.wav"; music(wav, total_s)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *inputs, "-i", str(wav), "-filter_complex", ";".join(filt),
                    "-map", f"[{last}]", "-map", f"{len(clips)}:a", "-c:v", "libx264", "-preset", "veryfast",
                    "-crf", "21", "-pix_fmt", "yuv420p", "-r", str(FPS), "-c:a", "aac", "-b:a", "128k",
                    "-movflags", "+faststart", "-shortest", str(out)], check=True)
    print(out.relative_to(ROOT), f"{total_s:.1f}s")

if __name__ == "__main__":
    main(sys.argv[1])
