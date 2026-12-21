"""中2 実力テスト対策（2年・1月）大問1 小問集合の予想問題 ⑨〜⑫（A4 4ページ＝4回分・作図なし）＋こたえ

  cd tools && python3 c2_jitsu_yosou_d1c.py

- 12/21 先生の依頼（中2KK 用）：「実力テスト大問1のプリントを PDF 4枚で」。
- 形は予想問題⑤〜⑧（c2_jitsu_yosou_d1b.py）と同じ：1ページ＝(1)〜(8) の小問（作図なし）。
  どの回にも「おうぎ形」「平行線と角（図）」「多角形の角」を入れた。①〜⑧と同じ問題はない（数を変えた）。
- ⑨⑩ は OK・KH・MS 用の c2_jitsu_yosou_mix1（1・2ページ目）でも使う。
- 出力：pdf/c2_jitsu_yosou_d1c.pdf と c2_jitsu_yosou_d1c_ans.pdf
"""
from fractions import Fraction as F

import sympy as sp

from c2_jitsu_lib import A, W, Q, make_header, run
from c2_jitsu_yosou_d1b import kunoji_svg, tri_par_svg, fig7, PAR

TAG = "実力テスト対策　2年・1月"
header = make_header(TAG)
x, y, a, b, S, h = sp.symbols("x y a b S h")

# ================= 答えの確認 =================
# ⑨
assert 6 - (-3) * (-4) == -6 and -5 ** 2 + (-4) ** 2 == -9
assert sp.expand(4 * (x - 2 * y) - (3 * x - 5 * y)) == x - 3 * y
assert sp.solve([5 * x + 2 * y - 1, 3 * x + 4 * y + 5], [x, y]) == {x: 1, y: -2}
assert 2 * 3 * 5 ** 2 == 150
assert 2 * sp.pi * 12 * F(150, 360) == 10 * sp.pi
assert 31 + 44 == 75 and 360 // 20 == 18
# ⑩
assert F(-20, -5) + (-7) == -3 and (-2) ** 2 * (-3) - (-1) ** 3 == -11
assert sp.simplify(15 * x ** 2 * y / (-5 * x) / (3 * y)) == -x
assert sp.solve(S - a * h / 2, a) == [2 * S / h]
assert F(-18, 3) == -6
assert sp.pi * 3 ** 2 * F(240, 360) == 6 * sp.pi
assert 180 - (52 + 66) == 62 and 1260 // 180 + 2 == 9
# ⑪
assert 3 * (-2) ** 3 + 10 == -14 and F(-2, 3) + F(1, 4) * (-2) == F(-7, 6)
assert sp.simplify((2 * a - b) / 3 - (a - 2 * b) / 2 - (a + 4 * b) / 6) == 0
assert sp.solve(3 * (x - 2) - (5 * x + 4), x) == [-5]
assert (2 * a ** 2 - a * b).subs({a: -2, b: 5}) == 18
assert F(5, 12) * 360 == 150
assert 42 + 39 == 81 and 180 - 360 // 6 == 120
# ⑫
assert -2 ** 2 - F(-6, 3) == -2 and F(3, 10) * (-4) - F(18, 10) == -3
assert sp.simplify(4 * a * (-3 * a * b) / (6 * b)) == -2 * a ** 2
assert sp.solve([2 * x - 3 * y - 13, y - (x - 5)], [x, y]) == {x: 2, y: -3}
assert sp.solve(3 * (x - 1) - 6 * 2, x) == [5]
assert sp.pi * 8 ** 2 * F(135, 360) == 24 * sp.pi
assert 180 - (64 + 49) == 67 and 180 - 360 // 5 == 108


def page(no, qs, q7, q8):
    return f"""<section class="page" style="display:flex;flex-direction:column">{header(f"大問1　小問集合　予想問題{'⑨⑩⑪⑫'[no - 9]}")}
<div class="lead">次の(1)〜(8)の問いに答えなさい。</div>
<div class="grid2" style="flex:1;grid-auto-rows:1fr;padding-bottom:4mm">{"".join(qs)}{q7}{q8}</div>
</section>"""


def kuno(t, b_):
    return fig7(PAR, kunoji_svg(t, b_), f"折れ曲がった点を通り ℓ に平行な直線をひく。錯角で上が{t}°、下が{b_}°<br>" + rf"$\angle x={t}^\circ+{b_}^\circ$", A(f"{t + b_}°", "w20"))


def tri(p, c):
    return fig7(PAR, tri_par_svg(p, c), rf"錯角で $\angle ABC={p}^\circ$<br>△ABCで　$\angle x=180^\circ-({p}^\circ+{c}^\circ)$", A(f"{180 - p - c}°", "w20"))


def p9():
    qs = [Q("(1)", r"$6-(-3)\times(-4)$ を計算しなさい。", W(r"$6-12$"), A("$-6$"), 10),
          Q("(2)", r"$-5^2+(-4)^2$ を計算しなさい。", W(r"$-25+16$"), A("$-9$"), 10),
          Q("(3)", r"$4(x-2y)-(3x-5y)$ を計算しなさい。", W(r"$4x-8y-3x+5y$"), A(r"$x-3y$"), 12),
          Q("(4)", r"連立方程式 $\begin{cases}5x+2y=1\\3x+4y=-5\end{cases}$ を解きなさい。",
            W(r"上を2倍してひく　$10x+4y=2$、$3x+4y=-5$<br>$7x=7$　$x=1$　$5+2y=1$　$y=-2$"), A(r"$x=1,\ y=-2$"), 16),
          Q("(5)", "150を素因数分解しなさい。", W(r"$150=2\times75=2\times3\times25=2\times3\times5\times5$"), A(r"$2\times3\times5^2$"), 12),
          Q("(6)", "半径12cm、中心角150°のおうぎ形の弧の長さを求めなさい。ただし、円周率はπとする。",
            W(r"$2\pi\times12\times\dfrac{150}{360}=24\pi\times\dfrac5{12}$"), A(r"$10\pi$ cm"), 14)]
    q8 = Q("(8)", "正二十角形の1つの外角の大きさを求めなさい。", W(r"外角の和はいつも $360^\circ$　$360^\circ\div20$"), A("18°", "w20"), 16)
    return page(9, qs, kuno(31, 44), q8)


def p10():
    qs = [Q("(1)", r"$-20\div(-5)+(-7)$ を計算しなさい。", W(r"$4-7$"), A("$-3$"), 10),
          Q("(2)", r"$(-2)^2\times(-3)-(-1)^3$ を計算しなさい。", W(r"$4\times(-3)-(-1)=-12+1$"), A("$-11$"), 10),
          Q("(3)", r"$15x^2y\div(-5x)\div3y$ を計算しなさい。", W(r"$-\dfrac{15x^2y}{5x\times3y}$"), A(r"$-x$"), 12),
          Q("(4)", r"等式 $S=\dfrac12ah$ を $a$ について解きなさい。", W(r"両辺を入れかえて2倍　$ah=2S$　両辺を $h$ でわる"), A(r"$a=\dfrac{2S}h$"), 14),
          Q("(5)", r"$y$ は $x$ に反比例し、$x=-2$ のとき $y=9$ である。$x=3$ のときの $y$ の値を求めなさい。",
            W(r"$y=\dfrac ax$ に代入　$9=\dfrac a{-2}$　$a=-18$　$y=\dfrac{-18}3$"), A("$-6$"), 14),
          Q("(6)", "半径3cm、中心角240°のおうぎ形の面積を求めなさい。ただし、円周率はπとする。",
            W(r"$\pi\times3^2\times\dfrac{240}{360}=9\pi\times\dfrac23$"), A(r"$6\pi$ cm²"), 14)]
    q8 = Q("(8)", "内角の和が1260°である多角形は何角形か答えなさい。",
           W(r"$180^\circ\times(n-2)=1260^\circ$　$n-2=7$"), A("九角形", "w20"), 16)
    return page(10, qs, tri(52, 66), q8)


def p11():
    qs = [Q("(1)", r"$3\times(-2)^3+10$ を計算しなさい。", W(r"$3\times(-8)+10=-24+10$"), A("$-14$"), 10),
          Q("(2)", r"$-\dfrac23+\dfrac14\times(-2)$ を計算しなさい。", W(r"$-\dfrac23-\dfrac12=-\dfrac46-\dfrac36$"), A(r"$-\dfrac76$"), 10),
          Q("(3)", r"$\dfrac{2a-b}3-\dfrac{a-2b}2$ を計算しなさい。", W(r"$\dfrac{2(2a-b)-3(a-2b)}6=\dfrac{4a-2b-3a+6b}6$"), A(r"$\dfrac{a+4b}6$"), 14),
          Q("(4)", r"方程式 $3(x-2)=5x+4$ を解きなさい。", W(r"$3x-6=5x+4$　$-2x=10$"), A(r"$x=-5$"), 12),
          Q("(5)", r"$a=-2$、$b=5$ のとき、$2a^2-ab$ の値を求めなさい。", W(r"$2\times(-2)^2-(-2)\times5=8+10$"), A("18"), 12),
          Q("(6)", "半径6cm、弧の長さが5πcmのおうぎ形の中心角を求めなさい。",
            W(r"円周は $2\pi\times6=12\pi$　弧は円周の $\dfrac{5\pi}{12\pi}=\dfrac5{12}$　$360^\circ\times\dfrac5{12}$"), A("150°"), 14)]
    q8 = Q("(8)", "正六角形の1つの内角の大きさを求めなさい。",
           W(r"外角は $360^\circ\div6=60^\circ$　内角 $180^\circ-60^\circ$"), A("120°", "w20"), 16)
    return page(11, qs, kuno(42, 39), q8)


def p12():
    qs = [Q("(1)", r"$-2^2-(-6)\div3$ を計算しなさい。", W(r"$-4-(-2)=-4+2$"), A("$-2$"), 10),
          Q("(2)", r"$0.3\times(-4)-1.8$ を計算しなさい。", W(r"$-1.2-1.8$"), A("$-3$"), 10),
          Q("(3)", r"$4a\times(-3ab)\div6b$ を計算しなさい。", W(r"$-\dfrac{4a\times3ab}{6b}$"), A(r"$-2a^2$"), 12),
          Q("(4)", r"連立方程式 $\begin{cases}2x-3y=13\\y=x-5\end{cases}$ を解きなさい。",
            W(r"下を上に代入　$2x-3(x-5)=13$　$-x+15=13$　$x=2$<br>$y=2-5=-3$"), A(r"$x=2,\ y=-3$"), 16),
          Q("(5)", r"比例式 $(x-1):6=2:3$ を解きなさい。", W(r"外側の積＝内側の積　$3(x-1)=12$　$x-1=4$"), A(r"$x=5$"), 12),
          Q("(6)", "半径8cm、中心角135°のおうぎ形の面積を求めなさい。ただし、円周率はπとする。",
            W(r"$\pi\times8^2\times\dfrac{135}{360}=64\pi\times\dfrac38$"), A(r"$24\pi$ cm²"), 14)]
    q8 = Q("(8)", "正五角形の1つの内角の大きさを求めなさい。",
           W(r"外角は $360^\circ\div5=72^\circ$　内角 $180^\circ-72^\circ$<br>（内角の和 $180^\circ\times3=540^\circ$、$540^\circ\div5$ でもよい）"), A("108°", "w20"), 16)
    return page(12, qs, tri(64, 49), q8)


def body():
    return p9() + p10() + p11() + p12()


JOBS = [("c2_jitsu_yosou_d1c", body)]

if __name__ == "__main__":
    run(JOBS)
