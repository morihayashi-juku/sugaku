"""高1 数学A 図形の性質「円の性質」（学校の進度：円周角の定理〜接線と接線の長さ）。12/4（金）の授業。
A4 縦・4ページ（その1〜その4・各4問）。各ページの上にポイント。図は座標から描き、答えは図の座標で確かめる。
問題 pdf/k1_en_seishitsu_1.pdf と、赤で答え・途中式を書きこんだ pdf/k1_en_seishitsu_1_ans.pdf。
  cd tools && python3 k1_en_seishitsu_1.py
その1 円周角の定理／その2 円周角の定理の逆／その3 円に内接する四角形／その4 接線と接線の長さ
"""
import math, re
from playwright.sync_api import sync_playwright
import k1_zukei_teiki_1 as Z
from k1_zukei_teiki_1 import P, add, sub, mul, lerp, dist, unit, ang, angle_at, tri_sides, incenter, Fig, ok
from texlib import tex, doc as texdoc

NAME = "k1_en_seishitsu_1"

def C(deg, r=1.0, c=(0.0, 0.0)):
    t = math.radians(deg); return P(c[0] + r*math.cos(t), c[1] + r*math.sin(t))

class F(Fig):
    def val(self, s): return (s, s in ("x", "y"))
    def circle(self, c, r, w=1.5):
        self.el.append(f'<circle cx="{c[0]*self.s:.1f}" cy="{-c[1]*self.s:.1f}" r="{r*self.s:.1f}" fill="none" stroke="#000" stroke-width="{w}"/>')
        self.pts += [add(c, (r, 0)), add(c, (-r, 0)), add(c, (0, r)), add(c, (0, -r))]
    def right(self, V, A, B, k=0.18):
        k = k*40/self.s; u, v = unit(sub(A, V)), unit(sub(B, V))
        p1, p2, p3 = add(V, mul(u, k)), add(add(V, mul(u, k)), mul(v, k)), add(V, mul(v, k))
        self.el.append(f'<polyline points="{self.X(p1)} {self.X(p2)} {self.X(p3)}" fill="none" stroke="#000" stroke-width="1"/>')
    def out(self, p, s, c=(0, 0)):
        """円の上の点の名前（中心から外向き）。"""
        self.name(p, s, sub(p, c))

def ang_ok(name, V, A, B, want): ok(name, angle_at(V, A, B), want, 1e-6)

# ---------- その1 円周角の定理 ----------
def page1():
    it = []
    A, B, Pp = C(215), C(325), C(100); O = P(0, 0)
    ang_ok("1-1 中心角", O, A, B, 110); ang_ok("1-1", Pp, A, B, 55)
    f = F(105); f.circle(O, 1); f.seg(O, A, 1.2); f.seg(O, B, 1.2); f.seg(Pp, A); f.seg(Pp, B); f.dot(O, r=2)
    f.out(A, "A"); f.out(B, "B"); f.out(Pp, "P"); f.text(add(O, (0, 16/f.s)), "O", 14)
    f.angmark(O, A, B, "110°", .3); f.angmark(Pp, A, B, "x")
    it.append((f.svg(), [r"$x$ は弧 AB に対する円周角", r"$x=\dfrac{1}{2}\times 110^\circ$"], r"x=55^\circ"))
    A, B, Cc = C(230), C(310), C(70)
    ang_ok("1-2", Cc, A, B, 40); ang_ok("1-2 中心角", O, A, B, 80)
    f = F(105); f.circle(O, 1); f.seg(O, A, 1.2); f.seg(O, B, 1.2); f.seg(Cc, A); f.seg(Cc, B); f.dot(O, r=2)
    f.out(A, "A"); f.out(B, "B"); f.out(Cc, "C"); f.text(add(O, (0, 16/f.s)), "O", 14)
    f.angmark(Cc, A, B, "40°"); f.angmark(O, A, B, "x", .3)
    it.append((f.svg(), [r"中心角は円周角の $2$ 倍", r"$x=2\times 40^\circ$"], r"x=80^\circ"))
    A, B, Cc, D = C(235), C(305), C(60), C(130)
    ang_ok("1-3a", Cc, A, B, 35); ang_ok("1-3b", D, A, B, 35)
    f = F(105); f.circle(O, 1); f.seg(Cc, A); f.seg(Cc, B); f.seg(D, A); f.seg(D, B)
    f.out(A, "A"); f.out(B, "B"); f.out(Cc, "C"); f.out(D, "D")
    f.angmark(Cc, A, B, "35°"); f.angmark(D, A, B, "x")
    it.append((f.svg(), [r"同じ弧 AB に対する円周角は等しい", r"$x=\angle\mathrm{ACB}$"], r"x=35^\circ"))
    A, B, Cc = C(180), C(0), C(56)
    ang_ok("1-4a", A, Cc, B, 28); ang_ok("1-4 直角", Cc, A, B, 90); ang_ok("1-4", B, A, Cc, 62)
    f = F(105); f.circle(O, 1); f.seg(A, B); f.seg(A, Cc); f.seg(Cc, B); f.dot(O, r=2)
    f.out(A, "A"); f.out(B, "B"); f.out(Cc, "C"); f.text(add(O, (0, -16/f.s)), "O", 14)
    f.angmark(A, B, Cc, "28°", .5); f.angmark(B, A, Cc, "x", .4)
    it.append((f.svg(), [r"AB は直径だから $\angle\mathrm{ACB}=90^\circ$", r"$x=180^\circ-(90^\circ+28^\circ)$"], r"x=62^\circ",
               r"AB は円 O の直径"))
    return dict(title="その1　円周角の定理",
        point=r"円周角は，同じ弧に対する<b>中心角の半分</b>。同じ弧に対する円周角は<b>等しい</b>。<br>"
              r"<b>直径</b>（半円の弧）に対する円周角は $90^\circ$。",
        lead="次の図で，$x$ を求めよ。点 O は円の中心である。", items=it)

# ---------- その2 円周角の定理の逆 ----------
def solve_scale(B, Cc, dirdeg, want):
    lo, hi = 0.2, 1.0
    for _ in range(80):
        m = (lo+hi)/2; D = C(dirdeg, m)
        if angle_at(D, B, Cc) > want: lo = m
        else: hi = m
    return C(dirdeg, (lo+hi)/2)

def page2():
    it = []
    A, B, Cc, D = C(140), C(228), C(312), C(50)
    ang_ok("2-1a", A, B, Cc, 42); ang_ok("2-1b", D, B, Cc, 42)
    f = F(105); f.seg(A, B); f.seg(A, Cc); f.seg(D, B); f.seg(D, Cc); f.seg(B, Cc)
    f.out(A, "A"); f.out(B, "B"); f.out(Cc, "C"); f.out(D, "D")
    f.angmark(A, B, Cc, "42°"); f.angmark(D, B, Cc, "42°")
    it.append((f.svg(), [r"A，D は BC について同じ側にあり", r"$\angle\mathrm{BAC}=\angle\mathrm{BDC}=42^\circ$"], r"\text{ある}"))
    A, B, Cc = C(145), C(232), C(308); D = solve_scale(B, Cc, 45, 44)
    ang_ok("2-2a", A, B, Cc, 38); ok("2-2b", angle_at(D, B, Cc), 44, 1e-4)
    f = F(105); f.seg(A, B); f.seg(A, Cc); f.seg(D, B); f.seg(D, Cc); f.seg(B, Cc)
    f.out(A, "A"); f.out(B, "B"); f.out(Cc, "C"); f.out(D, "D")
    f.angmark(A, B, Cc, "38°"); f.angmark(D, B, Cc, "44°")
    it.append((f.svg(), [r"$\angle\mathrm{BAC}=38^\circ,\ \angle\mathrm{BDC}=44^\circ$", r"等しくないので1つの円周上にない"], r"\text{ない}"))
    A, B, Cc, D = C(220), C(300), C(60), C(140)
    ang_ok("2-3a", A, Cc, B, 60); ang_ok("2-3b", B, A, Cc, 80); ang_ok("2-3c", D, A, B, 40)
    f = F(105); f.poly(A, B, Cc); f.seg(D, A); f.seg(D, B)
    f.out(A, "A"); f.out(B, "B"); f.out(Cc, "C"); f.out(D, "D")
    f.angmark(A, Cc, B, "60°", .35); f.angmark(B, A, Cc, "80°", .3); f.angmark(D, A, B, "40°")
    it.append((f.svg(), [r"$\angle\mathrm{ACB}=180^\circ-(60^\circ+80^\circ)=40^\circ$", r"C，D は AB について同じ側にあり",
                          r"$\angle\mathrm{ACB}=\angle\mathrm{ADB}=40^\circ$"], r"\text{ある}"))
    A, B, Cc, D = C(150), C(270), C(10), C(90)
    # E＝AC と BD の交点
    def inter(p1, p2, p3, p4):
        d = (p1[0]-p2[0])*(p3[1]-p4[1]) - (p1[1]-p2[1])*(p3[0]-p4[0])
        t = ((p1[0]-p3[0])*(p3[1]-p4[1]) - (p1[1]-p3[1])*(p3[0]-p4[0])) / d
        return lerp(p1, p2, t)
    E = inter(A, Cc, B, D)
    ang_ok("2-4a", A, B, Cc, 50); ang_ok("2-4b", Cc, A, D, 30); ang_ok("2-4c", E, D, Cc, 100); ang_ok("2-4d", D, B, Cc, 50)
    f = F(105); f.poly(A, B, Cc, D); f.seg(A, Cc, 1.3); f.seg(B, D, 1.3)
    f.out(A, "A"); f.out(B, "B"); f.out(Cc, "C"); f.out(D, "D"); f.name(E, "E", (-.6, -1.2))
    f.angmark(A, B, Cc, "50°", .5); f.angmark(Cc, A, D, "30°", .5); f.angmark(E, D, Cc, "100°", .22)
    it.append((f.svg(), [r"$\triangle\mathrm{EDC}$ で", r"$\angle\mathrm{BDC}=180^\circ-(100^\circ+30^\circ)=50^\circ$",
                          r"$\angle\mathrm{BAC}=\angle\mathrm{BDC}=50^\circ$"], r"\text{ある}", r"E は AC と BD の交点"))
    return dict(title="その2　円周角の定理の逆",
        point=r"2点 C，D が直線 AB について<b>同じ側</b>にあって $\angle\mathrm{ACB}=\angle\mathrm{ADB}$ ならば，"
              r"4点 A，B，C，D は<b>1つの円周上</b>にある。<br>角が直接書いていないときは，三角形の内角の和などで<b>計算してから</b>比べる。",
        lead="次の図で，4点 A，B，C，D が1つの円周上にあるかどうかを答えよ（「ある」か「ない」）。", items=it, pre="")

# ---------- その3 円に内接する四角形 ----------
def page3():
    it = []; O = P(0, 0)
    A, B, Cc, D = C(270), C(200), C(80), C(340)
    ang_ok("3-1a", A, B, D, 110); ang_ok("3-1", Cc, B, D, 70)
    f = F(105); f.circle(O, 1); f.poly(A, B, Cc, D)
    for p, n in ((A, "A"), (B, "B"), (Cc, "C"), (D, "D")): f.out(p, n)
    f.angmark(A, B, D, "110°", .3); f.angmark(Cc, B, D, "x", .3)
    it.append((f.svg(), [r"向かい合う角の和は $180^\circ$", r"$x=180^\circ-110^\circ$"], r"x=70^\circ"))
    A, B, Cc, D = C(130), C(210), C(300), C(50); E = add(Cc, mul(unit(sub(Cc, B)), .75))
    ang_ok("3-2a", A, B, D, 100); ang_ok("3-2", Cc, D, E, 100)
    f = F(105); f.circle(O, 1); f.poly(A, B, Cc, D); f.seg(Cc, E)
    for p, n in ((A, "A"), (B, "B"), (Cc, "C"), (D, "D")): f.out(p, n)
    f.name(E, "E", (1, -.4))
    f.angmark(A, B, D, "100°", .3); f.angmark(Cc, D, E, "x", .3)
    it.append((f.svg(), [r"外角 $\angle\mathrm{DCE}$ は，となりの内角の", r"向かいの角 $\angle\mathrm{A}$ に等しい"], r"x=100^\circ",
               r"E は BC の延長上の点"))
    A, B, Cc, D = C(200), C(310), C(10), C(100)
    ang_ok("3-3a", A, B, D, 75); ang_ok("3-3b", B, A, Cc, 95); ang_ok("3-3x", Cc, B, D, 105); ang_ok("3-3y", D, A, Cc, 85)
    f = F(105); f.circle(O, 1); f.poly(A, B, Cc, D)
    for p, n in ((A, "A"), (B, "B"), (Cc, "C"), (D, "D")): f.out(p, n)
    f.angmark(A, B, D, "75°", .3); f.angmark(B, A, Cc, "95°", .3); f.angmark(Cc, B, D, "x", .3); f.angmark(D, A, Cc, "y", .3)
    it.append((f.svg(), [r"$x=180^\circ-75^\circ=105^\circ$", r"$y=180^\circ-95^\circ=85^\circ$"], r"x=105^\circ,\ y=85^\circ"))
    A, B, Cc, D = C(90), C(200), C(270), C(340)
    ang_ok("3-4a", O, B, D, 140); ang_ok("3-4b", A, B, D, 70); ang_ok("3-4", Cc, B, D, 110)
    f = F(105); f.circle(O, 1); f.poly(A, B, Cc, D); f.seg(O, B, 1.2); f.seg(O, D, 1.2); f.dot(O, r=2)
    for p, n in ((A, "A"), (B, "B"), (Cc, "C"), (D, "D")): f.out(p, n)
    f.text(add(O, (0, 16/f.s)), "O", 14)
    f.angmark(O, B, D, "140°", .25); f.angmark(Cc, B, D, "x", .22)
    it.append((f.svg(), [r"$\angle\mathrm{BAD}=\dfrac{1}{2}\times 140^\circ=70^\circ$", r"$x=180^\circ-70^\circ$"], r"x=110^\circ",
               r"O は円の中心"))
    return dict(title="その3　円に内接する四角形",
        point=r"円に内接する四角形では，<b>向かい合う角の和は $180^\circ$</b>。<br>"
              r"1つの<b>外角</b>は，そのとなりの内角の<b>向かいの角</b>に等しい。",
        lead="四角形 ABCD は円に内接している。$x$（と $y$）を求めよ。", items=it)

# ---------- その4 接線と接線の長さ ----------
def page4():
    it = []; O = P(0, 0)
    d = 1/math.sin(math.radians(25)); Pp = P(d, 0); A, B = C(65), C(-65)
    ang_ok("4-1 直角", A, O, Pp, 90); ang_ok("4-1a", Pp, A, B, 50); ang_ok("4-1", O, A, B, 130)
    f = F(72); f.circle(O, 1); f.seg(Pp, A); f.seg(Pp, B); f.seg(O, A, 1.2); f.seg(O, B, 1.2); f.dot(O, r=2)
    f.right(A, O, Pp); f.right(B, O, Pp)
    f.out(A, "A"); f.out(B, "B"); f.name(Pp, "P", (1, 0)); f.text(add(O, (-14/f.s, 0)), "O", 14)
    f.angmark(Pp, A, B, "50°", .5); f.angmark(O, A, B, "x", .25)
    it.append((f.svg(), [r"$\angle\mathrm{OAP}=\angle\mathrm{OBP}=90^\circ$", r"四角形 OAPB の内角の和は $360^\circ$",
                          r"$x=360^\circ-(90^\circ+90^\circ+50^\circ)$"], r"x=130^\circ", r"PA，PB は円 O の接線"))
    A, B, Cc = tri_sides(8, 9, 7); I = incenter(A, B, Cc); s = 12
    Pt, Qt, Rt = lerp(B, Cc, (s-9)/8), lerp(Cc, A, (s-7)/9), lerp(A, B, (s-8)/7)
    r = dist(I, Pt); ok("4-2 接点", dist(I, Qt), r); ok("4-2 接点R", dist(I, Rt), r); ok("4-2", dist(A, Rt), 4)
    f = F(27); f.poly(A, B, Cc); f.circle(I, r, 1.2)
    for p in (Pt, Qt, Rt): f.dot(p, r=2.2)
    f.name(A, "A", (0, 1)); f.name(B, "B", (-1, -.5)); f.name(Cc, "C", (1, -.5))
    f.name(Pt, "P", (0, 1)); f.name(Qt, "Q", sub(I, Qt)); f.name(Rt, "R", sub(I, Rt))
    f.arc(B, A, "7", -1, .3); f.arc(A, Cc, "9", -1, .3); f.arc(Cc, B, "8", -1, .3)
    it.append((f.svg(), [r"$\mathrm{AQ}=\mathrm{AR}=x$", r"$\mathrm{BP}=\mathrm{BR}=7-x,\ \mathrm{CP}=\mathrm{CQ}=9-x$",
                          r"$(7-x)+(9-x)=8$", r"$2x=8$"], r"x=4", r"P，Q，R は内接円との接点。$\mathrm{AR}=x$ とする"))
    O2 = P(0, 0); Pp = P(13, 0); A = P(25/13, 60/13)
    ok("4-3 半径", dist(O2, A), 5); ang_ok("4-3 直角", A, O2, Pp, 90); ok("4-3", dist(A, Pp), 12)
    f = F(15); f.circle(O2, 5); f.seg(O2, A, 1.2); f.seg(A, Pp); f.seg(O2, Pp, 1.2); f.dot(O2, r=2); f.right(A, O2, Pp, .5)
    f.text(add(O2, (-14/f.s, -4/f.s)), "O", 14); f.name(A, "A", (0, 1)); f.name(Pp, "P", (1, 0))
    f.lab(O2, A, "5", 1, .3); f.lab(A, Pp, "x", 1, .3); f.lab(O2, Pp, "13", -1, .3)
    it.append((f.svg(), [r"接線は半径に垂直だから $\angle\mathrm{OAP}=90^\circ$", r"三平方の定理より $x^2=13^2-5^2=144$", r"$x>0$ より"],
               r"x=12", r"PA は円 O の接線，A は接点"))
    t = [2, 4, 4, 3]
    lo, hi = .5, 10.0
    for _ in range(100):
        rr = (lo+hi)/2
        if sum(math.atan(ti/rr) for ti in t) > math.pi: lo = rr
        else: hi = rr
    th = [math.atan(ti/rr) for ti in t]
    a0 = 90 + math.degrees(th[0])
    angs = []; cur = a0
    for k in range(4):
        angs.append(cur); cur -= math.degrees(th[k] + th[(k+1) % 4])
    V = [C(angs[k], math.hypot(rr, t[k])) for k in range(4)]
    Aq, Bq, Cq, Dq = V
    for (p, q, L) in ((Aq, Bq, 6), (Bq, Cq, 8), (Cq, Dq, 7), (Dq, Aq, 5)): ok(f"4-4 辺{L}", dist(p, q), L, 1e-6)
    f = F(19); f.poly(Aq, Bq, Cq, Dq); f.circle(O, rr, 1.2)
    f.ctr = (sum(p[0] for p in V)/4, sum(p[1] for p in V)/4)
    for p, n in zip(V, "ABCD"): f.name(p, n, sub(p, O))
    f.lab(Aq, Bq, "6"); f.lab(Bq, Cq, "8"); f.lab(Cq, Dq, "7"); f.lab(Dq, Aq, "x")
    it.append((f.svg(), [r"頂点から接点までの長さは等しいので", r"$\mathrm{AB}+\mathrm{CD}=\mathrm{BC}+\mathrm{DA}$", r"$6+7=8+x$"],
               r"x=5", r"円は四角形 ABCD の4つの辺に接する"))
    return dict(title="その4　接線と接線の長さ",
        point=r"円の<b>接線</b>は，接点を通る<b>半径に垂直</b>。<br>"
              r"円の外の点 P から引いた2本の接線の長さは<b>等しい</b>（$\mathrm{PA}=\mathrm{PB}$）。三角形・四角形の頂点から接点までも同じ。",
        lead="次の図で，$x$ を求めよ。", items=it)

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
.cell{border-right:.8pt solid #000;border-bottom:.8pt solid #000;padding:2mm 3mm;display:flex;flex-direction:column;min-height:0}
.q{font-size:10.5pt}.q .no{font-weight:600;margin-right:2mm}
.fig{display:flex;justify-content:center;margin-top:1mm}
.sol{color:#d40000;font-size:10.5pt;margin-top:1.5mm;line-height:1.6}.sol .katex,.ans .v .katex{color:#d40000}
.sol>div{margin:.6mm 0}
.ans{margin-top:auto;align-self:flex-end;white-space:nowrap;font-size:11pt}
.ans .v{display:inline-block;min-width:36mm;border-bottom:1pt solid #000;text-align:center;padding:0 1mm;color:#d40000}
.foot{text-align:center;font-size:9pt;margin-top:1.5mm}
"""
ANS = False
def page_html(i, Pg):
    cells = ""
    for k, item in enumerate(Pg["items"]):
        fig, steps, a = item[:3]; extra = item[3] if len(item) > 3 else ""
        sol = ('<div class="sol">' + "".join(f"<div>{s}</div>" for s in steps) + '</div>') if ANS else ''
        cells += (f'<div class="cell"><div class="q"><span class="no">({k+1})</span>{extra}</div><div class="fig">{fig}</div>{sol}'
                  f'<div class="ans">答　<span class="v">{"$"+a+"$" if ANS else ""}</span></div></div>')
    t = f'数学A 図形の性質　円の性質　{Pg["title"]}'
    nm = '<span style="color:#d40000;font-weight:600">【解答】</span>' if ANS else ('1年(　)組(　)番 名前(　　　　　　)' if i == 0 else '名前(　　　　　　)')
    return (f'<div class="page"><div class="hd"><div class="t">{t}</div><div class="n">{nm}</div></div>'
            f'<div class="pt"><span class="lb">ポイント</span>{Pg["point"]}</div><div class="lead">{Pg["lead"]}</div>'
            f'<div class="grid">{cells}</div><div class="foot">-{i+1}-</div></div>')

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
