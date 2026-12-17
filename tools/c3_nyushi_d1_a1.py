"""中3前半 A さん用 木 12/17：入試対策 大問1（小問集合）4ページ＋こたえ（赤で書き込み）

  cd tools && python3 c3_nyushi_d1_a1.py

- 12/17 先生の依頼「A用に入試の大問1の問題を4ページで」。
  その1＝計算（数・文字式）8問／その2＝計算（平方根・展開・因数分解）8問／
  その3＝小問（方程式・関数）8問／その4＝小問（確率・データ・平方根・図形）8問
- 紙面は c3_nyushi_mix1 の grid_page を使う。小問集合①〜③・大問1＋関数 と同じ問題は出さない。
- 答えは SymPy・Fraction で確かめる（check）。
- 出力：pdf/c3_nyushi_d1_a1.pdf と c3_nyushi_d1_a1_ans.pdf
"""
from fractions import Fraction as F
from itertools import combinations, product
from math import pi

import sympy as sp

import c3_nyushi_mix1 as M
from texlib import doc, tex as T, write_pdfs

FILE = "c3_nyushi_d1_a1"
x, y, a, b = sp.symbols("x y a b")
r = sp.sqrt

# (問題 tex, 途中式 tex[], 答え tex, 問題の式, 答えの式)
P1 = [
    ("8-(-5)\\times2", ["8+10"], "18", sp.Integer(8) - (-5) * 2, 18),
    ("-2^2+(-3)^2", ["-4+9"], "5", -sp.Integer(2)**2 + (-3)**2, 5),
    ("\\left(\\dfrac{3}{4}-\\dfrac{5}{6}\\right)\\times12", ["\\dfrac{3}{4}\\times12-\\dfrac{5}{6}\\times12=9-10"], "-1",
     (sp.Rational(3, 4) - sp.Rational(5, 6)) * 12, -1),
    ("-14\\div\\dfrac{7}{2}", ["-14\\times\\dfrac{2}{7}"], "-4", -14 / sp.Rational(7, 2), -4),
    ("5(x-2y)+3(x+4y)", ["5x-10y+3x+12y"], "8x+2y", 5 * (x - 2 * y) + 3 * (x + 4 * y), 8 * x + 2 * y),
    ("\\dfrac{2x-1}{3}-\\dfrac{x-2}{4}", ["\\dfrac{4(2x-1)-3(x-2)}{12}=\\dfrac{8x-4-3x+6}{12}"], "\\dfrac{5x+2}{12}",
     (2 * x - 1) / 3 - (x - 2) / 4, (5 * x + 2) / 12),
    ("8x^2y\\div(-2x)\\div4y", ["-4xy\\div4y"], "-x", 8 * x**2 * y / (-2 * x) / (4 * y), -x),
]
VAL = ("a=-2,\\ b=3", "3a^2-ab", ["3\\times(-2)^2-(-2)\\times3=12+6"], "18")

P2 = [
    ("\\sqrt{50}+\\sqrt{18}-\\sqrt{8}", ["5\\sqrt{2}+3\\sqrt{2}-2\\sqrt{2}"], "6\\sqrt{2}", r(50) + r(18) - r(8), 6 * r(2)),
    ("\\sqrt{3}\\times\\sqrt{15}", ["\\sqrt{45}"], "3\\sqrt{5}", r(3) * r(15), 3 * r(5)),
    ("\\dfrac{10}{\\sqrt{5}}+\\sqrt{45}", ["\\dfrac{10\\sqrt{5}}{5}+3\\sqrt{5}=2\\sqrt{5}+3\\sqrt{5}"], "5\\sqrt{5}", 10 / r(5) + r(45), 5 * r(5)),
    ("(\\sqrt{5}-2)^2", ["5-4\\sqrt{5}+4"], "9-4\\sqrt{5}", (r(5) - 2)**2, 9 - 4 * r(5)),
    ("(x+3)(x-7)", ["x^2+(3-7)x+3\\times(-7)"], "x^2-4x-21", (x + 3) * (x - 7), x**2 - 4 * x - 21),
    ("(2x+5)^2", ["(2x)^2+2\\times5\\times2x+5^2"], "4x^2+20x+25", (2 * x + 5)**2, 4 * x**2 + 20 * x + 25),
]
FAC = [("x^2-10x+21", "かけて 21，たして −10 → −3 と −7", "(x-3)(x-7)", x**2 - 10 * x + 21, (x - 3) * (x - 7)),
       ("2x^2-18", "2 でくくる → " + T("2(x^2-9)"), "2(x+3)(x-3)", 2 * x**2 - 18, 2 * (x + 3) * (x - 3))]

P3 = [
    ("方程式 " + T("4x-7=2(x+3)+1") + " を解きなさい。", [T("4x-7=2x+7") + "　" + T("2x=14")], T("x=7")),
    ("連立方程式 " + T(r"\begin{cases}x+y=7\\3x-2y=1\end{cases}") + " を解きなさい。",
     ["上の式から " + T("y=7-x") + "，下の式に代入", T("3x-2(7-x)=1") + "　" + T("5x=15") + "　" + T("x=3")], T("x=3,\\ y=4")),
    ("二次方程式 " + T("(x-2)^2=5") + " を解きなさい。", [T(r"x-2=\pm\sqrt{5}")], T(r"x=2\pm\sqrt{5}")),
    ("二次方程式 " + T("x^2+5x-2=0") + " を解きなさい。",
     [T(r"x=\dfrac{-5\pm\sqrt{5^2-4\times1\times(-2)}}{2\times1}")], T(r"x=\dfrac{-5\pm\sqrt{33}}{2}")),
    ("関数 " + T("y=ax^2") + " で，" + T("x=-2") + " のとき " + T("y=12") + " です。" + T("a") + " の値を求めなさい。",
     [T(r"12=a\times(-2)^2") + "　" + T("4a=12")], T("a=3")),
    ("関数 " + T("y=-x^2") + " で，" + T("x") + " の変域が " + T(r"-1\leqq x\leqq3") + " のとき，" + T("y") + " の変域を求めなさい。",
     [T("x=0") + " をふくむ → 最大は " + T("y=0"), T("x=3") + " のとき最小 " + T("y=-9")], T(r"-9\leqq y\leqq0")),
    ("傾きが 2 で，点 " + T("(1,\\ -3)") + " を通る直線の式を求めなさい。", [T("y=2x+b") + " に代入　" + T("-3=2+b") + "　" + T("b=-5")], T("y=2x-5")),
    (T("y") + " は " + T("x") + " に比例し，" + T("x=4") + " のとき " + T("y=-6") + " です。" + T("y") + " を " + T("x") + " の式で表しなさい。",
     [T("y=ax") + " に代入　" + T("-6=4a") + "　" + T(r"a=-\dfrac{3}{2}")], T(r"y=-\dfrac{3}{2}x")),
]

BAG = F(sum(1 for p in combinations("RRWWW", 2) if "W" in p), len(list(combinations("RRWWW", 2))))
COIN = F(sum(1 for c in product("HT", repeat=3) if c.count("H") >= 2), 8)
DATA = [5, 8, 3, 9, 6, 7]
P4 = [
    ("赤玉 2 個と白玉 3 個が入った袋から，同時に 2 個取り出すとき，少なくとも 1 個は白玉である確率を求めなさい。",
     ["取り出し方は全部で 10 通り", "2 個とも赤になるのは 1 通り → " + T(r"1-\dfrac{1}{10}")], T(r"\dfrac{9}{10}")),
    ("3 枚の硬貨を同時に投げるとき，2 枚以上が表になる確率を求めなさい。",
     ["表裏の出方は " + T("2^3=8") + " 通り", "表が2枚：3通り，3枚：1通り → 4通り"], T(r"\dfrac{1}{2}")),
    (T(r"2<\sqrt{n}<3") + " にあてはまる自然数 " + T("n") + " は何個あるか。", [T("4<n<9") + " → " + T("n=5,6,7,8")], "4 個"),
    ("次のデータは 6 人の小テストの得点です。中央値と範囲を求めなさい。<br>　5　8　3　9　6　7（点）",
     ["小さい順：3，5，6，7，8，9", "中央値 (6＋7)÷2＝6.5　範囲 9－3＝6"], "中央値 6.5 点，範囲 6 点"),
    ("正十角形の 1 つの外角の大きさを求めなさい。", ["外角の和は 360°", "360°÷10"], "36°"),
    ("半径 6 cm の球の体積を求めなさい。", [T(r"\dfrac{4}{3}\pi\times6^3=\dfrac{4}{3}\pi\times216")], T(r"288\pi") + " cm³"),
    ("底面の半径が 3 cm，母線の長さが 5 cm の円錐の体積を求めなさい。",
     ["高さ " + T(r"\sqrt{5^2-3^2}=4"), T(r"\dfrac{1}{3}\times\pi\times3^2\times4")], T(r"12\pi") + " cm³"),
    ("円 O で，弧 AB に対する中心角が 110° のとき，弧 AB に対する円周角の大きさを求めなさい。", ["円周角は中心角の半分", "110°÷2"], "55°"),
]


def head(no, title, ans):
    kai = "<span class=kai>【解答】</span>" if ans else ""
    return (f"<div class=head><b>中3数学 入試対策 大問1（小問集合） その{no}</b><span class=sub>{title}</span>{kai}"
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
    xx, yy = sp.symbols("x y")
    assert sp.solve(4 * xx - 7 - (2 * (xx + 3) + 1), xx) == [7]
    assert sp.solve([xx + yy - 7, 3 * xx - 2 * yy - 1], [xx, yy]) == {xx: 3, yy: 4}
    assert set(sp.solve((xx - 2)**2 - 5, xx)) == {2 + r(5), 2 - r(5)}
    assert set(sp.solve(xx**2 + 5 * xx - 2, xx)) == {(-5 + r(33)) / 2, (-5 - r(33)) / 2}
    assert F(12, 4) == 3 and -(3**2) == -9 and -3 - 2 == -5 and F(-6, 4) == F(-3, 2)
    assert BAG == F(9, 10) and COIN == F(1, 2)
    assert [n for n in range(1, 20) if 2 < n**0.5 < 3] == [5, 6, 7, 8]
    d = sorted(DATA)
    assert F(d[2] + d[3], 2) == F(13, 2) and d[-1] - d[0] == 6
    assert 360 / 10 == 36 and F(4, 3) * 216 == 288 and F(1, 3) * 9 * 4 == 12
    print("確認OK")


if __name__ == "__main__":
    check()
    pages = lambda ans: page1(ans) + page2(ans) + page3(ans) + page4(ans)
    CSS = M.CSS + ".head .u { width: 22mm; }\n"
    write_pdfs([(doc(CSS, pages(False)), f"{FILE}.pdf"), (doc(CSS, pages(True)), f"{FILE}_ans.pdf")])
