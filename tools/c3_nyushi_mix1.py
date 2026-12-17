"""中3前半 木 12/17：入試対策（大問1 2ページ＋関数 2ページ）＋こたえ（赤で書き込み）

  cd tools && python3 c3_nyushi_mix1.py

- 12/17 先生の依頼「1、2ページ目は入試の大問1の対策プリント、3、4ページは入試の関数の対策プリント」（前半組だけ。A さんは円と相似）。
  その1＝大問1 計算8問／その2＝大問1 小問8問（方程式・関数・確率・平方根・標本調査）／
  その3＝関数 y＝ax²（a を求める・変域・直線・面積・面積が等しい点）／その4＝関数 y＝⅓x²（格子点・面積・2等分する直線）
- 関数のページの紙面・図は c3_nyushi_kansu1 の部品（Fig・page）を使う。小問集合①〜③・関数①と同じ問題は出さない。
- 答えは SymPy・Fraction で確かめる（check）。
- 出力：pdf/c3_nyushi_mix1.pdf と c3_nyushi_mix1_ans.pdf
"""
from fractions import Fraction as F
from itertools import product

import sympy as sp

import c3_nyushi_kansu1 as K
from c3_nyushi_kansu1 import A, Fig, pt
from texlib import doc, tex as T, write_pdfs

FILE = "c3_nyushi_mix1"
x, a, b, y = sp.symbols("x a b y")
r = sp.sqrt

# ---------------- その1：計算 ----------------
KEISAN = [
    ("-7+3\\times(-4)", ["-7-12"], "-19", sp.Integer(-7) + 3 * (-4), -19),
    ("(-4)^2-3^3", ["16-27"], "-11", sp.Integer(-4)**2 - 3**3, -11),
    ("\\dfrac{2}{3}+\\dfrac{5}{6}\\div\\dfrac{5}{4}", ["\\dfrac{2}{3}+\\dfrac{5}{6}\\times\\dfrac{4}{5}=\\dfrac{2}{3}+\\dfrac{2}{3}"],
     "\\dfrac{4}{3}", sp.Rational(2, 3) + sp.Rational(5, 6) / sp.Rational(5, 4), sp.Rational(4, 3)),
    ("3(2a-b)-2(a-4b)", ["6a-3b-2a+8b"], "4a+5b", 3 * (2 * a - b) - 2 * (a - 4 * b), 4 * a + 5 * b),
    ("15a^2b\\div(-5ab)\\times2b", ["-3a\\times2b"], "-6ab", 15 * a**2 * b / (-5 * a * b) * 2 * b, -6 * a * b),
    ("\\sqrt{48}-\\sqrt{12}+\\sqrt{3}", ["4\\sqrt{3}-2\\sqrt{3}+\\sqrt{3}"], "3\\sqrt{3}", r(48) - r(12) + r(3), 3 * r(3)),
    ("(x+4)(x-4)-(x-2)^2", ["x^2-16-(x^2-4x+4)"], "4x-20", (x + 4) * (x - 4) - (x - 2)**2, 4 * x - 20),
    ("\\dfrac{6}{\\sqrt{2}}+\\sqrt{8}", ["\\dfrac{6\\sqrt{2}}{2}+2\\sqrt{2}=3\\sqrt{2}+2\\sqrt{2}"], "5\\sqrt{2}", 6 / r(2) + r(8), 5 * r(2)),
]

# ---------------- その2：小問 ----------------
WA5 = sum(1 for i, j in product(range(1, 7), repeat=2) if (i + j) % 5 == 0)
SHOU = [
    ("方程式 " + T(r"\dfrac{x+1}{3}=\dfrac{x-3}{2}") + " を解きなさい。",
     ["両辺に 6 をかける　" + T("2(x+1)=3(x-3)"), T("2x+2=3x-9") + "　" + T("-x=-11")], T("x=11")),
    ("連立方程式 " + T(r"\begin{cases}2x+3y=1\\x-2y=11\end{cases}") + " を解きなさい。",
     ["下の式から " + T("x=2y+11") + "，上の式に代入", T("2(2y+11)+3y=1") + "　" + T("7y=-21") + "　" + T("y=-3")], T("x=5,\\ y=-3")),
    ("二次方程式 " + T("x^2+3x-1=0") + " を解きなさい。",
     [T(r"x=\dfrac{-3\pm\sqrt{3^2-4\times1\times(-1)}}{2\times1}")], T(r"x=\dfrac{-3\pm\sqrt{13}}{2}")),
    (T("y") + " は " + T("x") + " に反比例し，" + T("x=3") + " のとき " + T("y=-8") + " です。" + T("x=-6") + " のときの " + T("y") + " の値を求めなさい。",
     [T(r"y=\dfrac{a}{x}") + "　" + T("a=xy=3\\times(-8)=-24"), T(r"y=\dfrac{-24}{-6}")], T("y=4")),
    ("関数 " + T("y=2x^2") + " で，" + T("x") + " の値が 1 から 3 まで増加するときの変化の割合を求めなさい。",
     [T("x=1") + " のとき " + T("y=2") + "，" + T("x=3") + " のとき " + T("y=18"), T(r"\dfrac{18-2}{3-1}=\dfrac{16}{2}")], T("8")),
    ("2つのさいころを同時に投げるとき，出る目の数の和が 5 の倍数になる確率を求めなさい。",
     ["和が 5：(1,4)(2,3)(3,2)(4,1) の4通り", "和が 10：(4,6)(5,5)(6,4) の3通り　全部で36通り"], T(r"\dfrac{7}{36}")),
    (T(r"\sqrt{28n}") + " が整数となるような，もっとも小さい自然数 " + T("n") + " を求めなさい。",
     [T(r"28=2^2\times7") + " → 7 をかけると " + T(r"2^2\times7^2=14^2")], T("n=7")),
    ("袋の中に白い玉がたくさん入っている。赤い玉 50 個を入れてよくかき混ぜ，40 個取り出したら赤い玉が 5 個ふくまれていた。"
     "袋の中の白い玉は，およそ何個と考えられるか。",
     ["取り出した白い玉は 35 個 → 白：赤＝35：5＝7：1", "白い玉は " + T(r"50\times7=350")], "およそ 350 個"),
]

# ---------------- その3：y＝ax² と直線 ----------------
a3 = F(1, 4)
A3, B3 = (-4, 4), (2, a3 * 4)                      # (−4, 4), (2, 1)
m3 = (B3[1] - A3[1]) / (B3[0] - A3[0])              # −1/2
k3 = A3[1] - m3 * A3[0]                             # 2
S3 = F(1, 2) * k3 * (B3[0] - A3[0])                 # 6
C3 = (0, 2 * k3)                                    # (0, 4)


def fig3():
    f = Fig(-5.5, 4, -1, 7.5, 5.2, 4.8)
    f.axes()
    f.curve(lambda t: t * t / 4, -5.4, 3.9)
    f.line(float(m3), float(k3), -5.5, 4)
    f.dot(*A3, "A", dx=-2.4, dy=-1.2)
    f.dot(*B3, "B", dx=2.2, dy=-1.6)
    X, Y = f.P(-5.3, 7.0)
    f.text(X + 3.6, Y + 1.5, "①", size=3)
    X, Y = f.P(3.8, 0.1)
    f.text(X, Y - 1.5, "ℓ", it=True)
    return f.svg()


def page3(ans):
    lead = (f"図のように，関数 {T('y=ax^2')} …① のグラフ上に2点 A，B があり，{pt('-4,\\ 4', 'A')}，"
            f"点 B の {T('x')} 座標は 2 である。2点 A，B を通る直線を {T(r'\ell')} とする。")
    qs = [
        ("1", T("a") + " の値を求めなさい。", [pt('-4,\\ 4', 'A') + " を代入　" + T("4=a\\times(-4)^2") + "　" + T("16a=4")], T(r"a=\dfrac{1}{4}"), .9),
        ("2", "関数①で，" + T("x") + " の変域が " + T(r"-4\leqq x\leqq2") + " のとき，" + T("y") + " の変域を求めなさい。",
         [T("x=0") + " をふくむ → 最小は " + T("y=0"), T("x=-4") + " のとき最大 " + T("y=4")], T(r"0\leqq y\leqq4"), 1),
        ("3", "直線 " + T(r"\ell") + " の式を求めなさい。",
         ["B の " + T("y") + " 座標 " + T(r"\dfrac{1}{4}\times2^2=1") + "　" + T(r"a=\dfrac{1-4}{2-(-4)}=-\dfrac{1}{2}"),
          T(r"y=-\dfrac{1}{2}x+b") + " に (2, 1) を代入　" + T("1=-1+b") + "　" + T("b=2")], T(r"y=-\dfrac{1}{2}x+2"), 1.2),
        ("4", "△OAB の面積を求めなさい。",
         [T(r"\ell") + " と " + T("y") + " 軸の交点（0，2）で2つに分ける", T(r"\dfrac{1}{2}\times2\times(4+2)")], "6", 1),
        ("5", T("y") + " 軸上の " + T("y>2") + " の部分に点 C をとる。△ABC の面積が △OAB の面積と等しくなるとき，点 C の座標を求めなさい。",
         ["△ABC も " + T("y") + " 軸で2つに分けると " + T(r"\dfrac{1}{2}\times(\text{C の }y\text{ 座標}-2)\times6=6"),
          "（C の " + T("y") + " 座標）" + T("-2=2") + " → C の " + T("y") + " 座標は 4"], T(r"(0,\ 4)"), 1.3),
    ]
    return K.page(3, "y＝ax² と直線・面積", lead, fig3(), qs, ans)


# ---------------- その4：y＝⅓x²・格子点・2等分 ----------------
a4 = F(1, 3)
A4, B4 = (-3, a4 * 9), (6, a4 * 36)                 # (−3, 3), (6, 12)
m4 = (B4[1] - A4[1]) / (B4[0] - A4[0])              # 1
k4 = A4[1] - m4 * A4[0]                             # 6
LAT4 = sum(1 for t in range(-3, 7) if (m4 * t + k4).denominator == 1)
C4 = (3, a4 * 9)                                    # (3, 3)
S4 = F(1, 2) * (C4[0] - A4[0]) * (B4[1] - A4[1])    # 27
M4 = (F(A4[0] + B4[0], 2), F(A4[1] + B4[1], 2))     # (3/2, 15/2)
m4b = (M4[1] - C4[1]) / (M4[0] - C4[0])
k4b = C4[1] - m4b * C4[0]


def fig4():
    f = Fig(-5, 7.5, -1, 14, 4.1, 2.8)
    f.axes()
    f.curve(lambda t: t * t / 3, -5, 6.45)
    f.line(1, 6, -5, 7.5)
    f.seg(A4, C4)
    f.seg(C4, B4)
    f.dot(*A4, "A", dx=-2.4, dy=-1)
    f.dot(*B4, "B", dx=2.4, dy=1.2)
    f.dot(*C4, "C", dx=2.2, dy=2.6)
    X, Y = f.P(6.45, 13.9)
    f.text(X - 3.6, Y + 3, "①", size=3)
    X, Y = f.P(-4.8, 1.2)
    f.text(X, Y - 1.5, "ℓ", it=True)
    return f.svg()


def page4(ans):
    lead = (f"図のように，関数 {T(r'y=\dfrac{1}{3}x^2')} …① のグラフと直線 {T(r'\ell')} が2点 A，B で交わり，"
            f"点 A，B の {T('x')} 座標は，それぞれ {T('-3')}，{T('6')} である。また，点 C は①のグラフ上の点で，"
            f"{T('x')} 座標は 3 である。")
    qs = [
        ("1", "直線 " + T(r"\ell") + " の式を求めなさい。",
         [pt('-3,\\ 3', 'A') + "，" + pt('6,\\ 12', 'B') + "　" + T(r"a=\dfrac{12-3}{6-(-3)}=1"),
          T("y=x+b") + " に (6, 12) を代入　" + T("b=6")], T("y=x+6"), 1.2),
        ("2", "線分 AB 上にある点のうち，" + T("x") + " 座標，" + T("y") + " 座標がともに整数である点は，A，B もふくめて何個あるか。",
         ["傾きが 1 → " + T("x") + " が整数なら " + T("y=x+6") + " も整数", T("x=-3,-2,\\cdots,6")], f"{LAT4} 個", 1.1),
        ("3", "△ABC の面積を求めなさい。",
         ["C" + pt('3,\\ 3') + " → AC は " + T("x") + " 軸に平行で長さ 6", "高さは B と AC の " + T("y") + " 座標の差 " + T("12-3=9"),
          T(r"\dfrac{1}{2}\times6\times9")], "27", 1.2),
        ("4", "点 C を通り，△ABC の面積を2等分する直線の式を求めなさい。",
         ["辺 AB の中点 M を通る（△AMC と △BMC は底辺 AM＝BM・高さが同じ）",
          "M" + pt(r'\dfrac{-3+6}{2},\ \dfrac{3+12}{2}') + "＝" + pt(r'\dfrac{3}{2},\ \dfrac{15}{2}'),
          T(r"a=\left(\dfrac{15}{2}-3\right)\div\left(\dfrac{3}{2}-3\right)=\dfrac{9}{2}\div\left(-\dfrac{3}{2}\right)=-3")
          + "　(3, 3) を代入　" + T("3=-9+b") + "　" + T("b=12")], T("y=-3x+12"), 1.7),
    ]
    return K.page(4, "y＝⅓x²・格子点・2等分", lead, fig4(), qs, ans)


# ---------------- 紙面（その1・その2） ----------------
CSS = K.CSS + """
.grid2 { flex: 1; min-height: 0; display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); grid-template-rows: repeat(4, 1fr);
         column-gap: 7mm; margin-top: 2mm; }
.c { display: flex; flex-direction: column; border-top: .4pt solid #bbb; padding-top: 1.3mm; min-height: 0; }
.c .tx { display: flex; line-height: 1.8; }
.c .no { flex: none; width: 8mm; font-weight: 700; }
.c .wk { flex: 1; padding-left: 8mm; font-size: 9.4pt; line-height: 1.75; }
.c .ln { align-self: flex-end; border-bottom: .9pt solid #111; min-width: 44mm; height: 8mm; display: flex; align-items: flex-end;
         justify-content: center; padding: 0 2mm .6mm; white-space: nowrap; margin-bottom: 1mm; }
.big { font-weight: 700; margin-top: 3mm; flex: none; }
"""


def head(no, title, ans):
    kai = "<span class=kai>【解答】</span>" if ans else ""
    return (f"<div class=head><b>中3数学 入試対策 大問1＋関数 その{no}</b><span class=sub>{title}</span>{kai}"
            f"<span class=nm>名前 <span class=u></span></span></div>")


K.head = head          # その3・その4（K.page）の見出しもこちらにする


def grid_page(no, title, lead, items, ans):
    c = ""
    for i, (q, steps, ans_t) in enumerate(items):
        stp = "".join(f"<div>{A(s)}</div>" for s in steps)
        c += (f"<div class=c><div class=tx><span class=no>({i + 1})</span><div>{q}</div></div>"
              f"<div class=wk>{stp}</div><div class=ln>{A(ans_t)}</div></div>")
    return (f"<div class='page{'' if ans else ' hide'}'>{head(no, title, ans)}<div class=big>{lead}</div>"
            f"<div class=grid2>{c}</div></div>")


def page1(ans):
    items = [(T(q), [T("=" + s) for s in st], T(an)) for q, st, an, _, _ in KEISAN]
    return grid_page(1, "大問1 計算", "次の計算をしなさい。", items, ans)


def page2(ans):
    return grid_page(2, "大問1 小問", "次の問いに答えなさい。", SHOU, ans)


def check():
    import c3_nyushi_shou1 as s1
    import c3_nyushi_shou2 as s2
    import c3_nyushi_shou3 as s3
    for q, _, _, e, v in KEISAN:
        assert sp.simplify(sp.expand(e) - sp.expand(v)) == 0, q
    old = {k[0] for m in (s1, s2, s3) for k in getattr(m, "KEISAN", [])}
    assert not old & {k[0] for k in KEISAN}
    xx, yy = sp.symbols("x y")
    assert sp.solve((xx + 1) / 3 - (xx - 3) / 2, xx) == [11]
    assert sp.solve([2 * xx + 3 * yy - 1, xx - 2 * yy - 11], [xx, yy]) == {xx: 5, yy: -3}
    assert set(sp.solve(xx**2 + 3 * xx - 1, xx)) == {(-3 + r(13)) / 2, (-3 - r(13)) / 2}
    assert F(3 * -8, -6) == 4 and F(2 * 9 - 2 * 1, 2) == 8 and WA5 == 7
    assert min(n for n in range(1, 50) if r(28 * n).is_integer) == 7 and 50 * F(35, 5) == 350
    # その3
    assert A3[1] == a3 * 16 and (m3, k3, S3, C3) == (F(-1, 2), 2, 6, (0, 4))
    assert F(1, 2) * (C3[1] - k3) * (B3[0] - A3[0]) == S3
    # その4
    assert (A4, B4, m4, k4, LAT4, C4, S4) == ((-3, 3), (6, 12), 1, 6, 10, (3, 3), 27)
    assert (m4b, k4b) == (-3, 12)
    print("確認OK")


if __name__ == "__main__":
    check()
    pages = lambda ans: page1(ans) + page2(ans) + page3(ans) + page4(ans)
    write_pdfs([(doc(CSS, pages(False)), f"{FILE}.pdf"), (doc(CSS, pages(True)), f"{FILE}_ans.pdf")])
