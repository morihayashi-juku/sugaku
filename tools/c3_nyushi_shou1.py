"""中3 入試対策 小問集合①（3ページ）＋円周角の定理 練習（1ページ）＝4ページ＋こたえ（赤で書き込み）

  cd tools && python3 c3_nyushi_shou1.py

- 月曜＝入試対策の日（11/30 先生の希望「4枚中3枚を入試対策、4枚目を円周角」）。
  その1＝計算（12問）／その2＝方程式・関数・確率・データ（10問）／その3＝図形の小問（8問）／その4＝円周角の定理 練習（6問）
- 答えは SymPy と図の座標で確かめる（check・CF.mark(val=…)）。
- 出力：pdf/c3_nyushi_shou1.pdf と c3_nyushi_shou1_ans.pdf
"""
import math
from fractions import Fraction as F
from itertools import combinations, product

import sympy as sp

from c3_en_shuukaku import CF, O, central
from texlib import doc, tex as T, write_pdfs

FILE = "c3_nyushi_shou1"
X_ = T("x")


def S(n):
    return T(r"\mathrm{%s}" % n)


def ANG(n):
    return T(r"\angle\mathrm{%s}" % n)


def A(s):
    return f"<span class=a>{s}</span>"


def st(*lines):
    return "".join(f"<span class=st>{A(l)}</span>" for l in lines)


def ln(body, w=34, label=""):
    return f"<div class=ln style='width:{w}mm'>{label}{A(body)}</div>"


# ---------- その1 計算 ----------
x, a, b = sp.symbols("x a b")
r = sp.sqrt
KEISAN = [  # (問題の TeX, こたえの途中, こたえの TeX, SymPy で確かめる式, 値)
    ("3-(-5)\\times 2", ["3+10"], "13", sp.Integer(3) - (-5) * 2, 13),
    ("-4^2+(-3)^2", ["-16+9"], "-7", -4**2 + (-3)**2, -7),
    ("\\dfrac{2}{3}-\\dfrac{5}{6}\\div\\dfrac{5}{4}", ["\\dfrac{2}{3}-\\dfrac{5}{6}\\times\\dfrac{4}{5}=\\dfrac{2}{3}-\\dfrac{2}{3}"], "0",
     sp.Rational(2, 3) - sp.Rational(5, 6) / sp.Rational(5, 4), 0),
    ("3(2a-b)-2(a-4b)", ["6a-3b-2a+8b"], "4a+5b", 3 * (2 * a - b) - 2 * (a - 4 * b), 4 * a + 5 * b),
    ("12a^2b\\div 4ab\\times 2b", ["\\dfrac{12a^2b\\times 2b}{4ab}"], "6ab", 12 * a**2 * b / (4 * a * b) * 2 * b, 6 * a * b),
    ("(x+3)(x-5)", [], "x^2-2x-15", (x + 3) * (x - 5), x**2 - 2 * x - 15),
    ("(2x-1)^2-4x(x-1)", ["4x^2-4x+1-4x^2+4x"], "1", (2 * x - 1)**2 - 4 * x * (x - 1), 1),
    ("\\sqrt{18}+\\sqrt{8}-\\sqrt{2}", ["3\\sqrt{2}+2\\sqrt{2}-\\sqrt{2}"], "4\\sqrt{2}", r(18) + r(8) - r(2), 4 * r(2)),
    ("(\\sqrt{3}+1)(\\sqrt{3}-2)", ["3-2\\sqrt{3}+\\sqrt{3}-2"], "1-\\sqrt{3}", (r(3) + 1) * (r(3) - 2), 1 - r(3)),
    ("\\dfrac{6}{\\sqrt{3}}+\\sqrt{12}", ["\\dfrac{6\\sqrt{3}}{3}+2\\sqrt{3}=2\\sqrt{3}+2\\sqrt{3}"], "4\\sqrt{3}", 6 / r(3) + r(12), 4 * r(3)),
    ("x^2-7x+12", ["かけて12，たして−7"], "(x-3)(x-4)", x**2 - 7 * x + 12, (x - 3) * (x - 4)),
    ("2x^2-18", ["2(x^2-9)"], "2(x+3)(x-3)", 2 * x**2 - 18, 2 * (x + 3) * (x - 3)),
]


# ---------- その2 方程式・関数・確率・データ ----------
DATA = [3, 7, 5, 9, 6, 4, 8, 6, 10]


def quartiles(d):
    s = sorted(d)
    n = len(s)
    lo, hi = s[:n // 2], s[(n + 1) // 2:]
    med = lambda t: F(t[len(t) // 2]) if len(t) % 2 else F(t[len(t) // 2 - 1] + t[len(t) // 2], 2)
    return med(lo), med(s), med(hi)


q1, q2, q3 = quartiles(DATA)
DICE5 = F(sum(1 for i, j in product(range(1, 7), repeat=2) if i + j == 5), 36)
BAG = ["赤1", "赤2", "赤3", "白1", "白2"]
RED2 = F(sum(1 for p in combinations(BAG, 2) if all(t.startswith("赤") for t in p)), len(list(combinations(BAG, 2))))

HOUTEI = [
    ("一次方程式　" + T("3x-4=5x+6") + "　を解きなさい。", [T("3x-5x=6+4"), T("-2x=10")], T("x=-5")),
    ("連立方程式　" + T(r"\begin{cases}2x+y=7\\x-3y=7\end{cases}") + "　を解きなさい。",
     ["上の式×3：" + T("6x+3y=21"), "たして " + T("7x=28") + "　" + T("x=4") + "，" + T("y=7-8")], T("x=4,\\ y=-1")),
    ("二次方程式　" + T("x^2+3x-1=0") + "　を解きなさい。", [T(r"x=\dfrac{-3\pm\sqrt{3^2-4\times1\times(-1)}}{2}")],
     T(r"x=\dfrac{-3\pm\sqrt{13}}{2}")),
    ("二次方程式　" + T("(x-2)^2=7") + "　を解きなさい。", [T(r"x-2=\pm\sqrt{7}")], T(r"x=2\pm\sqrt{7}")),
    (f"{T('y')} は {X_} に反比例し，{T('x=3')} のとき {T('y=-4')} です。{T('y')} を {X_} の式で表しなさい。",
     [T(r"y=\dfrac{a}{x}") + "，" + T("a=xy=3\\times(-4)=-12")], T(r"y=-\dfrac{12}{x}")),
    (f"関数 {T('y=ax^2')} のグラフが点 {T('(-2,\\ 12)')} を通るとき，{T('a')} の値を求めなさい。",
     [T("12=a\\times(-2)^2") + "　" + T("12=4a")], T("a=3")),
    (f"一次関数 {T('y=-2x+5')} で，{X_} の増加量が3のときの {T('y')} の増加量を求めなさい。",
     ["（yの増加量）＝（変化の割合）×（xの増加量）", T("-2\\times3")], T("-6")),
    ("2つのさいころを同時に投げるとき，出る目の数の和が5になる確率を求めなさい。",
     ["全部で 6×6＝36通り", "和が5：(1,4)(2,3)(3,2)(4,1) の4通り", T(r"\dfrac{4}{36}")], T(r"\dfrac{1}{9}")),
    ("赤玉3個と白玉2個が入った袋から，同時に2個取り出すとき，2個とも赤玉である確率を求めなさい。",
     ["取り出し方は全部で10通り（赤1赤2，赤1赤3，…）", "2個とも赤：赤1赤2，赤1赤3，赤2赤3 の3通り"], T(r"\dfrac{3}{10}")),
    ("次のデータは，9人のテストの得点です。中央値と四分位範囲を求めなさい。<br>"
     + "　".join(str(v) for v in DATA) + "（点）",
     ["小さい順：" + "，".join(str(v) for v in sorted(DATA)), "中央値は5番目 → 6",
      "第1四分位数 (4＋5)÷2＝4.5，第3四分位数 (8＋9)÷2＝8.5", "四分位範囲 8.5－4.5＝4"], "中央値 6点，四分位範囲 4点"),
]


# ---------- その3 図形 ----------
def fig_parallel():
    """ℓ∥m，折れ線の角 x＝a＋b（a＝40°，b＝35°）"""
    W, H = 52, 30
    yl, ym = 6, 26
    a, bb = 40, 35
    t1, t2 = math.radians(a), math.radians(bb)
    V = (40.0, 16.0)                                   # 折れ曲がる点（ℓ と m の間）
    P = (V[0] - (V[1] - yl) / math.tan(t1), yl)        # ℓ との角 40°
    Q = (V[0] - (ym - V[1]) / math.tan(t2), ym)        # m との角 35°
    o = [f'<svg class=fig width="{W}mm" height="{H + 2}mm" viewBox="0 0 {W} {H + 2}">']
    for y, lab in ((yl, "ℓ"), (ym, "m")):
        o.append(f'<line x1="2" y1="{y}" x2="{W - 2}" y2="{y}" stroke="#111" stroke-width=".4"/>')
        o.append(f'<text x="{W - 1}" y="{y - 1}" font-size="3.6" font-family="KaTeX_Math" font-style="italic" text-anchor="end">{lab}</text>')
        o.append(f'<polyline points="{W / 2 - 1},{y - 1} {W / 2 + 1},{y} {W / 2 - 1},{y + 1}" fill="none" stroke="#111" stroke-width=".3"/>')
    o.append(f'<polyline points="{P[0]},{P[1]} {V[0]:.2f},{V[1]:.2f} {Q[0]},{Q[1]}" fill="none" stroke="#111" stroke-width=".4"/>')

    def arc(c, t_from, t_to, rr):
        x1, y1 = c[0] + rr * math.cos(t_from), c[1] + rr * math.sin(t_from)
        x2, y2 = c[0] + rr * math.cos(t_to), c[1] + rr * math.sin(t_to)
        return f'<path d="M{x1:.2f},{y1:.2f} A{rr},{rr} 0 0 1 {x2:.2f},{y2:.2f}" fill="none" stroke="#111" stroke-width=".25"/>'
    o.append(arc(P, 0, t1, 4))
    o.append(f'<text x="{P[0] + 7}" y="{P[1] + 3.8}" font-size="3">{a}°</text>')
    o.append(arc(Q, -t2, 0, 4))
    o.append(f'<text x="{Q[0] + 6.5}" y="{Q[1] - 1.6}" font-size="3">{bb}°</text>')
    ta = math.atan2(P[1] - V[1], P[0] - V[0])
    tb = math.atan2(Q[1] - V[1], Q[0] - V[0])
    o.append(arc(V, tb, ta + 2 * math.pi if ta < tb else ta, 3.5))
    o.append(f'<text x="{V[0] - 6.5:.2f}" y="{V[1] + 1.2:.2f}" font-size="3.6" font-family="KaTeX_Math" font-style="italic">x</text>')
    o.append("</svg>")
    # 確かめ：V の角＝a＋b
    ang = math.degrees(abs((ta - tb + math.pi) % (2 * math.pi) - math.pi))
    assert abs(ang - (a + bb)) < 1e-6, ang
    return "".join(o)


ZUKEI = [
    (f"右の図で，ℓ ∥ m のとき，{ANG('x').replace('angle', 'angle')}の大きさを求めなさい。".replace(ANG('x'), "∠" + X_),
     ["折れ曲がった点を通り ℓ に平行な線をひく（錯角が2つ）", "x＝40°＋35°"], "75°", "par"),
    ("正八角形の1つの内角の大きさを求めなさい。", ["内角の和 180°×(8－2)＝1080°", "1080°÷8"], "135°", None),
    (f"{S('AB')}＝{S('AC')} の二等辺三角形 {S('ABC')} で，{T(r'\angle\mathrm{A}=40^\circ')} のとき，{ANG('B')} の大きさ。",
     ["底角は等しい", "(180°－40°)÷2"], "70°", None),
    ("1つの外角が 40° の正多角形は，正何角形ですか。", ["外角の和はいつも 360°", "360°÷40°＝9"], "正九角形", None),
    ("半径 6cm，中心角 120° のおうぎ形の弧の長さと面積を求めなさい。",
     [T(r"2\pi\times6\times\dfrac{120}{360}=4\pi"), T(r"\pi\times6^2\times\dfrac{120}{360}=12\pi")], f"弧 {T('4\\pi')}cm，面積 {T('12\\pi')}cm²", None),
    ("底面の半径が 3cm，高さが 4cm の円すいの体積を求めなさい。", [T(r"\dfrac{1}{3}\times\pi\times3^2\times4")], f"{T('12\\pi')}cm³", None),
    ("半径 3cm の球の表面積と体積を求めなさい。", [T(r"4\pi\times3^2=36\pi"), T(r"\dfrac{4}{3}\pi\times3^3=36\pi")],
     f"表面積 {T('36\\pi')}cm²，体積 {T('36\\pi')}cm³", None),
    ("相似比が 2：5 の2つの三角形があります。小さい方の面積が 8cm² のとき，大きい方の面積を求めなさい。",
     ["面積比は 4：25", T("4:25=8:x") + "　" + T("x=50")], "50cm²", None),
]


# ---------- その4 円周角 ----------
def en_qs():
    q = []
    f = central(230, 326, 100).mark("O", "A", "B", "96°", val=96).mark("P", "A", "B", "x", r=5, val=48)
    q.append((f, "", "48°", ["96°÷2"]))
    f = central(190, 294, 40).mark("P", "A", "B", "52°", r=5, val=52).mark("O", "A", "B", "x", val=104)
    q.append((f, "", "104°", ["52°×2"]))
    f = CF({"O": O, "A": 205, "B": 335, "C": 90}).seg("OA", "OB", "AB", "CA", "CB")
    f.mark("A", "O", "B", "25°", r=7, val=25).mark("C", "A", "B", "x", r=5, val=65)
    q.append((f, "O は円の中心", "65°", [f"{ANG('AOB')}＝180°－25°×2＝130°", "130°÷2"]))
    f = CF({"O": O, "A": 180, "B": 0, "C": 48, "D": 250}).seg("AB", "AC", "BC", "AD", "DC")
    f.mark("A", "B", "C", "24°", r=8, val=24).mark("D", "A", "C", "x", r=5, val=66)
    q.append((f, f"{S('AB')} は直径", "66°", [f"{ANG('ACB')}＝90° → {ANG('ABC')}＝66°", f"弧 AC → x＝{ANG('ABC')}"]))
    f = CF({"A": 150, "B": 220, "C": 320, "D": 80}).seg("AC", "BD", "AB", "CD").inter("E", "A", "C", "B", "D")
    f.mark("D", "B", "C", "50°", r=6, val=50).mark("C", "A", "D", "35°", r=6, val=35).mark("E", "A", "B", "x", r=3.5, d=6.5, val=95)
    q.append((f, f"{S('E')} は {S('AC')} と {S('BD')} の交点", "95°",
              [f"{ANG('BAC')}＝{ANG('BDC')}＝50°，{ANG('ABD')}＝{ANG('ACD')}＝35°", "x＝180°－50°－35°"]))
    pts = {chr(65 + k): 90 - 30 * k for k in range(12)}
    f = CF(pts).seg("AE", "AH", "EH")
    f.mark("A", "E", "H", "x", r=6, val=45)
    q.append((f, "円周を12等分した点", "45°", ["弧1つ分の円周角は 360°÷12÷2＝15°", "弧 EH は3つ分 → 15°×3"]))
    return q


def check():
    for t, _, ans, e, v in KEISAN:
        assert sp.simplify(sp.expand(e) - sp.expand(v)) == 0, t
    xx, yy = sp.symbols("x y")
    assert sp.solve(3 * xx - 4 - (5 * xx + 6), xx) == [-5]
    assert sp.solve([2 * xx + yy - 7, xx - 3 * yy - 7], [xx, yy]) == {xx: 4, yy: -1}
    assert set(sp.solve(xx**2 + 3 * xx - 1, xx)) == {(-3 + r(13)) / 2, (-3 - r(13)) / 2}
    assert set(sp.solve((xx - 2)**2 - 7, xx)) == {2 + r(7), 2 - r(7)}
    assert 3 * -4 == -12 and 12 / 4 == 3
    assert DICE5 == F(1, 9) and RED2 == F(3, 10)
    assert (q1, q2, q3) == (F(9, 2), 6, F(17, 2)) and q3 - q1 == 4 and max(DATA) - min(DATA) == 7
    assert 180 * 6 / 8 == 135 and (180 - 40) / 2 == 70 and 360 / 40 == 9
    assert F(2 * 6 * 120, 360) == 4 and F(36 * 120, 360) == 12 and F(9 * 4, 3) == 12
    assert 4 * 9 == 36 and F(4 * 27, 3) == 36 and F(8 * 25, 4) == 50
    fig_parallel()
    en_qs()
    print("確認OK")


# ---------- ページ ----------
CSS = """
@page { size: A4; margin: 0; }
* { box-sizing: border-box; margin: 0; padding: 0; }
body { font-family: 'Noto Sans CJK JP', sans-serif; color: #111; font-size: 10.2pt; }
.page { width: 210mm; height: 297mm; padding: 10mm 13mm 9mm; page-break-after: always; display: flex; flex-direction: column; overflow: hidden; }
.page:last-child { page-break-after: auto; }
.katex { font-size: 1.08em; }
.a, .a .katex { color: #c8102e; }
.hide .a { visibility: hidden; }
.head { display: flex; align-items: baseline; white-space: nowrap; border-bottom: 1.2pt solid #111; padding-bottom: 1.5mm; flex: none; }
.head b { font-size: 14pt; }
.head .sub { margin-left: 3mm; font-size: 10.5pt; }
.head .kai { color: #c8102e; font-weight: 700; margin-left: 2mm; }
.head .nm { margin-left: auto; font-size: 9.5pt; }
.head .u { display: inline-block; border-bottom: .7pt solid #111; width: 34mm; }
.lead { flex: none; margin-top: 2mm; font-size: 9.5pt; color: #333; }
.big { flex: none; font-weight: 700; margin-top: 2.5mm; }
.grid { flex: 1; min-height: 0; display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); column-gap: 6mm; margin-top: 1.5mm; }
.cell { display: flex; flex-direction: column; min-height: 0; border-top: .4pt solid #ccc; padding-top: 1mm; }
.cell .tx { display: flex; line-height: 1.6; }
.no { flex: none; width: 7.5mm; font-size: 9pt; padding-top: .4mm; }
.wk { flex: 1 0 auto; padding-left: 7.5mm; }
.st { display: block; font-size: 9pt; line-height: 1.5; }
.ln { border-bottom: .9pt solid #111; margin-left: auto; height: 7mm; flex: none; display: flex; align-items: flex-end; justify-content: center; padding-bottom: .5mm; white-space: nowrap; }
.row { display: flex; justify-content: space-between; align-items: flex-start; gap: 2mm; }
.row .wk { flex: 1 1 0; min-width: 0; }
.fg { display: flex; justify-content: center; flex: none; }
.fig { flex: none; }
.fig text { fill: #111; }
.c3 { grid-template-columns: repeat(3, minmax(0, 1fr)); column-gap: 5mm; }
"""


def head(no, title, ans, kind="入試対策 小問集合①"):
    kai = "<span class=kai>【解答】</span>" if ans else ""
    return (f"<div class=head><b>中3数学 {kind} その{no}</b><span class=sub>{title}</span>{kai}"
            f"<span class=nm>名前 <span class=u></span></span></div>")


def cell(no, text, wk, ans_line, fig=""):
    body = f"<div class=row><div class=wk>{wk}</div>{fig}</div>" if fig else f"<div class=wk>{wk}</div>"
    return f"<div class=cell><div class=tx><span class=no>({no})</span><div>{text}</div></div>{body}{ans_line}</div>"


def page1(ans):
    c = "".join(cell(i + 1, T(q), st(*[T(w) if not w.startswith("かけて") else w for w in mid]), ln(T(r_), 36))
                for i, (q, mid, r_, _, _) in enumerate(KEISAN))
    return (f"<div class='page{'' if ans else ' hide'}'>{head(1, '計算', ans)}"
            f"<div class=lead>(1)〜(10) は計算しなさい。(11)(12) は因数分解しなさい。入試の大問1でまず確実にとる問題です。</div>"
            f"<div class=grid style='grid-template-rows:repeat(6,1fr)'>{c}</div></div>")


def page2(ans):
    c = "".join(cell(i + 1, q, st(*mid), ln(r_, 44)) for i, (q, mid, r_) in enumerate(HOUTEI))
    return (f"<div class='page{'' if ans else ' hide'}'>{head(2, '方程式・関数・確率・データ', ans)}"
            f"<div class=grid style='grid-template-rows:repeat(5,1fr)'>{c}</div></div>")


def page3(ans):
    c = ""
    for i, (q, mid, r_, fig) in enumerate(ZUKEI):
        c += cell(i + 1, q, st(*mid), ln(r_, 50 if len(r_) > 12 else 34), fig_parallel() if fig else "")
    return (f"<div class='page{'' if ans else ' hide'}'>{head(3, '図形', ans)}"
            f"<div class=grid style='grid-template-rows:repeat(4,1fr)'>{c}</div></div>")


def page4(ans):
    c = ""
    for i, (f, cond, r_, why) in enumerate(en_qs()):
        c += (f"<div class=cell><div class=tx><span class=no>({i + 1})</span><div>{cond}</div></div>"
              f"<div class=fg>{f.svg()}</div><div class=wk style='padding-left:0'>{st(*why)}</div>{ln(r_, 26, X_ + '＝')}</div>")
    return (f"<div class='page{'' if ans else ' hide'}'>{head(4, '円周角の定理 練習', ans, kind='入試対策 小問集合①')}"
            f"<div class=big>次の図で，{X_} の値を求めなさい。</div>"
            f"<div class='grid c3' style='grid-template-rows:1fr 1fr'>{c}</div></div>")


if __name__ == "__main__":
    check()
    pages = lambda ans: page1(ans) + page2(ans) + page3(ans) + page4(ans)
    write_pdfs([(doc(CSS, pages(False)), f"{FILE}.pdf"), (doc(CSS, pages(True)), f"{FILE}_ans.pdf")])
