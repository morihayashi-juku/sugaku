"""高1 数学A 図形の性質「三角形と比」（学校の進度：平行線と線分の比・内分と外分・角の二等分線と比）。12/1（火）の授業。
A4 縦・4ページ（その1〜その4・各4問）。各ページの上にポイント。図の部品は k1_zukei_teiki_1.py（Z）を使い、答えは図の座標で確かめる。
問題 pdf/k1_zukei_hiritsu_1.pdf と、赤で答え・途中式を書きこんだ pdf/k1_zukei_hiritsu_1_ans.pdf。
  cd tools && python3 k1_zukei_hiritsu_1.py
その1 平行線と線分の比（基本）／その2 いろいろな形（交わる形・平行線・中点連結定理）／その3 内分と外分／その4 角の二等分線と比
"""
import re
from playwright.sync_api import sync_playwright
import k1_zukei_teiki_1 as Z
from k1_zukei_teiki_1 import P, add, mul, lerp, dist, unit, sub, angle_at, tri_sides, Fig, ok
from texlib import tex, doc as texdoc

NAME = "k1_zukei_hiritsu_1"

def tri_pq(t, A=P(1.8, 4.0), B=P(0, 0), C=P(4.6, 0)):
    """AP:AB = t の PQ∥BC。"""
    return A, B, C, lerp(A, B, t), lerp(A, C, t)

def base_fig(A, B, C, Pp, Q, scale=40):
    f = Fig(scale); f.poly(A, B, C); f.seg(Pp, Q); f.par(Pp, Q); f.par(B, C)
    f.name(A, "A", (0, 1)); f.name(B, "B", (-1, -.6)); f.name(C, "C", (1, -.6)); f.name(Pp, "P", (-1, .3)); f.name(Q, "Q", (1, .3))
    return f

# ---------- その1 ----------
def page1():
    items = []
    A, B, C, Pp, Q = tri_pq(6/9)                       # AP=6, PB=3, AQ=8, QC=x(=4)
    ok("1-1", dist(A, Q)/dist(Q, C), 8/4)
    f = base_fig(A, B, C, Pp, Q); f.arc(A, Pp, "6", 1, .25); f.arc(Pp, B, "3", 1, .22); f.arc(Q, A, "8", 1, .25); f.arc(C, Q, "x", 1, .22)
    items.append((f.svg(), [r"$\mathrm{AP}:\mathrm{PB}=\mathrm{AQ}:\mathrm{QC}$", r"$6:3=8:x$", r"$6x=24$"], "4"))
    A, B, C, Pp, Q = tri_pq(4/10)                      # AP=4, PB=6, BC=15, PQ=x(=6)
    ok("1-2", dist(Pp, Q)/dist(B, C)*15, 6)
    f = base_fig(A, B, C, Pp, Q); f.arc(A, Pp, "4", 1, .22); f.arc(Pp, B, "6", 1, .25); f.arc(C, B, "15", 1, .3); f.lab(Pp, Q, "x", -1, .3)
    items.append((f.svg(), [r"PQ と BC は「全体」の AB と比べる", r"$\mathrm{AP}:\mathrm{AB}=\mathrm{PQ}:\mathrm{BC}$", r"$4:10=x:15$", r"$10x=60$"], "6"))
    A, B, C, Pp, Q = tri_pq(3/7)                       # AP=x(=3), PB=4, AQ=6, QC=8
    ok("1-3", dist(A, Pp)/dist(Pp, B), 6/8)
    f = base_fig(A, B, C, Pp, Q); f.arc(A, Pp, "x", 1, .22); f.arc(Pp, B, "4", 1, .25); f.arc(Q, A, "6", 1, .22); f.arc(C, Q, "8", 1, .25)
    items.append((f.svg(), [r"$\mathrm{AP}:\mathrm{PB}=\mathrm{AQ}:\mathrm{QC}$", r"$x:4=6:8$", r"$8x=24$"], "3"))
    A, B, C, Pp, Q = tri_pq(1/3)                       # AQ=5, QC=10, PQ=4, BC=x(=12)
    ok("1-4", dist(B, C)/dist(Pp, Q)*4, 12)
    f = base_fig(A, B, C, Pp, Q); f.arc(Q, A, "5", 1, .2); f.arc(C, Q, "10", 1, .28); f.lab(Pp, Q, "4", -1, .3); f.arc(C, B, "x", 1, .3)
    items.append((f.svg(), [r"$\mathrm{AQ}:\mathrm{AC}=\mathrm{PQ}:\mathrm{BC}$", r"$5:15=4:x$", r"$5x=60$"], "12"))
    return dict(title="その1　平行線と線分の比（基本）",
        point=r"$\mathrm{PQ}\parallel\mathrm{BC}$ のとき　<span class=nw>$\mathrm{AP}:\mathrm{PB}=\mathrm{AQ}:\mathrm{QC}$</span>（上と下の比）<br>"
              r"<span class=nw>$\mathrm{AP}:\mathrm{AB}=\mathrm{AQ}:\mathrm{AC}=\mathrm{PQ}:\mathrm{BC}$</span>（PQ と BC を使うときは<b>全体</b>の AB・AC と比べる）",
        lead="$\\mathrm{PQ}\\parallel\\mathrm{BC}$ のとき，$x$ の値を求めよ。", items=items)

# ---------- その2 ----------
def parallel_lines():
    """3本の平行線 ℓ, m, n と2本の直線。左の直線で 4・6、右の直線で 6・x（=9）。"""
    y = [3.0, 1.8, 0.0]                                # ℓ, m, n の高さ（間かくの比 1.2:1.8 = 4:6）
    L = lambda yy: P(0.6 + 0.25*yy, yy); R = lambda yy: P(3.6 - 0.45*yy, yy)
    ok("2-2", (y[0]-y[1])/(y[1]-y[2]), 4/6)
    f = Fig(42)
    for yy, nm in zip(y, ("ℓ", "m", "n")):
        f.seg(P(-0.2, yy), P(4.6, yy), 1.3); f.text(P(4.85, yy), nm, 15, it=True)
    f.seg(L(-0.3), L(3.4)); f.seg(R(-0.3), R(3.4))
    f.lab(L(y[0]), L(y[1]), "4", 1, .3); f.lab(L(y[1]), L(y[2]), "6", 1, .3)
    f.lab(R(y[0]), R(y[1]), "6", -1, .3); f.lab(R(y[1]), R(y[2]), "x", -1, .3)
    return f.svg()

def page2():
    items = []
    # (1) 交わる形：AQ=6, AC=9, BC=12, QP=x(=8)
    A = P(0, 0); B, C = P(-1.8, -1.2), P(1.8, -1.2); Q, Pp = mul(C, -6/9), mul(B, -6/9)
    ok("2-1", dist(Q, Pp)/dist(B, C)*12, 8)
    f = Fig(40); f.seg(Q, C); f.seg(Pp, B); f.seg(Q, Pp); f.seg(B, C); f.par(Q, Pp, .25); f.par(B, C, .3)
    f.name(A, "A", (1, 0)); f.name(B, "B", (-1, -.4)); f.name(C, "C", (1, -.4)); f.name(Q, "Q", (-1, .3)); f.name(Pp, "P", (1, .3))
    f.arc(Q, A, "6", -1, .22); f.arc(A, C, "9", 1, .22); f.arc(C, B, "12", 1, .3); f.arc(Pp, Q, "x", -1, .3)
    items.append((f.svg(), [r"$\triangle\mathrm{AQP}$ と $\triangle\mathrm{ACB}$ で", r"$\mathrm{AQ}:\mathrm{AC}=\mathrm{QP}:\mathrm{CB}$", r"$6:9=x:12$", r"$9x=72$"], "8"))
    # (2) 平行線：4:6=6:x → 9
    items.append((parallel_lines(), [r"平行線にはさまれた線分の比は等しい", r"$4:6=6:x$", r"$4x=36$"], "9"))
    # (3) 中点連結定理：BC=14 → MN=7
    A, B, C = P(1.5, 3.8), P(0, 0), P(4.8, 0); M, N = lerp(A, B, .5), lerp(A, C, .5)
    ok("2-3", dist(M, N), dist(B, C)/2)
    f = Fig(40); f.poly(A, B, C); f.seg(M, N)
    f.name(A, "A", (0, 1)); f.name(B, "B", (-1, -.6)); f.name(C, "C", (1, -.6)); f.name(M, "M", (-1, .3)); f.name(N, "N", (1, .3))
    for a, b in ((A, M), (M, B)): mk = lerp(a, b, .5); u = unit(sub(b, a)); n = (-u[1], u[0]); f.seg(add(mk, mul(n, .12)), add(mk, mul(n, -.12)), 1.2)
    for a, b in ((A, N), (N, C)):
        mk = lerp(a, b, .5); u = unit(sub(b, a)); n = (-u[1], u[0])
        for d in (-.05, .05): c = add(mk, mul(u, d)); f.seg(add(c, mul(n, .12)), add(c, mul(n, -.12)), 1.2)
    f.arc(C, B, "14", 1, .3); f.lab(M, N, "x", -1, .3)
    items.append((f.svg(), [r"M，N は AB，AC の中点だから", r"中点連結定理より $\mathrm{MN}=\dfrac{1}{2}\mathrm{BC}$", r"$x=14\times\dfrac{1}{2}$"], "7"))
    # (4) 比だけ：AP:PB=2:3, BC=20 → PQ=8
    A, B, C, Pp, Q = tri_pq(2/5)
    ok("2-4", dist(Pp, Q)/dist(B, C)*20, 8)
    f = base_fig(A, B, C, Pp, Q); f.arc(C, B, "20", 1, .3); f.lab(Pp, Q, "x", -1, .3)
    items.append((f.svg(), [r"$\mathrm{AP}:\mathrm{AB}=2:(2+3)=2:5$", r"$2:5=x:20$", r"$5x=40$"], "8", r"$\mathrm{AP}:\mathrm{PB}=2:3$，$\mathrm{PQ}\parallel\mathrm{BC}$"))
    return dict(title="その2　平行線と線分の比（いろいろな形）",
        point=r"線が<b>交わる形</b>でも，平行な線をはさむ2つの三角形の対応する辺の比は等しい。<br>"
              r"3本の平行線にはさまれた線分の比は等しい。　<br><b>中点連結定理</b>：M，N が AB，AC の中点なら <span class=nw>$\mathrm{MN}\parallel\mathrm{BC}$，$\mathrm{MN}=\dfrac{1}{2}\mathrm{BC}$</span>",
        lead="(1)・(4) は $\\mathrm{PQ}\\parallel\\mathrm{BC}$，(2) は $\\ell\\parallel m\\parallel n$ である。$x$ の値を求めよ。", items=items)

# ---------- その3 ----------
def numberline(ans):
    """A=0, B=6。P＝2:1 に内分（4）、Q＝4:1 に外分（8）、R＝1:4 に外分（−2）。"""
    assert 6*2/3 == 4 and 6*4/3 == 8 and -6*1/3 == -2
    s = 26; x0, x1 = -4, 10; W = (x1-x0)*s + 40; y = 30; X = lambda v: 20 + (v-x0)*s
    el = [f'<line x1="{X(x0)-8}" y1="{y}" x2="{X(x1)+8}" y2="{y}" stroke="#000" stroke-width="1.5"/>']
    el += [f'<line x1="{X(v)}" y1="{y-6}" x2="{X(v)}" y2="{y+6}" stroke="#000" stroke-width="1.2"/>' for v in range(x0, x1+1)]
    el += [f'<text x="{X(v)}" y="{y+24}" font-size="15" text-anchor="middle" font-family="KaTeX_Main, serif">{n}</text>' for v, n in ((0, "A"), (6, "B"))]
    if ans:
        el += [f'<circle cx="{X(v)}" cy="{y}" r="4" fill="#d40000"/><text x="{X(v)}" y="{y-12}" font-size="15" text-anchor="middle" fill="#d40000" font-family="KaTeX_Main, serif">{n}</text>' for v, n in ((4, "P"), (8, "Q"), (-2, "R"))]
    return f'<svg viewBox="0 0 {W} 60" style="width:100%;max-width:150mm;height:auto" xmlns="http://www.w3.org/2000/svg">' + "".join(el) + '</svg>'

def seg_fig(n_left, n_right, total):
    """線分 AB と長さ（その3 の (2)〜(4) 用の小さな図）。"""
    s = 22; W = (n_left + total + n_right)*s + 40; X = lambda v: 20 + (v + n_left)*s; y = 22
    el = [f'<line x1="{X(-n_left)}" y1="{y}" x2="{X(total+n_right)}" y2="{y}" stroke="#999" stroke-width="1" stroke-dasharray="3 3"/>',
          f'<line x1="{X(0)}" y1="{y}" x2="{X(total)}" y2="{y}" stroke="#000" stroke-width="1.8"/>']
    for v, n in ((0, "A"), (total, "B")):
        el.append(f'<circle cx="{X(v)}" cy="{y}" r="2.6" fill="#000"/><text x="{X(v)}" y="{y+20}" font-size="14" text-anchor="middle" font-family="KaTeX_Main, serif">{n}</text>')
    return f'<svg viewBox="0 0 {W} 48" style="width:{W*0.2646:.1f}mm;max-width:100%;height:auto" xmlns="http://www.w3.org/2000/svg">' + "".join(el) + '</svg>'

def page3():
    from fractions import Fraction as Fr
    assert Fr(10*3, 5) == 6 and Fr(10*3, 3-2) == 30 and Fr(12*1, 3-1) == 6
    items = [
        ("NL", [r"P：$\mathrm{AP}=6\times\dfrac{2}{3}=4$ 目もり",
                r"Q：$4>1$ だから B の外側。$\mathrm{AQ}:\mathrm{QB}=4:1$ より $\mathrm{AB}$ は $3$ つ分 → $\mathrm{AQ}=6\times\dfrac{4}{3}=8$ 目もり",
                r"R：$1<4$ だから A の外側。$\mathrm{AR}=6\times\dfrac{1}{3}=2$ 目もり"], "図にしるす",
         r"線分 AB を $2:1$ に内分する点 P，$4:1$ に外分する点 Q，$1:4$ に外分する点 R を，下の図にしるせ。"),
        (seg_fig(1, 1, 5), [r"$\mathrm{AP}=10\times\dfrac{3}{3+2}$"], r"\mathrm{AP}=6",
         r"$\mathrm{AB}=10$ の線分 AB を $3:2$ に<b>内分</b>する点を P とする。AP の長さを求めよ。"),
        (seg_fig(1, 6, 5), [r"$3>2$ だから Q は B の外側", r"$\mathrm{AQ}:\mathrm{QB}=3:2$ で，AB はその差の $1$ つ分", r"$\mathrm{AQ}=10\times\dfrac{3}{3-2}$"], r"\mathrm{AQ}=30",
         r"$\mathrm{AB}=10$ の線分 AB を $3:2$ に<b>外分</b>する点を Q とする。AQ の長さを求めよ。"),
        (seg_fig(4, 1, 6), [r"$1<3$ だから R は A の外側", r"$\mathrm{AR}:\mathrm{RB}=1:3$ で，AB はその差の $2$ つ分", r"$\mathrm{AR}=12\times\dfrac{1}{3-1}$"], r"\mathrm{AR}=6",
         r"$\mathrm{AB}=12$ の線分 AB を $1:3$ に<b>外分</b>する点を R とする。AR の長さを求めよ。"),
    ]
    return dict(title="その3　内分と外分",
        point=r"$m:n$ に<b>内分</b>：点は A と B の間。$\mathrm{AP}=\mathrm{AB}\times\dfrac{m}{m+n}$<br>"
              r"$m:n$ に<b>外分</b>：点は線分の外。$m>n$ なら B の外側，$m<n$ なら A の外側。$\mathrm{AQ}:\mathrm{QB}=m:n$ で，AB は「差」の分",
        lead="", items=items)

# ---------- その4 ----------
def page4():
    items = []
    # (1) AB=6, AC=4, BC=5, BD=x(=3)
    A, B, C = tri_sides(5, 4, 6); D = P(3, 0)
    ok("4-1", angle_at(A, B, D), angle_at(A, D, C))
    f = Fig(30); f.poly(A, B, C); f.seg(A, D); f.bis_dots(A, B, D, C, .6)
    f.name(A, "A", (0, 1)); f.name(B, "B", (-1, -.5)); f.name(C, "C", (1, -.5)); f.name(D, "D", (0, -1))
    f.arc(B, A, "6", -1, .3); f.arc(A, C, "4", -1, .3); f.arc(C, B, "5", -1, .62); f.arc(B, D, "x", 1, .2)
    items.append((f.svg(), [r"$\mathrm{BD}:\mathrm{DC}=\mathrm{AB}:\mathrm{AC}=6:4=3:2$", r"$x=5\times\dfrac{3}{5}$"], "3"))
    # (2) AB=10, AC=6, BC=8, BD=x(=5), DC=3
    A, B, C = tri_sides(8, 6, 10); D = P(5, 0)
    ok("4-2", angle_at(A, B, D), angle_at(A, D, C))
    f = Fig(20); f.poly(A, B, C); f.seg(A, D); f.bis_dots(A, B, D, C, .6)
    f.name(A, "A", (0, 1)); f.name(B, "B", (-1, -.5)); f.name(C, "C", (1, -.5)); f.name(D, "D", (0, -1))
    f.arc(B, A, "10", -1, .3); f.arc(A, C, "6", -1, .3); f.arc(D, B, "x", -1, .3); f.arc(C, D, "3", -1, .3)
    items.append((f.svg(), [r"$\mathrm{BD}:\mathrm{DC}=\mathrm{AB}:\mathrm{AC}$", r"$x:3=10:6$", r"$6x=30$"], "5"))
    # (3) AB=9, AC=12, BC=14, BD=x(=6)
    A, B, C = tri_sides(14, 12, 9); D = P(6, 0)
    ok("4-3", angle_at(A, B, D), angle_at(A, D, C))
    f = Fig(14); f.poly(A, B, C); f.seg(A, D); f.bis_dots(A, B, D, C, .6)
    f.name(A, "A", (0, 1)); f.name(B, "B", (-1, -.5)); f.name(C, "C", (1, -.5)); f.name(D, "D", (0, -1))
    f.arc(B, A, "9", -1, .3); f.arc(A, C, "12", -1, .3); f.arc(C, B, "14", -1, .62); f.arc(B, D, "x", 1, .2)
    items.append((f.svg(), [r"$\mathrm{BD}:\mathrm{DC}=9:12=3:4$", r"$x=14\times\dfrac{3}{7}$"], "6"))
    # (4) 外角：AB=6, AC=4, BC=3, CD=x(=6)
    A, B, C = tri_sides(3, 4, 6); D = P(9, 0); E = add(A, mul(unit(sub(A, B)), 2.2))
    ok("4-4", angle_at(A, E, D), angle_at(A, D, C))
    f = Fig(24); f.poly(A, B, C); f.seg(C, D); f.seg(A, D); f.seg(A, E, 1.2); f.bis_dots(A, E, D, C, .6)
    f.name(A, "A", (0, 1)); f.name(B, "B", (-1, -.5)); f.name(C, "C", (0, -1)); f.name(D, "D", (1, -.5))
    f.arc(B, A, "6", -1, .3); c0 = f.ctr; f.ctr = None; f.lab(A, C, "4", 1, .3); f.ctr = c0
    f.arc(C, B, "3", -1, .3); f.arc(D, C, "x", -1, .3)
    items.append((f.svg(), [r"外角の二等分線でも $\mathrm{BD}:\mathrm{DC}=\mathrm{AB}:\mathrm{AC}$", r"$(3+x):x=6:4$", r"$6x=4(3+x)$", r"$2x=12$"], "6",
                  r"AD は $\angle\mathrm{A}$ の<b>外角</b>の二等分線"))
    return dict(title="その4　角の二等分線と比",
        point=r"AD が $\angle\mathrm{A}$ の二等分線なら　<span class=nw>$\mathrm{BD}:\mathrm{DC}=\mathrm{AB}:\mathrm{AC}$</span>（となりの2辺の比で BC を分ける）<br>"
              r"<b>外角</b>の二等分線でも <span class=nw>$\mathrm{BD}:\mathrm{DC}=\mathrm{AB}:\mathrm{AC}$</span>。ただし D は辺 BC の<b>延長</b>の上にある。",
        lead="(1)〜(3) は AD が $\\angle\\mathrm{A}$ の二等分線である。$x$ の値を求めよ。", items=items)

CSS = r"""
@page{size:A4;margin:0}*{box-sizing:border-box}
body{margin:0;font-family:'Noto Sans CJK JP';font-size:11pt;line-height:1.45;color:#000;-webkit-print-color-adjust:exact}
.page{width:210mm;height:297mm;padding:10mm 11mm 8mm;display:flex;flex-direction:column;page-break-after:always;overflow:hidden}
.hd{display:flex;justify-content:space-between;align-items:flex-end;border-bottom:1.5pt solid #000;padding-bottom:1.5mm}
.hd .t{font-size:12.5pt;font-weight:600;white-space:nowrap}.hd .n{font-size:10.5pt;white-space:nowrap}.nw{white-space:nowrap}
.pt{border:1pt solid #666;border-radius:2mm;background:#f2f2f2;padding:2mm 3mm;margin:3mm 0 2mm;font-size:10pt;line-height:1.7}
.pt b{font-weight:600}.pt .lb{font-weight:600;margin-right:2mm}
.lead{margin:1mm 0 2mm;font-size:10.5pt}
.grid{flex:1;display:grid;grid-template-columns:1fr 1fr;grid-template-rows:1fr 1fr;border-top:.8pt solid #000;border-left:.8pt solid #000;min-height:0}
.grid.g3{grid-template-rows:auto 1fr 1fr 1fr;grid-template-columns:1fr}
.cell{border-right:.8pt solid #000;border-bottom:.8pt solid #000;padding:2mm 3mm;display:flex;flex-direction:column;min-height:0}
.q{font-size:11pt}.q .no{font-weight:600;margin-right:2mm}
.fig{display:flex;justify-content:center;margin-top:1mm}
.sol{color:#d40000;font-size:10.5pt;margin-top:1.5mm;line-height:1.6}.sol .katex,.ans .v .katex{color:#d40000}
.ans{margin-top:auto;align-self:flex-end;white-space:nowrap;font-size:11pt}
.ans .v{display:inline-block;min-width:32mm;border-bottom:1pt solid #000;text-align:center;padding:0 1mm;color:#d40000}
.row3{display:flex;gap:4mm;align-items:flex-start}.row3 .fig{margin:0;flex:none}
.foot{text-align:center;font-size:9pt;margin-top:1.5mm}
"""
ANS = False
def page_html(i, Pg):
    cells = ""
    if i == 2:   # その3：(1) 数直線（横長）＋ (2)〜(4) 線分
        for k, (fig, steps, a, q) in enumerate(Pg["items"]):
            sol = ('<div class="sol">' + "".join(f"<div>{s}</div>" for s in steps) + '</div>') if ANS else ''
            if fig == "NL":
                cells += (f'<div class="cell"><div class="q"><span class="no">({k+1})</span>{q}</div>'
                          f'<div class="fig">{numberline(ANS)}</div>{sol}</div>')
            else:
                cells += (f'<div class="cell"><div class="q"><span class="no">({k+1})</span>{q}</div><div class="fig" style="justify-content:flex-start">{fig}</div>{sol}'
                          f'<div class="ans">答　<span class="v">{"$"+a+"$" if ANS else ""}</span></div></div>')
        grid = f'<div class="grid g3">{cells}</div>'
    else:
        for k, it in enumerate(Pg["items"]):
            fig, steps, a = it[:3]; extra = it[3] if len(it) > 3 else ""
            sol = ('<div class="sol">' + "".join(f"<div>{s}</div>" for s in steps) + '</div>') if ANS else ''
            cells += (f'<div class="cell"><div class="q"><span class="no">({k+1})</span>{extra}</div><div class="fig">{fig}</div>{sol}'
                      f'<div class="ans">答　$x=$<span class="v">{"$"+a+"$" if ANS else ""}</span></div></div>')
        grid = f'<div class="grid">{cells}</div>'
    t = f'数学A 図形の性質　三角形と比　{Pg["title"]}'
    nm = '<span style="color:#d40000;font-weight:600">【解答】</span>' if ANS else ('1年(　)組(　)番 名前(　　　　　　)' if i == 0 else '名前(　　　　　　)')
    lead = f'<div class="lead">{Pg["lead"]}</div>' if Pg["lead"] else '<div style="height:1mm"></div>'
    return (f'<div class="page"><div class="hd"><div class="t">{t}</div><div class="n">{nm}</div></div>'
            f'<div class="pt"><span class="lb">ポイント</span>{Pg["point"]}</div>{lead}{grid}<div class="foot">-{i+1}-</div></div>')

def doc(pages): return texdoc(CSS, re.sub(r"\$(.+?)\$", lambda m: tex(m.group(1)), "".join(page_html(i, Pg) for i, Pg in enumerate(pages))))

if __name__ == "__main__":
    bad = 0
    with sync_playwright() as p:
        br = p.chromium.launch(); pg = br.new_page()
        for ans, name in [(False, NAME), (True, NAME + "_ans")]:
            ANS = ans; Z.CHK.clear()
            pages = [page1(), page2(), page3(), page4()]
            pg.set_content(doc(pages)); pg.wait_for_timeout(400); pg.evaluate("document.fonts.ready")
            over = pg.evaluate("""()=>[...document.querySelectorAll('.cell,.page')].filter(e=>e.scrollHeight>e.clientHeight+1).map(e=>e.textContent.slice(0,25))""")
            if over: bad += 1; print("!! はみ出し", name, over)
            pg.pdf(path=str(Z.OUT / f"{name}.pdf"), prefer_css_page_size=True, print_background=True)
            print(name + ".pdf", "検算", len(Z.CHK), "件OK")
        br.close()
    if bad: raise SystemExit("はみ出しあり")
