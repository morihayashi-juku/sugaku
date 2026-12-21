"""中2 実力テスト対策（2年・1月）予想問題ミックス①（A4 4ページ）＋こたえ ― OK・KH・MS 用

  cd tools && python3 c2_jitsu_yosou_mix1.py

- 12/21 先生の依頼：「OK・KH・MS は2ページ目までは実力テスト大問1、3・4ページ目は大問1以外の実力テストの範囲の問題」。
- 1・2ページ目＝大問1 予想問題⑨⑩（c2_jitsu_yosou_d1c と同じページ。KK は⑨〜⑫の4ページ）。
- 3ページ目＝大問2 連立方程式の利用（チケット・割合）＋大問3 データの活用（度数分布表：最頻値・相対度数・累積相対度数・中央値の階級）。
- 4ページ目＝大問4 空間図形（立方体の辺・面の位置関係、表面積・体積、円錐）＋大問5 一次関数（グラフの特徴・2点を通る直線・利用）。
  （範囲の「合同の証明」は 12/17 の実力テスト対策④ c2_jitsu_goudou1 でやった）
- 文章題の答えのらんは「答」だけ（連立方程式を書く専用の欄は作らない）。こたえの計算スペースに x・y の決め方 → 連立方程式 → 解き方。
- 出力：pdf/c2_jitsu_yosou_mix1.pdf と c2_jitsu_yosou_mix1_ans.pdf
"""
from fractions import Fraction as F

import sympy as sp

from c2_jitsu_lib import A, W, Q, make_header, run
from c3_jitsu_test import cube_svg
import c2_jitsu_yosou_d1c as D

TAG = "実力テスト対策　2年・1月"
header = make_header(TAG)
x, y = sp.symbols("x y")

# ================= 答えの確認 =================
assert sp.solve([x + y - 40, 500 * x + 300 * y - 15600], [x, y]) == {x: 18, y: 22}
s2 = sp.solve([x + y - 200, sp.Rational(1, 10) * x - sp.Rational(5, 100) * y - 5], [x, y])
assert s2 == {x: 100, y: 100} and (110, 95) == (100 * 11 // 10, 100 * 95 // 100)
CNT = [3, 6, 8, 2, 1]
assert sum(CNT) == 20
assert F(8, 20) == F(40, 100) and F(3 + 6 + 8, 20) == F(85, 100)
assert sum(CNT[:2]) < 10 and sum(CNT[:3]) >= 11            # 中央値（10・11番目）は10分以上15分未満
assert 6 * 4 ** 2 == 96 and 4 ** 3 == 64
assert sp.pi * 3 ** 2 * 4 / 3 == 12 * sp.pi and sp.pi * 9 + sp.pi * 3 * 5 == 24 * sp.pi
assert (-2) * 1 + 6 == 4 and (-2) * 4 + 6 == -2
assert sp.solve([-x + y - 1, 2 * x + y - 5], [x, y]) == {x: sp.Rational(4, 3), y: sp.Rational(7, 3)}  # 使わない（確かめ用）
assert (5 - (-1)) / (2 - (-1)) == 2 and -1 - 2 * (-1) == 1
assert sp.solve(-2 * x + 20, x) == [10]


def tbl():
    st = 'style="border:1px solid #333;padding:1mm 3mm;text-align:center"'
    rows = ["0以上〜5未満", "5〜10", "10〜15", "15〜20", "20〜25"]
    s = f'<table style="border-collapse:collapse;margin:1mm 0 0 7mm;font-size:9.5pt"><tr><th {st}>通学時間（分）</th><th {st}>度数（人）</th></tr>'
    for r, c in zip(rows, CNT):
        s += f"<tr><td {st}>{r}</td><td {st}>{c}</td></tr>"
    return s + f"<tr><th {st}>合計</th><td {st}>20</td></tr></table>"


def p3():
    q1 = Q("(1)", "ある劇の入場券は、大人1枚500円、中学生1枚300円である。この入場券を合わせて40枚売ったところ、売り上げは15600円だった。売れた大人の入場券と中学生の入場券は、それぞれ何枚か求めなさい。",
           W(r"大人 $x$ 枚、中学生 $y$ 枚とする<br>$\begin{cases}x+y=40\\500x+300y=15600\end{cases}$　下を100でわる $5x+3y=156$<br>上を3倍してひく　$2x=36$　$x=18$　$y=22$"),
           A("大人18枚、中学生22枚", "w30"), 26)
    q2 = Q("(2)", "ある中学校の昨年度の生徒数は、男子と女子を合わせて200人だった。今年度は、昨年度とくらべて男子が10％増え、女子が5％減ったので、全体では5人増えた。今年度の男子と女子の人数をそれぞれ求めなさい。",
           W(r"昨年度の男子 $x$ 人、女子 $y$ 人とする<br>$\begin{cases}x+y=200\\0.1x-0.05y=5\end{cases}$　下を20倍 $2x-y=100$<br>たして $3x=300$　$x=100$　$y=100$<br>今年度　男子 $100\times1.1=110$、女子 $100\times0.95=95$"),
           A("男子110人、女子95人", "w30"), 30)
    d = '<div class="flex"><div class="grow">'
    d += Q("(1)", "最頻値を求めなさい。", W("度数がいちばん多いのは10分以上15分未満（8人）。階級値は (10＋15)÷2"), A("12.5分", "w20"), 6)
    d += Q("(2)", "10分以上15分未満の階級の相対度数を求めなさい。", W(r"$8\div20$"), A("0.40", "w20"), 6)
    d += '</div>' + f'<div class="fig">{tbl()}</div></div>'
    d += '<div class="grid2">'
    d += Q("(3)", "15分未満の生徒の累積相対度数を求めなさい。", W(r"15分未満は $3+6+8=17$ 人　$17\div20$"), A("0.85", "w20"), 8)
    d += Q("(4)", "中央値がふくまれる階級を答えなさい。", W("20人の中央値は10番目と11番目の平均。少ないほうから数えると 3人・9人・17人 → 10番目も11番目も10分以上15分未満"), A("10分以上15分未満", "w30"), 8)
    d += '</div>'
    return f"""<section class="page">{header("大問2・3　連立方程式／データの活用")}
<div class="lead"><b>大問2</b>　次の(1)、(2)の問いに答えなさい。</div>
{q1}{q2}
<div class="lead" style="margin-top:3mm"><b>大問3</b>　右の表は、ある中学校の2年生20人の通学時間を度数分布表にまとめたものである。次の(1)〜(4)の問いに答えなさい。</div>
{d}
</section>"""


def p4():
    k = ('<div class="flex"><div class="grow">'
         + Q("(1)", "辺ABとねじれの位置にある辺をすべて答えなさい。", W("ABと平行でなく、交わらない辺"), A("辺CG、辺DH、辺EH、辺FG", "w30"), 6)
         + Q("(2)", "面ABCDと平行な辺をすべて答えなさい。", W("向かい合う面EFGHの辺"), A("辺EF、辺FG、辺GH、辺HE", "w30"), 6)
         + f'</div><div class="fig">{cube_svg()}</div></div>'
         + '<div class="grid2">'
         + Q("(3)", "この立方体の1辺が4cmのとき、表面積と体積を求めなさい。", W(r"表面積 $4\times4\times6$　体積 $4\times4\times4$"), A("96cm²、64cm³", "w30"), 8)
         + Q("(4)", "底面の半径が3cm、高さが4cm、母線の長さが5cmの円錐の体積と表面積を求めなさい。ただし、円周率はπとする。",
             W(r"体積 $\dfrac13\times\pi\times3^2\times4=12\pi$<br>側面のおうぎ形 $\pi\times5^2\times\dfrac{2\pi\times3}{2\pi\times5}=15\pi$　底面 $9\pi$"),
             A(r"$12\pi$ cm³、$24\pi$ cm²", "w30"), 12)
         + '</div>')
    f = ('<div class="grid2">'
         + Q("(1)", r"一次関数 $y=-2x+6$ のグラフの傾きと切片を答えなさい。", W(r"$y=ax+b$ の $a$ が傾き、$b$ が切片"), A("傾き $-2$、切片 6", "w30"), 6)
         + Q("(2)", r"一次関数 $y=-2x+6$ で、$x$ の増加量が3のときの $y$ の増加量を求めなさい。", W(r"$y$ の増加量＝傾き×$x$ の増加量　$-2\times3$"), A("$-6$", "w20"), 6)
         + Q("(3)", r"一次関数 $y=-2x+6$ で、$x$ の変域が $1\leqq x\leqq4$ のときの $y$ の変域を求めなさい。", W(r"$x=1$ のとき $y=4$、$x=4$ のとき $y=-2$（右下がり）"), A(r"$-2\leqq y\leqq4$", "w30"), 8)
         + Q("(4)", r"2点 $(-1,\ -1)$、$(2,\ 5)$ を通る直線の式を求めなさい。", W(r"傾き $\dfrac{5-(-1)}{2-(-1)}=2$　$y=2x+b$ に $(2,\ 5)$ を代入 $5=4+b$　$b=1$"), A(r"$y=2x+1$", "w30"), 8)
         + '</div>'
         + Q("(5)", r"20Lの水が入った水そうから、毎分2Lずつ水をぬく。水をぬきはじめてから $x$ 分後の水の量を $y$ Lとするとき、$y$ を $x$ の式で表しなさい。また、水そうが空になるのは何分後か求めなさい。",
             W(r"$y=-2x+20$　$y=0$ のとき $0=-2x+20$　$x=10$"), A(r"$y=-2x+20$、10分後", "w30"), 8))
    return f"""<section class="page">{header("大問4・5　空間図形／一次関数")}
<div class="lead"><b>大問4</b>　右の図の立方体ABCDEFGHについて、次の(1)〜(3)の問いに答えなさい。また、(4)に答えなさい。</div>
{k}
<div class="lead" style="margin-top:2mm"><b>大問5</b>　次の(1)〜(5)の問いに答えなさい。</div>
{f}
</section>"""


def body():
    return D.p9() + D.p10() + p3() + p4()


JOBS = [("c2_jitsu_yosou_mix1", body)]

if __name__ == "__main__":
    run(JOBS)
