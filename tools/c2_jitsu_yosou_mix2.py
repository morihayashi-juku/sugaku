"""中2 実力テスト対策（2年・1月）予想問題ミックス②（A4 4ページ）＋こたえ ― KH 用（金 12/25）

  cd tools && python3 c2_jitsu_yosou_mix2.py

- 12/25 先生の依頼：「KH の数学のプリントを PDF 4枚で。1・2ページは大問1の問題、3・4は平面図形と空間図形」。
- 1・2ページ目＝大問1 予想問題⑬⑭（⑤〜⑫ と同じ形・作図なし。①〜⑫・冬休みの宿題と同じ問題はない）。
- 3ページ目＝平面図形（合同の証明：たこ形の穴うめ（3組の辺）・二等辺三角形で証明を書く（2組の辺とその間の角）＋角度）。
- 4ページ目＝空間図形（三角柱の位置関係・体積・表面積、回転体（円錐）、半球）。
- 出力：pdf/c2_jitsu_yosou_mix2.pdf と c2_jitsu_yosou_mix2_ans.pdf
"""
import math
from fractions import Fraction as F

import sympy as sp

from c2_jitsu_lib import A, W, BX, Q, T, L, lines, right_mark, make_header, svg, poly, run
from c2_jitsu_yosou_d1 import P, angdeg, amark, xmark, inter, parallel_frame, chk
from c2_jitsu_yosou_d1b import tri_par_svg, fig7, PAR

TAG = "実力テスト対策　2年・1月"
header = make_header(TAG)
x, y, a, b = sp.symbols("x y a b")

# ================= 答えの確認 =================
# ⑬
assert -8 - (-2) * 5 == 2 and (-4) ** 2 - 3 ** 3 == -11
assert sp.expand(2 * (5 * x - y) - 3 * (2 * x + 3 * y)) == 4 * x - 11 * y
assert sp.solve([2 * x + 3 * y - 5, 4 * x - y - 17], [x, y]) == {x: 4, y: -1}
assert 2 ** 2 * 3 * 11 == 132
assert 2 * sp.pi * 15 * F(96, 360) == 8 * sp.pi
assert 36 + 43 == 79 and 180 - 360 // 15 == 156
# ⑭
assert F(14, -7) - (-9) == 7 and -3 ** 2 * 2 - (-2) ** 3 == -10
assert sp.simplify(8 * a ** 2 * b / (-2 * a * b) * (-3 * b)) == 12 * a * b
assert sp.solve(5 * x - 4 * y - 20, y) == [sp.Rational(5, 4) * x - 5]
assert F(3 * -8, -6) == 4
assert sp.pi * 5 ** 2 * F(72, 360) == 5 * sp.pi
assert 180 - (54 + 71) == 55 and 1620 // 180 + 2 == 11
# 平面図形
assert F(360 - (80 + 50), 2) == 115
assert (180 - 40) // 2 == 70 and 180 - (70 + 25) == 85 and 180 - 25 * 2 == 130
# 空間図形
assert 6 ** 2 + 8 ** 2 == 10 ** 2 and F(6 * 8, 2) * 7 == 168 and 24 * 2 + (6 + 8 + 10) * 7 == 216
assert 9 ** 2 + 12 ** 2 == 15 ** 2 and F(1, 3) * 81 * 12 == 324 and F(360 * 9, 15) == 216
assert 81 + 15 * 9 == 216
assert F(4, 3) * 6 ** 3 / 2 == 144 and 4 * 36 // 2 + 36 == 108


# ================= 大問1 =================
def page(no, qs, q7, q8):
    return f"""<section class="page" style="display:flex;flex-direction:column">{header(f"大問1　小問集合　予想問題{'⑬⑭'[no - 13]}")}
<div class="lead">次の(1)〜(8)の問いに答えなさい。</div>
<div class="grid2" style="flex:1;grid-auto-rows:1fr;padding-bottom:4mm">{"".join(qs)}{q7}{q8}</div>
</section>"""


def p13():
    qs = [Q("(1)", r"$-8-(-2)\times5$ を計算しなさい。", W(r"$-8+10$"), A("2"), 10),
          Q("(2)", r"$(-4)^2-3^3$ を計算しなさい。", W(r"$16-27$"), A("$-11$"), 10),
          Q("(3)", r"$2(5x-y)-3(2x+3y)$ を計算しなさい。", W(r"$10x-2y-6x-9y$"), A(r"$4x-11y$"), 12),
          Q("(4)", r"連立方程式 $\begin{cases}2x+3y=5\\4x-y=17\end{cases}$ を解きなさい。",
            W(r"下を3倍してたす　$2x+3y=5$、$12x-3y=51$<br>$14x=56$　$x=4$　$16-y=17$　$y=-1$"), A(r"$x=4,\ y=-1$"), 16),
          Q("(5)", "132を素因数分解しなさい。", W(r"$132=2\times66=2\times2\times33=2\times2\times3\times11$"), A(r"$2^2\times3\times11$"), 12),
          Q("(6)", "半径15cm、中心角96°のおうぎ形の弧の長さを求めなさい。ただし、円周率はπとする。",
            W(r"$2\pi\times15\times\dfrac{96}{360}=30\pi\times\dfrac4{15}$"), A(r"$8\pi$ cm"), 14)]
    q7 = fig7(PAR, kunoji_svg(36, 43), "折れ曲がった点を通り ℓ に平行な直線をひく。錯角で上が36°、下が43°<br>" + r"$\angle x=36^\circ+43^\circ$", A("79°", "w20"))
    q8 = Q("(8)", "正十五角形の1つの内角の大きさを求めなさい。",
           W(r"外角は $360^\circ\div15=24^\circ$　内角 $180^\circ-24^\circ$"), A("156°", "w20"), 16)
    return page(13, qs, q7, q8)


def p14():
    qs = [Q("(1)", r"$14\div(-7)-(-9)$ を計算しなさい。", W(r"$-2+9$"), A("7"), 10),
          Q("(2)", r"$-3^2\times2-(-2)^3$ を計算しなさい。", W(r"$-9\times2-(-8)=-18+8$"), A("$-10$"), 10),
          Q("(3)", r"$8a^2b\div(-2ab)\times(-3b)$ を計算しなさい。", W(r"$\dfrac{8a^2b\times3b}{2ab}$"), A(r"$12ab$"), 12),
          Q("(4)", r"等式 $5x-4y=20$ を $y$ について解きなさい。", W(r"$-4y=-5x+20$　両辺を $-4$ でわる"), A(r"$y=\dfrac54x-5$"), 14),
          Q("(5)", r"$y$ は $x$ に反比例し、$x=3$ のとき $y=-8$ である。$x=-6$ のときの $y$ の値を求めなさい。",
            W(r"$y=\dfrac ax$ に代入　$-8=\dfrac a3$　$a=-24$　$y=\dfrac{-24}{-6}$"), A("4"), 14),
          Q("(6)", "半径5cm、中心角72°のおうぎ形の面積を求めなさい。ただし、円周率はπとする。",
            W(r"$\pi\times5^2\times\dfrac{72}{360}=25\pi\times\dfrac15$"), A(r"$5\pi$ cm²"), 14)]
    q7 = fig7(PAR, tri_par_svg(54, 71), r"錯角で $\angle ABC=54^\circ$<br>△ABCで　$\angle x=180^\circ-(54^\circ+71^\circ)$", A("55°", "w20"))
    q8 = Q("(8)", "内角の和が1620°である多角形は何角形か答えなさい。",
           W(r"$180^\circ\times(n-2)=1620^\circ$　$n-2=9$"), A("十一角形", "w20"), 16)
    return page(14, qs, q7, q8)


# ================= 図 =================
def kunoji_svg(top, bot):
    """ℓ∥m、くの字：上 top°・下 bot°。d1b の図と同じ形で、x の文字を角の内側（左）に書く"""
    y1, y2 = 22, 122
    A_ = (40, y1)
    my = (y1 + y2) / 2
    V = (A_[0] + (my - y1) / math.tan(math.radians(top)), my)
    B_ = (V[0] - (y2 - my) / math.tan(math.radians(bot)), y2)
    s = parallel_frame(220, y1, y2) + L(A_, V) + L(V, B_)
    s += amark(A_, -top, 0, 26, f"{top}°", 38) + amark(B_, 0, bot, 24, f"{bot}°", 36)
    s += xmark(V, angdeg(V, A_), angdeg(V, B_), 12, 24)
    chk(V, A_, B_, top + bot)
    return svg(220, 140, s)


def tako_svg():
    """AB＝AD、BC＝DC。∠BAD＝80°、∠BCD＝50°（実際の角度で描く）"""
    A_ = (95, 18)
    B_, D_ = P(A_, 85, 270 - 40), P(A_, 85, 270 + 40)
    C_ = (95, B_[1] + (95 - B_[0]) / math.tan(math.radians(25)))
    chk(A_, B_, D_, 80)
    chk(C_, D_, B_, 50)
    chk(B_, A_, C_, 115)
    s = poly([A_, B_, C_, D_]) + L(A_, C_)
    s += T(95, 12, "A") + T(B_[0] - 9, B_[1] + 4, "B") + T(95, C_[1] + 14, "C") + T(D_[0] + 9, D_[1] + 4, "D")
    return svg(190, C_[1] + 20, s)


def nito_svg():
    """AB＝AC（∠A＝40°）、BD＝CE、∠DCB＝∠EBC＝25°、F は BE と CD の交点"""
    B_, C_ = (25, 178), (145, 178)
    A_ = inter(B_, 70, C_, 110)
    D_ = inter(B_, 70, C_, 180 - 25)
    E_ = inter(C_, 110, B_, 25)
    F_ = inter(B_, 25, C_, 180 - 25)
    assert math.isclose(math.dist(B_, D_), math.dist(C_, E_))
    chk(A_, B_, C_, 40)
    chk(D_, B_, C_, 85)
    chk(F_, B_, C_, 130)
    s = poly([A_, B_, C_]) + L(B_, E_) + L(C_, D_)
    s += T(A_[0], A_[1] - 5, "A") + T(B_[0] - 8, B_[1] + 10, "B") + T(C_[0] + 8, C_[1] + 10, "C")
    s += T(D_[0] - 9, D_[1] + 2, "D") + T(E_[0] + 9, E_[1] + 2, "E") + T(F_[0], F_[1] - 7, "F")
    return svg(170, 194 - (A_[1] - 20), s, 0, A_[1] - 20)


def prism_svg():
    """三角柱 ABC-DEF（∠ABC＝90°）。A・D が奥"""
    h = 92
    A_, B_, C_ = (88, 22), (34, 54), (160, 54)
    D_, E_, F_ = [(p[0], p[1] + h) for p in (A_, B_, C_)]
    s = poly([A_, B_, C_], 1.3) + L(B_, E_, 1.3) + L(C_, F_, 1.3) + L(E_, F_, 1.3)
    s += L(A_, D_, 1.1, True) + L(D_, E_, 1.1, True) + L(D_, F_, 1.1, True)
    k = math.dist(A_, B_)
    s += right_mark(B_, ((A_[0] - B_[0]) / k, (A_[1] - B_[1]) / k), (1, 0), 9)
    s += T(88, 16, "A") + T(24, 55, "B") + T(170, 55, "C") + T(97, 110, "D") + T(24, 152, "E") + T(170, 152, "F")
    s += T(46, 32, "6cm", "sm") + T(122, 65, "8cm", "sm") + T(138, 32, "10cm", "sm") + T(20, 104, "7cm", "sm")
    return svg(190, 160, s)


def kaiten_svg():
    """直角三角形ABC（∠B＝90°、AB＝12・BC＝9・CA＝15）と回転の軸 ℓ（AB）"""
    k = 9
    B_ = (45, 142)
    A_, C_ = (45, B_[1] - 12 * k), (45 + 9 * k, B_[1])
    s = L((45, 8), (45, 164), 1) + poly([A_, B_, C_], 1.4, "#eee") + right_mark(B_, (1, 0), (0, -1), 9)
    s += T(52, 14, '<tspan class="ax">ℓ</tspan>') + T(34, A_[1] + 4, "A") + T(34, B_[1] + 6, "B") + T(C_[0] + 9, C_[1] + 6, "C")
    s += T(27, 92, "12cm", "sm") + T(86, 156, "9cm", "sm") + T(104, 84, "15cm", "sm")
    return svg(145, 168, s)


# ================= 平面図形・空間図形 =================
def p3():
    pf = ("（証明）△ABCと△ADCにおいて<br>"
          f"仮定から　AB＝{BX('ア', 'AD')}　…①　　　BC＝{BX('イ', 'DC')}　…②<br>"
          f"共通な辺だから　AC＝{BX('ウ', 'AC')}　…③<br>"
          f"①、②、③より、{BX('エ', '3組の辺')}がそれぞれ等しいから　△ABC≡△{BX('オ', 'ADC')}<br>"
          f"合同な図形の対応する角は等しいから　∠ABC＝∠{BX('カ', 'ADC')}")
    ans2 = ("（証明）△DBCと△ECBにおいて<br>"
            "仮定から　DB＝EC　…①<br>"
            "共通な辺だから　BC＝CB　…②<br>"
            "AB＝ACで、二等辺三角形の底角は等しいから　∠DBC＝∠ECB　…③<br>"
            "①、②、③より、2組の辺とその間の角がそれぞれ等しいから<br>"
            "△DBC≡△ECB")
    return f"""<section class="page" style="display:flex;flex-direction:column">{header("平面図形　合同の証明と角")}
<div class="flex"><div class="grow">
<div class="lead"><b>1</b>　右の図の四角形ABCDは、AB＝AD、BC＝DC である。次の(1)、(2)の問いに答えなさい。</div>
<div class="qt"><span class="no">(1)</span>∠ABC＝∠ADC であることを、次のように証明した。□にあてはまる記号やことばを書きなさい。</div>
<div class="frame" style="line-height:2.15">{pf}</div>
</div><div class="fig">{tako_svg()}</div></div>
{Q("(2)", "∠BAD＝80°、∠BCD＝50° のとき、∠ABC の大きさを求めなさい。", W(r"四角形の内角の和は360°。(1)より ∠ABC＝∠ADC だから　$(360^\circ-80^\circ-50^\circ)\div2$"), A("115°", "w20"), 15)}
<div class="flex" style="margin-top:3mm"><div class="grow">
<div class="lead"><b>2</b>　右の図の△ABCは、AB＝AC の二等辺三角形である。辺AB、AC上に、BD＝CE となる点D、Eをそれぞれとり、BEとCDの交点をFとする。次の(1)〜(3)の問いに答えなさい。</div>
<div class="qt"><span class="no">(1)</span>△DBC≡△ECB であることを証明しなさい。</div>
</div><div class="fig">{nito_svg()}</div></div>
{lines(ans2, 56)}
<div class="grid2" style="flex:1;margin-top:2mm">
{Q("(2)", "∠A＝40°、∠DCB＝25° のとき、∠BDC の大きさを求めなさい。", W(r"$\angle ABC=(180^\circ-40^\circ)\div2=70^\circ$<br>△DBCで　$180^\circ-(70^\circ+25^\circ)$"), A("85°", "w20"), 14)}
{Q("(3)", "(2)のとき、∠BFC の大きさを求めなさい。", W(r"(1)より ∠EBC＝∠DCB＝25°<br>△FBCで　$180^\circ-25^\circ\times2$"), A("130°", "w20"), 14)}
</div>
</section>"""


def p4():
    return f"""<section class="page" style="display:flex;flex-direction:column">{header("空間図形　位置関係・体積など")}
<div class="flex"><div class="grow">
<div class="lead"><b>1</b>　右の図は、∠ABC＝90° の直角三角形ABCを底面とする三角柱である。次の(1)〜(5)の問いに答えなさい。</div>
{Q("(1)", "辺BEとねじれの位置にある辺をすべて答えなさい。", W("BEと平行でなく、交わらない辺"), A("辺AC、辺DF", "w30"), 7)}
{Q("(2)", "面ABCと垂直な辺をすべて答えなさい。", W("角柱の側面の辺は、底面に垂直"), A("辺AD、辺BE、辺CF", "w30"), 7)}
</div><div class="fig">{prism_svg()}</div></div>
{Q("(3)", "面ADEBと垂直な辺をすべて答えなさい。", W(r"$\angle ABC=90^\circ$ だから BC⊥AB、また BC⊥BE。よって BC は面ADEBに垂直。EF も同じ"), A("辺BC、辺EF", "w30"), 7)}
<div class="grid2" style="flex:1">
{Q("(4)", "この三角柱の体積を求めなさい。", W(r"底面積 $\dfrac12\times6\times8=24$　体積 $24\times7$"), A("168cm³", "w20"), 14)}
{Q("(5)", "この三角柱の表面積を求めなさい。", W(r"底面2つ $24\times2=48$<br>側面 $7\times(6+8+10)=168$　$48+168$"), A("216cm²", "w20"), 14)}
</div>
<div class="flex" style="margin-top:2mm"><div class="grow">
<div class="lead"><b>2</b>　右の図の直角三角形ABCを、直線 ℓ を回転の軸として1回転させる。次の(1)〜(4)の問いに答えなさい。ただし、円周率はπとする。</div>
{Q("(1)", "できる立体の名前を答えなさい。", W("底面の半径9cm、高さ12cm、母線15cm"), A("円錐", "w20"), 6)}
{Q("(2)", "この立体の体積を求めなさい。", W(r"$\dfrac13\times\pi\times9^2\times12$"), A(r"$324\pi$ cm³", "w20"), 11)}
</div><div class="fig">{kaiten_svg()}</div></div>
<div class="grid2" style="flex:1">
{Q("(3)", "この立体の展開図で、側面になるおうぎ形の中心角を求めなさい。", W(r"弧の長さ＝底面の円周 $18\pi$　$360^\circ\times\dfrac{18\pi}{30\pi}$"), A("216°", "w20"), 14)}
{Q("(4)", "この立体の表面積を求めなさい。", W(r"側面 $\pi\times15^2\times\dfrac{216}{360}=135\pi$<br>底面 $\pi\times9^2=81\pi$"), A(r"$216\pi$ cm²", "w20"), 14)}
</div>
{Q("<b>3</b>", "半径6cmの球を、中心を通る平面で半分に切った半球の、体積と表面積を求めなさい。ただし、円周率はπとする。", W(r"体積 $\dfrac43\pi\times6^3\times\dfrac12$　表面積（曲面の半分＋切り口の円） $4\pi\times6^2\times\dfrac12+\pi\times6^2=72\pi+36\pi$"), A(r"$144\pi$ cm³、$108\pi$ cm²", "w30"), 14)}
</section>"""


def body():
    return p13() + p14() + p3() + p4()


JOBS = [("c2_jitsu_yosou_mix2", body)]

if __name__ == "__main__":
    run(JOBS)
