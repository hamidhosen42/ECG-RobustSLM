"""Figure 1 (paired extractor-shift pipeline), drawn as SVG with every label >= 8 pt at final size.
Run: python3 fig1_pipeline.py fig1.svg && rsvg-convert -f pdf -o ECG_Extractor_Shift_Pipeline.pdf fig1.svg
SVG units are points; the figure is placed at \\textwidth = 504 pt, so 1 unit = 1 pt in print."""
import math, sys

W, H = 504, 296
SANS = "Helvetica, Arial, sans-serif"
SERIF = "Times New Roman, Times, serif"
INK = "#1f2a36"
C12, CUG, CED, CEH = "#2f6db5", "#e07b26", "#2a8a6e", "#7d4fb5"
F12, FUG, FED, FEH = "#bcd5ef", "#f8d0a6", "#b5ddd0", "#dccdf0"
o = []

def a(s): o.append(s)
def rect(x, y, w, h, fill="none", stroke="none", sw=0.6, rx=0, dash=None, op=None):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    p = f' fill-opacity="{op}"' if op is not None else ""
    a(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{d}{p}/>')
def text(x, y, s, size=8, anchor="start", weight="normal", fill=INK, style="normal", fam=SANS, rot=None):
    r = f' transform="rotate({rot} {x} {y})"' if rot is not None else ""
    a(f'<text x="{x}" y="{y}" font-family="{fam}" font-size="{size}" font-weight="{weight}" font-style="{style}" '
      f'text-anchor="{anchor}" fill="{fill}"{r}>{s}</text>')
def line(x1, y1, x2, y2, stroke=INK, sw=0.7, arrow=False, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    m = ' marker-end="url(#ah)"' if arrow else ""
    a(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{stroke}" stroke-width="{sw}"{d}{m}/>')
def poly(pts, stroke=INK, sw=0.7, arrow=False, fill="none", dash=None, marker="ah"):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    m = f' marker-end="url(#{marker})"' if arrow else ""
    p = " ".join(f"{x},{y}" for x, y in pts)
    a(f'<polyline points="{p}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round"{d}{m}/>')
def path(dd, fill="none", stroke=INK, sw=0.7, dash=None, arrow=False, marker="ah"):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    m = f' marker-end="url(#{marker})"' if arrow else ""
    a(f'<path d="{dd}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round" stroke-linecap="round"{d}{m}/>')
def circ(cx, cy, r, fill="white", stroke=INK, sw=0.7):
    a(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')
def dot(cx, cy, r=1.0, fill=INK):
    a(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{fill}"/>')

# ---------- icons ----------
def op_minus(cx, cy, r=4.6):
    circ(cx, cy, r); line(cx - r * .5, cy, cx + r * .5, cy, sw=0.9)
def op_sigmoid(cx, cy, r=4.6):
    circ(cx, cy, r)
    path(f"M{cx-r*.6},{cy+r*.45} C{cx-r*.05},{cy+r*.45} {cx+r*.05},{cy-r*.45} {cx+r*.6},{cy-r*.45}", sw=0.8)
def op_half(cx, cy, r=4.6, fill="white"):
    circ(cx, cy, r, fill=fill); text(cx, cy + 2.8, "½", 8, "middle", "bold")
def op_neq(cx, cy, r=4.6):
    circ(cx, cy, r); text(cx, cy + 3.0, "≠", 9, "middle")
def snow(cx, cy, r=4.6):
    circ(cx, cy, r, fill="#3f8fd8", stroke="#2a6fb0")
    for k in range(3):
        t = math.pi * k / 3
        line(cx - r * .62 * math.cos(t), cy - r * .62 * math.sin(t), cx + r * .62 * math.cos(t), cy + r * .62 * math.sin(t), stroke="white", sw=0.8)
def lock(cx, cy, s=1.0, fill="#f4b73a"):
    path(f"M{cx-2.4*s},{cy-0.5*s} v{-2.6*s} a{2.4*s},{2.4*s} 0 0 1 {4.8*s},0 v{2.6*s}", sw=1.0 * s)
    rect(cx - 3.6 * s, cy - 0.6 * s, 7.2 * s, 5.4 * s, fill=fill, stroke=INK, sw=0.7, rx=0.8 * s)
    dot(cx, cy + 1.9 * s, 0.75 * s)
def star(cx, cy, r=4.8, fill="#f4b73a"):
    pts = []
    for k in range(10):
        rr = r if k % 2 == 0 else r * .45
        t = -math.pi / 2 + k * math.pi / 5
        pts.append((round(cx + rr * math.cos(t), 2), round(cy + rr * math.sin(t), 2)))
    p = " ".join(f"{x},{y}" for x, y in pts)
    a(f'<polygon points="{p}" fill="{fill}" stroke="{INK}" stroke-width="0.6" stroke-linejoin="round"/>')
def gear(cx, cy, r=3.6, fill="#e07b26"):
    a(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{fill}" stroke-width="2.0" stroke-dasharray="1.45 1.35"/>')
    circ(cx, cy, r * .72, fill=fill, stroke=fill, sw=0.4); circ(cx, cy, r * .3, fill="white", stroke="white", sw=0.1)
def heart(cx, cy, s=1.0):
    path(f"M{cx},{cy+7*s} C{cx-9*s},{cy+1*s} {cx-9*s},{cy-6*s} {cx-4.3*s},{cy-6.2*s} C{cx-1.8*s},{cy-6.3*s} {cx},{cy-4.3*s} {cx},{cy-3*s} "
         f"C{cx},{cy-4.3*s} {cx+1.8*s},{cy-6.3*s} {cx+4.3*s},{cy-6.2*s} C{cx+9*s},{cy-6*s} {cx+9*s},{cy+1*s} {cx},{cy+7*s} Z", fill="#e5484d", stroke=INK, sw=0.7)
    poly([(cx - 6 * s, cy), (cx - 2.5 * s, cy), (cx - 1.2 * s, cy - 2.6 * s), (cx + .4 * s, cy + 2.6 * s), (cx + 1.8 * s, cy), (cx + 6 * s, cy)], stroke="white", sw=0.9)
def featbar(x, y, colors, w=5.2, h=8, outline=None):
    for i, c in enumerate(colors):
        rect(x + i * w, y, w, h, fill=c, stroke=INK, sw=0.45)
    rect(x, y, w * len(colors), h, stroke=INK, sw=0.7)
    if outline:
        for i in outline:
            rect(x + i * w - 0.3, y - 0.3, w + 0.6, h + 0.6, stroke="#d62728", sw=1.0)
def shade(c, k):
    c = c.lstrip("#"); r, g, b = int(c[0:2], 16), int(c[2:4], 16), int(c[4:6], 16)
    return "#%02x%02x%02x" % tuple(int(v + (255 - v) * k) for v in (r, g, b))
def doc(x, y, w, h, rows, ab=True):
    path(f"M{x},{y} h{w-6} l6,6 v{h-6} h{-w} Z", fill="white", stroke=INK, sw=0.7)
    path(f"M{x+w-6},{y} v6 h6", sw=0.6)
    for i, (frac, c) in enumerate(rows):
        rect(x + 4, y + 4 + i * 4.2, (w - 12) * frac, 2.8, fill=c, stroke=INK, sw=0.35, rx=0.6)
    if ab:
        by = y + h - 11
        rect(x + 4, by, 10, 8.5, fill="#c9e8c4", stroke=INK, sw=0.5, rx=1); text(x + 9, by + 7, "A", 8, "middle", "bold")
        rect(x + 16, by, 10, 8.5, fill="#f6c7c7", stroke=INK, sw=0.5, rx=1); text(x + 21, by + 7, "B", 8, "middle", "bold")
def hist(x, y):
    for i, (hh, c) in enumerate([(5, "#cfcfcf"), (12, "#4caf50"), (4, "#cfcfcf"), (8, "#e5484d"), (3, "#cfcfcf")]):
        rect(x + i * 3.6, y - hh, 3.0, hh, fill=c, stroke=INK, sw=0.35)
    line(x - 1, y, x + 18.5, y, sw=0.6)
def zlab(x, y):
    a(f'<text x="{x}" y="{y}" font-family="{SERIF}" font-style="italic" font-size="10" fill="{INK}">z<tspan font-size="8" dy="2.4">A</tspan>'
      f'<tspan dx="3" dy="-2.4">z</tspan><tspan font-size="8" dy="2.4">B</tspan></text>')
def mathlab(x, y, base, sub=None, sup=None, size=10.5, anchor="start", bar=False, hat=False, tilde=False):
    t = f'<text x="{x}" y="{y}" font-family="{SERIF}" font-style="italic" font-size="{size}" fill="{INK}" text-anchor="{anchor}">{base}'
    if sub: t += f'<tspan font-size="8" font-style="normal" dy="2.6">{sub}</tspan>'
    if sup: t += f'<tspan font-size="8" font-style="normal" dy="-4.2">{sup}</tspan>'
    a(t + "</text>")
    if bar: line(x + 0.6, y - 7.6, x + 5.0, y - 7.6, sw=0.6)
    if hat: path(f"M{x+0.8},{y-7.0} L{x+2.7},{y-8.8} L{x+4.6},{y-7.0}", sw=0.55)
    if tilde: path(f"M{x+0.6},{y-7.6} q1.1,-1.3 2.2,0 t2.2,0", sw=0.55)
def panel(x, y, w, h, bg, edge, title=None):
    rect(x, y, w, h, fill=bg, stroke=edge, sw=0.8, rx=4, dash="1.2 1.6")
    if title: text(x + w / 2, y + 11.5, title, 9.5, "middle", "bold")

a(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}pt" height="{H}pt" viewBox="0 0 {W} {H}">')
a('<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5.5" markerHeight="5.5" orient="auto-start-reverse">'
  f'<path d="M0,0 L10,5 L0,10 z" fill="{INK}"/></marker>'
  '<marker id="ahb" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5.5" markerHeight="5.5" orient="auto-start-reverse">'
  '<path d="M0,0 L10,5 L0,10 z" fill="#9a6a1f"/></marker>'
  '<marker id="ahp" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse">'
  f'<path d="M0,0 L10,5 L0,10 z" fill="{CEH}"/></marker></defs>')
rect(0, 0, W, H, fill="white")

# =============== top row ===============
TY, TH = 2, 90
# legend
lx, lw = 2, 84
panel(lx, TY, lw, TH, "#f3f4f6", "#9aa3ad")
items = [("Difference", op_minus), ("Sigmoid", op_sigmoid), ("Order mean", op_half), ("Disagreement", op_neq),
         ("Frozen weights", snow), ("Fixed on 12SL", lambda x, y: lock(x, y - 1.4, 0.95)), ("Reference", star), ("Fit / sample", None)]
for i, (lab, f) in enumerate(items):
    yy = TY + 10.5 + i * 10.4
    if f: f(lx + 9, yy)
    else: line(lx + 3.5, yy, lx + 15, yy, stroke="#9a6a1f", sw=0.9, dash="2 1.3", arrow=False); path(f"M{lx+13.5},{yy-2} L{lx+16.5},{yy} L{lx+13.5},{yy+2} Z", fill="#9a6a1f", stroke="#9a6a1f", sw=0.4)
    text(lx + 18, yy + 2.9, lab, 8)

# quantile map panel
qx, qw = lx + lw + 3, 78
panel(qx, TY, qw, TH, "#efe9f8", "#9b86c9", "Quantile map")
text(qx + 22, TY + 23, "12SL", 8.5, "middle", "bold", C12); text(qx + 56, TY + 23, "ECGDeli", 8.5, "middle", "bold", CED)
ax0, ay0, ax1, ay1 = qx + 7, TY + 76, qx + qw - 5, TY + 27
poly([(ax0, ay1), (ax0, ay0), (ax1, ay0)], sw=0.8)
def sig(cx, k, col):
    pts = [(ax0 + i, ay0 - 1 - 44 / (1 + math.exp(-(ax0 + i - cx) / k))) for i in range(0, int(ax1 - ax0) + 1)]
    poly([(round(x, 2), round(y, 2)) for x, y in pts], stroke=col, sw=1.3)
cb, ct = qx + 24, qx + 48
sig(cb, 3.4, C12); sig(ct, 3.4, CED)
ym = ay0 - 1 - 22
circ(ct, ym, 2.1, fill=CED, stroke=INK, sw=0.5); circ(cb, ym, 2.1, fill=C12, stroke=INK, sw=0.5)
line(ct - 3, ym, cb + 3.2, ym, stroke=CEH, sw=0.8, dash="2 1.3", arrow=True)
a(f'<line x1="{cb}" y1="{ym+2.5}" x2="{cb}" y2="{ay0-1}" stroke="{CEH}" stroke-width="0.8" stroke-dasharray="2 1.3" marker-end="url(#ahp)"/>')
a(f'<line x1="{ct}" y1="{ay0-1}" x2="{ct}" y2="{ym+2.6}" stroke="{CEH}" stroke-width="0.8" stroke-dasharray="2 1.3" marker-end="url(#ahp)"/>')
mathlab(cb - 2.6, TY + 87.5, "x", tilde=True); mathlab(ct - 2.6, TY + 87.5, "x")

# prompt panel
px, pw = qx + qw + 3, 124
panel(px, TY, pw, TH, "#fdf5df", "#d9b24a", "Prompt")
dx0, dy0, dw, dh = px + 5, TY + 17, 58, 70
path(f"M{dx0},{dy0} h{dw-7} l7,7 v{dh-7} h{-dw} Z", fill="white", stroke=INK, sw=0.7); path(f"M{dx0+dw-7},{dy0} v7 h7", sw=0.6)
for i, frac in enumerate([.55, .8, .7, .9, .6]):
    dot(dx0 + 5, dy0 + 6.5 + i * 5.6, 1.1)
    rect(dx0 + 9, dy0 + 5 + i * 5.6, (dw - 17) * frac, 3.0, fill="#f9d98a", stroke=INK, sw=0.35, rx=0.8)
text(dx0 + dw / 2, dy0 + 43, "CBBB / LVH ?", 8, "middle", "bold")
rect(dx0 + 3, dy0 + 50, 25, 12, fill="#c9e8c4", stroke=INK, sw=0.5, rx=1.5); text(dx0 + 15.5, dy0 + 59, "A Yes", 8, "middle", "bold")
rect(dx0 + 30, dy0 + 50, 24, 12, fill="#f6c7c7", stroke=INK, sw=0.5, rx=1.5); text(dx0 + 42, dy0 + 59, "B No", 8, "middle", "bold")
rx0 = px + 68
for i, (s, c) in enumerate([("+", "#c9e8c4"), ("+", "#c9e8c4"), ("–", "#f6c7c7"), ("–", "#f6c7c7")]):
    rect(rx0 + i * 9.5, TY + 17, 8.5, 9, fill=c, stroke=INK, sw=0.5, rx=1); text(rx0 + i * 9.5 + 4.25, TY + 24.3, s, 8.5, "middle", "bold")
text(rx0 + 18.5, TY + 36, "0/4-shot", 8, "middle")
def stack(x, y, cols):
    for i, c in enumerate(cols): rect(x, y + i * 3.4, 9, 3.4, fill=c, stroke=INK, sw=0.4)
light = ["#fde9b5", "#f9d98a", "#f3c45c", "#e3a93a", "#c98a1e"]
stack(rx0, TY + 42, light); line(rx0 + 12, TY + 42, rx0 + 12, TY + 58, arrow=True, sw=0.8)
stack(rx0 + 16, TY + 42, light[::-1]); line(rx0 + 28, TY + 59, rx0 + 28, TY + 43, arrow=True, sw=0.8)
text(rx0 + 33, TY + 53.5, "Order", 8)
rect(rx0, TY + 66, 10, 11, fill="#c9e8c4", stroke=INK, sw=0.5, rx=1.5); text(rx0 + 5, TY + 74.6, "A", 8.5, "middle", "bold")
rect(rx0 + 20, TY + 66, 10, 11, fill="#f6c7c7", stroke=INK, sw=0.5, rx=1.5); text(rx0 + 25, TY + 74.6, "B", 8.5, "middle", "bold")
line(rx0 + 11, TY + 69.5, rx0 + 19, TY + 69.5, arrow=True, sw=0.7); line(rx0 + 19, TY + 73.5, rx0 + 11, TY + 73.5, arrow=True, sw=0.7)
text(rx0 + 33, TY + 75, "Swap", 8)

# model pool
mx, mw = px + pw + 3, 100
panel(mx, TY, mw, TH, "#e9f4e6", "#7fb77a", "Model pool")
models = [("Qwen2.5", "0.5B", 0.5), ("Qwen2.5", "1.5B", 1.5), ("SmolLM2", "1.7B", 1.7), ("Qwen3", "4B", 4.0), ("Phi-4-mini†", "3.8B", 3.8)]
for i, (n, s, v) in enumerate(models):
    yy = TY + 22 + i * 13.6
    text(mx + 46, yy + 6.6, n, 8, "end")
    bw = 3 + v * 7
    if i < 4: rect(mx + 49, yy, bw, 9, fill="#8fd19e", stroke=INK, sw=0.5, rx=1.5)
    else: rect(mx + 49, yy, bw, 9, fill="white", stroke=INK, sw=0.6, rx=1.5, dash="2 1.2")
    text(mx + 49 + bw + 2.5, yy + 7, s, 8, "start", "bold")

# paired flip
fx, fw = mx + mw + 3, W - 2 - (mx + mw + 3)
panel(fx, TY, fw, TH, "#fbe7e7", "#d98080", "Paired flip")
gx0, gy = fx + 4, TY + 72
tau_x = fx + 26
def gauss(c, s, h):
    return [(round(gx0 + i, 2), round(gy - h * math.exp(-((gx0 + i - c) ** 2) / (2 * s * s)), 2)) for i in range(0, 47)]
g1 = gauss(fx + 21, 6.0, 36)
a('<path d="M' + " L".join(f"{x},{y}" for x, y in g1) + f' Z" fill="#a9c8ea" fill-opacity="0.85" stroke="{C12}" stroke-width="0.9"/>')
poly(gauss(fx + 35, 6.5, 32), stroke=CUG, sw=1.0, dash="2.2 1.4")
line(gx0, gy, gx0 + 47, gy, sw=0.6)
line(tau_x, TY + 25, tau_x, gy + 1, sw=0.8)
lock(tau_x, TY + 22.5, 0.9)
circ(fx + 23, gy - 18, 2.2, fill=C12, stroke=INK, sw=0.5); circ(fx + 37, gy - 18, 2.2, fill=CUG, stroke=INK, sw=0.5)
line(fx + 25.5, gy - 18, fx + 34.5, gy - 18, arrow=True, sw=0.7)
mathlab(tau_x - 2.4, TY + 84, "τ", size=11)
line(fx + 54, TY + 17, fx + 54, TY + 87, stroke="#d62728", sw=0.6, dash="1 1.4")
rcx = fx + 54 + (fw - 54) / 2
def mini(x, y, cols):
    for i, c in enumerate(cols): rect(x + i * 4, y, 4, 9, fill=c, stroke=INK, sw=0.4)
mini(rcx - 21, TY + 17, [F12, "#86b2e3", F12, "#86b2e3"]); op_neq(rcx, TY + 21.5, 4.2); mini(rcx + 5, TY + 17, [FUG, "#f2a967", FUG, "#f2a967"])
text(rcx, TY + 37, "Extractor", 8, "middle")
stack(rcx - 15, TY + 42, light); op_neq(rcx, TY + 50, 4.2); stack(rcx + 6, TY + 42, light[::-1])
text(rcx, TY + 66, "Order", 8, "middle")
rect(rcx - 21, TY + 70, 15, 10, fill="white", stroke=INK, sw=0.6, rx=1.5); text(rcx - 13.5, TY + 78, "AB", 8, "middle", "bold")
op_neq(rcx, TY + 75, 4.2)
rect(rcx + 6, TY + 70, 15, 10, fill="white", stroke=INK, sw=0.6, rx=1.5); text(rcx + 13.5, TY + 78, "BA", 8, "middle", "bold")
text(rcx, TY + 88, "Letters", 8, "middle")

# =============== main panel ===============
MY, MH = TY + TH + 4, 152
S1, S2, S3, S4 = 2, 152, 226, 362
rect(S1, MY, S2 - S1, MH, fill="#e4eef8"); rect(S2, MY, S3 - S2, MH, fill="#fdf2d6")
rect(S3, MY, S4 - S3, MH, fill="#e6f2e4"); rect(S4, MY, W - 2 - S4, MH, fill="#f9e2e2")
rect(S1, MY, W - 4, MH, stroke=INK, sw=0.9)
BY = MY + MH - 5
text(112, BY, "Paired extraction", 9.5, "middle", "bold")
text(198, BY, "Prompting", 9.5, "middle", "bold")
text((S3 + S4) / 2 + 14, BY, "Frozen scoring", 9.5, "middle", "bold")
text((S4 + W) / 2 - 8, BY, "Paired decision", 9.5, "middle", "bold")

# --- extraction
heart(26, MY + 18, 1.25)
ex, ey, ew, eh = 6, MY + 34, 40, 30
rect(ex, ey, ew, eh, fill="white", stroke=INK, sw=0.8, rx=1.5)
for i in range(1, 8): line(ex + i * 5, ey + 1, ex + i * 5, ey + eh - 1, stroke="#f3b9b9", sw=0.3)
for j in range(1, 6): line(ex + 1, ey + j * 5, ex + ew - 1, ey + j * 5, stroke="#f3b9b9", sw=0.3)
ecg = [(0, 0), (4, 0), (5, -2), (6, 0), (8, 0), (9, 2), (10, -11), (11, 5), (12, 0), (15, 0), (17, -3), (19, 0), (22, 0), (23, -2), (24, 0),
       (25, 1.5), (26, -10), (27, 4), (28, 0), (31, 0), (33, -3), (35, 0), (38, 0)]
poly([(ex + 1 + x, ey + 18 + y) for x, y in ecg], stroke="#d62728", sw=0.85)
text(ex + ew / 2 + 1.5, ey + eh + 10, "12-lead ECG", 8, "middle", "bold")
ys = [MY + 22, MY + 49, MY + 76]
names = [("12SL", F12, "#3a78c2"), ("Uni-G", FUG, CUG), ("ECGDeli", FED, CED)]
bus_x = 52
line(ex + ew, ey + eh / 2, bus_x, ey + eh / 2, sw=0.8)
line(bus_x, ys[0], bus_x, ys[2], sw=0.8); dot(bus_x, ey + eh / 2, 1.2)
tx0, tw = 57, 50
for (n, f, gc), yy in zip(names, ys):
    line(bus_x, yy, tx0, yy, arrow=True, sw=0.8)
    path(f"M{tx0},{yy-9} L{tx0+tw},{yy-6} L{tx0+tw},{yy+6} L{tx0},{yy+9} Z", fill=f, stroke=INK, sw=0.7)
    gear(tx0 + 8, yy, 3.5, gc)
    text(tx0 + 31, yy + 3, n, 8, "middle", "bold")
star(tx0 + tw - 2, ys[0] - 11, 4.6)
fb_x = 113
cols12 = [F12, "#86b2e3", F12, "#5b93d3", F12, "#86b2e3"]
colsug = [FUG, "#f2a967", FUG, "#ec8d43", FUG, "#f2a967"]
colsed = [FED, "#6fbfa5", FED, "#3d9f80", FED, "#6fbfa5"]
colseh = [FEH, "#b59ae0", FEH, "#9271c9", FEH, "#b59ae0"]
for cols, yy in zip([cols12, colsug, colsed], ys):
    line(tx0 + tw, yy, fb_x, yy, sw=0.8); featbar(fb_x, yy - 4, cols)
mathlab(fb_x + 3, MY + 12, "x", sup="(e)"); text(fb_x + 21, MY + 12, "×18", 8.5)
qy = MY + 100
line(tx0 + 25, ys[2] + 8, tx0 + 25, qy - 9, arrow=True, sw=0.8)
rect(tx0, qy - 9, tw, 20, fill=FEH, stroke=INK, sw=0.7, rx=3)
path(f"M{tx0+4},{qy+6} C{tx0+8},{qy+6} {tx0+8},{qy-5} {tx0+12},{qy-5}", stroke=C12, sw=1.0)
path(f"M{tx0+7},{qy+6} C{tx0+11},{qy+6} {tx0+11},{qy-5} {tx0+15},{qy-5}", stroke=CED, sw=1.0)
text(tx0 + 32.5, qy - 1, "Quantile", 8, "middle", "bold"); text(tx0 + 32.5, qy + 8, "map", 8, "middle", "bold")
line(tx0 + tw, qy, fb_x, qy, sw=0.8); featbar(fb_x, qy - 4, colseh)
text(fb_x + 15.6, qy + 15, "ECGDeli-h", 8, "middle", "bold", CEH)

# --- prompting
ser_x = 159
bus2 = 150
for yy in ys + [qy]:
    line(fb_x + 31.2, yy, bus2, yy, sw=0.8)
line(bus2, ys[0], bus2, MY + 125.5, sw=0.8)
rect(ser_x, MY + 12, 15, 88, fill="#f6c35c", stroke="#a87412", sw=0.8, rx=4)
text(ser_x + 10.5, MY + 56, "Serialise", 9.5, "middle", "bold", rot=-90)
for yy in [ys[1]]:
    dot(bus2, yy, 1.2); line(bus2, yy, ser_x, yy, arrow=True, sw=0.8)
cdx, cdy = 189, MY + 12
doc(cdx, cdy, 30, 34, [(.7, "#fde9b5"), (.95, "#f9d98a"), (.85, "#f3c45c"), (.6, "#e3a93a")])
text(cdx + 15, cdy + 44, "Canonical", 8, "middle")
rdy = MY + 74
text(cdx + 15, rdy - 4, "Reversed", 8, "middle")
doc(cdx, rdy, 30, 34, [(.6, "#c98a1e"), (.85, "#e3a93a"), (.95, "#f3c45c"), (.7, "#f9d98a")])
line(ser_x + 15, cdy + 14, cdx, cdy + 14, arrow=True, sw=0.8)
line(ser_x + 15, rdy + 14, cdx, rdy + 14, arrow=True, sw=0.8)
# shots squares under Serialise
shy = MY + 106
for i, (s, c) in enumerate([("+", "#c9e8c4"), ("+", "#c9e8c4"), ("–", "#f6c7c7"), ("–", "#f6c7c7")]):
    rect(155 + i * 9.5, shy, 8.5, 9, fill=c, stroke=INK, sw=0.5, rx=1); text(155 + i * 9.5 + 4.25, shy + 7.3, s, 8.5, "middle", "bold")
line(ser_x + 7.5, shy - 0.5, ser_x + 7.5, MY + 100.5, arrow=True, sw=0.8)

# --- frozen scoring
mbx, mby, mbw, mbh = 234, MY + 16, 50, 96
text(mbx + 22, MY + 11, "SLM", 9.5, "middle", "bold")
snow(mbx + mbw - 1, MY + 12, 5.2)
rect(mbx, mby, mbw, mbh, fill="white", stroke=INK, sw=1.0, rx=5)
blocks = [("Embedding", F12), ("Attention", "#f9cb9c"), ("Feed-forward", "#9fd8a8"), ("LM head", "#d5c6ef")]
for i, (n, c) in enumerate(blocks):
    bx = mbx + 4 + i * 11
    rect(bx, mby + 5, 9.6, mbh - 10, fill=c, stroke=INK, sw=0.6, rx=2.5)
    text(bx + 7.6, mby + mbh / 2, n, 8, "middle", "bold", rot=-90)
rect(mbx + 13.4, mby + 3, 22.4, mbh - 6, stroke="#3c9a4a", sw=0.7, rx=3, dash="1.6 1.2")
line(cdx + 30, cdy + 14, mbx, cdy + 14, arrow=True, sw=0.8)
line(cdx + 30, rdy + 14, mbx, rdy + 14, arrow=True, sw=0.8)
y_up, y_dn = cdy + 14, rdy + 14
for yy in (y_up, y_dn):
    line(mbx + mbw, yy, mbx + mbw + 5, yy, sw=0.8)
    hist(mbx + mbw + 6, yy + 1)
    zlab(mbx + mbw + 5.5, yy + 13)
    op_minus(320, yy, 5)
    line(mbx + mbw + 25, yy, 315, yy, arrow=True, sw=0.8)
jx = 334
for yy in (y_up, y_dn):
    line(325, yy, S4 + 10, yy, sw=0.8); dot(jx, yy, 1.2)
mathlab(342, y_up - 4, "d", size=11); mathlab(342, y_dn - 4, "d", size=11)
ym_ = (y_up + y_dn) / 2
op_sigmoid(jx, ym_ - 15, 5); op_half(jx, ym_, 5.2, fill="#f6d27a"); op_sigmoid(jx, ym_ + 15, 5)
line(jx, y_up + 1, jx, ym_ - 20.5, arrow=True, sw=0.8); line(jx, ym_ - 10, jx, ym_ - 5.8, arrow=True, sw=0.8)
line(jx, y_dn - 1, jx, ym_ + 20.5, arrow=True, sw=0.8); line(jx, ym_ + 10, jx, ym_ + 5.8, arrow=True, sw=0.8)
mathlab(342, ym_ - 4.5, "p", sub="yes", size=11, bar=True)

# --- paired decision
sline = S4 + 6
line(sline, MY + 9, sline, MY + 128, sw=0.8)
dot(sline, y_up, 1.2); dot(sline, y_dn, 1.2)
mathlab(sline + 5, MY + 7.5, "s", size=11)
# baselines box (spans prompting/scoring)
blx, bly, blw, blh = 198, MY + 117, 158, 17
rect(blx, bly, blw, blh, fill="white", stroke=INK, sw=0.9, rx=4)
rect(blx + 6, bly + 4.5, 14, 8, fill="#f6d36b", stroke=INK, sw=0.5)
for k in range(1, 7): line(blx + 6 + k * 2, bly + 4.5, blx + 6 + k * 2, bly + (8 if k % 2 else 7), sw=0.4)
text(blx + 23, bly + 11.8, "Rules", 8.5, "start", "bold")
poly([(blx + 58, bly + 3), (blx + 58, bly + 13.5), (blx + 71, bly + 13.5)], sw=0.6)
path(f"M{blx+58.5},{bly+13} C{blx+62},{bly+13} {blx+62},{bly+4} {blx+70},{bly+4}", stroke=C12, sw=1.0)
text(blx + 74, bly + 11.8, "LR", 8.5, "start", "bold")
tcx = blx + 98
for (x1, y1, x2, y2) in [(0, 3, -5, 8), (0, 3, 5, 8), (-5, 8, -8, 13), (-5, 8, -2, 13), (5, 8, 8, 13)]:
    line(tcx + x1, bly + y1, tcx + x2, bly + y2, sw=0.5)
for (x, y, c) in [(0, 3, "#9fd8a8"), (-5, 8, "#9fd8a8"), (5, 8, "#9fd8a8"), (-8, 13, "#f6d36b"), (-2, 13, "#f6d36b"), (8, 13, "#f6d36b")]:
    circ(tcx + x, bly + y, 1.6, fill=c, stroke=INK, sw=0.4)
text(blx + 108, bly + 11.8, "Boosting", 8.5, "start", "bold")
line(bus2, bly + blh / 2, blx, bly + blh / 2, arrow=True, sw=0.8)
line(blx + blw, bly + blh / 2, sline, bly + blh / 2, sw=0.8)
line(sline, bly + blh / 2, sline, MY + 128, sw=0.8)
# threshold box
tbx, tby, tbw, tbh = 375, ym_ - 11, 30, 22
line(jx + 5.2, ym_, tbx, ym_, arrow=True, sw=0.8)
rect(tbx, tby, tbw, tbh, fill="#f6c35c", stroke="#a87412", sw=0.8, rx=4)
a(f'<text x="{tbx+tbw/2}" y="{ym_+4}" font-family="{SERIF}" font-style="italic" font-size="11" text-anchor="middle" fill="{INK}">s ≥ τ</text>')
lock(tbx + tbw / 2, tby - 8, 1.0)
obx = tbx + tbw + 5
line(tbx + tbw, ym_, obx, ym_, sw=0.8)
y12 = MY + 30
line(obx, y12, obx, ym_ + 31, sw=0.8)
bx0 = obx + 4
line(obx, y12, bx0, y12, arrow=True, sw=0.8)
featbar(bx0, y12 - 4, [C12, "white", "white", C12, "white", "white"], w=5.6)
mathlab(bx0 + 8, y12 - 8, "y", sup="12SL", hat=True)
sh_rows = [([CUG, CUG, "white", "white", "white", "white"], [1]), ([CED, CED, "white", CED, "white", CED], [1, 3, 4]), ([CEH, "white", "white", "white", "white", CEH], [2, 5])]
for k, (cols, outl) in enumerate(sh_rows):
    yy = ym_ + 9 + k * 10
    if k == 0: line(obx, yy + 4, bx0, yy + 4, arrow=True, sw=0.8)
    featbar(bx0, yy, cols, w=5.6, outline=outl)
mathlab(bx0 + 8, ym_ + 48, "y", sup="shift", hat=True)
nx = bx0 + 33.6 + 7.4
op_neq(nx, ym_, 5)
poly([(bx0 + 33.6, y12), (nx, y12), (nx, ym_ - 5.3)], arrow=True, sw=0.8)
poly([(bx0 + 33.6, ym_ + 13), (nx, ym_ + 13), (nx, ym_ + 5.3)], arrow=True, sw=0.8)
# right icon column
icx = 482
def icon_box(cy):
    rect(icx - 13, cy - 11, 26, 22, fill="white", stroke=INK, sw=0.8, rx=3)
r1 = MY + 16
icon_box(r1)
poly([(icx - 9, r1 - 8), (icx - 9, r1 + 8), (icx + 9, r1 + 8)], sw=0.5)
line(icx - 9, r1 + 8, icx + 9, r1 - 8, stroke="#999", sw=0.5, dash="1.2 1")
path(f"M{icx-9},{r1+8} C{icx-7},{r1-4} {icx-2},{r1-7} {icx+9},{r1-8}", stroke=C12, sw=1.1)
text(icx, r1 + 21, "AUROC", 8.5, "middle", "bold")
line(sline, MY + 9, icx - 14, MY + 9, sw=0.8); line(icx - 22, MY + 9, icx - 22, r1, sw=0.8); line(icx - 22, r1, icx - 13.5, r1, arrow=True, sw=0.8)
r2 = ym_
icon_box(r2)
path(f"M{icx-9},{r2+5} A9,9 0 0 1 {icx+9},{r2+5}", fill="#eeeeee", stroke=INK, sw=0.6)
path(f"M{icx},{r2+5} L{icx+4},{r2-3.2} A9,9 0 0 1 {icx+9},{r2+5} Z", fill="#e5484d", stroke=INK, sw=0.4)
line(icx, r2 + 5, icx + 5.5, r2 - 2, sw=0.9); dot(icx, r2 + 5, 1.2)
text(icx, r2 + 21, "Flip rate", 8.5, "middle", "bold")
line(nx + 5, ym_, icx - 13.5, ym_, arrow=True, sw=0.8)
r3 = ym_ + 40
icon_box(r3)
line(icx + 1, r3 - 9, icx + 1, r3 + 9, stroke="#777", sw=0.5, dash="1 1")
for k, (dx, c) in enumerate([(-4, C12), (3, CUG), (1, CEH)]):
    yy = r3 - 5 + k * 5
    line(icx + dx - 4, yy, icx + dx + 4, yy, sw=0.6); circ(icx + dx, yy, 1.7, fill=c, stroke=INK, sw=0.4)
text(icx, r3 + 21, "Contrasts", 8.5, "middle", "bold")
line(icx, r2 + 23.5, icx, r3 - 11.5, arrow=True, sw=0.8)

# =============== bottom strip ===============
SY, SH = MY + MH + 4, H - (MY + MH + 4) - 2
rect(S1, SY, W - 4, SH, fill="#eef1f5", stroke=INK, sw=0.9)
cyl_x, cyl_y, cyl_w = 6, SY + 7, 38
path(f"M{cyl_x},{cyl_y+4} v22 a{cyl_w/2},4 0 0 0 {cyl_w},0 v-22", fill="#c8dcf2", stroke=INK, sw=0.7)
a(f'<ellipse cx="{cyl_x+cyl_w/2}" cy="{cyl_y+4}" rx="{cyl_w/2}" ry="4" fill="#e3eefa" stroke="{INK}" stroke-width="0.7"/>')
text(cyl_x + cyl_w / 2, cyl_y + 21, "PTB-XL+", 8, "middle", "bold")
fy, fh = SY + 9, 15
f0, fwid = 52, 33
line(cyl_x + cyl_w, fy + fh / 2, f0, fy + fh / 2, arrow=True, sw=0.8)
for k in range(8):
    rect(f0 + k * fwid, fy, fwid, fh, fill="#bcd4ee", stroke=INK, sw=0.6)
    text(f0 + k * fwid + fwid / 2, fy + 11, str(k + 1), 9, "middle", "bold")
text(f0 + 4 * fwid, fy + fh + 12, "Train · 17,414", 9, "middle", "bold")
v0 = f0 + 8 * fwid + 9
line(f0 + 8 * fwid, fy + fh / 2, v0, fy + fh / 2, arrow=True, sw=0.8)
rect(v0, fy, 40, fh, fill="#f8c07f", stroke=INK, sw=0.6, rx=1.5); text(v0 + 20, fy + 11, "9", 9, "middle", "bold")
text(v0 + 20, fy + fh + 12, "Validation · 2,183", 8.5, "middle", "bold")
shx = v0 + 40 + 35
line(v0 + 40, fy + fh / 2, shx - 7, fy + fh / 2, arrow=True, sw=0.8)
path(f"M{shx},{fy-3} L{shx+7},{fy} V{fy+8} C{shx+7},{fy+14} {shx+2},{fy+17} {shx},{fy+18} C{shx-2},{fy+17} {shx-7},{fy+14} {shx-7},{fy+8} V{fy} Z", fill="#2e7d4f", stroke=INK, sw=0.6)
lock(shx, fy + 7.2, 0.62, fill="white")
text(shx, fy + fh + 12, "SHA-256", 8.5, "middle", "bold")
t0 = shx + 16
line(shx + 7, fy + fh / 2, t0, fy + fh / 2, arrow=True, sw=0.8)
rect(t0, fy, W - 8 - t0, fh, fill="#e5484d", stroke=INK, sw=0.6, rx=1.5); text((t0 + W - 8) / 2, fy + 11, "10", 9, "middle", "bold", "white")
text((t0 + W - 8) / 2, fy + fh + 12, "Test · 2,198", 9, "middle", "bold")
line(icx, fy, icx, MY + MH + 0.5, arrow=True, sw=0.9)
# fit / sample arrows
for xx, ytop in [(f0 + 0.5 * fwid, qy + 11.5), (164, shy + 9.5), (f0 + 5.5 * fwid, bly + blh + 0.5)]:
    a(f'<line x1="{xx}" y1="{fy}" x2="{xx}" y2="{ytop}" stroke="#9a6a1f" stroke-width="0.9" stroke-dasharray="2 1.3" marker-end="url(#ahb)"/>')
poly([(v0 + 27, fy), (v0 + 27, MY + 137), (tbx + tbw / 2, MY + 137), (tbx + tbw / 2, tby + tbh + 0.5)], stroke="#9a6a1f", sw=0.9, dash="2 1.3", arrow=True, marker="ahb")

a("</svg>")
open(sys.argv[1], "w").write("\n".join(o))
print("ok", len(o), "elements")
