# Builds 4 black-and-white A5 posters with a QR code to git.kubanovak.cz.
# Output: plakat-<id>.html, .pdf (print size) and .png (preview). Run: python3 build.py
import json, os, re, subprocess, segno
HERE = os.path.dirname(os.path.abspath(__file__))
URL = "https://git.kubanovak.cz"
SHELL = os.path.expanduser("~/Library/Caches/ms-playwright/chromium_headless_shell-1255/chrome-headless-shell-mac-arm64/chrome-headless-shell")
data = json.loads(re.search(r"window\.REPO = (\{.*\});", open(os.path.join(HERE, "..", "repo-data.js")).read(), re.S).group(1))
c = data["counts"]
qr = segno.make(URL, error="m")
def qrsvg(px):  # crisp inline SVG, quiet zone 2 modules
    s = qr.svg_inline(scale=1, border=2, dark="#000", light="#fff")
    n = re.search(r'width="(\d+)"', s).group(1)
    s = re.sub(r'<svg width="\d+" height="\d+"', f'<svg viewBox="0 0 {n} {n}" style="width:{px};height:{px};display:block" shape-rendering="crispEdges"', s, 1)
    return s
ELF = "../elf-gnome.webp"
BASE = """<!doctype html><html lang="cs"><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Inter:opsz,wght@14..32,400;14..32,500;14..32,600;14..32,700;14..32,800&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet">
<style>@page{size:%(w)s %(h)s;margin:0}*{box-sizing:border-box}html,body{margin:0}
body{width:%(w)s;height:%(h)s;background:#fff;color:#000;font-family:Inter,sans-serif;position:relative;overflow:hidden;-webkit-print-color-adjust:exact}
.mono{font-family:'JetBrains Mono',monospace}%(css)s</style></head><body>%(body)s</body></html>"""
P = ("148mm", "210mm"); L = ("210mm", "148mm")
dot = '<span style="display:inline-block;width:.22em;height:.22em;border-radius:50%;background:#000;margin-left:.08em"></span>'
posters = {}
# A: Try me. Huge type, QR at the bottom.
posters["a-try-me"] = (P, """
.t{position:absolute;left:12mm;top:14mm;font-size:52mm;line-height:.84;font-weight:800;letter-spacing:-.06em}
.s{position:absolute;left:12mm;top:112mm;width:100mm;font-size:5.2mm;line-height:1.3;font-weight:500;letter-spacing:-.01em}
.q{position:absolute;right:10mm;bottom:12mm}.u{position:absolute;left:12mm;bottom:13mm;font-size:4.6mm;font-weight:600}
.n{position:absolute;left:12mm;bottom:21mm;font-size:3.3mm}""",
f"""<div class="t">Try<br>me{dot}</div>
<div class="s">Skilly, know-how a pravidla pro tvého Clauda. Naskenuj, vlož jeden text a projdi si to se svou AI.</div>
<div class="n mono">{c['skills']} skillů · {c['knowledge']} poznámek · {c['routines']} rutiny</div>
<div class="u">git.kubanovak.cz</div><div class="q">{qrsvg('46mm')}</div>""")
# B: simplified OG image, landscape.
items = ["Skilly", "Pravidla", "Know-how", "Automatika", "Onboarding"]
ys = [26, 44, 62, 80, 98]
paths = "".join(f'<path d="M106 62 C114 62,112 {y},120 {y}"/>' for y in ys)
nodes = "".join(f'<div class="nd" style="top:{y-6}mm">{t}</div>' for t, y in zip(items, ys))
posters["b-og-podelny"] = (L, """
h1{position:absolute;left:12mm;top:50mm;margin:0;font-size:14mm;line-height:.95;letter-spacing:-.05em;font-weight:800}
.p{position:absolute;left:12mm;top:66mm;font-size:5.4mm;line-height:1.3;font-weight:500}
svg.c{position:absolute;left:0;top:0;width:210mm;height:148mm}
.nd{position:absolute;left:120mm;width:40mm;height:12mm;border:.5mm solid #000;border-radius:3mm;display:flex;align-items:center;padding-left:4mm;font-size:4.4mm;font-weight:600}
.q{position:absolute;right:10mm;bottom:12mm}.u{position:absolute;left:12mm;bottom:12mm;font-size:4.4mm;font-weight:600}
.k{position:absolute;right:10mm;top:12mm;font-size:3.6mm;text-align:right;line-height:1.5}""",
f"""<h1>Kubovo repo{dot}</h1><div class="p">Skilly, know-how a pravidla<br>pro tvého Clauda</div>
<svg class="c" viewBox="0 0 210 148" fill="none" stroke="#000" stroke-width=".5" stroke-linecap="round"><path d="M98 62 H106"/>{paths}</svg>{nodes}
<div class="k mono">Try me<br>↓</div>
<div class="u">git.kubanovak.cz</div><div class="q">{qrsvg('34mm')}</div>""")
# C: the elf from the footer, grayscale, invitation line.
posters["c-skritek"] = (P, """
.e{position:absolute;left:50%;top:12mm;transform:translateX(-50%);height:96mm;filter:grayscale(1) contrast(1.35) brightness(1.05)}
.t{position:absolute;left:0;right:0;top:118mm;text-align:center;font-size:9mm;line-height:1.05;font-weight:800;letter-spacing:-.04em}
.q{position:absolute;left:50%;bottom:22mm;transform:translateX(-50%)}
.u{position:absolute;left:0;right:0;bottom:13mm;text-align:center;font-size:4.2mm;font-weight:600}""",
f"""<img class="e" src="{ELF}"><div class="t">Pusť si mého skřítka<br>ke svému Claudovi.</div>
<div class="q">{qrsvg('40mm')}</div><div class="u">git.kubanovak.cz</div>""")
# D: QR as the hero, three steps, terminal feel.
posters["d-tri-kroky"] = (P, """
.k{position:absolute;left:12mm;top:14mm;font-size:3.6mm}
.t{position:absolute;left:12mm;top:24mm;font-size:13mm;line-height:.95;font-weight:800;letter-spacing:-.05em}
.q{position:absolute;left:12mm;top:62mm}
ol{position:absolute;left:12mm;right:12mm;top:150mm;margin:0;padding:0;list-style:none;font-size:4.6mm;line-height:1.35;font-weight:500}
ol li{display:flex;gap:4mm;padding:2.2mm 0;border-top:.35mm solid #000}ol li span{font-family:'JetBrains Mono',monospace;font-weight:400}
.u{position:absolute;left:12mm;bottom:12mm;font-size:4.2mm;font-weight:600}.c{position:absolute;right:12mm;bottom:12mm;font-size:3.3mm}""",
f"""<div class="k mono">~/kubovo-repo</div><div class="t">Pískoviště<br>pro tvého Clauda</div>
<div class="q">{qrsvg('82mm')}</div>
<ol><li><span>01</span>Naskenuj a zkopíruj jeden text.</li><li><span>02</span>Vlož ho svému Claudovi.</li><li><span>03</span>Vezmi si, co se hodí.</li></ol>
<div class="u">git.kubanovak.cz</div><div class="c mono">{c['skills']} skillů · {c['routines']} rutiny</div>""")
for k, ((w, h), css, body) in posters.items():
    html = os.path.join(HERE, f"plakat-{k}.html")
    open(html, "w").write(BASE % dict(w=w, h=h, css=css, body=body))
    pdf = html[:-5] + ".pdf"; png = html[:-5] + ".png"
    subprocess.run([SHELL, "--no-pdf-header-footer", "--virtual-time-budget=4000", f"--print-to-pdf={pdf}", "file://" + html], capture_output=True)
    wpx, hpx = (round(float(w[:-2]) * 4), round(float(h[:-2]) * 4))
    subprocess.run([SHELL, "--hide-scrollbars", "--virtual-time-budget=4000", "--force-device-scale-factor=2", f"--window-size={round(wpx/1.058)},{round(hpx/1.058)}", f"--screenshot={png}", "file://" + html], capture_output=True)
    print(k, os.path.getsize(pdf) if os.path.exists(pdf) else "no pdf", os.path.exists(png))
