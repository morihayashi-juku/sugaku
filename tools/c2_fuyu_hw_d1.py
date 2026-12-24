"""中2 冬休みの宿題 大問1だけ（KK 用・10日分・1日1ページ8問）＋解答・解説（問題の後ろにまとめる）

  cd tools && python3 c2_fuyu_hw_d1.py

- 12/24 先生の依頼「KK のために大問1だけの宿題を同じように」。形は c2_fuyu_hw と同じ（1日1ページ、
  11ページ目からの解答・解説に、日ごとのポイント＋答え＋途中式）。
- 1日8問：(1)(2) 数の計算、(3)(4) 文字式の計算、(5) 方程式・連立方程式・等式の変形、
  (6) 素因数分解・式の値・比例と反比例・比例式、(7) おうぎ形、(8) 平行線と角（図）または多角形の角。
- 予想問題①〜⑫・ミックス①・冬休みの宿題（c2_fuyu_hw）と同じ問題はない。
- 出力：pdf/c2_fuyu_hw_d1.pdf（問題10ページ＋解答・解説）と c2_fuyu_hw_d1_ans.pdf（解答・解説だけ）
"""
from fractions import Fraction as F

import sympy as sp

import c2_fuyu_hw as H
from c2_jitsu_lib import A, W
from c2_jitsu_yosou_d1b import kunoji_svg, tri_par_svg

Qr, rec, header = H.Qr, H.rec, H.header
x, y, a, b, l = sp.symbols("x y a b l")

# ================= 答えの確認 =================
S = sp.simplify
# 1日目
assert 8 - (-2) * 5 == 18 and F((-4) ** 2, 8) - 3 == -1
assert sp.expand(3 * (2 * a + b) - 4 * (a - b)) == 2 * a + 7 * b and S(10 * a ** 2 * b / (-5 * a)) == -2 * a * b
assert sp.solve([x + 3 * y - 7, 2 * x - y - 7], [x, y]) == {x: 4, y: 1}
assert 2 ** 3 * 3 ** 2 == 72 and 2 * sp.pi * 8 * F(45, 360) == 2 * sp.pi and 26 + 51 == 77
# 2日目
assert F(-12, 4) - (-7) == 4 and -3 ** 2 * (-2) + (-5) == 13
assert S((a + 3 * b) / 4 - (a - b) / 2 - (-a + 5 * b) / 4) == 0 and sp.expand((-2 * x) ** 2 * 3 * y) == 12 * x ** 2 * y
assert sp.solve(5 * x - 3 - (2 * x + 9), x) == [4] and (x ** 2 + 3 * x * y).subs({x: 3, y: -2}) == -9
assert sp.pi * 36 * F(150, 360) == 15 * sp.pi and 180 - 360 // 10 == 144
# 3日目
assert 2 * (-3) ** 2 - 20 == -2 and F(3, 4) - F(-1, 2) == F(5, 4)
assert sp.expand(2 * (x - 4 * y) + 3 * (2 * x + y)) == 8 * x - 5 * y and S(6 * a * b ** 2 / (2 * b) * (-a)) == -3 * a ** 2 * b
assert sp.solve([3 * x + 2 * y - 1, 5 * x + 3 * y - 2], [x, y]) == {x: 1, y: -1}
assert sp.solve(2 * x - 5 * y - 10, y) == [sp.Rational(2, 5) * x - 2]
assert F(4, 20) * 360 == 72 and 180 - (47 + 72) == 61
# 4日目
assert -9 + 4 * (-3) == -21 and (-2) ** 3 - (-3) ** 2 == -17
assert sp.expand(5 * x - 2 * (3 * x - y)) == -x + 2 * y and S((-3 * a) ** 2 / (9 * a) * 2 * b) == 2 * a * b
assert sp.solve(sp.Rational(1, 2) * x + sp.Rational(6, 5) - (sp.Rational(3, 10) * x - sp.Rational(2, 5)), x) == [-8]
assert F(-12, 4) * (-3) == 9 and sp.pi * 144 * F(30, 360) == 12 * sp.pi and 180 * (6 - 2) == 720
# 5日目
assert 15 - (-5) * (-4) == -5 and F(-1, 3) * F(9, 2) == F(-3, 2)
assert S((3 * x - y) / 2 + (x + y) / 3 - (11 * x - y) / 6) == 0 and S(-8 * x ** 2 * y / (-2 * x * y)) == 4 * x
assert sp.solve([y - 2 * x - 1, 3 * x - y - 1], [x, y]) == {x: 2, y: 5}
assert 2 ** 3 * 3 * 5 == 120 and 2 * sp.pi * 9 * F(200, 360) == 10 * sp.pi and 38 + 34 == 72
# 6日目
assert -6 + F(18, -3) == -12 and 5 * (-1) ** 3 - (-2) ** 2 == -9
assert sp.expand(4 * (a - 2 * b) - (5 * a - 3 * b)) == -a - 5 * b and S(sp.Rational(2, 3) * x * (-9 * x * y)) == -6 * x ** 2 * y
assert sp.solve((2 * x - 1) / 3 - (x - 2), x) == [5] and (a ** 2 * b - 2 * b).subs({a: -3, b: 2}) == 14
assert F(6, 16) * 360 == 135 and 360 // 40 == 9
# 7日目
assert (-5) * (-3) - (-8) == 23 and -2 ** 2 + F(-6, -2) == -1
assert S((5 * a - b) / 6 - (a + b) / 3 - (a - b) / 2) == 0 and S(20 * x ** 3 / (-4 * x)) == -5 * x ** 2
assert sp.solve([4 * x - 3 * y - 18, x + 2 * y + 1], [x, y]) == {x: 3, y: -2}
assert sp.solve(5 * 24 - 8 * x, x) == [15]
assert (2 * sp.pi * 3 * F(120, 360), sp.pi * 9 * F(120, 360)) == (2 * sp.pi, 3 * sp.pi) and 180 - (36 + 81) == 63
# 8日目
assert 7 - 3 * (-2) ** 2 == -5 and F(15, 10) - F(-5, 10) * 4 == F(35, 10)
assert sp.expand(3 * (x ** 2 - 2 * x) - 2 * (x ** 2 - 4 * x)) == x ** 2 + 2 * x and S(12 * a ** 2 * b ** 2 / (4 * a * b) * (-a)) == -3 * a ** 2 * b
assert sp.solve(l - 2 * (a + b), b) == [l / 2 - a]
assert F(-24, -8) == 3 and 6 * (-4) == -24
assert sp.pi * 64 * F(225, 360) == 40 * sp.pi and 1800 // 180 + 2 == 12
# 9日目
assert -4 * (-5) - (-3) ** 2 == 11 and F(-5, 6) / F(-10, 3) == F(1, 4)
assert S((x - 2 * y) / 3 - (2 * x - y) / 6 + y / 2) == 0 and S((-x * y) ** 3 / (x ** 2 * y)) == -x * y ** 2
assert sp.solve([x / 2 - y / 3 - 1, x + y - 7], [x, y]) == {x: 4, y: 3}
assert 2 ** 2 * 3 ** 2 * 5 == 180 and F(5, 18) * 360 == 100 and 44 + 47 == 91
# 10日目
assert (-2) ** 3 * F(-1, 4) + (-3) == -1 and F(-2, 10) * (-5) - 3 == -2
assert sp.expand(2 * (3 * a - b) - 3 * (a + 2 * b)) == 3 * a - 8 * b and S(-12 * x ** 2 * y / (3 * x) / (-2 * y)) == 2 * x
assert sp.solve(3 * (x + 4) - 5 * (x - 2), x) == [11] and (4 * x ** 2 - x * y).subs({x: sp.Rational(-1, 2), y: 3}) == sp.Rational(5, 2)
assert (2 * sp.pi * 6 * F(240, 360), sp.pi * 36 * F(240, 360)) == (8 * sp.pi, 24 * sp.pi) and 180 - (53 + 58) == 69

PAR = r"右の図で、$\ell\parallel m$ のとき、$\angle x$ の大きさを求めなさい。"


def figq(fig, work, ans):
    rec("(8)", A(ans, "w20"), W(work))
    return (f'<div class="q"><div class="qt"><span class="no">(8)</span>{PAR}</div>'
            f'<div class="flex"><div class="grow">{W(work)}</div><div class="fig">{fig}</div></div>'
            f'<div class="al">答　{A(ans, "w20")}</div></div>')


def kuno(t, b_):
    return figq(kunoji_svg(t, b_), f"折れ曲がった点を通り ℓ に平行な直線をひく。錯角で上が{t}°、下が{b_}°<br>" + rf"$\angle x={t}^\circ+{b_}^\circ$", f"{t + b_}°")


def tri(p, c):
    return figq(tri_par_svg(p, c), rf"錯角で $\angle ABC={p}^\circ$<br>△ABCで　$\angle x=180^\circ-({p}^\circ+{c}^\circ)$", f"{180 - p - c}°")


def qs(items):
    """items: (問題, 途中式, 答え) を (1)〜 で"""
    return [Qr(f"({i})", t, W(w), A(an, "w20" if len(an) < 14 else "w30"), 10) for i, (t, w, an) in enumerate(items, 1)]


def page(no, items, q8):
    H.THEME[no] = "大問1（小問集合）"
    return f"""<section class="page" style="display:flex;flex-direction:column">{header(f"{no}日目　大問1の練習")}
<div class="lead">次の(1)〜(8)の問いに答えなさい。<span style="font-size:8.5pt">（終わったら後ろの解答・解説で丸つけをして、まちがえた問題は直そう）</span></div>
<div class="grid2" style="flex:1;grid-auto-rows:1fr;padding-bottom:3mm">{"".join(qs(items))}{q8}</div>
</section>"""


def C(e):
    return f"${e}$ を計算しなさい。"


def d1():
    return page(1, [(C(r"8-(-2)\times5"), r"$8+10$", "18"),
                    (C(r"(-4)^2\div8-3"), r"$16\div8-3=2-3$", "$-1$"),
                    (C(r"3(2a+b)-4(a-b)"), r"$6a+3b-4a+4b$", r"$2a+7b$"),
                    (C(r"10a^2b\div(-5a)"), r"$-\dfrac{10a^2b}{5a}$", r"$-2ab$"),
                    (r"連立方程式 $\begin{cases}x+3y=7\\2x-y=7\end{cases}$ を解きなさい。", r"上から $x=7-3y$ を下に代入　$14-6y-y=7$　$y=1$　$x=4$", r"$x=4,\ y=1$"),
                    ("72を素因数分解しなさい。", r"$72=2\times36=2\times2\times18=2\times2\times2\times9$", r"$2^3\times3^2$"),
                    ("半径8cm、中心角45°のおうぎ形の弧の長さを求めなさい。ただし、円周率はπとする。", r"$2\pi\times8\times\dfrac{45}{360}=16\pi\times\dfrac18$", r"$2\pi$ cm")],
                kuno(26, 51))


def d2():
    q8 = Qr("(8)", "正十角形の1つの内角の大きさを求めなさい。", W(r"外角 $360^\circ\div10=36^\circ$　内角 $180^\circ-36^\circ$"), A("144°", "w20"), 10)
    return page(2, [(C(r"-12\div4-(-7)"), r"$-3+7$", "4"),
                    (C(r"-3^2\times(-2)+(-5)"), r"$-9\times(-2)-5=18-5$", "13"),
                    (C(r"\dfrac{a+3b}4-\dfrac{a-b}2"), r"$\dfrac{(a+3b)-2(a-b)}4=\dfrac{a+3b-2a+2b}4$", r"$\dfrac{-a+5b}4$"),
                    (C(r"(-2x)^2\times3y"), r"$4x^2\times3y$", r"$12x^2y$"),
                    (r"方程式 $5x-3=2x+9$ を解きなさい。", r"$5x-2x=9+3$　$3x=12$", r"$x=4$"),
                    (r"$x=3$、$y=-2$ のとき、$x^2+3xy$ の値を求めなさい。", r"$3^2+3\times3\times(-2)=9-18$", "$-9$"),
                    ("半径6cm、中心角150°のおうぎ形の面積を求めなさい。ただし、円周率はπとする。", r"$\pi\times6^2\times\dfrac{150}{360}=36\pi\times\dfrac5{12}$", r"$15\pi$ cm²")],
                q8)


def d3():
    return page(3, [(C(r"2\times(-3)^2-20"), r"$2\times9-20=18-20$", "$-2$"),
                    (C(r"\dfrac34-\left(-\dfrac12\right)"), r"$\dfrac34+\dfrac24$", r"$\dfrac54$"),
                    (C(r"2(x-4y)+3(2x+y)"), r"$2x-8y+6x+3y$", r"$8x-5y$"),
                    (C(r"6ab^2\div2b\times(-a)"), r"$3ab\times(-a)$", r"$-3a^2b$"),
                    (r"連立方程式 $\begin{cases}3x+2y=1\\5x+3y=2\end{cases}$ を解きなさい。", r"上を3倍・下を2倍してひく　$9x+6y=3$、$10x+6y=4$<br>$-x=-1$　$x=1$　$3+2y=1$　$y=-1$", r"$x=1,\ y=-1$"),
                    (r"等式 $2x-5y=10$ を $y$ について解きなさい。", r"$-5y=-2x+10$　両辺を $-5$ でわる", r"$y=\dfrac25x-2$"),
                    ("半径10cm、弧の長さが4πcmのおうぎ形の中心角を求めなさい。", r"円周 $20\pi$　$\dfrac{4\pi}{20\pi}=\dfrac15$　$360^\circ\times\dfrac15$", "72°")],
                tri(47, 72))


def d4():
    q8 = Qr("(8)", "六角形の内角の和を求めなさい。", W(r"$180^\circ\times(6-2)$"), A("720°", "w20"), 10)
    return page(4, [(C(r"-9+4\times(-3)"), r"$-9-12$", "$-21$"),
                    (C(r"(-2)^3-(-3)^2"), r"$-8-9$", "$-17$"),
                    (C(r"5x-2(3x-y)"), r"$5x-6x+2y$", r"$-x+2y$"),
                    (C(r"(-3a)^2\div9a\times2b"), r"$\dfrac{9a^2\times2b}{9a}$", r"$2ab$"),
                    (r"方程式 $0.5x+1.2=0.3x-0.4$ を解きなさい。", r"両辺を10倍　$5x+12=3x-4$　$2x=-16$", r"$x=-8$"),
                    (r"$y$ は $x$ に比例し、$x=4$ のとき $y=-12$ である。$x=-3$ のときの $y$ の値を求めなさい。", r"$y=ax$ に代入 $-12=4a$　$a=-3$　$y=-3\times(-3)$", "9"),
                    ("半径12cm、中心角30°のおうぎ形の面積を求めなさい。", r"$\pi\times12^2\times\dfrac{30}{360}=144\pi\times\dfrac1{12}$", r"$12\pi$ cm²")],
                q8)


def d5():
    return page(5, [(C(r"15-(-5)\times(-4)"), r"$15-20$", "$-5$"),
                    (C(r"-\dfrac13\times\dfrac92"), r"$-\dfrac{9}{6}$", r"$-\dfrac32$"),
                    (C(r"\dfrac{3x-y}2+\dfrac{x+y}3"), r"$\dfrac{3(3x-y)+2(x+y)}6=\dfrac{9x-3y+2x+2y}6$", r"$\dfrac{11x-y}6$"),
                    (C(r"-8x^2y\div(-2xy)"), r"$\dfrac{8x^2y}{2xy}$", r"$4x$"),
                    (r"連立方程式 $\begin{cases}y=2x+1\\3x-y=1\end{cases}$ を解きなさい。", r"上を下に代入　$3x-(2x+1)=1$　$x=2$　$y=5$", r"$x=2,\ y=5$"),
                    ("120を素因数分解しなさい。", r"$120=2\times60=2\times2\times30=2\times2\times2\times15$", r"$2^3\times3\times5$"),
                    ("半径9cm、中心角200°のおうぎ形の弧の長さを求めなさい。", r"$2\pi\times9\times\dfrac{200}{360}=18\pi\times\dfrac59$", r"$10\pi$ cm")],
                kuno(38, 34))


def d6():
    q8 = Qr("(8)", "1つの外角が40°である正多角形は正何角形か答えなさい。", W(r"外角の和は $360^\circ$　$360^\circ\div40^\circ=9$"), A("正九角形", "w20"), 10)
    return page(6, [(C(r"-6+18\div(-3)"), r"$-6-6$", "$-12$"),
                    (C(r"5\times(-1)^3-(-2)^2"), r"$-5-4$", "$-9$"),
                    (C(r"4(a-2b)-(5a-3b)"), r"$4a-8b-5a+3b$", r"$-a-5b$"),
                    (C(r"\dfrac23x\times(-9xy)"), r"$-\dfrac{2\times9}{3}x^2y$", r"$-6x^2y$"),
                    (r"方程式 $\dfrac{2x-1}3=x-2$ を解きなさい。", r"両辺を3倍　$2x-1=3x-6$　$-x=-5$", r"$x=5$"),
                    (r"$a=-3$、$b=2$ のとき、$a^2b-2b$ の値を求めなさい。", r"$(-3)^2\times2-2\times2=18-4$", "14"),
                    ("半径4cm、面積が6πcm²のおうぎ形の中心角を求めなさい。", r"円の面積 $16\pi$　$\dfrac{6\pi}{16\pi}=\dfrac38$　$360^\circ\times\dfrac38$", "135°")],
                q8)


def d7():
    return page(7, [(C(r"(-5)\times(-3)-(-8)"), r"$15+8$", "23"),
                    (C(r"-2^2+(-6)\div(-2)"), r"$-4+3$", "$-1$"),
                    (C(r"\dfrac{5a-b}6-\dfrac{a+b}3"), r"$\dfrac{5a-b-2(a+b)}6=\dfrac{3a-3b}6$", r"$\dfrac{a-b}2$"),
                    (C(r"20x^3\div(-4x)"), r"$-\dfrac{20x^3}{4x}$", r"$-5x^2$"),
                    (r"連立方程式 $\begin{cases}4x-3y=18\\x+2y=-1\end{cases}$ を解きなさい。", r"下から $x=-1-2y$ を上に代入　$-4-8y-3y=18$<br>$-11y=22$　$y=-2$　$x=3$", r"$x=3,\ y=-2$"),
                    (r"比例式 $5:8=x:24$ を解きなさい。", r"外側の積＝内側の積　$8x=120$", r"$x=15$"),
                    ("半径3cm、中心角120°のおうぎ形の弧の長さと面積を求めなさい。", r"弧 $2\pi\times3\times\dfrac13$　面積 $\pi\times9\times\dfrac13$", r"$2\pi$ cm、$3\pi$ cm²")],
                tri(36, 81))


def d8():
    q8 = Qr("(8)", "内角の和が1800°である多角形は何角形か答えなさい。", W(r"$180^\circ\times(n-2)=1800^\circ$　$n-2=10$"), A("十二角形", "w20"), 10)
    return page(8, [(C(r"7-3\times(-2)^2"), r"$7-3\times4=7-12$", "$-5$"),
                    (C(r"1.5-(-0.5)\times4"), r"$1.5+2$", "3.5"),
                    (C(r"3(x^2-2x)-2(x^2-4x)"), r"$3x^2-6x-2x^2+8x$", r"$x^2+2x$"),
                    (C(r"12a^2b^2\div4ab\times(-a)"), r"$3ab\times(-a)$", r"$-3a^2b$"),
                    (r"等式 $\ell=2(a+b)$ を $b$ について解きなさい。", r"両辺を2でわる $\dfrac{\ell}2=a+b$　$a$ を移項", r"$b=\dfrac{\ell}2-a$"),
                    (r"$y$ は $x$ に反比例し、$x=-4$ のとき $y=6$ である。$y=-8$ のときの $x$ の値を求めなさい。", r"$a=xy=-4\times6=-24$　$-8=\dfrac{-24}x$　$x=\dfrac{-24}{-8}$", "3"),
                    ("半径8cm、中心角225°のおうぎ形の面積を求めなさい。", r"$\pi\times8^2\times\dfrac{225}{360}=64\pi\times\dfrac58$", r"$40\pi$ cm²")],
                q8)


def d9():
    return page(9, [(C(r"-4\times(-5)-(-3)^2"), r"$20-9$", "11"),
                    (C(r"-\dfrac56\div\left(-\dfrac{10}3\right)"), r"$\dfrac56\times\dfrac3{10}$", r"$\dfrac14$"),
                    (C(r"\dfrac{x-2y}3-\dfrac{2x-y}6"), r"$\dfrac{2(x-2y)-(2x-y)}6=\dfrac{-3y}6$", r"$-\dfrac y2$"),
                    (C(r"(-xy)^3\div x^2y"), r"$-\dfrac{x^3y^3}{x^2y}$", r"$-xy^2$"),
                    (r"連立方程式 $\begin{cases}\dfrac x2-\dfrac y3=1\\x+y=7\end{cases}$ を解きなさい。", r"上を6倍 $3x-2y=6$　下を2倍してたす $5x=20$<br>$x=4$　$y=3$", r"$x=4,\ y=3$"),
                    ("180を素因数分解しなさい。", r"$180=2\times90=2\times2\times45=2\times2\times3\times15$", r"$2^2\times3^2\times5$"),
                    ("半径9cm、弧の長さが5πcmのおうぎ形の中心角を求めなさい。", r"円周 $18\pi$　$\dfrac{5\pi}{18\pi}=\dfrac5{18}$　$360^\circ\times\dfrac5{18}$", "100°")],
                kuno(44, 47))


def d10():
    return page(10, [(C(r"(-2)^3\times\left(-\dfrac14\right)+(-3)"), r"$2-3$", "$-1$"),
                     (C(r"(-0.2)\times(-5)-3"), r"$1-3$", "$-2$"),
                     (C(r"2(3a-b)-3(a+2b)"), r"$6a-2b-3a-6b$", r"$3a-8b$"),
                     (C(r"-12x^2y\div3x\div(-2y)"), r"$\dfrac{12x^2y}{3x\times2y}$", r"$2x$"),
                     (r"方程式 $3(x+4)=5(x-2)$ を解きなさい。", r"$3x+12=5x-10$　$-2x=-22$", r"$x=11$"),
                     (r"$x=-\dfrac12$、$y=3$ のとき、$4x^2-xy$ の値を求めなさい。", r"$4\times\dfrac14-\left(-\dfrac12\right)\times3=1+\dfrac32$", r"$\dfrac52$"),
                     ("半径6cm、中心角240°のおうぎ形の弧の長さと面積を求めなさい。", r"弧 $2\pi\times6\times\dfrac23$　面積 $\pi\times36\times\dfrac23$", r"$8\pi$ cm、$24\pi$ cm²")],
                 tri(53, 58))


POINT = {
    1: "かけ算・わり算を先に。かっこをはずすときは前の数を全部の項にかける。連立方程式は「x＝」の形にできれば代入法が速い。",
    2: "−3² は −9、(−3)² は 9（累乗はどこまでにかかるかを見る）。分数の式は通分して分子をかっこに入れる。正n角形の外角は 360°÷n。",
    3: "ひく負の数は、たす正の数に。加減法は係数の絶対値をそろえる。等式の変形は「求める文字＝」の形にする。中心角は「全体の何分のいくつか」。",
    4: "小数の方程式は10倍・100倍して整数に。比例は y＝ax に代入して a を求める。n角形の内角の和は 180°×(n−2)。",
    5: "分数のかけ算は約分してから。代入法は（ ）をつけて代入する。素因数分解は小さい素数から順にわっていく。",
    6: "分数の方程式は分母の最小公倍数を両辺にかける。式の値は、負の数を代入するとき（ ）をつける。",
    7: "−2² は −4。比例式は「外側の積＝内側の積」。おうぎ形の弧と面積は、どちらも円の何分のいくつか（中心角/360）をかける。",
    8: "かっこの前のひき算に注意（−2(x²−4x)＝−2x²＋8x）。反比例は xy＝a（一定）。内角の和から n を求めるときは 180 でわって 2 をたす。",
    9: "わり算は逆数のかけ算に。(−xy)³ は −x³y³（−が3つで−）。分数の連立方程式は、まず分母をはらう。",
    10: "(−2)³＝−8。わり算が2つ続くときは、どちらも分母に入れてまとめて約分。平行線と三角形の角は、錯角で三角形の中に角を集める。",
}


def main():
    import pathlib
    from playwright.sync_api import sync_playwright
    from c2_jitsu_lib import build
    from c3_jitsu_test import OUT
    H.REC.clear()
    H.THEME.clear()
    prob = ""
    for i, f in enumerate([d1, d2, d3, d4, d5, d6, d7, d8, d9, d10], 1):
        H.CUR[0] = i
        prob += f()
    for d in range(1, 11):
        assert len(H.REC[d]) == 8, (d, len(H.REC[d]))
        H.REC[d].sort(key=lambda r: int(r[0].strip("()")))      # (8) は先に作るので番号順にならべ直す
    H.POINT.clear()
    H.POINT.update(POINT)
    kai = H.ans_pages([[1, 2, 3], [4, 5, 6], [7, 8], [9, 10]])
    cv = H.cover("実力テスト 大問1（計算・小問集合）の練習　10日分",
                 "1日1ページ8問：(1)(2) 数の計算　(3)(4) 文字式の計算　(5) 方程式・連立方程式　"
                 "(6) 素因数分解・式の値・比例と反比例など　(7) おうぎ形　(8) 平行線と角・多角形の角",
                 {d: "計算・方程式・おうぎ形・" + ("多角形の角" if d % 2 == 0 and d != 10 else "平行線と角") for d in range(1, 11)})
    with sync_playwright() as pw:
        br = pw.chromium.launch()
        for name, body in (("c2_fuyu_hw_d1", cv + prob + kai), ("c2_fuyu_hw_d1_ans", kai)):
            hp = pathlib.Path(f"/tmp/{name}.html")
            hp.write_text(build(body, "mondai"), encoding="utf-8")
            pg = br.new_page(viewport={"width": 794, "height": 1123})
            pg.goto(f"file://{hp}")
            pg.wait_for_selector("body[data-done]")
            pg.evaluate("document.fonts.ready")
            bad = pg.evaluate("""() => { const r = []; document.querySelectorAll('.page').forEach((p, i) => {
                if (p.scrollHeight > p.clientHeight + 1) r.push('ページ' + (i + 1) + ' はみ出し ' + (p.scrollHeight - p.clientHeight) + 'px'); }); return r; }""")
            if bad:
                print("!!", name, bad)
            pg.pdf(path=str(OUT / f"{name}.pdf"), format="A4", print_background=True, prefer_css_page_size=True)
            pg.close()
        br.close()


if __name__ == "__main__":
    main()
