"""中3前半 R・A 用 木 12/24：入試対策 大問1（小問集合）② 4ページ＋こたえ（赤で書き込み）

  cd tools && python3 c3_nyushi_d1_a2.py

- 12/24 先生の依頼「R と A 用に大問1だけのプリント」。c3_nyushi_d1_a1（A さんの12/17）と同じ形で問題を入れかえた。
  その1＝計算（数・文字式）8問／その2＝計算（平方根・展開・因数分解）8問／
  その3＝小問（方程式・関数）8問／その4＝小問（確率・データ・平方根・図形）8問
- 紙面は c3_nyushi_mix1 の grid_page。小問集合①〜③・大問1＋関数・大問1＋平面図形・大問1①と同じ計算は出さない。
- 答えは SymPy・Fraction で確かめる（check）。
- 出力：pdf/c3_nyushi_d1_a2.pdf と c3_nyushi_d1_a2_ans.pdf
"""
from fractions import Fraction as F
from itertools import combinations, product
from math import pi

import sympy as sp

import c3_nyushi_mix1 as M
from texlib import doc, tex as T, write_pdfs

FILE = "c3_nyushi_d1_a2"
x, y, a, b = sp.symbols("x y a b")
r = sp.sqrt

# (問題 tex, 途中式 tex[], 答え tex, 問題の式, 答えの式)
P1 = [
    ("-5+3\\times(-4)", ["-5-12"], "-17", sp.Integer(-5) + 3 * (-4), -17),
    ("(-2)^3-3^2", ["-8-9"], "-17", sp.Integer(-2)**3 - 3**2, -17),
    ("\\left(\\dfrac{2}{3}-\\dfrac{1}{4}\\right)\\times24", ["\\dfrac{2}{3}\\times24-\\dfrac{1}{4}\\times24=16-6"], "10",
     (sp.Rational(2, 3) - sp.Rational(1, 4)) * 24, 10),
    ("-12\\div\\dfrac{4}{3}", ["-12\\times\\dfrac{3}{4}"], "-9", -12 / sp.Rational(4, 3), -9),
    ("4(2x-y)-3(x-3y)", ["8x-4y-3x+9y"], "5x+5y", 4 * (2 * x - y) - 3 * (x - 3 * y), 5 * x + 5 * y),
    ("\\dfrac{x+3}{2}-\\dfrac{2x-1}{5}", ["\\dfrac{5(x+3)-2(2x-1)}{10}=\\dfrac{5x+15-4x+2}{10}"], "\\dfrac{x+17}{10}",
     (x + 3) / 2 - (2 * x - 1) / 5, (x + 17) / 10),
    ("6xy^2\\div3y\\times(-2x)", ["2xy\\times(-2x)"], "-4x^2y", 6 * x * y**2 / (3 * y) * (-2 * x), -4 * x**2 * y),
]
VAL = ("a=3,\\ b=-2", "a^2+2ab", ["3^2+2\\times3\\times(-2)=9-12"], "-3")

P2 = [
    ("\\sqrt{27}+\\sqrt{12}-\\sqrt{3}", ["3\\sqrt{3}+2\\sqrt{3}-\\sqrt{3}"], "4\\sqrt{3}", r(27) + r(12) - r(3), 4 * r(3)),
    ("\\sqrt{6}\\times\\sqrt{10}", ["\\sqrt{60}"], "2\\sqrt{15}", r(6) * r(10), 2 * r(15)),
    ("\\dfrac{12}{\\sqrt{3}}-\\sqrt{12}", ["\\dfrac{12\\sqrt{3}}{3}-2\\sqrt{3}=4\\sqrt{3}-2\\sqrt{3}"], "2\\sqrt{3}", 12 / r(3) - r(12), 2 * r(3)),
    ("(\\sqrt{3}+2)(\\sqrt{3}-2)", ["(\\sqrt{3})^2-2^2=3-4"], "-1", (r(3) + 2) * (r(3) - 2), -1),
    ("(x-5)(x+8)", ["x^2+(-5+8)x+(-5)\\times8"], "x^2+3x-40", (x - 5) * (x + 8), x**2 + 3 * x - 40),
    ("(3x-1)^2", ["(3x)^2-2\\times1\\times3x+1^2"], "9x^2-6x+1", (3 * x - 1)**2, 9 * x**2 - 6 * x + 1),
]
FAC = [("x^2+2x-15", "かけて −15，たして 2 → 5 と −3", "(x+5)(x-3)", x**2 + 2 * x - 15, (x + 5) * (x - 3)),
       ("3x^2-12", "3 でくくる → " + T("3(x^2-4)"), "3(x+2)(x-2)", 3 * x**2 - 12, 3 * (x + 2) * (x - 2))]

P3 = [
    ("方程式 " + T("5x+2=3(x-4)") + " を解きなさい。", [T("5x+2=3x-12") + "　" + T("2x=-14")], T("x=-7")),
    ("連立方程式 " + T(r"\begin{cases}x-y=1\\2x+3y=17\end{cases}") + " を解きなさい。",
     ["上の式から " + T("x=y+1") + "，下の式に代入", T("2(y+1)+3y=17") + "　" + T("5y=15") + "　" + T("y=3")], T("x=4,\\ y=3")),
    ("二次方程式 " + T("x^2-7x+12=0") + " を解きなさい。", [T("(x-3)(x-4)=0")], T("x=3,\\ 4")),
    ("二次方程式 " + T("x^2+3x-5=0") + " を解きなさい。",
     [T(r"x=\dfrac{-3\pm\sqrt{3^2-4\times1\times(-5)}}{2\times1}")], T(r"x=\dfrac{-3\pm\sqrt{29}}{2}")),
    ("関数 " + T("y=ax^2") + " で，" + T("x=3") + " のとき " + T("y=-18") + " です。" + T("a") + " の値を求めなさい。",
     [T(r"-18=a\times3^2") + "　" + T("9a=-18")], T("a=-2")),
    ("関数 " + T("y=x^2") + " で，" + T("x") + " の変域が " + T(r"-2\leqq x\leqq4") + " のとき，" + T("y") + " の変域を求めなさい。",
     [T("x=0") + " をふくむ → 最小は " + T("y=0"), T("x=4") + " のとき最大 " + T("y=16")], T(r"0\leqq y\leqq16")),
    ("2点 " + T("(1,\\ 5)") + "，" + T("(3,\\ 9)") + " を通る直線の式を求めなさい。",
     ["傾き " + T(r"\dfrac{9-5}{3-1}=2") + "　" + T("y=2x+b") + " に " + T("(1,\\ 5)") + " を代入　" + T("b=3")], T("y=2x+3")),
    (T("y") + " は " + T("x") + " に反比例し，" + T("x=2") + " のとき " + T("y=-9") + " です。" + T("y") + " を " + T("x") + " の式で表しなさい。",
     [T(r"y=\dfrac{a}{x}") + "　" + T(r"a=xy=2\times(-9)=-18")], T(r"y=-\dfrac{18}{x}")),
]

DICE7 = F(sum(1 for i, j in product(range(1, 7), repeat=2) if i + j == 7), 36)
CARD = F(sum(1 for p in combinations([1, 2, 3, 4, 5], 2) if (p[0] * p[1]) % 2 == 0), 10)
DATA = [4, 7, 2, 9, 5, 8, 7]
P4 = [
    ("2つのさいころを同時に投げるとき，出る目の数の和が 7 になる確率を求めなさい。",
     ["(1,6)(2,5)(3,4)(4,3)(5,2)(6,1) の6通り", "全部で36通り"], T(r"\dfrac{1}{6}")),
    ("1，2，3，4，5 のカードから同時に 2 枚取り出すとき，2 枚の数の積が偶数になる確率を求めなさい。",
     ["全部で 10 通り", "積が奇数（奇数どうし）：{1,3}{1,5}{3,5} の3通り → " + T(r"1-\dfrac{3}{10}")], T(r"\dfrac{7}{10}")),
    (T(r"3<\sqrt{a}<4") + " にあてはまる自然数 " + T("a") + " は何個あるか。", [T("9<a<16") + " → " + T("a=10,\\ 11,\\ \\cdots,\\ 15")], "6 個"),
    ("次のデータは 7 人の小テストの得点です。中央値と平均値を求めなさい。<br>　4　7　2　9　5　8　7（点）",
     ["小さい順：2，4，5，7，7，8，9 → 中央値は4番目", "平均値 42÷7"], "中央値 7 点，平均値 6 点"),
    ("正八角形の 1 つの内角の大きさを求めなさい。", ["外角は 360°÷8＝45°", "内角は 180°－45°"], "135°"),
    ("半径 4 cm の球の表面積を求めなさい。", [T(r"4\pi\times4^2")], T(r"64\pi") + " cm²"),
    ("縦 6 cm，横 8 cm の長方形の対角線の長さを求めなさい。", ["三平方の定理", T(r"\sqrt{6^2+8^2}=\sqrt{100}")], "10 cm"),
    ("円 O の周上に点 A，B，C がある。∠AOB＝140° のとき，弧 AB（点 C をふくまない側）に対する円周角 ∠ACB の大きさを求めなさい。",
     ["円周角は中心角の半分", "140°÷2"], "70°"),
]


def head(no, title, ans):
    kai = "<span class=kai>【解答】</span>" if ans else ""
    return (f"<div class=head><b>中3数学 入試対策 大問1（小問集合）② その{no}</b><span class=sub>{title}</span>{kai}"
            f"<span class=nm>名前 <span class=u></span></span></div>")


M.head = head


def calc_items(lst):
    return [(T(q), [T("=" + s) for s in st], T(an)) for q, st, an, _, _ in lst]


def page1(ans):
    items = calc_items(P1)
    c, e, st, an = VAL
    items.append((T(c) + " のとき，" + T(e) + " の値を求めなさい。", [T("=" + s) for s in st], T(an)))
    return M.grid_page(1, "数・文字式の計算", "次の計算をしなさい（(8) は式の値）。", items, ans)


def page2(ans):
    items = calc_items(P2)
    for q, hint, an, _, _ in FAC:
        items.append((T(q) + " を因数分解しなさい。", [hint], T(an)))
    return M.grid_page(2, "平方根・展開・因数分解", "次の計算をしなさい（(7)(8) は因数分解）。", items, ans)


def page3(ans):
    return M.grid_page(3, "方程式・関数", "次の問いに答えなさい。", P3, ans)


def page4(ans):
    return M.grid_page(4, "確率・データ・図形", "次の問いに答えなさい。", P4, ans)


def check():
    import c3_nyushi_shou1 as s1
    import c3_nyushi_shou2 as s2
    import c3_nyushi_shou3 as s3
    for q, _, _, e, v in P1 + P2:
        assert sp.simplify(sp.expand(e) - sp.expand(v)) == 0, q
    for q, _, _, e, v in FAC:
        assert sp.expand(e - v) == 0 and sp.factor(e) == sp.factor(v), q
    assert 3 * (-2)**2 - (-2) * 3 == 18
    old = {k[0] for m in (s1, s2, s3, M) for k in getattr(m, "KEISAN", [])}
    new = {k[0] for k in P1 + P2 + FAC}
    assert not old & new, old & new
    import c3_nyushi_d1_a1 as A1
    import c3_nyushi_mix2 as M2
    old2 = {k[0] for k in A1.P1 + A1.P2 + A1.FAC + M2.KEISAN}
    assert not old2 & new, old2 & new
    assert 3**2 + 2 * 3 * (-2) == -3
    xx, yy = sp.symbols("x y")
    assert sp.solve(5 * xx + 2 - 3 * (xx - 4), xx) == [-7]
    assert sp.solve([xx - yy - 1, 2 * xx + 3 * yy - 17], [xx, yy]) == {xx: 4, yy: 3}
    assert set(sp.solve(xx**2 - 7 * xx + 12, xx)) == {3, 4}
    assert set(sp.solve(xx**2 + 3 * xx - 5, xx)) == {(-3 + r(29)) / 2, (-3 - r(29)) / 2}
    assert F(-18, 9) == -2 and 4**2 == 16 and F(9 - 5, 3 - 1) == 2 and 5 - 2 == 3 and 2 * (-9) == -18
    assert DICE7 == F(1, 6) and CARD == F(7, 10)
    assert [n for n in range(1, 30) if 3 < n**0.5 < 4] == list(range(10, 16))
    d = sorted(DATA)
    assert d[3] == 7 and sum(d) == 42
    assert 180 - 360 / 8 == 135 and 4 * 16 == 64 and (6**2 + 8**2) ** .5 == 10
    print("確認OK")


if __name__ == "__main__":
    check()
    M.head = head      # check で読んだ d1_a1 が M.head を書きかえるので戻す
    pages = lambda ans: page1(ans) + page2(ans) + page3(ans) + page4(ans)
    CSS = M.CSS + ".head .u { width: 22mm; }\n"
    write_pdfs([(doc(CSS, pages(False)), f"{FILE}.pdf"), (doc(CSS, pages(True)), f"{FILE}_ans.pdf")])
