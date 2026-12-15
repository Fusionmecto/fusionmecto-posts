"""Render a practical animated reel (1080x1920 MP4) from an animation scene file.

Usage: python3 tools/animate.py animations/day-005-2.html --part 7 [--style explainer]   ->  videos/day-005-2.mp4
       (--part N adds the series badge and "Follow for #N+1" on the end card.
        --style short (default): "Engineering in 15s", DURATION 11-14 s.
        --style explainer: "Engineering explained", DURATION 24-29 s, step-by-step captions with a label each:
        CAPTIONS = [{from: 0, to: 3, label: "THE QUESTION", text: "..."}, {.., label: "1 · WHAT IT IS"}, ...])

A scene file is an HTML fragment: one <svg id="scene" viewBox="0 0 1080 1000"> plus a <script> that defines
  DURATION = 13;                                   // seconds (11-14). Viewers watch ~6-10 s: show the answer by second 3
  HOOK = "How parking sensors|[measure distance]";  // [..] = blue accent, | = line break, max ~40 chars
  CAPTIONS = [{from: 2.5, to: 6, text: "..."}];     // what is happening, max ~45 chars each
  SOUNDS = [{t: 3.1, freq: 2000, dur: 0.08}];       // optional beeps/clicks synced to the animation
  function frame(t) { ... }                         // set SVG attributes for time t (seconds). Must be
                                                    // deterministic: no Date.now(), no requestAnimationFrame.
The shell adds the FusionMecto header, the hook title, captions, a progress bar and an end card.
Draw the machine actually working (moving parts, signals, live numbers), not slides of text.
Music: original synth track from reel.py (no copyrighted audio), mixed with SOUNDS.
Voiceover (--voice): each caption is spoken with the built-in flite voice, starting at caption.from. Give each caption
a `say` field with the words to speak (write numbers and symbols as words: "one point five milliseconds", "times",
"degrees"); without `say` the caption text is spoken after simple symbol replacement. Speech must fit its caption slot
(it is sped up at most 1.2x; a WARNING is printed if it still does not fit). Music is turned down under the voice.
"""
import html as H, json, os, re, subprocess, sys, tempfile, wave
from pathlib import Path
import numpy as np
from playwright.sync_api import sync_playwright

sys.path.insert(0, str(Path(__file__).resolve().parent))
from render import ACCENT, LOGO  # noqa: E402
from reel import music  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
W, HGT, FPS, END_S = 1080, 1920, 30, 1.2

SHELL = """<!doctype html><html><head><meta charset="utf-8"><style>
*{box-sizing:border-box}body{margin:0;background:#04091C;overflow:hidden}
#f{position:relative;width:1080px;height:1920px;background:radial-gradient(circle at 50% 45%,#0B1A3D 0%,#04091C 70%);color:#E8F1FF;font-family:Inter,sans-serif}
.head{font-family:Anton,'Archivo Black',sans-serif;text-transform:uppercase;letter-spacing:.5px}
#brand{position:absolute;left:80px;top:70px;display:flex;align-items:center;gap:16px;font-size:38px}
#hook{position:absolute;left:80px;right:80px;top:190px;margin:0;font-size:96px;line-height:1.04}
#stage{position:absolute;left:0;top:470px;width:1080px;height:1000px}
#cap{position:absolute;left:70px;right:70px;top:1490px;min-height:240px;padding:30px 40px;border-radius:30px;background:rgba(8,18,43,.92);
 border:3px solid #1A2B52;font-size:52px;line-height:1.3;font-weight:600;display:flex;flex-direction:column;justify-content:center;gap:10px}
#capl{font-family:Anton,sans-serif;font-size:34px;letter-spacing:2px;color:ACCENT;text-transform:uppercase}
#series{position:absolute;right:80px;top:78px;font-size:34px;letter-spacing:1px;color:#04091C;background:ACCENT;padding:8px 22px;border-radius:999px}
#bar{position:absolute;left:80px;right:80px;top:1810px;height:10px;border-radius:5px;background:#1A2B52;overflow:hidden}
#bar i{display:block;height:100%;width:0;background:ACCENT}
#end{position:absolute;inset:0;background:#04091C;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:40px;text-align:center;opacity:0}
.a{color:ACCENT}
</style></head><body><div id="f">
<div id="brand"><img src="data:image/png;base64,LOGO" style="width:96px;height:88px;object-fit:contain"><span class="head">FUSION<span class="a">MECTO</span></span></div>
<h1 id="hook" class="head"></h1>
@@SERIES@@
<div id="stage">@@SCENE@@</div>
<div id="cap"><span id="capl"></span><span id="capt"></span></div>
<div id="bar"><i id="bari"></i></div>
<div id="end"><img src="data:image/png;base64,LOGO" style="width:420px;height:386px;object-fit:contain">
<h2 class="head" style="margin:0;font-size:104px">FOLLOW <span class="a">@FUSIONMECTO</span></h2>
<p style="margin:0;font-size:52px;line-height:1.4;color:#DCE6F7;padding:0 90px">@@ENDLINE@@</p></div>
</div>
<script>
var SOUNDS=[];
@@SCRIPT@@
function esc(s){return s.replace(/&/g,'&amp;').replace(/</g,'&lt;')}
document.getElementById('hook').innerHTML=esc(HOOK).replace(/\\[(.+?)\\]/g,'<span class="a">$1</span>').replace(/\\|/g,'<br>');
window.__set=function(t){
  var end=document.getElementById('end'), total=DURATION+@@ENDS@@;
  end.style.opacity = t<DURATION ? 0 : Math.min(1,(t-DURATION)/0.25);
  document.getElementById('bari').style.width=(100*Math.min(1,t/DURATION))+'%';
  var c=null; for(var i=0;i<CAPTIONS.length;i++){if(t>=CAPTIONS[i].from&&t<CAPTIONS[i].to)c=CAPTIONS[i];}
  var cap=document.getElementById('cap'), ct=document.getElementById('capt');
  var cl=document.getElementById('capl'); cl.textContent=(c&&c.label)?c.label:''; cl.style.display=(c&&c.label)?'block':'none';
  if(c){ct.textContent=c.text; cap.style.opacity=Math.min(1,(t-c.from)/0.25,(c.to-t)/0.25);} else cap.style.opacity=0;
  frame(Math.min(t,DURATION));
};
</script></body></html>"""

def build(scene_path, part=None, style="short"):
    src = Path(scene_path).read_text()
    m = re.search(r"<script>(.*?)</script>", src, re.S)
    if not m:
        sys.exit("scene file needs one <script> block")
    script = m.group(1)
    scene = src[:m.start()] + src[m.end():]
    name = "ENGINEERING EXPLAINED" if style == "explainer" else "ENGINEERING IN 15s"
    series = f'<div id="series" class="head">{name} · #{part}</div>' if part else ""
    endline = (f"Follow for part #{part + 1}: one engineering idea explained every few hours" if part
               else "Practical AI, electronics, robotics and mechanical lessons every day")
    page = (SHELL.replace("ACCENT", ACCENT).replace("LOGO", LOGO).replace("@@ENDS@@", str(END_S))
            .replace("@@SERIES@@", series).replace("@@ENDLINE@@", endline)
            .replace("@@SCRIPT@@", script).replace("@@SCENE@@", scene))
    return page

def sounds_track(sounds, seconds, sr=44100):
    out = np.zeros(int(seconds * sr))
    for s in sounds:
        n = int(s.get("dur", 0.08) * sr); st = int(s["t"] * sr)
        if st >= len(out): continue
        seg = np.arange(min(n, len(out) - st)) / sr
        env = np.minimum(1, seg / 0.005) * np.minimum(1, (s.get("dur", 0.08) - seg) / 0.01)
        out[st:st + len(seg)] += s.get("vol", 0.5) * env * np.sin(2 * np.pi * s.get("freq", 1800) * seg)
    return out

SPOKEN = [("°", " degrees"), ("×", " times "), ("÷", " divided by "), ("−", " minus "), ("≈", " about "),
          ("→", ", so "), (" ms", " milliseconds"), ("%", " percent"), ("Ω", " ohms"), ("µ", " micro"), ("·", " "), ("=", " equals ")]

def speakable(s):
    for a, b in SPOKEN:
        s = s.replace(a, b)
    return " ".join(s.split())

def voice_track(caps, seconds, voice, tmp, sr=44100):
    out = np.zeros(int(seconds * sr))
    for i, c in enumerate(caps):
        text = c.get("say") or speakable(c["text"])
        tf = tmp / f"say{i}.txt"; tf.write_text(text)
        raw = tmp / f"say{i}.wav"
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "lavfi", "-i",
                        f"flite=textfile={tf}:voice={voice}", "-ar", str(sr), "-ac", "1", str(raw)], check=True)
        with wave.open(str(raw)) as w:
            n = w.getnframes()
        slot = c["to"] - c["from"] - 0.15
        speed = max(1.0, (n / sr) / slot) if slot > 0 else 1.0
        if speed > 1.0:
            fast = tmp / f"say{i}f.wav"
            subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(raw), "-filter:a",
                            f"atempo={min(speed, 1.2):.3f}", "-ar", str(sr), str(fast)], check=True)
            raw = fast
            if speed > 1.2:
                print(f"WARNING voice for caption {i+1} is {n/sr:.1f}s but the slot is {slot:.1f}s: shorten 'say'")
        with wave.open(str(raw)) as w:
            a = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(float) / 32767
        st = int((c["from"] + 0.1) * sr)
        a = a[:max(0, min(len(a), len(out) - st))]
        out[st:st + len(a)] += a
    return out

def main(scene_path, part=None, style="short", voice=None):
    stem = Path(scene_path).stem
    out = ROOT / "videos" / f"{stem}.mp4"; out.parent.mkdir(exist_ok=True)
    tmp = Path(tempfile.mkdtemp())
    with sync_playwright() as pw:
        b = pw.chromium.launch(executable_path=os.environ.get("CHROME", "/usr/bin/google-chrome"))
        pg = b.new_page(viewport={"width": W, "height": HGT})
        pg.set_content(build(scene_path, part, style)); pg.wait_for_timeout(300)
        dur = pg.evaluate("DURATION"); sounds = pg.evaluate("SOUNDS"); caps = pg.evaluate("CAPTIONS")
        over = pg.evaluate("() => { const h=document.getElementById('hook'); return h.getBoundingClientRect().bottom - 460; }")
        if over > 0: print(f"WARNING hook title too long: overlaps the stage by {over:.0f}px")
        lo, hi = (24, 29) if style == "explainer" else (11, 14)
        if not lo <= dur <= hi: print(f"WARNING DURATION is {dur}s: a {style} reel should be {lo}-{hi} s")
        total = dur + END_S
        n = int(total * FPS)
        ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "image2pipe", "-framerate", str(FPS), "-i", "-",
                               "-c:v", "libx264", "-preset", "veryfast", "-crf", "21", "-pix_fmt", "yuv420p",
                               str(tmp / "v.mp4")], stdin=subprocess.PIPE)
        for i in range(n):
            pg.evaluate(f"window.__set({i / FPS})")
            ff.stdin.write(pg.screenshot(type="jpeg", quality=88))
        ff.stdin.close(); ff.wait()
        b.close()
    sr = 44100
    wav = tmp / "m.wav"; music(wav, total)
    with wave.open(str(wav)) as w:
        base = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(float) / 32767 * 0.45
    fx = sounds_track(sounds, total)
    mix = base[:len(fx)] + fx[:len(base)]
    if voice:
        vo = voice_track(caps, total, voice, tmp)
        n = min(len(mix), len(vo))
        duck = np.clip(1 - 3 * np.convolve(np.abs(vo[:n]), np.ones(8820) / 8820, mode="same"), 0.3, 1)
        mix = mix[:n] * duck + vo[:n] * 1.6
    mix = np.int16(np.clip(mix / max(1, np.abs(mix).max()), -1, 1) * 32767)
    with wave.open(str(tmp / "a.wav"), "w") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes(mix.tobytes())
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(tmp / "v.mp4"), "-i", str(tmp / "a.wav"),
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", "-shortest", str(out)], check=True)
    print(out.relative_to(ROOT), f"{total:.1f}s")

if __name__ == "__main__":
    import argparse
    ap = argparse.ArgumentParser(); ap.add_argument("scene"); ap.add_argument("--part", type=int)
    ap.add_argument("--style", choices=["short", "explainer"], default="short")
    ap.add_argument("--voice", choices=["rms", "slt", "awb", "kal16"], help="add a spoken voiceover with this voice")
    a = ap.parse_args(); main(a.scene, a.part, a.style, a.voice)
