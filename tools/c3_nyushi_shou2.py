"""中3 入試対策 小問集合②（2ページ）＋円周角の定理 練習（2ページ）＝4ページ＋こたえ（赤で書き込み）

  cd tools && python3 c3_nyushi_shou2.py

- ①（c3_nyushi_shou1.py）と同じ形・同じ並びで、問題を変えたもの。部品とページの形は①から借りる。
  その1＝計算12問／その2＝方程式・関数・確率・図形10問（HOUTEI・ZUKEI から MIX でえらぶ）／
  その3・その4＝円周角の定理 練習 各6問（12/7 先生の希望で「入試対策2ページ＋円周角2ページ」に）
- 出力：pdf/c3_nyushi_shou2.pdf と c3_nyushi_shou2_ans.pdf
"""
import math
from fractions import Fraction as F
from itertools import combinations, product

import sympy as sp

import c3_nyushi_shou1 as base
from c3_en_shuukaku import CF, O, central
from c3_nyushi_shou1 import ANG, CSS, S, T, X_, quartiles
from texlib import doc, write_pdfs

FILE = "c3_nyushi_shou2"
ORIG_KEISAN = list(base.KEISAN)
ORIG_HOUTEI = list(base.HOUTEI)
_HEAD = base.head
x, a, b, y = sp.symbols("x a b y")
r = sp.sqrt

KEISAN = [
    ("-6+4\\times(-3)", ["-6-12"], "-18", sp.Integer(-6) + 4 * (-3), -18),
    ("(-2)^3\\div 4", ["-8\\div 4"], "-2", sp.Integer(-2)**3 / 4, -2),
    ("\\dfrac{5}{6}-\\dfrac{3}{4}\\div\\dfrac{9}{8}", ["\\dfrac{5}{6}-\\dfrac{3}{4}\\times\\dfrac{8}{9}=\\dfrac{5}{6}-\\dfrac{2}{3}"],
     "\\dfrac{1}{6}", sp.Rational(5, 6) - sp.Rational(3, 4) / sp.Rational(9, 8), sp.Rational(1, 6)),
    ("4(x-2y)-3(2x-y)", ["4x-8y-6x+3y"], "-2x-5y", 4 * (x - 2 * y) - 3 * (2 * x - y), -2 * x - 5 * y),
    ("18x^2y\\div(-6xy)\\times 2x", ["-3x\\times 2x"], "-6x^2", 18 * x**2 * y / (-6 * x * y) * 2 * x, -6 * x**2),
    ("(x-4)(x+6)", [], "x^2+2x-24", (x - 4) * (x + 6), x**2 + 2 * x - 24),
    ("(x+5)^2-(x+3)(x-3)", ["x^2+10x+25-(x^2-9)"], "10x+34", (x + 5)**2 - (x + 3) * (x - 3), 10 * x + 34),
    ("\\sqrt{50}-\\sqrt{32}+\\sqrt{2}", ["5\\sqrt{2}-4\\sqrt{2}+\\sqrt{2}"], "2\\sqrt{2}", r(50) - r(32) + r(2), 2 * r(2)),
    ("(\\sqrt{5}+2)^2", ["5+4\\sqrt{5}+4"], "9+4\\sqrt{5}", (r(5) + 2)**2, 9 + 4 * r(5)),
    ("\\sqrt{27}-\\dfrac{12}{\\sqrt{3}}", ["3\\sqrt{3}-\\dfrac{12\\sqrt{3}}{3}=3\\sqrt{3}-4\\sqrt{3}"], "-\\sqrt{3}",
     r(27) - 12 / r(3), -r(3)),
    ("x^2+2x-35", ["かけて−35，たして2"], "(x+7)(x-5)", x**2 + 2 * x - 35, (x + 7) * (x - 5)),
    ("3x^2-12x+12", ["3(x^2-4x+4)"], "3(x-2)^2", 3 * x**2 - 12 * x + 12, 3 * (x - 2)**2),
]

DATA = [12, 15, 9, 20, 15, 18, 11, 16]
q1, q2, q3 = quartiles(DATA)
ODD = F(sum(1 for i, j in product(range(1, 7), repeat=2) if (i * j) % 2), 36)
PICK_A = F(sum(1 for p in combinations("ABCD", 2) if "A" in p), len(list(combinations("ABCD", 2))))

HOUTEI = [
    ("一次方程式　" + T("0.3x-1.2=0.5x+0.4") + "　を解きなさい。", ["両辺を10倍：" + T("3x-12=5x+4"), T("-2x=16")], T("x=-8")),
    ("連立方程式　" + T(r"\begin{cases}3x+2y=4\\x-y=8\end{cases}") + "　を解きなさい。",
     ["下の式から " + T("x=y+8") + "，上の式に代入", T("3(y+8)+2y=4") + "　" + T("5y=-20") + "　" + T("y=-4")], T("x=4,\\ y=-4")),
    ("二次方程式　" + T("2x^2-5x+1=0") + "　を解きなさい。", [T(r"x=\dfrac{5\pm\sqrt{(-5)^2-4\times2\times1}}{2\times2}=\dfrac{5\pm\sqrt{17}}{4}")],
     T(r"x=\dfrac{5\pm\sqrt{17}}{4}")),
    ("二次方程式　" + T("x^2=4x+21") + "　を解きなさい。", [T("x^2-4x-21=0"), T("(x-7)(x+3)=0")], T("x=7,\\ -3")),
    (f"{T('y')} は {X_} に比例し，{T('x=-4')} のとき {T('y=10')} です。{T('y')} を {X_} の式で表しなさい。",
     [T("y=ax") + " に代入　" + T("10=a\\times(-4)") + "　" + T(r"a=-\dfrac{5}{2}")], T(r"y=-\dfrac{5}{2}x")),
    (f"関数 {T(r'y=\dfrac{1}{2}x^2')} で，{X_} の値が 2 から 6 まで増加するときの変化の割合を求めなさい。",
     [T("x=2") + " のとき " + T("y=2") + "，" + T("x=6") + " のとき " + T("y=18"), T(r"\dfrac{18-2}{6-2}=\dfrac{16}{4}")], T("4")),
    (f"2点 {T('(1,\\ 3)')}，{T('(3,\\ -1)')} を通る直線の式を求めなさい。",
     [T(r"a=\dfrac{-1-3}{3-1}=-2"), T("y=-2x+b") + " に (1, 3) を代入　" + T("3=-2+b") + "　" + T("b=5")], T("y=-2x+5")),
    ("2つのさいころを同時に投げるとき，出る目の数の積が奇数になる確率を求めなさい。",
     ["積が奇数 → 2つとも奇数（1，3，5）", "3×3＝9通り（全部で36通り）", T(r"\dfrac{9}{36}")], T(r"\dfrac{1}{4}")),
    ("A，B，C，D の4人の中から，くじびきで2人の係を選びます。A が選ばれる確率を求めなさい。",
     ["選び方：AB，AC，AD，BC，BD，CD の6通り", "A が入るのは AB，AC，AD の3通り"], T(r"\dfrac{1}{2}")),
    ("次のデータは，8人の握力の記録です。中央値と四分位範囲を求めなさい。<br>"
     + "　".join(str(v) for v in DATA) + "（kg）",
     ["小さい順：" + "，".join(str(v) for v in sorted(DATA)), "中央値は4番目と5番目の平均 (15＋15)÷2＝15",
      "第1四分位数 (11＋12)÷2＝11.5，第3四分位数 (16＋18)÷2＝17", "四分位範囲 17－11.5＝5.5"], "中央値 15kg，四分位範囲 5.5kg"),
]


def fig_parallel(a=55, bb=30):
    """ℓ∥m，折れ線の角 x＝a＋b"""
    W, H = 52, 30
    yl, ym = 6, 26
    t1, t2 = math.radians(a), math.radians(bb)
    V = (40.0, 15.0)
    P = (V[0] - (V[1] - yl) / math.tan(t1), yl)
    Q = (V[0] - (ym - V[1]) / math.tan(t2), ym)
    o = [f'<svg class=fig width="{W}mm" height="{H + 2}mm" viewBox="0 0 {W} {H + 2}">']
    for yy, lab in ((yl, "ℓ"), (ym, "m")):
        o.append(f'<line x1="2" y1="{yy}" x2="{W - 2}" y2="{yy}" stroke="#111" stroke-width=".4"/>')
        o.append(f'<text x="{W - 1}" y="{yy - 1}" font-size="3.6" font-family="KaTeX_Math" font-style="italic" text-anchor="end">{lab}</text>')
        o.append(f'<polyline points="{12},{yy - 1} {14},{yy} {12},{yy + 1}" fill="none" stroke="#111" stroke-width=".3"/>')
    o.append(f'<polyline points="{P[0]:.2f},{P[1]} {V[0]:.2f},{V[1]:.2f} {Q[0]:.2f},{Q[1]}" fill="none" stroke="#111" stroke-width=".4"/>')

    def arc(c, t_from, t_to, rr):
        x1, y1 = c[0] + rr * math.cos(t_from), c[1] + rr * math.sin(t_from)
        x2, y2 = c[0] + rr * math.cos(t_to), c[1] + rr * math.sin(t_to)
        return f'<path d="M{x1:.2f},{y1:.2f} A{rr},{rr} 0 0 1 {x2:.2f},{y2:.2f}" fill="none" stroke="#111" stroke-width=".25"/>'
    o.append(arc(P, 0, t1, 4))
    o.append(f'<text x="{P[0] + 5.5:.2f}" y="{P[1] + 4.2:.2f}" font-size="3">{a}°</text>')
    o.append(arc(Q, -t2, 0, 4))
    o.append(f'<text x="{Q[0] + 6.5:.2f}" y="{Q[1] - 1.4:.2f}" font-size="3">{bb}°</text>')
    ta = math.atan2(P[1] - V[1], P[0] - V[0])
    tb = math.atan2(Q[1] - V[1], Q[0] - V[0])
    o.append(arc(V, tb, ta + 2 * math.pi if ta < tb else ta, 3.5))
    o.append(f'<text x="{V[0] - 6.5:.2f}" y="{V[1] + 1.2:.2f}" font-size="3.6" font-family="KaTeX_Math" font-style="italic">x</text>')
    o.append("</svg>")
    ang = math.degrees(abs((ta - tb + math.pi) % (2 * math.pi) - math.pi))
    assert abs(ang - (a + bb)) < 1e-6, ang
    return "".join(o)


ZUKEI = [
    ("右の図で，ℓ ∥ m のとき，∠" + X_ + " の大きさを求めなさい。",
     ["折れ曲がった点を通り ℓ に平行な線をひく（錯角が2つ）", "x＝55°＋30°"], "85°", "par"),
    ("内角の和が 1440° になる多角形は何角形ですか。", [T(r"180\times(n-2)=1440"), T("n-2=8") + "　" + T("n=10")], "十角形", None),
    ("1つの内角が 150° の正多角形は，正何角形ですか。", ["1つの外角は 180°－150°＝30°", "360°÷30°＝12"], "正十二角形", None),
    (f"{S('AB')}＝{S('AC')} の二等辺三角形 {S('ABC')} で，{T(r'\angle\mathrm{B}=65^\circ')} のとき，{ANG('A')} の大きさ。",
     [T(r"\angle\mathrm{C}=\angle\mathrm{B}=65^\circ"), "180°－65°×2"], "50°", None),
    ("半径 4cm，中心角 135° のおうぎ形の弧の長さと面積を求めなさい。",
     [T(r"2\pi\times4\times\dfrac{135}{360}=3\pi"), T(r"\pi\times4^2\times\dfrac{135}{360}=6\pi")], f"弧 {T('3\\pi')}cm，面積 {T('6\\pi')}cm²", None),
    ("底面の半径が 3cm，高さが 5cm の円柱の体積と表面積を求めなさい。",
     [T(r"\pi\times3^2\times5=45\pi"), "表面積：底面2つ " + T(r"9\pi\times2=18\pi") + "，側面 " + T(r"6\pi\times5=30\pi")],
     f"体積 {T('45\\pi')}cm³，表面積 {T('48\\pi')}cm²", None),
    (f"{T(r'\triangle\mathrm{ABC}')} の辺 {S('AB')}，{S('AC')} 上に，{S('DE')} ∥ {S('BC')} となる点 {S('D')}，{S('E')} をとります。"
     f"{T(r'\mathrm{AD}=6')}cm，{T(r'\mathrm{DB}=4')}cm，{T(r'\mathrm{AE}=9')}cm のとき，{S('EC')} の長さを求めなさい。",
     [T(r"\mathrm{AD}:\mathrm{DB}=\mathrm{AE}:\mathrm{EC}"), T("6:4=9:x") + "　" + T("6x=36")], "6cm", None),
    (f"{T(r'\triangle\mathrm{ABC}')} の辺 {S('AB')}，{S('AC')} の中点をそれぞれ {S('M')}，{S('N')} とします。"
     f"{T(r'\mathrm{BC}=14')}cm のとき，{S('MN')} の長さを求めなさい。", ["中点連結定理 " + T(r"\mathrm{MN}=\dfrac{1}{2}\mathrm{BC}")], "7cm", None),
]


def en_qs():
    q = []
    f = central(225, 315, 95).mark("O", "A", "B", "90°", val=90).mark("P", "A", "B", "x", r=5, val=45)
    q.append((f, "", "45°", ["90°÷2"]))
    f = CF({"A": 200, "B": 340, "P": 60, "Q": 120}).seg("PA", "PB", "QA", "QB")
    f.mark("P", "A", "B", "70°", r=5, val=70).mark("Q", "A", "B", "x", r=5, val=70)
    q.append((f, "", "70°", ["同じ弧 AB に対する円周角は等しい"]))
    f = CF({"O": O, "A": 180, "B": 0, "C": 70}).seg("AB", "AC", "BC")
    f.mark("B", "A", "C", "55°", r=7, val=55).mark("A", "B", "C", "x", r=7, val=35)
    q.append((f, f"{S('AB')} は直径", "35°", [f"{ANG('ACB')}＝90°（直径）", "x＝180°－90°－55°"]))
    f = CF({"O": O, "A": 200, "B": 340, "C": 90}).seg("OA", "OB", "AB", "CA", "CB")
    f.mark("A", "O", "B", "20°", r=8, val=20).mark("C", "A", "B", "x", r=5, val=70)
    f.lab["O"] = (0, -3.2)
    q.append((f, "O は円の中心", "70°", [f"OA＝OB → {ANG('AOB')}＝180°－20°×2＝140°", "x＝140°÷2"]))
    f = CF({"A": 150, "B": 210, "C": 310, "D": 70}).seg("AC", "BD", "AB", "CD").inter("E", "A", "C", "B", "D")
    f.mark("D", "B", "C", "50°", r=6, val=50).mark("C", "A", "D", "40°", r=6, val=40).mark("E", "A", "B", "x", r=3.5, d=6.5, val=90)
    f.lab["E"] = (0, -3.4)
    q.append((f, f"{S('E')} は {S('AC')} と {S('BD')} の交点", "90°",
              [f"弧 BC → {ANG('BAC')}＝{ANG('BDC')}＝50°", f"弧 AD → {ANG('ABD')}＝{ANG('ACD')}＝40°", "x＝180°－50°－40°"]))
    pts = {chr(65 + k): 90 - 45 * k for k in range(8)}
    f = CF(pts).seg("AD", "AF", "DF")
    f.mark("A", "D", "F", "x", r=7, val=45)
    q.append((f, "円周を8等分した点", "45°", ["弧1つ分の中心角は 360°÷8＝45°", "弧 DF は2つ分 → 中心角 90°", "x＝90°÷2"]))
    return q


def en_qs2():
    q = []
    f = central(215, 325, 90).mark("P", "A", "B", "55°", r=5, val=55).mark("O", "A", "B", "x", val=110)
    q.append((f, "O は円の中心", "110°", ["中心角は円周角の2倍", "x＝55°×2"]))
    f = central(220, 320, 270).mark("O", "A", "B", "100°", r=4, d=6.5, val=100).mark("P", "A", "B", "x", r=3, d=5, val=130)
    f.lab["P"] = (0, 3.6)
    q.append((f, "O は円の中心", "130°", [f"{S('P')} をふくまない弧 AB の中心角は 360°－100°＝260°", "x＝260°÷2"]))
    f = CF({"O": O, "A": 180, "B": 0, "C": 68, "D": 240}).seg("AB", "AC", "BC", "AD", "DC")
    f.mark("A", "C", "B", "34°", r=7, val=34).mark("D", "A", "C", "x", r=5, val=56)
    f.lab["O"] = (3.2, -2.4)
    q.append((f, f"{S('AB')} は直径", "56°", [f"{ANG('ACB')}＝90° → {ANG('ABC')}＝180°－90°－34°＝56°",
                                             f"弧 AC → x＝{ANG('ABC')}"]))
    f = CF({"A": 160, "B": 90, "C": 20}).seg("AB", "BC", "CA")
    f.mark("B", "A", "C", "110°", r=4, val=110).mark("A", "B", "C", "x", r=6, val=35)
    q.append((f, "弧 AB＝弧 BC", "35°", ["等しい弧の円周角は等しい → " + T(r"\angle\mathrm{BAC}=\angle\mathrm{BCA}"),
                                       "x＝(180°－110°)÷2"]))
    f = CF({"A": 150, "B": 250, "C": 350, "D": 80}).seg("AC", "BD", "AB", "CD").inter("E", "A", "C", "B", "D")
    f.mark("B", "A", "D", "35°", r=7, val=35).mark("E", "B", "C", "85°", r=3.5, d=7, val=85)
    f.mark("D", "B", "C", "x", r=6, val=50)
    q.append((f, f"{S('E')} は {S('AC')} と {S('BD')} の交点", "50°",
              [f"弧 AD → {ANG('ACD')}＝{ANG('ABD')}＝35°", f"△ECD の外角 {ANG('BEC')}＝{ANG('ECD')}＋{ANG('EDC')}", "x＝85°－35°"]))
    f = CF({"O": O, "A": 90, "B": 220, "C": 340}).seg("OA", "OB", "OC", "AB", "AC")
    f.mark("A", "O", "B", "25°", r=8, val=25).mark("A", "O", "C", "35°", r=8, val=35).mark("O", "B", "C", "x", r=4, val=120)
    f.lab["O"] = (-3.2, -0.8)
    q.append((f, "O は円の中心", "120°", [f"{ANG('BAC')}＝25°＋35°＝60°", "x は弧 BC の中心角 → 60°×2"]))
    return q


def check():
    for t, _, _, e, v in KEISAN:
        assert sp.simplify(sp.expand(e) - sp.expand(v)) == 0, t
    xx, yy = sp.symbols("x y")
    assert sp.solve(sp.Rational(3, 10) * xx - sp.Rational(12, 10) - (sp.Rational(1, 2) * xx + sp.Rational(2, 5)), xx) == [-8]
    assert sp.solve([3 * xx + 2 * yy - 4, xx - yy - 8], [xx, yy]) == {xx: 4, yy: -4}
    assert set(sp.solve(2 * xx**2 - 5 * xx + 1, xx)) == {(5 + r(17)) / 4, (5 - r(17)) / 4}
    assert set(sp.solve(xx**2 - 4 * xx - 21, xx)) == {7, -3}
    assert F(10, -4) == F(-5, 2)
    assert F(F(1, 2) * 36 - F(1, 2) * 4, 4) == 4
    assert F(-1 - 3, 3 - 1) == -2 and 3 - (-2) * 1 == 5
    assert ODD == F(1, 4) and PICK_A == F(1, 2)
    assert (q1, q2, q3) == (F(23, 2), 15, 17) and q3 - q1 == F(11, 2)
    assert 1440 / 180 + 2 == 10 and 360 / (180 - 150) == 12 and 180 - 65 * 2 == 50
    assert F(2 * 4 * 135, 360) == 3 and F(16 * 135, 360) == 6 and 9 * 5 == 45 and 18 + 30 == 48
    assert F(9 * 4, 6) == 6 and 14 / 2 == 7
    fig_parallel()
    en_qs()
    en_qs2()
    # ①と同じ問題がないか
    assert not {k[0] for k in KEISAN} & {k[0] for k in ORIG_KEISAN}
    assert not {k[0] for k in HOUTEI} & {k[0] for k in ORIG_HOUTEI}
    print("確認OK")


def head(no, title, ans, kind="入試対策 小問集合②"):
    return _HEAD(no, title, ans, kind)


# その2：方程式・関数・確率・図形（HOUTEI・ZUKEI から えらぶ）
MIX = [h + (None,) for h in (HOUTEI[0], HOUTEI[1], HOUTEI[2], HOUTEI[3], HOUTEI[6], HOUTEI[7])] + \
      [ZUKEI[0], ZUKEI[1], ZUKEI[4], ZUKEI[6]]


def page2(ans):
    c = ""
    for i, (q, mid, r_, fig) in enumerate(MIX):
        c += base.cell(i + 1, q, base.st(*mid), base.ln(r_, 50 if len(r_) > 40 else 36), fig_parallel() if fig else "")
    return (f"<div class='page{'' if ans else ' hide'}'>{head(2, '方程式・関数・確率・図形', ans)}"
            f"<div class=grid style='grid-template-rows:repeat(5,1fr)'>{c}</div></div>")


def en_page(no, sub, qs, ans):
    c = ""
    for i, (f, cond, r_, why) in enumerate(qs):
        c += (f"<div class=cell><div class=tx><span class=no>({i + 1})</span><div>{cond}</div></div>"
              f"<div class=fg>{f.svg()}</div><div class=wk style='padding-left:0'>{base.st(*why)}</div>{base.ln(r_, 26, X_ + '＝')}</div>")
    return (f"<div class='page{'' if ans else ' hide'}'>{head(no, '円周角の定理 練習' + sub, ans)}"
            f"<div class=big>次の図で，{X_} の値を求めなさい。</div>"
            f"<div class='grid c3' style='grid-template-rows:1fr 1fr'>{c}</div></div>")


base.fig_parallel = fig_parallel
base.KEISAN = KEISAN

if __name__ == "__main__":
    check()
    pages = lambda ans: (base.page1(ans).replace("入試対策 小問集合①", "入試対策 小問集合②") + page2(ans)
                         + en_page(3, "（1）", en_qs(), ans) + en_page(4, "（2）", en_qs2(), ans))
    write_pdfs([(doc(CSS, pages(False)), f"{FILE}.pdf"), (doc(CSS, pages(True)), f"{FILE}_ans.pdf")])
