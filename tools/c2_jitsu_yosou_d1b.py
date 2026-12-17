"""中2 実力テスト対策（2年・1月）大問1 小問集合の予想問題 ⑤〜⑧（A4 4ページ＝4回分・作図なし）＋こたえ

  cd tools && python3 c2_jitsu_yosou_d1b.py

- 12/17 先生の依頼（中2の KK・OK・MS 用）：「実力テストの大問1の問題プリントを4ページで。作図は今回の範囲に入っていないのでなし」。
- 形は予想問題①〜④（c2_jitsu_yosou_d1.py）と同じ：1ページ＝(1)〜(8) の小問。(8) の作図のかわりに、多角形の角の問題を入れた。
- 今年の範囲（基本的な計算・円・平行線と角）に合わせ、どの回にも「おうぎ形」と「平行線と角（図）」と「多角形の角」を入れた。
  ①〜④と同じ問題はない（数を変えた）。答えは assert で確かめ、角の図は実際の角度で描く。
- 出力：pdf/c2_jitsu_yosou_d1b.pdf と c2_jitsu_yosou_d1b_ans.pdf
"""
import math
from fractions import Fraction as F

import sympy as sp

from c2_jitsu_lib import A, W, Q, T, L, make_header, svg, run
from c2_jitsu_yosou_d1 import P, angdeg, amark, xmark, inter, parallel_frame, chk

TAG = "実力テスト対策　2年・1月"
header = make_header(TAG)
x, y, a, b = sp.symbols("x y a b")

# ================= 答えの確認 =================
# ⑤
assert -9 - (-3) * 4 == 3 and (-2) ** 3 + 3 ** 2 == 1
assert sp.expand(3 * (2 * a - b) - 2 * (a - 4 * b)) == 4 * a + 5 * b
assert sp.solve([3 * x + 2 * y - 4, x - y - 3], [x, y]) == {x: 2, y: -1}
assert 2 * 3 ** 2 * 7 == 126
assert 2 * sp.pi * 4 * F(135, 360) == 3 * sp.pi
assert 28 + 46 == 74
assert 180 - 360 // 12 == 150
# ⑥
assert F(12, -4) - (-5) == 2 and -3 ** 2 * F(2, 3) == -6
assert sp.simplify(12 * a * b ** 2 / (-3 * b) * 2 * a) == -8 * a ** 2 * b
assert sp.solve(3 * x - 2 * y - 6, y) == [sp.Rational(3, 2) * x - 3]
assert F(10, -4) * 6 == -15
assert sp.pi * 10 ** 2 * F(72, 360) == 20 * sp.pi
assert 180 - (48 + 75) == 57
assert 180 * (7 - 2) == 900
# ⑦
assert -4 + 6 * F(-1, 2) == -7 and F((-6) ** 2, -4) == -9
assert sp.simplify((x + 2) / 3 - (x - 1) / 2 - (-x + 7) / 6) == 0
assert sp.solve(x / 3 - 1 - (x + 5) / 4, x) == [27]
assert (-12 * x ** 2 * y ** 2 / (4 * x * y)).subs({x: -3, y: 2}) == 18
assert F(12, 36) * 360 == 120
assert 37 + 52 == 89
assert 360 // 24 == 15
# ⑧
assert -15 + (-3) * (-2) ** 2 == -27 and F(3, 4) / F(-9, 8) == F(-2, 3)
assert sp.simplify((-3 * x) ** 2 * 2 * y / (6 * x * y)) == 3 * x
assert sp.solve([4 * x + 3 * y - 1, 3 * x - 2 * y + 12], [x, y]) == {x: -2, y: 3}
assert F(4 * 15, 6) == 10
assert sp.pi * 5 ** 2 * F(216, 360) == 15 * sp.pi
assert 180 - (70 + 45) == 65
assert 360 / (180 - 135) == 8


# ================= 図（予想問題①〜④の図を、数を変えて使う） =================
def kunoji_svg(top, bot):
    """ℓ∥m、くの字：上 top°・下 bot° → x＝top＋bot"""
    w, y1, y2 = 220, 22, 122
    A_ = (40, y1)
    my = (y1 + y2) / 2
    Pp = (A_[0] + (my - y1) / math.tan(math.radians(top)), my)
    B_ = (Pp[0] - (y2 - my) / math.tan(math.radians(bot)), y2)
    s = parallel_frame(w, y1, y2) + L(A_, Pp) + L(Pp, B_)
    s += amark(A_, -top, 0, 26, f"{top}°", 38) + amark(B_, 0, bot, 24, f"{bot}°", 36)
    s += xmark(Pp, angdeg(Pp, B_), angdeg(Pp, A_), 12, 24)
    chk(Pp, A_, B_, top + bot)
    return svg(w, 140, s, 0, 0)


def tri_par_svg(p, c):
    """ℓ∥m、A は ℓ 上、B・C は m 上。ℓ と AB の角 p°、∠ACB＝c°、x＝∠BAC＝180−p−c"""
    w, y1, y2 = 220, 20, 120
    xa = 180 - p - c
    A_ = (100, y1)
    B_ = inter(A_, 180 + p, (0, y2), 0)
    C_ = inter(A_, 180 + p + xa, (0, y2), 0)
    s = parallel_frame(w, y1, y2) + L(A_, B_) + L(A_, C_)
    s += amark(A_, 180, 180 + p, 22, f"{p}°", 34) + amark(C_, angdeg(C_, A_), 180, 20, f"{c}°", 32)
    s += xmark(A_, angdeg(A_, B_), angdeg(A_, C_), 14, 26)
    s += T(A_[0], A_[1] - 6, "A") + T(B_[0] - 2, B_[1] + 15, "B") + T(C_[0] + 2, C_[1] + 15, "C")
    chk(C_, A_, B_, c)
    chk(A_, B_, C_, xa)
    return svg(w, 140, s, 0, -4)


def fig7(text, fig, work, ans):
    return ('<div class="q"><div class="qt"><span class="no">(7)</span>' + text + '</div>'
            f'<div class="flex"><div class="grow">{W(work)}</div><div class="fig">{fig}</div></div>'
            f'<div class="al">答　{ans}</div></div>')


PAR = r"右の図で、$\ell\parallel m$ のとき、$\angle x$ の大きさを求めなさい。"


def page(no, qs, q7, q8):
    # 作図がないぶん、4段をページの下まで同じ高さにのばして計算スペースを広くする
    return f"""<section class="page" style="display:flex;flex-direction:column">{header(f"大問1　小問集合　予想問題{'⑤⑥⑦⑧'[no - 5]}")}
<div class="lead">次の(1)〜(8)の問いに答えなさい。</div>
<div class="grid2" style="flex:1;grid-auto-rows:1fr;padding-bottom:4mm">{"".join(qs)}{q7}{q8}</div>
</section>"""


def p5():
    qs = [Q("(1)", r"$-9-(-3)\times4$ を計算しなさい。", W(r"$-9+12$"), A("3"), 10),
          Q("(2)", r"$(-2)^3+3^2$ を計算しなさい。", W(r"$-8+9$"), A("1"), 10),
          Q("(3)", r"$3(2a-b)-2(a-4b)$ を計算しなさい。", W(r"$6a-3b-2a+8b$"), A(r"$4a+5b$"), 12),
          Q("(4)", r"連立方程式 $\begin{cases}3x+2y=4\\x-y=3\end{cases}$ を解きなさい。",
            W(r"下を2倍してたす　$3x+2y=4$、$2x-2y=6$<br>$5x=10$　$x=2$　$2-y=3$　$y=-1$"), A(r"$x=2,\ y=-1$"), 16),
          Q("(5)", "126を素因数分解しなさい。", W(r"$126=2\times63=2\times3\times21=2\times3\times3\times7$"), A(r"$2\times3^2\times7$"), 12),
          Q("(6)", "半径4cm、中心角135°のおうぎ形の弧の長さを求めなさい。ただし、円周率はπとする。",
            W(r"$2\pi\times4\times\dfrac{135}{360}=8\pi\times\dfrac38$"), A(r"$3\pi$ cm"), 14)]
    q7 = fig7(PAR, kunoji_svg(28, 46), "折れ曲がった点を通り ℓ に平行な直線をひく。錯角で上が28°、下が46°<br>" + r"$\angle x=28^\circ+46^\circ$", A("74°", "w20"))
    q8 = Q("(8)", "正十二角形の1つの内角の大きさを求めなさい。",
           W(r"外角は $360^\circ\div12=30^\circ$　内角 $180^\circ-30^\circ$<br>（内角の和 $180^\circ\times10=1800^\circ$、$1800^\circ\div12$ でもよい）"), A("150°", "w20"), 16)
    return page(5, qs, q7, q8)


def p6():
    qs = [Q("(1)", r"$12\div(-4)-(-5)$ を計算しなさい。", W(r"$-3+5$"), A("2"), 10),
          Q("(2)", r"$-3^2\times\dfrac23$ を計算しなさい。", W(r"$-3^2=-9$　$-9\times\dfrac23$"), A("$-6$"), 10),
          Q("(3)", r"$12ab^2\div(-3b)\times2a$ を計算しなさい。", W(r"$-\dfrac{12ab^2\times2a}{3b}$"), A(r"$-8a^2b$"), 12),
          Q("(4)", r"等式 $3x-2y=6$ を $y$ について解きなさい。", W(r"$-2y=-3x+6$　両辺を $-2$ でわる"),
            A(r"$y=\dfrac32x-3$"), 14),
          Q("(5)", r"$y$ は $x$ に比例し、$x=-4$ のとき $y=10$ である。$x=6$ のときの $y$ の値を求めなさい。",
            W(r"$y=ax$ に代入　$10=-4a$　$a=-\dfrac52$　$y=-\dfrac52\times6$"), A("$-15$"), 14),
          Q("(6)", "半径10cm、中心角72°のおうぎ形の面積を求めなさい。ただし、円周率はπとする。",
            W(r"$\pi\times10^2\times\dfrac{72}{360}=100\pi\times\dfrac15$"), A(r"$20\pi$ cm²"), 14)]
    q7 = fig7(PAR, tri_par_svg(48, 75), r"錯角で $\angle ABC=48^\circ$<br>△ABCで　$\angle x=180^\circ-(48^\circ+75^\circ)$", A("57°", "w20"))
    q8 = Q("(8)", "七角形の内角の和を求めなさい。",
           W(r"$n$ 角形の内角の和は $180^\circ\times(n-2)$<br>$180^\circ\times(7-2)=180^\circ\times5$"), A("900°", "w20"), 16)
    return page(6, qs, q7, q8)


def p7():
    qs = [Q("(1)", r"$-4+6\times\left(-\dfrac12\right)$ を計算しなさい。", W(r"$-4-3$"), A("$-7$"), 10),
          Q("(2)", r"$(-6)^2\div(-4)$ を計算しなさい。", W(r"$36\div(-4)$"), A("$-9$"), 10),
          Q("(3)", r"$\dfrac{x+2}3-\dfrac{x-1}2$ を計算しなさい。", W(r"$\dfrac{2(x+2)-3(x-1)}6=\dfrac{2x+4-3x+3}6$"), A(r"$\dfrac{-x+7}6$"), 14),
          Q("(4)", r"方程式 $\dfrac x3-1=\dfrac{x+5}4$ を解きなさい。", W(r"両辺を12倍　$4x-12=3x+15$"), A(r"$x=27$"), 14),
          Q("(5)", r"$x=-3$、$y=2$ のとき、$-12x^2y^2\div4xy$ の値を求めなさい。", W(r"先に式を簡単にする　$-3xy=-3\times(-3)\times2$"), A("18"), 12),
          Q("(6)", "半径6cm、面積が12πcm²のおうぎ形の中心角を求めなさい。",
            W(r"円の面積は $\pi\times6^2=36\pi$　$\dfrac{12\pi}{36\pi}=\dfrac13$　$360^\circ\times\dfrac13$"), A("120°"), 14)]
    q7 = fig7(PAR, kunoji_svg(37, 52), "折れ曲がった点を通り ℓ に平行な直線をひく。錯角で上が37°、下が52°<br>" + r"$\angle x=37^\circ+52^\circ$", A("89°", "w20"))
    q8 = Q("(8)", "1つの外角が24°である正多角形は正何角形か答えなさい。",
           W(r"外角の和はいつも $360^\circ$　$360^\circ\div24^\circ=15$"), A("正十五角形", "w20"), 16)
    return page(7, qs, q7, q8)


def p8():
    qs = [Q("(1)", r"$-15+(-3)\times(-2)^2$ を計算しなさい。", W(r"$-15+(-3)\times4=-15-12$"), A("$-27$"), 10),
          Q("(2)", r"$\dfrac34\div\left(-\dfrac98\right)$ を計算しなさい。", W(r"$\dfrac34\times\left(-\dfrac89\right)$"), A(r"$-\dfrac23$"), 10),
          Q("(3)", r"$(-3x)^2\times2y\div6xy$ を計算しなさい。", W(r"$\dfrac{9x^2\times2y}{6xy}$"), A(r"$3x$"), 12),
          Q("(4)", r"連立方程式 $\begin{cases}4x+3y=1\\3x-2y=-12\end{cases}$ を解きなさい。",
            W(r"上を2倍、下を3倍してたす　$8x+6y=2$、$9x-6y=-36$<br>$17x=-34$　$x=-2$　$-8+3y=1$　$y=3$"), A(r"$x=-2,\ y=3$"), 16),
          Q("(5)", r"比例式 $4:x=6:15$ を解きなさい。", W(r"外側の積＝内側の積　$6x=60$"), A(r"$x=10$"), 12),
          Q("(6)", "半径5cm、中心角216°のおうぎ形の面積を求めなさい。ただし、円周率はπとする。",
            W(r"$\pi\times5^2\times\dfrac{216}{360}=25\pi\times\dfrac35$"), A(r"$15\pi$ cm²"), 14)]
    q7 = fig7(PAR, tri_par_svg(70, 45), r"錯角で $\angle ABC=70^\circ$<br>△ABCで　$\angle x=180^\circ-(70^\circ+45^\circ)$", A("65°", "w20"))
    q8 = Q("(8)", "1つの内角が135°である正多角形は正何角形か答えなさい。",
           W(r"外角は $180^\circ-135^\circ=45^\circ$　$360^\circ\div45^\circ=8$"), A("正八角形", "w20"), 16)
    return page(8, qs, q7, q8)


def body():
    return p5() + p6() + p7() + p8()


JOBS = [("c2_jitsu_yosou_d1b", body)]

if __name__ == "__main__":
    run(JOBS)
