"""中3前半 木 12/24：入試対策 大問1＋平面図形（4ページ）＋こたえ（赤で書き込み）

  cd tools && python3 c3_nyushi_mix2.py

- 12/24 先生の依頼「入試対策プリント」→「大問1と平面図形」（前半組だけ）。
  その1＝大問1 計算8問／その2＝大問1 小問8問（c3_nyushi_mix1 の grid_page）／
  その3＝平面図形 直径と垂線（円周角・相似の証明・三平方・長さ・面積比）／
  その4＝平面図形 交わる2つの弦（円周角・相似の証明・長さ・面積比）
- 図は座標から描き、長さは座標で確かめる（check）。証明の解答欄は罫線なしの枠。
- 出力：pdf/c3_nyushi_mix2.pdf と c3_nyushi_mix2_ans.pdf
"""
import math
from fractions import Fraction as F
from itertools import combinations

import sympy as sp

import c3_nyushi_kansu1 as K
import c3_nyushi_mix1 as M
from c3_nyushi_kansu1 import A
from texlib import doc, tex as T, write_pdfs

FILE = "c3_nyushi_mix2"
x, y, a, b = sp.symbols("x y a b")
r = sp.sqrt
RED = "#c8102e"

# ---------------- その1：計算 ----------------
KEISAN = [
    ("-3^2+(-2)^3\\div4", ["-9+(-8)\\div4=-9-2"], "-11", -sp.Integer(3)**2 + sp.Integer(-2)**3 / 4, -11),
    ("\\dfrac{3}{4}-\\dfrac{5}{6}\\times\\dfrac{3}{10}", ["\\dfrac{3}{4}-\\dfrac{1}{4}"], "\\dfrac{1}{2}",
     sp.Rational(3, 4) - sp.Rational(5, 6) * sp.Rational(3, 10), sp.Rational(1, 2)),
    ("2(3x-4y)-3(x-2y)", ["6x-8y-3x+6y"], "3x-2y", 2 * (3 * x - 4 * y) - 3 * (x - 2 * y), 3 * x - 2 * y),
    ("\\dfrac{3x-1}{4}-\\dfrac{x-3}{6}", ["\\dfrac{3(3x-1)-2(x-3)}{12}=\\dfrac{9x-3-2x+6}{12}"], "\\dfrac{7x+3}{12}",
     (3 * x - 1) / 4 - (x - 3) / 6, (7 * x + 3) / 12),
    ("12a^3b^2\\div4ab\\div(-3a)", ["-\\dfrac{12a^3b^2}{4ab\\times3a}"], "-ab", 12 * a**3 * b**2 / (4 * a * b) / (-3 * a), -a * b),
    ("\\sqrt{50}-\\sqrt{18}+\\sqrt{2}", ["5\\sqrt{2}-3\\sqrt{2}+\\sqrt{2}"], "3\\sqrt{2}", r(50) - r(18) + r(2), 3 * r(2)),
    ("(x-3)(x+5)-(x+1)^2", ["x^2+2x-15-(x^2+2x+1)"], "-16", (x - 3) * (x + 5) - (x + 1)**2, -16),
    ("(\\sqrt{3}+1)^2-\\dfrac{6}{\\sqrt{3}}", ["4+2\\sqrt{3}-\\dfrac{6\\sqrt{3}}{3}=4+2\\sqrt{3}-2\\sqrt{3}"], "4",
     (r(3) + 1)**2 - 6 / r(3), 4),
]

# ---------------- その2：小問 ----------------
CARD_ODD = F(sum(1 for p in combinations([1, 2, 3, 4], 2) if sum(p) % 2), 6)
SHOU = [
    ("方程式 " + T("0.3x-1.2=0.5x+0.4") + " を解きなさい。",
     ["両辺を 10 倍　" + T("3x-12=5x+4"), T("-2x=16")], T("x=-8")),
    ("連立方程式 " + T(r"\begin{cases}3x+2y=4\\2x-y=5\end{cases}") + " を解きなさい。",
     ["下の式から " + T("y=2x-5") + "，上の式に代入", T("3x+2(2x-5)=4") + "　" + T("7x=14") + "　" + T("x=2")], T("x=2,\\ y=-1")),
    ("二次方程式 " + T("x^2-6x+4=0") + " を解きなさい。",
     [T(r"x=\dfrac{6\pm\sqrt{36-16}}{2}=\dfrac{6\pm2\sqrt{5}}{2}")], T(r"x=3\pm\sqrt{5}")),
    (T("y") + " は " + T("x") + " に比例し，" + T("x=-4") + " のとき " + T("y=10") + " です。" + T("x=6") + " のときの " + T("y") + " の値を求めなさい。",
     [T("y=ax") + " に代入　" + T("10=-4a") + "　" + T(r"a=-\dfrac{5}{2}"), T(r"y=-\dfrac{5}{2}\times6")], T("y=-15")),
    ("関数 " + T("y=-x^2") + " で，" + T("x") + " の変域が " + T(r"-1\leqq x\leqq3") + " のときの " + T("y") + " の変域を求めなさい。",
     [T("x=0") + " のとき最大 " + T("y=0"), T("x=3") + " のとき最小 " + T("y=-9")], T(r"-9\leqq y\leqq0")),
    ("1，2，3，4 の数字を1つずつ書いた4枚のカードから，同時に2枚を取り出すとき，2枚の数の和が奇数になる確率を求めなさい。",
     ["全部：{1,2}{1,3}{1,4}{2,3}{2,4}{3,4} の6通り", "和が奇数：{1,2}{1,4}{2,3}{3,4} の4通り"], T(r"\dfrac{2}{3}")),
    (T(r"\sqrt{54-n}") + " が整数となるような自然数 " + T("n") + " のうち，もっとも小さいものを求めなさい。",
     [T("54-n") + " が 54 より小さい平方数 → いちばん大きい " + T("49=7^2"), T("54-n=49")], T("n=5")),
    ("円 O で，弧 AB に対する中心角が " + T("110^\\circ") + " のとき，弧 AB に対する円周角の大きさを求めなさい。",
     ["円周角は中心角の半分", T(r"110^\circ\div2")], T("55^\\circ")),
]


# ---------------- 図の部品 ----------------
class G:
    """座標（cm と考える）→ SVG（mm）。y は上向き"""

    def __init__(self, x0, x1, y0, y1, s):
        self.x0, self.y1, self.s = x0, y1, s
        self.w, self.h = (x1 - x0) * s, (y1 - y0) * s
        self.out = []

    def P(self, p):
        return ((p[0] - self.x0) * self.s, (self.y1 - p[1]) * self.s)

    def circle(self, c, rad):
        X, Y = self.P(c)
        self.out.append(f"<circle cx='{X:.2f}' cy='{Y:.2f}' r='{rad * self.s:.2f}' fill='none' stroke='#111' stroke-width='.35'/>")

    def seg(self, p, q, w=.35, col="#111"):
        (X1, Y1), (X2, Y2) = self.P(p), self.P(q)
        self.out.append(f"<line x1='{X1:.2f}' y1='{Y1:.2f}' x2='{X2:.2f}' y2='{Y2:.2f}' stroke='{col}' stroke-width='{w}'/>")

    def dot(self, p):
        X, Y = self.P(p)
        self.out.append(f"<circle cx='{X:.2f}' cy='{Y:.2f}' r='.55' fill='#111'/>")

    def lab(self, p, t, dx, dy, size=3.6):
        X, Y = self.P(p)
        self.out.append(f"<text x='{X + dx:.2f}' y='{Y + dy:.2f}' font-size='{size}' text-anchor='middle' "
                        f"dominant-baseline='middle'>{t}</text>")

    def right(self, v, p, q, k=.42):
        """∠pvq の直角の印"""
        def u(z):
            d = math.hypot(z[0] - v[0], z[1] - v[1])
            return ((z[0] - v[0]) / d * k, (z[1] - v[1]) / d * k)
        a_, b_ = u(p), u(q)
        p1, p2, p3 = (v[0] + a_[0], v[1] + a_[1]), (v[0] + a_[0] + b_[0], v[1] + a_[1] + b_[1]), (v[0] + b_[0], v[1] + b_[1])
        (X1, Y1), (X2, Y2), (X3, Y3) = self.P(p1), self.P(p2), self.P(p3)
        self.out.append(f"<polyline points='{X1:.2f},{Y1:.2f} {X2:.2f},{Y2:.2f} {X3:.2f},{Y3:.2f}' fill='none' stroke='#111' stroke-width='.3'/>")

    def svg(self):
        return (f"<svg width='{self.w:.1f}mm' height='{self.h:.1f}mm' viewBox='0 0 {self.w:.2f} {self.h:.2f}' "
                f"style='font-family:Noto Sans CJK JP'>{''.join(self.out)}</svg>")


def dist(p, q):
    return math.hypot(p[0] - q[0], p[1] - q[1])


# ---------------- その3：直径と垂線 ----------------
A3, B3, O3 = (-5.0, 0.0), (5.0, 0.0), (0.0, 0.0)
AD3 = F(36, 10)                                  # AC²÷AB
D3 = (-5 + float(AD3), 0.0)
C3 = (D3[0], 4.8)


def fig3():
    g = G(-6.2, 6.2, -5.4, 6.0, 4.3)
    g.circle(O3, 5)
    for p, q in [(A3, B3), (A3, C3), (B3, C3), (C3, D3)]:
        g.seg(p, q)
    g.right(D3, B3, C3)
    for p in (A3, B3, O3, C3, D3):
        g.dot(p)
    g.lab(A3, "A", -3, 0)
    g.lab(B3, "B", 3, 0)
    g.lab(O3, "O", 0, 3.2)
    g.lab(D3, "D", 0, 3.2)
    g.lab(C3, "C", -1.5, -3)
    return g.svg()


def proof(lines, h):
    body = "".join(f"<div>{A(t)}</div>" for t in lines)
    return (f"<div style='border:.6pt solid #111;width:150mm;height:{h}mm;margin-top:1.5mm;padding:1.5mm 3mm;font-size:9.6pt;line-height:1.7'>"
            f"<div style='font-weight:700'>（証明）</div>{body}</div>")


PROOF3 = [
    "△ABC と △ACD で，",
    "半円の弧に対する円周角だから　∠ACB＝90°",
    "仮定より　∠ADC＝90°　よって　∠ACB＝∠ADC　…①",
    "共通な角だから　∠BAC＝∠CAD　…②",
    "①，②より，2組の角がそれぞれ等しいから　△ABC∽△ACD",
]


def page3(ans):
    lead = ("右の図のように，線分 AB を直径とする円 O の周上に点 C をとり，点 C から線分 AB に垂線 CD をひく。<br>"
            "<span style='font-size:9.3pt'>ポイント：直径に対する円周角は 90°。相似の証明は「2組の角がそれぞれ等しい」がいちばん多い。"
            "相似比が " + T("m:n") + " なら面積比は " + T("m^2:n^2") + "。</span>")
    qs = [
        ("(1)", "∠ACB の大きさを求めなさい。", ["直径 AB に対する円周角"], T("90^\\circ"), .75),
        ("(2)", "△ABC∽△ACD であることを証明しなさい。" + proof(PROOF3 if ans else [], 52), [], "", 2.3),
        ("(3)", T("\\text{AB}=10") + " cm，" + T("\\text{AC}=6") + " cm のとき，線分 BC の長さを求めなさい。",
         ["△ABC は ∠ACB＝90° の直角三角形　三平方の定理", T(r"\text{BC}^2=10^2-6^2=64")], T("8") + " cm", 1),
        ("(4)", "(3) のとき，線分 AD の長さを求めなさい。",
         ["△ABC∽△ACD より　AB：AC＝AC：AD", T(r"10:6=6:\text{AD}") + "　" + T(r"10\,\text{AD}=36")], T(r"\dfrac{18}{5}") + " cm", 1.05),
        ("(5)", "(3) のとき，△ACD と △ABC の面積の比を求めなさい。",
         ["相似比は　AC：AB＝6：10＝3：5", "面積比は　" + T("3^2:5^2")], T("9:25"), 1),
    ]
    return K.page(3, "円と相似①（直径と垂線）", lead, fig3(), qs, ans).replace("<div class=ln><span class=a></span></div>", "")


# ---------------- その4：交わる2つの弦 ----------------
AE4, EC4, BE4 = 4, 6, 3
DE4 = F(AE4 * EC4, BE4)                         # 8
E4 = (0.0, 0.0)
th1, th2 = math.radians(200), math.radians(110)   # AC と BD の向き（直交 → AB＝5）
A4 = (AE4 * math.cos(th1), AE4 * math.sin(th1))
C4 = (-EC4 * math.cos(th1), -EC4 * math.sin(th1))
B4 = (BE4 * math.cos(th2), BE4 * math.sin(th2))
D4 = (-float(DE4) * math.cos(th2), -float(DE4) * math.sin(th2))


def circum(p, q, s):
    ax, ay = p
    bx, by = q
    cx, cy = s
    d = 2 * (ax * (by - cy) + bx * (cy - ay) + cx * (ay - by))
    ux = ((ax**2 + ay**2) * (by - cy) + (bx**2 + by**2) * (cy - ay) + (cx**2 + cy**2) * (ay - by)) / d
    uy = ((ax**2 + ay**2) * (cx - bx) + (bx**2 + by**2) * (ax - cx) + (cx**2 + cy**2) * (bx - ax)) / d
    return (ux, uy), dist((ux, uy), p)


O4, R4 = circum(A4, B4, C4)


def fig4():
    pad = 1.7
    g = G(O4[0] - R4 - pad, O4[0] + R4 + pad, O4[1] - R4 - pad, O4[1] + R4 + pad, 3.5)
    g.circle(O4, R4)
    for p, q in [(A4, C4), (B4, D4), (A4, B4), (D4, C4)]:
        g.seg(p, q)
    for p in (A4, B4, C4, D4, E4):
        g.dot(p)
    def outward(p, name):
        v = (p[0] - O4[0], p[1] - O4[1])
        n = math.hypot(*v)
        g.lab(p, name, v[0] / n * 3.2, -v[1] / n * 3.2)
    for p, nm in [(A4, "A"), (B4, "B"), (C4, "C"), (D4, "D")]:
        outward(p, nm)
    g.lab(E4, "E", 3.2, -1.6)
    return g.svg()


PROOF4 = [
    "△ABE と △DCE で，",
    "弧 BC に対する円周角だから　∠BAE＝∠CDE　…①",
    "対頂角は等しいから　∠AEB＝∠DEC　…②",
    "①，②より，2組の角がそれぞれ等しいから　△ABE∽△DCE",
]


def page4(ans):
    lead = ("右の図のように，円周上に4点 A，B，C，D があり，線分 AC と線分 BD の交点を E とする。<br>"
            "<span style='font-size:9.3pt'>ポイント：同じ弧に対する円周角は等しい。対応する頂点の順に書く（A↔D，B↔C，E↔E）。"
            "相似な図形では対応する辺の比が等しい。</span>")
    qs = [
        ("(1)", "∠BAC＝37° のとき，∠BDC の大きさを求めなさい。", ["弧 BC に対する円周角は等しい"], T("37^\\circ"), .75),
        ("(2)", "△ABE∽△DCE であることを証明しなさい。" + proof(PROOF4 if ans else [], 50), [], "", 2.0),
        ("(3)", T(r"\text{AE}=4") + " cm，" + T(r"\text{EC}=6") + " cm，" + T(r"\text{BE}=3") + " cm のとき，線分 ED の長さを求めなさい。",
         ["△ABE∽△DCE より　AE：DE＝BE：CE", T(r"4:\text{DE}=3:6") + "　" + T(r"3\,\text{DE}=24")], T("8") + " cm", 1.05),
        ("(4)", "(3) のとき，△ABE と △DCE の面積の比を求めなさい。",
         ["相似比は　BE：CE＝3：6＝1：2", "面積比は　" + T("1^2:2^2")], T("1:4"), 1),
        ("(5)", "(3) のとき，さらに " + T(r"\text{AB}=5") + " cm とする。線分 DC の長さを求めなさい。",
         ["相似比 1：2 より　AB：DC＝1：2", T(r"\text{DC}=5\times2")], T("10") + " cm", 1),
    ]
    return K.page(4, "円と相似②（交わる弦）", lead, fig4(), qs, ans).replace("<div class=ln><span class=a></span></div>", "")


def check():
    for q, _, _, e, v in KEISAN:
        assert sp.simplify(sp.expand(e) - sp.expand(v)) == 0, q
    old = set()
    for f in ("c3_nyushi_shou1", "c3_nyushi_shou2", "c3_nyushi_shou3", "c3_nyushi_mix1", "c3_nyushi_d1_a1"):
        src = open(f + ".py", encoding="utf-8").read()
        old |= {q for q, *_ in KEISAN if f'"{q}"' in src or '"' + q.replace("\\", "\\\\") + '"' in src}
    assert not old, ("前と同じ計算", old)
    assert sp.solve(sp.Rational(3, 10) * x - sp.Rational(12, 10) - (sp.Rational(1, 2) * x + sp.Rational(2, 5)), x) == [-8]
    assert sp.solve([3 * x + 2 * y - 4, 2 * x - y - 5], [x, y]) == {x: 2, y: -1}
    assert set(sp.solve(x**2 - 6 * x + 4, x)) == {3 + r(5), 3 - r(5)}
    assert F(10, -4) * 6 == -15 and CARD_ODD == F(2, 3) and 54 - 49 == 5
    # その3
    assert abs(dist(A3, C3) - 6) < 1e-9 and abs(dist(B3, C3) - 8) < 1e-9 and abs(dist(O3, C3) - 5) < 1e-9
    assert abs(dist(A3, D3) - float(AD3)) < 1e-9 and AD3 == F(18, 5) and F(6, 10) ** 2 == F(9, 25)
    # その4
    for p in (A4, B4, C4, D4):
        assert abs(dist(O4, p) - R4) < 1e-9
    assert DE4 == 8 and abs(dist(A4, B4) - 5) < 1e-9 and abs(dist(D4, C4) - 10) < 1e-9
    ang = math.degrees(math.acos(((B4[0] - A4[0]) * (C4[0] - A4[0]) + (B4[1] - A4[1]) * (C4[1] - A4[1])) / dist(A4, B4) / dist(A4, C4)))
    assert abs(ang - 37) < 0.5, ang                 # 図の ∠BAC は約 36.9°
    print("確認OK")


def head(no, title, ans):
    kai = "<span class=kai>【解答】</span>" if ans else ""
    return (f"<div class=head><b>中3数学 入試対策 大問1＋平面図形 その{no}</b><span class=sub>{title}</span>{kai}"
            f"<span class=nm>名前 <span class=u></span></span></div>")


CSS = M.CSS + ".head .u { width: 24mm; }"

if __name__ == "__main__":
    check()
    M.head = K.head = head
    p1 = lambda ans: M.grid_page(1, "大問1 計算", "次の計算をしなさい。",
                                 [(T(q), [T("=" + s) for s in st], T(an)) for q, st, an, _, _ in KEISAN], ans)
    p2 = lambda ans: M.grid_page(2, "大問1 小問", "次の問いに答えなさい。", SHOU, ans)
    pages = lambda ans: p1(ans) + p2(ans) + page3(ans) + page4(ans)
    write_pdfs([(doc(CSS, pages(False)), f"{FILE}.pdf"), (doc(CSS, pages(True)), f"{FILE}_ans.pdf")])
