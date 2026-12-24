"""中2 冬休みの宿題（実力テスト 2年・1月の範囲）10日分（A4 10ページ・1日1ページ）＋こたえ

  cd tools && python3 c2_fuyu_hw.py

- 12/24 先生の依頼：「実力テストの数学の範囲で冬休みの宿題を作ってください」。
- 1日1ページ：上の (1)〜(4) は大問1の練習（計算・式・方程式・おうぎ形など）、下は大問2〜5 の範囲を1日1テーマ。
  1 連立方程式を解く／2 連立方程式の利用／3 円・おうぎ形と平行線と角／4 データの活用（度数分布表）／5 合同の証明（穴うめ）／
  6 空間図形（直線と平面の位置関係）／7 立体の表面積と体積／8 一次関数のグラフの特徴／9 一次関数の利用（グラフと図形）／10 まとめ（ヒストグラムの比較・連立方程式の利用）
- こたえは問題に赤で途中式と答えを書きこんだ形（生徒に渡して、毎日自分で丸つけ・直し）。授業のプリント（予想問題①〜⑫・ミックス①）と同じ問題はない。
- 出力：pdf/c2_fuyu_hw.pdf と c2_fuyu_hw_ans.pdf
"""
import math
from fractions import Fraction as F

import sympy as sp

from c2_jitsu_lib import A, W, BX, Q, lines, T, L, make_header, svg, dot, run
from c3_jitsu_test import cube_svg
from c2_jitsu_r501 import hist
from c2_jitsu_yosou_d1b import kunoji_svg, tri_par_svg

TAG = "中2 冬休みの宿題"
header = make_header(TAG)
x, y, a, b, V, S, h = sp.symbols("x y a b V S h")

# ================= 答えの確認 =================
# 1日目
assert -7 + 3 * (-2) == -13 and F((-3) ** 2, -9) * 4 == -4
assert sp.expand(5 * (a - 2 * b) - 2 * (3 * a - b)) == -a - 8 * b
assert sp.simplify(18 * x ** 2 * y / (-6 * x)) == -3 * x * y
assert sp.solve([3 * x + y - 11, x - 2 * y + 1], [x, y]) == {x: 3, y: 2}
assert sp.solve([2 * x + 5 * y + 4, 3 * x - 2 * y - 13], [x, y]) == {x: 3, y: -2}
# 2日目
assert 12 - F(-8, 4) == 14 and -2 ** 3 + (-2) ** 2 == -4
assert sp.simplify((x + 5 * y) / 2 - (x - y) / 3 - (x + 17 * y) / 6) == 0
assert sp.solve(3 * x + 4 * y - 8, x) == [sp.Rational(8, 3) - sp.Rational(4, 3) * y]
assert sp.solve([x + y - 15, 120 * x + 80 * y - 1520], [x, y]) == {x: 8, y: 7}
assert sp.solve([x + y - 2700, x / 60 + y / 150 - 30], [x, y]) == {x: 1200, y: 1500}
assert F(1200, 60) + F(1500, 150) == 30
# 3日目
assert (2 * sp.pi * 6, sp.pi * 36) == (12 * sp.pi, 36 * sp.pi)
assert 2 * sp.pi * 10 * F(36, 360) == 2 * sp.pi and sp.pi * 16 * F(270, 360) == 12 * sp.pi
assert F(18, 81) * 360 == 80
assert 33 + 49 == 82 and 180 - (58 + 63) == 59 and 180 * (8 - 2) == 1080
# 4日目
assert 4 - (-6) * (-2) == -8 and -(-2) ** 2 * 3 ** 2 == -36
assert sp.simplify(2 * a ** 2 * b * (-3 * b) / (6 * a * b)) == -a * b
assert sp.solve((x + 3) / 4 - (x - 1) / 2, x) == [5]
CNT4 = [2, 5, 7, 4, 2]
assert sum(CNT4) == 20 and F(7, 20) == F(35, 100) and F(14, 20) == F(70, 100)
assert sum(CNT4[:2]) < 10 and sum(CNT4[:3]) >= 11
# 5日目
assert -3 ** 2 + (-5) * (-2) == 1 and F(6, 10) - F(-14, 10) * 2 == F(34, 10)
assert sp.expand(3 * (4 * x - y) - 5 * (2 * x + y)) == 2 * x - 8 * y
assert (4 * x - 2 * y ** 2).subs({x: -1, y: 3}) == -22
# 6日目
assert F(9, -3) - (-4) * 2 == 5 and F(-1, 3) * (-6) + (-2) ** 2 == 6
assert sp.simplify((-4 * x) ** 2 / (8 * x)) == 2 * x
assert sp.solve([x + y - 1, 2 * x - y - 8], [x, y]) == {x: 3, y: -2}
# 7日目
assert F(-15, -3) * (-2) == -10 and -4 ** 2 + 3 * (-2) ** 3 == -40
assert sp.simplify((2 * x - y) / 3 + (x + y) / 2 - (7 * x + y) / 6) == 0
assert sp.solve(V - S * h / 3, h) == [3 * V / S]
assert 3 * 4 // 2 * 6 == 36 and 2 * 6 + (3 + 4 + 5) * 6 == 84
assert sp.pi * 4 * 5 == 20 * sp.pi and 2 * 4 * sp.pi + 2 * sp.pi * 2 * 5 == 28 * sp.pi
assert F(1, 3) * 36 * 4 == 48 and 36 + 4 * (6 * 5 // 2) == 96 and 3 ** 2 + 4 ** 2 == 5 ** 2
assert F(4, 3) * sp.pi * 27 == 36 * sp.pi and 4 * sp.pi * 9 == 36 * sp.pi
# 8日目
assert 2 * (-5) - (-3) ** 2 == -19 and 6 / F(-2, 3) == -9
assert sp.expand(4 * (2 * a + b) - 3 * (a - 2 * b)) == 5 * a + 10 * b
assert 2 ** 2 * 3 * 7 == 84
assert F(-1, 2) * 4 == -2 and (-(-2) + 5, -3 + 5) == (7, 2) and -3 * 2 + 7 == 1
assert sp.solve([y - 2 * x + 1, y + x - 5], [x, y]) == {x: 2, y: 3}
# 9日目
assert -8 - F(-12, -4) == -11 and (-2) ** 3 * F(-1, 4) == 2
assert sp.simplify(-12 * a ** 2 * b / (4 * a) * (-b)) == 3 * a * b ** 2
assert sp.solve(3 * 4 - (x + 2), x) == [10]
C9 = sp.solve([y + x - 8, y - x - 2], [x, y])
assert C9 == {x: 3, y: 5}
assert F(1, 2) * 6 * 3 == 9 and F(1, 2) * 10 * 5 == 25
M9 = (F(8 + 3, 2), F(0 + 5, 2))
k9 = M9[1] / (M9[0] + 2)
assert k9 == F(1, 3) and k9 * 2 == F(2, 3)                       # y＝⅓x＋⅔ は E(−2, 0) を通る
# 10日目
assert -3 + F((-4) ** 2, 8) == -1 and F(2, 3) - F(5, 6) == F(-1, 6)
assert sp.expand(2 * (x - 3 * y) - (4 * x - y)) == -2 * x - 5 * y
assert 2 * sp.pi * 5 * F(144, 360) == 4 * sp.pi
K1, K2 = [1, 3, 6, 3, 2], [1, 2, 4, 5, 3]
assert sum(K1) == sum(K2) == 15
assert sum(K1[:2]) < 8 <= sum(K1[:3]) and sum(K2[:3]) < 8 <= sum(K2[:4])   # 中央値（8番目）：1組 4〜6、2組 6〜8
assert round(8 / 15, 2) == 0.53
assert sp.solve([x + y - 5000, sp.Rational(8, 10) * x + sp.Rational(9, 10) * y - 4300], [x, y]) == {x: 2000, y: 3000}


# ================= 図 =================
def proof_svg():
    """線分ADとBCが点Oで交わり、AO＝DO、BO＝CO"""
    O_ = (100, 70)
    A_, D_ = (36, 26), (164, 114)
    B_, C_ = (40, 112), (160, 28)
    s = L(A_, D_) + L(B_, C_) + L(A_, B_) + L(C_, D_)
    s += T(A_[0] - 8, A_[1], "A") + T(B_[0] - 8, B_[1] + 6, "B") + T(C_[0] + 8, C_[1], "C") + T(D_[0] + 8, D_[1] + 6, "D") + T(O_[0], O_[1] + 18, "O")
    for p, q, n in ((A_, O_, 1), (O_, D_, 1), (B_, O_, 2), (O_, C_, 2)):        # 等しい長さの印
        m = ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
        dx, dy = q[0] - p[0], q[1] - p[1]
        d = math.hypot(dx, dy)
        nx, ny = -dy / d * 4, dx / d * 4
        for i in range(n):
            off = (i - (n - 1) / 2) * 3.4
            c = (m[0] + dx / d * off, m[1] + dy / d * off)
            s += L((c[0] - nx, c[1] - ny), (c[0] + nx, c[1] + ny), 1)
    assert abs(math.dist(A_, O_) - math.dist(O_, D_)) < 1e-9 and abs(math.dist(B_, O_) - math.dist(O_, C_)) < 1e-9
    return svg(200, 140, s, 0, 0)


def graph9():
    """ℓ：y＝−x＋8、m：y＝x＋2。マス目なし（座標は問題文に）"""
    k = 13
    ox, oy = 60, 150
    X = lambda v: ox + v * k
    Y = lambda v: oy - v * k
    s = L((X(-4), Y(0)), (X(10), Y(0)), 1) + L((X(0), Y(-1)), (X(0), Y(10)), 1)
    s += T(X(10) + 6, Y(0) + 4, '<tspan class="ax">x</tspan>', "pl") + T(X(0) + 4, Y(10) + 2, '<tspan class="ax">y</tspan>', "pl", "start") + T(X(0) - 8, Y(0) + 12, "O", "sm")
    s += L((X(-0.8), Y(8.8)), (X(9), Y(-1)), 1.2) + L((X(-3.5), Y(-1.5)), (X(6.5), Y(8.5)), 1.2)
    s += T(X(9) + 4, Y(-1) + 2, '<tspan class="ax">ℓ</tspan>', "pl", "start") + T(X(6.5) + 4, Y(8.5), '<tspan class="ax">m</tspan>', "pl", "start")
    for (px, py), n, dx, dy in (((8, 0), "A", 0, 14), ((0, 8), "B", -10, 4), ((3, 5), "C", 2, -9), ((0, 2), "D", -10, 4), ((-2, 0), "E", -2, 14)):
        s += dot((X(px), Y(py))) + T(X(px) + dx, Y(py) + dy, n)
    return svg(230, 176, s, 0, 0)


# ================= こたえの記録（解答・解説のページ用） =================
REC, THEME, CUR = {}, {}, [0]


def _kai(html):
    return (html.replace('class="work"', 'class="kw"').replace('class="ans', 'class="ka')
            .replace('class="lines"', 'class="kw"').replace('class="lt"', 'class="klt"'))


def rec(no, ans, work):
    REC.setdefault(CUR[0], []).append((no, _kai(ans), _kai(work)))


def Qr(no, text, work="", ans="", sp=14, cls=""):
    rec(no, ans if ans else A("（説明）", "w30"), work)
    return Q(no, text, work, ans, sp, cls)


# ================= ページ =================
def page(no, theme, small, lead, unit):
    THEME[no] = theme
    return f"""<section class="page" style="display:flex;flex-direction:column">{header(f"{no}日目　{theme}")}
<div class="lead"><b>大問1の練習</b>　次の(1)〜(4)の問いに答えなさい。<span style="font-size:8.5pt">（終わったらこたえで丸つけをして、まちがえた問題は直そう）</span></div>
<div class="grid2">{"".join(small)}</div>
<div class="lead" style="margin-top:2mm"><b>{lead}</b></div>
<div style="flex:1;display:flex;flex-direction:column">{unit}</div>
</section>"""


def q4(items):
    return [Qr(f"({i})", t, W(w), A(an, "w20"), 9) for i, (t, w, an) in enumerate(items, 1)]


def d1():
    small = q4([(r"$-7+3\times(-2)$ を計算しなさい。", r"$-7-6$", "$-13$"),
                (r"$(-3)^2\div(-9)\times4$ を計算しなさい。", r"$9\div(-9)\times4=-1\times4$", "$-4$"),
                (r"$5(a-2b)-2(3a-b)$ を計算しなさい。", r"$5a-10b-6a+2b$", r"$-a-8b$"),
                (r"$18x^2y\div(-6x)$ を計算しなさい。", r"$-\dfrac{18x^2y}{6x}$", r"$-3xy$")])
    unit = ('<div class="grid2" style="flex:1;grid-auto-rows:1fr">'
            + Qr("(5)", r"$\begin{cases}3x+y=11\\x-2y=-1\end{cases}$", W(r"上を2倍してたす　$6x+2y=22$、$x-2y=-1$<br>$7x=21$　$x=3$　$9+y=11$　$y=2$"), A(r"$x=3,\ y=2$", "w30"), 20)
            + Qr("(6)", r"$\begin{cases}2x+5y=-4\\3x-2y=13\end{cases}$", W(r"上を2倍、下を5倍してたす　$4x+10y=-8$、$15x-10y=65$<br>$19x=57$　$x=3$　$6+5y=-4$　$y=-2$"), A(r"$x=3,\ y=-2$", "w30"), 20)
            + "</div>")
    return page(1, "連立方程式を解く", small, "大問2の練習　次の連立方程式を解きなさい。", unit)


def d2():
    small = q4([(r"$12-(-8)\div4$ を計算しなさい。", r"$12-(-2)=12+2$", "14"),
                (r"$-2^3+(-2)^2$ を計算しなさい。", r"$-8+4$", "$-4$"),
                (r"$\dfrac{x+5y}2-\dfrac{x-y}3$ を計算しなさい。", r"$\dfrac{3(x+5y)-2(x-y)}6=\dfrac{3x+15y-2x+2y}6$", r"$\dfrac{x+17y}6$"),
                (r"等式 $3x+4y=8$ を $x$ について解きなさい。", r"$3x=-4y+8$　両辺を3でわる", r"$x=\dfrac{-4y+8}3$")])
    unit = (Qr("(5)", "1個120円のりんごと1個80円のみかんを合わせて15個買ったところ、代金は1520円だった。りんごとみかんをそれぞれ何個買ったか求めなさい。",
              W(r"りんご $x$ 個、みかん $y$ 個とする　$\begin{cases}x+y=15\\120x+80y=1520\end{cases}$<br>下を40でわる $3x+2y=38$　上を2倍してひく　$x=8$　$y=7$"), A("りんご8個、みかん7個", "w30"), 34)
            + Qr("(6)", "家から2700mはなれた駅まで行くのに、はじめは分速60mで歩き、途中から分速150mで走ったところ、全部で30分かかった。歩いた道のりと走った道のりをそれぞれ求めなさい。",
                W(r"歩いた道のり $x$ m、走った道のり $y$ m とする<br>$\begin{cases}x+y=2700\\\dfrac x{60}+\dfrac y{150}=30\end{cases}$　下を300倍 $5x+2y=9000$<br>上を2倍してひく　$3x=3600$　$x=1200$　$y=1500$"),
                A("歩いた道のり1200m、走った道のり1500m", "w30"), 40))
    return page(2, "連立方程式の利用", small, "大問2の練習　次の問いに答えなさい。", unit)


def d3():
    small = q4([("半径6cmの円の周の長さと面積を求めなさい。ただし、円周率はπとする。", r"$2\pi\times6$、$\pi\times6^2$", r"$12\pi$ cm、$36\pi$ cm²"),
                ("半径10cm、中心角36°のおうぎ形の弧の長さを求めなさい。", r"$2\pi\times10\times\dfrac{36}{360}=20\pi\times\dfrac1{10}$", r"$2\pi$ cm"),
                ("半径4cm、中心角270°のおうぎ形の面積を求めなさい。", r"$\pi\times4^2\times\dfrac{270}{360}=16\pi\times\dfrac34$", r"$12\pi$ cm²"),
                ("半径9cm、面積が18πcm²のおうぎ形の中心角を求めなさい。", r"円の面積 $81\pi$　$\dfrac{18\pi}{81\pi}=\dfrac29$　$360^\circ\times\dfrac29$", "80°")])
    par = r"右の図で、$\ell\parallel m$ のとき、$\angle x$ の大きさを求めなさい。"
    rec("(5)", A("82°", "w20"), W("折れ曲がった点を通り ℓ に平行な直線をひく。錯角で上が33°、下が49°。" + r"$\angle x=33^\circ+49^\circ$"))
    rec("(6)", A("59°", "w20"), W(r"錯角で $\angle ABC=58^\circ$。△ABCの内角の和から　$\angle x=180^\circ-(58^\circ+63^\circ)$"))
    unit = ('<div class="grid2" style="flex:1">'
            + f'<div class="q"><div class="qt"><span class="no">(5)</span>{par}</div><div class="fig" style="text-align:center">{kunoji_svg(33, 49)}</div>{W("折れ曲がった点を通り ℓ に平行な直線をひく。錯角で " + r"$\angle x=33^\circ+49^\circ$")}<div class="al">答　{A("82°", "w20")}</div></div>'
            + f'<div class="q"><div class="qt"><span class="no">(6)</span>{par}</div><div class="fig" style="text-align:center">{tri_par_svg(58, 63)}</div>{W(r"錯角で $\angle ABC=58^\circ$　$\angle x=180^\circ-(58^\circ+63^\circ)$")}<div class="al">答　{A("59°", "w20")}</div></div>'
            + "</div>"
            + Qr("(7)", "八角形の内角の和を求めなさい。また、正八角形の1つの外角の大きさを求めなさい。",
                W(r"内角の和 $180^\circ\times(8-2)$　外角 $360^\circ\div8$"), A("1080°、45°", "w30"), 12))
    return page(3, "円・おうぎ形と角", small, "大問1の練習（角）　次の問いに答えなさい。", unit)


def d4():
    small = q4([(r"$4-(-6)\times(-2)$ を計算しなさい。", r"$4-12$", "$-8$"),
                (r"$-(-2)^2\times3^2$ を計算しなさい。", r"$-4\times9$", "$-36$"),
                (r"$2a^2b\times(-3b)\div6ab$ を計算しなさい。", r"$-\dfrac{2a^2b\times3b}{6ab}$", r"$-ab$"),
                (r"方程式 $\dfrac{x+3}4=\dfrac{x-1}2$ を解きなさい。", r"両辺を4倍　$x+3=2(x-1)$　$x+3=2x-2$", r"$x=5$")])
    st = 'style="border:1px solid #333;padding:1mm 3mm;text-align:center"'
    rows = ["10以上〜15未満", "15〜20", "20〜25", "25〜30", "30〜35"]
    tb = f'<table style="border-collapse:collapse;font-size:9.5pt"><tr><th {st}>記録（m）</th><th {st}>度数（人）</th></tr>'
    tb += "".join(f"<tr><td {st}>{r}</td><td {st}>{c}</td></tr>" for r, c in zip(rows, CNT4)) + f"<tr><th {st}>合計</th><td {st}>20</td></tr></table>"
    unit = ('<div class="flex"><div class="grow">'
            + Qr("(5)", "最頻値を求めなさい。", W("度数がいちばん多いのは20m以上25m未満（7人）。階級値は (20＋25)÷2"), A("22.5m", "w20"), 10)
            + Qr("(6)", "20m以上25m未満の階級の相対度数を求めなさい。", W(r"$7\div20$"), A("0.35", "w20"), 10)
            + f'</div><div class="fig">{tb}</div></div>'
            + Qr("(7)", "25m未満の生徒の累積相対度数を求めなさい。", W(r"25m未満は $2+5+7=14$ 人　$14\div20$"), A("0.70", "w20"), 10)
            + Qr("(8)", "中央値がふくまれる階級を答えなさい。また、そう考えた理由を書きなさい。",
                lines("20人の中央値は、記録の小さいほうから10番目と11番目の平均。<br>小さいほうから数えると、20m未満が7人、25m未満が14人なので、10番目と11番目はどちらも20m以上25m未満の階級にふくまれる。", 18),
                A("20m以上25m未満", "w30"), 0))
    return page(4, "データの活用", small, "大問3の練習　右の表は、ある中学校の2年生20人のハンドボール投げの記録を度数分布表にまとめたものである。", unit)


def d5():
    small = q4([(r"$-3^2+(-5)\times(-2)$ を計算しなさい。", r"$-9+10$", "1"),
                (r"$0.6-(-1.4)\times2$ を計算しなさい。", r"$0.6+2.8$", "3.4"),
                (r"$3(4x-y)-5(2x+y)$ を計算しなさい。", r"$12x-3y-10x-5y$", r"$2x-8y$"),
                (r"$x=-1$、$y=3$ のとき、$4x-2y^2$ の値を求めなさい。", r"$4\times(-1)-2\times3^2=-4-18$", "$-22$")])
    pf = ("（証明）△ABOと△DCOにおいて<br>"
          f"仮定から　AO＝{BX('', 'DO')}　…①<br>"
          f"仮定から　BO＝{BX('', 'CO')}　…②<br>"
          f"{BX('', '対頂角')}は等しいから　∠AOB＝∠{BX('', 'DOC')}　…③<br>"
          f"①、②、③より、{BX('', '2組の辺とその間の角')}がそれぞれ等しいから<br>"
          f"△ABO≡△{BX('', 'DCO')}<br>"
          f"合同な図形の対応する辺は等しいから　AB＝{BX('', 'DC')}")
    rec("(5)", A("DO、CO、対頂角、DOC、2組の辺とその間の角、DCO、DC", "w30"),
        W("AO＝DO・BO＝CO は仮定。∠AOB と ∠DOC は対頂角。「2組の辺とその間の角」の「間の角」は、等しい2組の辺にはさまれた角（ここでは∠AOB と ∠DOC）。"))
    unit = (f'<div class="flex"><div class="grow"><div class="frame" style="line-height:2.2">{pf}</div></div><div class="fig">{proof_svg()}</div></div>'
            + Qr("(6)", "上の証明から、∠OAB と等しい角を答えなさい。また、そのことから AB と DC の関係について何がいえるか答えなさい。",
                W("合同な図形の対応する角は等しいから ∠OAB＝∠ODC。錯角が等しいので AB∥DC"), A("∠ODC、AB∥DC", "w30"), 16))
    return page(5, "合同の証明", small, "大問4の練習　(5) 右の図のように、線分ADとBCが点Oで交わり、AO＝DO、BO＝CO である。AB＝DC であることを、次のように証明した。空らんに当てはまることばや記号を書きなさい。", unit)


def d6():
    small = q4([(r"$9\div(-3)-(-4)\times2$ を計算しなさい。", r"$-3+8$", "5"),
                (r"$\left(-\dfrac13\right)\times(-6)+(-2)^2$ を計算しなさい。", r"$2+4$", "6"),
                (r"$(-4x)^2\div8x$ を計算しなさい。", r"$\dfrac{16x^2}{8x}$", r"$2x$"),
                (r"連立方程式 $\begin{cases}x+y=1\\2x-y=8\end{cases}$ を解きなさい。", r"たして $3x=9$　$x=3$　$3+y=1$", r"$x=3,\ y=-2$")])
    unit = ('<div class="flex"><div class="grow">'
            + Qr("(5)", "辺AEと平行な辺をすべて答えなさい。", W("AEと同じ向きの辺"), A("辺BF、辺CG、辺DH", "w30"), 8)
            + Qr("(6)", "辺AEとねじれの位置にある辺をすべて答えなさい。", W("AEと平行でなく、交わらない辺"), A("辺BC、辺CD、辺FG、辺GH", "w30"), 8)
            + f'</div><div class="fig">{cube_svg()}</div></div>'
            + '<div class="grid2">'
            + Qr("(7)", "面BFGCと垂直な辺をすべて答えなさい。", W("面BFGCに垂直に交わる辺"), A("辺AB、辺DC、辺EF、辺HG", "w30"), 10)
            + Qr("(8)", "面ABCDと面BFGCはどのような位置関係にあるか答えなさい。また、面ABCDと平行な面を答えなさい。", W("となりあう面は垂直、向かい合う面は平行"), A("垂直、面EFGH", "w30"), 10)
            + "</div>")
    return page(6, "空間図形（位置関係）", small, "大問4の練習　右の図の立方体ABCDEFGHについて、次の問いに答えなさい。", unit)


def d7():
    small = q4([(r"$-15\div(-3)\times(-2)$ を計算しなさい。", r"$5\times(-2)$", "$-10$"),
                (r"$-4^2+3\times(-2)^3$ を計算しなさい。", r"$-16+3\times(-8)=-16-24$", "$-40$"),
                (r"$\dfrac{2x-y}3+\dfrac{x+y}2$ を計算しなさい。", r"$\dfrac{2(2x-y)+3(x+y)}6=\dfrac{4x-2y+3x+3y}6$", r"$\dfrac{7x+y}6$"),
                (r"等式 $V=\dfrac13Sh$ を $h$ について解きなさい。", r"両辺を3倍 $3V=Sh$　両辺を $S$ でわる", r"$h=\dfrac{3V}S$")])
    unit = ('<div class="grid2" style="flex:1;grid-auto-rows:1fr">'
            + Qr("(5)", "底面が、直角をはさむ2辺が3cmと4cm、斜辺が5cmの直角三角形で、高さが6cmの三角柱の体積と表面積を求めなさい。",
                W(r"底面積 $3\times4\div2=6$　体積 $6\times6=36$<br>表面積 $6\times2+(3+4+5)\times6=12+72$"), A("36cm³、84cm²", "w30"), 14)
            + Qr("(6)", "底面の半径が2cm、高さが5cmの円柱の体積と表面積を求めなさい。ただし、円周率はπとする。",
                W(r"体積 $\pi\times2^2\times5$<br>表面積 $\pi\times2^2\times2+2\pi\times2\times5=8\pi+20\pi$"), A(r"$20\pi$ cm³、$28\pi$ cm²", "w30"), 14)
            + Qr("(7)", "底面が1辺6cmの正方形で、高さが4cmの正四角錐の体積を求めなさい。また、側面の三角形の高さが5cmのとき、表面積を求めなさい。",
                W(r"体積 $\dfrac13\times6\times6\times4$<br>表面積 $6\times6+\left(\dfrac12\times6\times5\right)\times4=36+60$"), A("48cm³、96cm²", "w30"), 14)
            + Qr("(8)", "半径3cmの球の体積と表面積を求めなさい。ただし、円周率はπとする。",
                W(r"体積 $\dfrac43\pi r^3=\dfrac43\times\pi\times27$<br>表面積 $4\pi r^2=4\times\pi\times9$"), A(r"$36\pi$ cm³、$36\pi$ cm²", "w30"), 14)
            + "</div>")
    return page(7, "立体の表面積と体積", small, "大問4の練習　次の立体の体積と表面積を求めなさい。", unit)


def d8():
    small = q4([(r"$2\times(-5)-(-3)^2$ を計算しなさい。", r"$-10-9$", "$-19$"),
                (r"$6\div\left(-\dfrac23\right)$ を計算しなさい。", r"$6\times\left(-\dfrac32\right)$", "$-9$"),
                (r"$4(2a+b)-3(a-2b)$ を計算しなさい。", r"$8a+4b-3a+6b$", r"$5a+10b$"),
                ("84を素因数分解しなさい。", r"$84=2\times42=2\times2\times21=2\times2\times3\times7$", r"$2^2\times3\times7$")])
    unit = ('<div class="grid2" style="flex:1;grid-auto-rows:1fr">'
            + Qr("(5)", r"一次関数 $y=3x-2$ のグラフの傾きと切片を答えなさい。", W(r"$y=ax+b$ の $a$ が傾き、$b$ が切片"), A("傾き3、切片 $-2$", "w30"), 10)
            + Qr("(6)", r"一次関数 $y=-\dfrac12x+4$ で、$x$ の値が4増加するときの $y$ の増加量を求めなさい。", W(r"$y$ の増加量＝変化の割合×$x$ の増加量　$-\dfrac12\times4$"), A("$-2$", "w20"), 10)
            + Qr("(7)", r"一次関数 $y=-x+5$ で、$x$ の変域が $-2\leqq x\leqq3$ のときの $y$ の変域を求めなさい。", W(r"$x=-2$ のとき $y=7$、$x=3$ のとき $y=2$（右下がり）"), A(r"$2\leqq y\leqq7$", "w30"), 10)
            + Qr("(8)", r"傾きが $-3$ で、点 $(2,\ 1)$ を通る直線の式を求めなさい。", W(r"$y=-3x+b$ に代入　$1=-6+b$　$b=7$"), A(r"$y=-3x+7$", "w30"), 10)
            + "</div>"
            + Qr("(9)", r"2直線 $y=2x-1$ と $y=-x+5$ の交点の座標を求めなさい。", W(r"$2x-1=-x+5$　$3x=6$　$x=2$　$y=3$"), A(r"$(2,\ 3)$", "w20"), 10))
    return page(8, "一次関数のグラフの特徴", small, "大問5の練習　次の問いに答えなさい。", unit)


def d9():
    small = q4([(r"$-8-(-12)\div(-4)$ を計算しなさい。", r"$-8-3$", "$-11$"),
                (r"$(-2)^3\times\left(-\dfrac14\right)$ を計算しなさい。", r"$-8\times\left(-\dfrac14\right)$", "2"),
                (r"$-12a^2b\div4a\times(-b)$ を計算しなさい。", r"$-3ab\times(-b)$", r"$3ab^2$"),
                (r"比例式 $3:(x+2)=1:4$ を解きなさい。", r"外側の積＝内側の積　$x+2=12$", r"$x=10$")])
    unit = ('<div class="flex"><div class="grow">'
            + Qr("(5)", "点Cの座標を求めなさい。", W(r"$-x+8=x+2$　$2x=6$　$x=3$　$y=5$"), A(r"C$(3,\ 5)$", "w20"), 9)
            + Qr("(6)", "△BDCの面積を求めなさい。", W(r"B$(0,\ 8)$、D$(0,\ 2)$　BD＝6、高さはCの $x$ 座標3　$\dfrac12\times6\times3$"), A("9", "w20"), 9)
            + f'</div><div class="fig">{graph9()}</div></div>'
            + '<div class="grid2">'
            + Qr("(7)", "△ACEの面積を求めなさい。", W(r"A$(8,\ 0)$、E$(-2,\ 0)$　AE＝10、高さはCの $y$ 座標5　$\dfrac12\times10\times5$"), A("25", "w20"), 12)
            + Qr("(8)", "点Eを通り、△ACEの面積を2等分する直線の式を求めなさい。",
                W(r"ACの中点 $\left(\dfrac{11}2,\ \dfrac52\right)$ を通る<br>傾き $\dfrac{5}{2}\div\left(\dfrac{11}2+2\right)=\dfrac13$　$0=-\dfrac23+b$　$b=\dfrac23$"),
                A(r"$y=\dfrac13x+\dfrac23$", "w30"), 12)
            + "</div>")
    return page(9, "一次関数の利用", small,
                "大問5の練習　右の図のように、直線 ℓ：$y=-x+8$ と $x$ 軸、$y$ 軸との交点をそれぞれA、Bとし、直線 $m$：$y=x+2$ と $y$ 軸、$x$ 軸との交点をそれぞれD、Eとする。ℓ と $m$ の交点をCとする。座標の1目もりを1cmとして、次の問いに答えなさい。", unit)


def d10():
    small = q4([(r"$-3+(-4)^2\div8$ を計算しなさい。", r"$-3+16\div8=-3+2$", "$-1$"),
                (r"$\dfrac23-\dfrac56$ を計算しなさい。", r"$\dfrac46-\dfrac56$", r"$-\dfrac16$"),
                (r"$2(x-3y)-(4x-y)$ を計算しなさい。", r"$2x-6y-4x+y$", r"$-2x-5y$"),
                ("半径5cm、中心角144°のおうぎ形の弧の長さを求めなさい。", r"$2\pi\times5\times\dfrac{144}{360}=10\pi\times\dfrac25$", r"$4\pi$ cm")])
    hs = (f'<div style="text-align:center">図Ⅰ {hist("1組", K1).replace("(本)", "(回)")}　図Ⅱ {hist("2組", K2).replace("(本)", "(回)")}</div>')
    unit = (hs
            + '<div class="grid2">'
            + Qr("(5)", "1組の最頻値を求めなさい。", W("度数がいちばん多いのは4回以上6回未満（6人）。階級値は (4＋6)÷2"), A("5回", "w20"), 8)
            + Qr("(6)", "2組で、成功した回数が6回以上の人の相対度数を、四捨五入して小数第2位まで求めなさい。", W(r"6回以上は $5+3=8$ 人　$8\div15=0.533\cdots$"), A("0.53", "w20"), 8)
            + "</div>"
            + Qr("(7)", "「2組のほうが1組より成功した回数が多い傾向にある」といえる理由を、中央値がふくまれる階級を使って説明しなさい。",
                lines("15人の中央値は小さいほうから8番目。中央値がふくまれる階級は、1組が4回以上6回未満、2組が6回以上8回未満で、2組のほうが大きいから。", 14), "", 0)
            + '<div class="lead" style="margin-top:1mm"><b>大問2の練習</b></div>'
            + Qr("(8)", "シャツとズボンの定価の合計は5000円である。シャツを定価の2割引、ズボンを定価の1割引で買ったところ、代金の合計は4300円だった。シャツとズボンの定価をそれぞれ求めなさい。",
                W(r"シャツ $x$ 円、ズボン $y$ 円　$\begin{cases}x+y=5000\\0.8x+0.9y=4300\end{cases}$　下を10倍 $8x+9y=43000$<br>上を9倍してひく　$x=2000$　$y=3000$"),
                A("シャツ2000円、ズボン3000円", "w30"), 16))
    return page(10, "まとめ（データ・連立）", small,
                "大問3の練習　1組と2組の生徒（それぞれ15人）が、バスケットボールのシュートを10回ずつして、成功した回数を記録した。図Ⅰは1組、図Ⅱは2組の記録をヒストグラムに表したものである（例えば、0回以上2回未満は1組1人）。", unit)


POINT = {
    1: "加減法は、どちらかの文字の係数の絶対値をそろえてたすかひく。代入法は「y＝」「x＝」の形の式があるときに使う。答えはもとの2つの式に代入して確かめる。",
    2: "① 何を x・y にするか決める　② 2つの数量の関係（個数・代金、道のり・時間）で式を2つ作る　③ 解く　④ 聞かれているものに答える。時間＝道のり÷速さ。",
    3: "弧＝2πr×中心角/360、面積＝πr²×中心角/360。中心角は「全体の何分のいくつか」で考える。平行線では同位角・錯角が等しい。n角形の内角の和は180°×(n−2)、外角の和は360°。",
    4: "最頻値＝度数がいちばん多い階級の階級値。相対度数＝その階級の度数÷合計。累積相対度数＝そこまでの度数の合計÷合計。中央値は小さいほうから数えて真ん中の値。",
    5: "証明は ① どの三角形とどの三角形か ② 等しい辺・角を理由つきで3つ ③ 合同条件 ④ 合同からいえること、の順に書く。",
    6: "ねじれの位置＝平行でなく、交わらない2直線（同じ平面にない）。面と垂直な辺は、その面と垂直に交わる辺。",
    7: "柱の体積＝底面積×高さ、錐の体積＝1/3×底面積×高さ。表面積＝底面積＋側面積（柱は底面2つ）。球の体積＝4/3πr³、表面積＝4πr²。",
    8: "y＝ax＋b の a が傾き（変化の割合）、b が切片。y の増加量＝a×x の増加量。a＜0 のグラフは右下がりなので、変域は x の両はしを代入して大小を見る。",
    9: "交点は2つの式を連立方程式として解く。座標軸の上の辺を底辺にすると高さが座標でわかる。頂点を通って三角形の面積を2等分する直線は、向かい合う辺の中点を通る。",
    10: "分布を比べるときは、最頻値・中央値・相対度数など「何を比べたか」をはっきり書く。割引の問題は、定価の2割引＝定価×0.8。",
}

KCSS = """<style>
.kday { border:1.2px solid #333; border-radius:3px; margin:0 0 2.2mm; padding:1.2mm 3mm 1.4mm; break-inside:avoid; }
.kday h3 { font-size:10.5pt; margin:0 0 0.6mm; }
.kpt { font-size:8.6pt; color:#333; background:#f1f1f1; padding:0.6mm 2mm; margin-bottom:0.8mm; line-height:1.5; }
.krow { display:grid; grid-template-columns:8mm 46mm 1fr; column-gap:2mm; font-size:8.8pt; line-height:1.55; border-top:0.4px dotted #aaa; padding:0.5mm 0; align-items:start; }
.krow .ka { color:#c00; font-weight:700; }
.krow .ka .katex { color:#c00; }
.krow .kw, .krow .klt { color:#222; }
</style>"""


def ans_pages(groups):
    out = ""
    for days in groups:
        blocks = ""
        for d in days:
            rows = "".join(f'<div class="krow"><b>{no}</b><div>{an}</div>{wk}</div>' for no, an, wk in REC[d])
            blocks += f'<div class="kday"><h3>{d}日目　{THEME[d]}</h3><div class="kpt">ポイント：{POINT[d]}</div>{rows}</div>'
        hd = header("解答・解説", f"{days[0]}日目〜{days[-1]}日目").replace('<div class="nm">　月　　日　名前（　　　　　　　　　）</div>', '<div class="nm">まちがえた問題は、解説を読んでもう一度とき直そう</div>')
        out += f'<section class="page">{hd}{KCSS}{blocks}</section>'
    return out


# ================= 表紙（12/24 先生の希望） =================
CVCSS = """<style>
.cvp { display:flex; flex-direction:column; }
.cv-top { text-align:center; border:2.5px solid #222; border-radius:5px; padding:14mm 6mm 12mm; margin:14mm 0 16mm; }
.cv-top .cg { font-size:15pt; letter-spacing:0.12em; }
.cv-top .ct { font-size:42pt; font-weight:700; letter-spacing:0.3em; margin:4mm 0 3mm; }
.cv-top .cs { font-size:14pt; }
.cv-name { font-size:16pt; margin:0 0 16mm auto; width:125mm; border-bottom:1.5px solid #222; padding:0 0 2mm 2mm; }
.cv-how { border:1.4px solid #333; border-radius:4px; padding:5mm 6mm; font-size:12.5pt; line-height:2; margin-bottom:7mm; }
.cv-how .cb { font-weight:700; }
.cv-how .ch { font-size:13.5pt; }
.cv-rng { font-size:11pt; line-height:1.8; background:#f1f1f1; padding:3mm 5mm; }
.cv-ft { margin-top:auto; text-align:center; font-size:13pt; padding:4mm 0 6mm; }
.ck-ttl { font-size:18pt; font-weight:700; text-align:center; letter-spacing:0.15em; margin:4mm 0 2mm; }
.ck-sub { font-size:10.5pt; text-align:center; margin-bottom:5mm; }
table.cv-tb { width:100%; border-collapse:collapse; font-size:11.5pt; }
table.cv-tb th, table.cv-tb td { border:1.1px solid #333; padding:0 2mm; height:21mm; text-align:center; }
table.cv-tb th { background:#e8e8e8; height:10mm; font-size:11pt; }
table.cv-tb td.cl { text-align:left; font-size:10.5pt; }
.ck-ft { margin-top:auto; font-size:10.5pt; line-height:1.7; border-top:1px dashed #888; padding-top:2mm; }
</style>"""


def cover(sub, rng="", naiyou=None):
    """表紙（1ページ）とチェック表（1ページ）。A3 に2ページずつ両面で刷るので別のページにした（12/24 先生の希望）。"""
    naiyou = naiyou or THEME
    rows = "".join(f'<tr><td>{d}日目</td><td>　月　　日</td><td class="cl">{naiyou[d]}</td><td>　　／{len(REC[d])}</td><td></td><td></td></tr>'
                   for d in range(1, 11))
    rng = f'<div class="cv-rng">{rng}</div>' if rng else ""
    hyoushi = f"""<section class="page cvp">{CVCSS}
<div class="cv-top"><div class="cg">中学2年　数学</div><div class="ct">冬休みの宿題</div><div class="cs">{sub}</div></div>
<div class="cv-name">名前</div>
<div class="cv-how"><span class="cb ch">やり方</span><br>
① 1日1ページ。<span class="cb">プリントに直接</span>、途中の式も書いてとく。<br>
② 終わったら、うしろ（13〜16ページ）の<span class="cb">解答・解説</span>で自分で丸つけをする。<br>
③ まちがえた問題は、解説を読んで<span class="cb">もう一度とき直す</span>。<br>
④ 次のページの<span class="cb">チェック表</span>に、やった日・点数を書き、丸つけ・直しが終わったら ○ をつける。</div>
{rng}
<div class="cv-ft">冬休みあけに、この宿題を持ってこよう。1月の実力テストでがんばろう！</div>
</section>"""
    check = f"""<section class="page cvp">
<div class="ck-ttl">チェック表</div>
<div class="ck-sub">1日やったら書きこもう。丸つけ・直しが終わったら ○ をつける。</div>
<table class="cv-tb"><tr><th style="width:16mm">日</th><th style="width:26mm">やった日</th><th>内容</th><th style="width:22mm">点数</th><th style="width:17mm">丸つけ</th><th style="width:17mm">直し</th></tr>{rows}</table>
<div class="ck-ft">まちがえが多かった日は、冬休みのうちにもう一度とき直してみよう。</div>
</section>"""
    return hyoushi + check


DAYS = [d1, d2, d3, d4, d5, d6, d7, d8, d9, d10]
GROUPS = [[1, 2, 3], [4, 5, 6], [7, 8], [9, 10]]


def problems():
    REC.clear()
    html = ""
    for i, f in enumerate(DAYS, 1):
        CUR[0] = i
        html += f()
    return html


def main():
    import pathlib
    from playwright.sync_api import sync_playwright
    from c2_jitsu_lib import build
    from c3_jitsu_test import OUT
    prob = problems()
    kai = ans_pages(GROUPS)
    cv = cover("実力テストの範囲ぜんぶの練習　10日分",
               "1日1ページ：上の(1)〜(4)は大問1（計算・小問）の練習、下は1日1テーマ"
               "（連立方程式・データの活用・合同の証明・空間図形・一次関数）。")
    with sync_playwright() as pw:
        br = pw.chromium.launch()
        for name, body in (("c2_fuyu_hw", cv + prob + kai), ("c2_fuyu_hw_ans", kai)):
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
