"""実力テスト 令和3年度 2年・1月（大問1〜5）。test id は r3-2-01。

  大問1    小問集合                           c2_jitsu_r301_d1
  大問2-1  データの活用（度数分布表・累積度数） c2_jitsu_r301_data
  大問2-2  連立方程式の利用（入園料）           c2_jitsu_r301_renritsu
  大問3    一次関数（グラフの形・2直線）        c2_jitsu_r301_ichiji
  大問4    平面図形（正三角形・合同の証明）     c2_jitsu_r301_zukei
  大問5    空間図形（円柱）                     c2_jitsu_r301_kuukan
"""
from fractions import Fraction as F
import math
from c2_jitsu_lib import A, W, BX, Q, lines, T, L, right_mark, _arc, make_header, svg, dot, poly, arc_at, circle, run

# ================= 答えの確認 =================
assert -6 + -4 == -10 and 8 / F(-4, 3) == -6 and 210 == 2 * 3 * 5 * 7 and F(4 * F(3, 2), 3) == 2
assert F(24, -6) == -4 and 360 // 20 == 18 and all(9 * n - 2 * (n - 1) == 7 * n + 2 for n in range(1, 5))
A_ = [2, 4, 6, 8, 3, 2]
B_ = [5, 8, 9, 8, 6, 4]
cum = lambda v: [sum(v[:i + 1]) for i in range(len(v))]
assert cum(A_)[2] < 13 <= cum(A_)[3] and cum(B_)[1] < 20 and cum(B_)[2] >= 21
assert F(cum(A_)[3], 25) == F(80, 100) and F(cum(B_)[3], 40) == F(75, 100)
assert 12800 - 720 * 5 == 9200 and 4 + 12 == 16 and 800 * 4 + 500 * 12 == 9200
assert -(-2) - 3 == -1 and 3 * -2 + 5 == -1 and F(1, 2) * 8 * 2 == 8
assert 180 - 60 - 47 == 73
assert 9 * math.pi * 8 == 72 * math.pi and abs(2 * 9 * math.pi / 3 + 6 * math.pi / 3 * 8 + 48 - (22 * math.pi + 48)) < 1e-9

TAG = "令和3年度　2年・1月"
header = make_header(TAG)


def tape_svg():
    s = ""
    k = 7
    for i, (n, y) in enumerate([(1, 20), (2, 50), (3, 80)]):
        x0 = 40
        wd = (9 * n - 2 * (n - 1)) * k
        s += f'<rect x="{x0}" y="{y}" width="{wd}" height="16" fill="none" stroke="#000"/>'
        for j in range(1, n):
            xs = x0 + (7 * j) * k
            s += f'<rect x="{xs}" y="{y}" width="{2 * k}" height="16" fill="#999" stroke="#000"/>'
        s += T(16, y + 12, f"{n}枚", "sm")
    s += T(40 + 4.5 * k, 15, "9cm", "sm") + T(40 + 8 * k + 8, 46, "2cm", "sm")
    return svg(220, 104, s)


def fan_svg():
    O_ = (24, 150)
    r = 130
    A_, B_ = (O_[0] + r, O_[1]), (O_[0], O_[1] - r)
    s = L(O_, A_) + L(O_, B_) + _arc(O_, r, 90, 0) + right_mark(O_, (1, 0), (0, -1), 6)
    s += T(O_[0] - 8, O_[1] + 4, "O") + T(A_[0] + 8, A_[1] + 4, "A") + T(B_[0] - 8, B_[1] + 4, "B")
    P = lambda deg: (O_[0] + r * math.cos(math.radians(deg)), O_[1] - r * math.sin(math.radians(deg)))
    Q_ = P(60)
    c = arc_at(A_, r, Q_, 8) + dot(Q_, 2, "#c00") + T(Q_[0] + 9, Q_[1] - 2, "Q", "sm")
    rr = 70
    pB, pQ = P(90), Q_
    X = P(75)
    # B・Q から同じ半径の弧の交点（∠QOB の二等分線上）
    d = math.dist(pB, pQ) / 2
    hgt = math.sqrt(rr * rr - d * d)
    mid = ((pB[0] + pQ[0]) / 2, (pB[1] + pQ[1]) / 2)
    u = ((X[0] - O_[0]) / r, (X[1] - O_[1]) / r)
    Y = (mid[0] + u[0] * hgt, mid[1] + u[1] * hgt)
    c += arc_at(pB, rr, Y, 8) + arc_at(pQ, rr, Y, 8) + L(O_, (O_[0] + u[0] * (r + 30), O_[1] + u[1] * (r + 30)), 1.1, False, "#c00")
    c += dot(X, 2.6, "#c00") + T(X[0] + 4, X[1] - 8, "P") + L(O_, Q_, 0.8, True, "#c00")
    return svg(190, 168, s + f'<g class="cons">{c}</g>', 0, 0)


def graphs_svg():
    def g(kind, ox):
        s = L((ox + 14, 74), (ox + 96, 74), 1) + L((ox + 14, 74), (ox + 14, 8), 1) + T(ox + 8, 84, "O", "sm") + T(ox + 100, 78, '<tspan class="ax">x</tspan>', "sm") + T(ox + 14, 6, '<tspan class="ax">y</tspan>', "sm")
        if kind == "ア":
            s += L((ox + 14, 74), (ox + 70, 14))
        elif kind == "イ":
            s += '<polyline points="' + " ".join(f"{ox + 14 + t:.1f},{74 - 900 / (t + 14):.1f}" for t in range(6, 82, 2)) + '" fill="none" stroke="#000" stroke-width="1.2"/>'
        elif kind == "ウ":
            s += L((ox + 14, 26), (ox + 90, 26))
        else:
            s += L((ox + 14, 14), (ox + 70, 74))
        return s + T(ox + 4, 12, kind)
    return svg(440, 90, "".join(g(k, i * 110) for i, k in enumerate("アイウエ")))


def lines_svg():
    k = 14
    ox, oy = 110, 112
    X = lambda v: ox + v * k
    Y = lambda v: oy - v * k
    s = L((X(-7), Y(0)), (X(3.5), Y(0)), 1) + L((X(0), Y(-8)), (X(0), Y(6.5)), 1)
    s += T(X(3.5) + 6, Y(0) + 4, '<tspan class="ax">x</tspan>', "pl") + T(X(0) - 4, Y(6.5) + 4, '<tspan class="ax">y</tspan>', "pl", "end") + T(X(0) + 8, Y(0) + 12, "O", "sm")
    s += L((X(-4.2), Y(-7.6)), (X(0.5), Y(6.5)), 1.2) + L((X(-5), Y(2)), (X(5), Y(-8)), 1.2)
    s += dot((X(0), Y(5))) + dot((X(0), Y(-3))) + dot((X(-2), Y(-1)))
    s += T(X(0) + 9, Y(5) + 2, "A") + T(X(0) + 9, Y(-3) + 4, "B") + T(X(-2) - 10, Y(-1) + 2, "C")
    s += T(X(1), Y(6.2), '<tspan class="ax">y</tspan>＝<tspan class="ax">ax</tspan>＋5', "sm", "start") + T(X(-5), Y(2) - 4, '<tspan class="ax">y</tspan>＝−<tspan class="ax">x</tspan>−3', "sm")
    c = poly([(X(0), Y(5)), (X(0), Y(-3)), (X(-2), Y(-1))], 1, "rgba(204,0,0,0.12)", "#c00")
    return svg(220, 232, s + f'<g class="cons">{c}</g>', 0, 0)


def eq_svg():
    k = 30
    s3 = math.sqrt(3)
    P = lambda x, y: (20 + x * k, 190 - y * k)
    A_, B_, C_ = P(3, 3 * s3), P(0, 0), P(6, 0)
    D_ = P(4.2, 0)
    E_ = (C_[0] + (A_[0] - C_[0]) * 1.8 / 6, C_[1] + (A_[1] - C_[1]) * 1.8 / 6)

    def inter(p1, p2, p3, p4):
        d1, d2 = (p2[0] - p1[0], p2[1] - p1[1]), (p4[0] - p3[0], p4[1] - p3[1])
        den = d1[0] * d2[1] - d1[1] * d2[0]
        t = ((p3[0] - p1[0]) * d2[1] - (p3[1] - p1[1]) * d2[0]) / den
        return (p1[0] + t * d1[0], p1[1] + t * d1[1])
    F_ = inter(A_, D_, B_, E_)
    s = poly([A_, B_, C_]) + L(A_, D_) + L(B_, E_)
    s += T(A_[0], A_[1] - 4, "A") + T(B_[0] - 8, B_[1] + 4, "B") + T(C_[0] + 8, C_[1] + 4, "C") + T(D_[0], D_[1] + 13, "D") + T(E_[0] + 8, E_[1] - 2, "E") + T(F_[0] - 8, F_[1] - 2, "F", "sm")
    return svg(220, 204, s)


def net_svg():
    s = '<rect x="40" y="56" width="150" height="40" fill="none" stroke="#000" stroke-width="1.2"/>'
    s += f'<circle cx="62" cy="38" r="18" fill="none" stroke="#000"/><circle cx="62" cy="114" r="18" fill="none" stroke="#000"/>'
    s += T(34, 54, "A", "sm") + T(34, 104, "B", "sm") + T(196, 104, "C", "sm") + T(196, 54, "D", "sm")
    return svg(212, 138, s)


def prism_svg():
    s = '<path d="M20 40 A60 18 0 0 1 120 40" fill="none" stroke="#000"/>' + L((20, 40), (70, 56)) + L((70, 56), (120, 40)) + L((20, 40), (20, 170)) + L((120, 40), (120, 170)) + L((70, 56), (70, 186))
    s += L((20, 170), (70, 186)) + L((70, 186), (120, 170)) + '<path d="M20 170 A60 18 0 0 1 120 170" fill="none" stroke="#000" stroke-dasharray="3 2"/>'
    s += T(70, 34, "120°", "sm") + T(36, 196, "3cm", "sm") + T(104, 196, "3cm", "sm")
    return svg(140, 204, s)


# ================= 大問1 =================
def d1():
    c = [Q("(1)", r"$(-6)+(-4)$ を計算しなさい。", "", A("$-10$"), 6),
         Q("(2)", r"$8\div\left(-\dfrac43\right)$ を計算しなさい。", W(r"$8\times\left(-\dfrac34\right)$"), A("$-6$"), 6),
         Q("(3)", r"$(4x+2y)-(-x+5y)$ を計算しなさい。", W(r"$4x+2y+x-5y$"), A(r"$5x-3y$"), 6),
         Q("(4)", "210を素因数分解しなさい。", W(r"$210=2\times105=2\times3\times35$"), A(r"$2\times3\times5\times7$"), 6),
         Q("(5)", r"比例式 $x:1.5=4:3$ を解きなさい。", W(r"$3x=1.5\times4=6$"), A(r"$x=2$"), 6),
         Q("(6)", r"$y$ は $x$ に反比例していて、$x=8$ のとき $y=3$ である。$x=-6$ のとき、$y$ の値を求めなさい。", W(r"$xy=24$　$y=\dfrac{24}{-6}$"), A(r"$y=-4$"), 6),
         Q("(7)", "正二十角形の1つの外角の大きさを求めなさい。", W(r"外角の和は360°　$360^\circ\div20$"), A("18°"), 6)]
    c8 = ('<div class="q"><div class="flex"><div class="grow"><div class="qt"><span class="no">(8)</span>右の図のように、横の長さが9cmの長方形の紙を、のりしろの幅が2cmとなるようにつないで、横に長い長方形を作っていく。紙を'
          r'$n$ 枚使ってできる長方形の横の長さを、$n$ を用いて表すとき、適切なものを次のア〜エから1つ選び、記号で答えなさい。'
          r'<div class="ch">ア　$7n$ cm　　イ　$(7n+2)$ cm　　ウ　$(7n+9)$ cm　　エ　$(9n-2)$ cm</div></div>'
          + W(r"紙 $n$ 枚の長さ $9n$ から、のりしろ $(n-1)$ か所分 $2(n-1)$ をひく　$9n-2(n-1)=7n+2$（1枚：9、2枚：16 で合う）")
          + f'<div class="al">答　{A("イ", "w20")}</div></div><div class="fig">{tape_svg()}</div></div></div>')
    c9 = ('<div class="q"><div class="flex"><div class="grow"><div class="qt"><span class="no">(9)</span>右の図のように、中心角90°のおうぎ形がある。弧AB上にあって、∠AOP＝75°となる点Pを、コンパスと定規を使って作図しなさい。作図に用いた線は消さずに残しておくこと。</div>'
          + W("① Aを中心に半径OAの円をかき、弧ABとの交点をQとする（△OAQは正三角形なので ∠AOQ＝60°）。<br>"
              "② ∠QOB（＝30°）の二等分線をひき、弧ABとの交点をPとする。　$60^\\circ+15^\\circ=75^\\circ$")
          + f'</div><div class="fig">{fan_svg()}</div></div></div>')
    return f"""<section class="page tight">{header("大問1　小問集合")}
<div class="lead">次の(1)〜(9)の問いに答えなさい。</div>
<div class="grid2">{"".join(c)}</div>
{c8}{c9}
</section>"""


# ================= 大問2-1 データ =================
def d2a():
    rows = [("6.5 〜 7.0", 2, 2, 5, 5), ("7.0 〜 7.5", 4, 6, 8, 13), ("7.5 〜 8.0", 6, 12, 9, 22), ("8.0 〜 8.5", 8, 20, 8, 30), ("8.5 〜 9.0", 3, 23, 6, 36), ("9.0 〜 9.5", 2, 25, 4, 40)]
    tb = ('<table class="tb" style="font-size:9pt;margin:1mm auto"><tr><th rowspan="2">記録(秒)</th><th colspan="2">A中学校</th><th colspan="2">B中学校</th></tr>'
          '<tr><th>度数(人)</th><th>累積度数</th><th>度数(人)</th><th>累積度数</th></tr><tr><td style="font-size:7.5pt">以上　未満</td><td></td><td></td><td></td><td></td></tr>'
          + "".join(f"<tr><td>{r[0]}</td><td>{r[1]}</td><td>{r[2]}</td><td>{r[3]}</td><td>{r[4]}</td></tr>" for r in rows)
          + "<tr><td>計</td><td>25</td><td></td><td>40</td><td></td></tr></table>")
    q1 = Q("(1)", "階級の幅を答えなさい。", W(r"$7.0-6.5$"), A("0.5秒", "w20"), 6)
    q2 = Q("(2)", "A中学校とB中学校それぞれの陸上部における50m走の記録で、中央値のふくまれる階級の組み合わせとして正しいものを、次のア〜エから1つ選び、記号で答えなさい。"
           '<div class="ch">ア　A中学校 7.5秒以上8.0秒未満の階級 ／ B中学校 7.5秒以上8.0秒未満の階級<br>イ　A中学校 7.5秒以上8.0秒未満の階級 ／ B中学校 8.0秒以上8.5秒未満の階級<br>'
           'ウ　A中学校 8.0秒以上8.5秒未満の階級 ／ B中学校 7.5秒以上8.0秒未満の階級<br>エ　A中学校 8.0秒以上8.5秒未満の階級 ／ B中学校 8.0秒以上8.5秒未満の階級</div>',
           W("A：25人なので13番目。累積度数は8.0秒未満で12人なので、13番目は8.0〜8.5の階級<br>B：40人なので20番目と21番目。累積度数は7.5秒未満で13人、8.0秒未満で22人なので7.5〜8.0の階級"),
           A("ウ", "w20"), 6)
    q3 = Q("(3)", "それぞれの陸上部では、50mを8.5秒未満で走るという目標を設定している。A中学校とB中学校では、どちらのほうがより目標を達成しているといえるか、それぞれの達成率を％で表し、説明しなさい。",
           lines(r"8.5秒未満の人数は、A中学校が20人、B中学校が30人。<br>達成率は　A中学校 $20\div25=0.8$ → 80％、B中学校 $30\div40=0.75$ → 75％<br>80％＞75％ なので、A中学校のほうがより目標を達成しているといえる。", 26), "", 0)
    return f"""<section class="page">{header("大問2-1　データの活用")}
<div class="lead"><b>1</b>　下の表は、A中学校とB中学校について、陸上部員の50m走の記録を整理したものである。このとき、下の(1)〜(3)の問いに答えなさい。</div>
{tb}{q1}{q2}{q3}
</section>"""


# ================= 大問2-2 連立方程式 =================
def d2b():
    fee = ('<div class="frame"><b>【料金表】</b><table class="tb" style="margin:1mm auto"><tr><th></th><th>おとな</th><th>小学生</th></tr><tr><th>通常料金</th><td>800円</td><td>500円</td></tr></table>'
           '※ 学生割引あり　※ 小学生未満は無料</div>')
    talk = ('<div class="frame" style="font-size:9.4pt;line-height:1.8"><b>【会話】</b><br>せいや：僕たち中学生の入園料はいくらになるのかな。<br>'
            'あんり：学生割引でおとな料金の1割引きということは、800×(1−0.1)＝720円だと思うよ。<br>'
            'せいや：本当だ。今回参加しているのは全部で21人で、そのうち学生割引の適用がある中学生・高校生の参加者は5人だね。それに、小学生未満の参加者はいないよ。<br>'
            'あんり：入園料の合計金額は12800円だから、学生割引が適用されない人の入園料の合計は ' + BX("", "9200") + ' 円になるね。<br>'
            'せいや：なるほど。ということは、<u>参加しているおとなと小学生の人数をそれぞれ求めることができるよね。</u></div>')
    q1 = Q("(1)", "【会話】の中の□に当てはまる数を求めなさい。", W(r"$12800-720\times5=12800-3600$"), A("9200", "w20"), 8)
    q2 = Q("(2)", "【会話】の中の下線部について、参加しているおとなと小学生の人数をそれぞれ求めなさい。",
           W(r"おとなを $x$ 人、小学生を $y$ 人とする。中高生5人をのぞくと $21-5=16$（人）<br>"
             r"$\begin{cases}x+y=16\\800x+500y=9200\end{cases}$　下の式を100でわって $8x+5y=92$、上の式を5倍して $5x+5y=80$<br>ひくと $3x=12$　$x=4$　$y=12$"),
           "おとな" + A("4人", "w20") + "　小学生" + A("12人", "w20"), 34)
    return f"""<section class="page">{header("大問2-2　連立方程式の利用")}
<div class="lead"><b>2</b>　町内の子ども会で遊園地に行くことになり、中学生のせいやさんとあんりさんも一緒に参加することになった。通常の入園料は【料金表】の通りである。この遊園地では、中学生・高校生は学生割引の適用を受け、おとな料金の1割引きとなる。下の【会話】は、2人が入園料について話し合っている場面の一部である。このとき、次の(1)、(2)の問いに答えなさい。</div>
{fee}{talk}{q1}{q2}
</section>"""


# ================= 大問3 一次関数 =================
def d3():
    q1 = Q("1", r"水が120L入っている水そうの排水管を開け、毎分15Lの割合で排水する。排水管を開けてから $x$ 分後の水そうの水の量を $y$ Lとするとき、$x$ と $y$ の関係を表すグラフの形として適切なものを、次のア〜エから1つ選び、記号で答えなさい。"
           f'<div style="margin:1mm 0 0 4mm">{graphs_svg()}</div>',
           W(r"$y=120-15x$（$y=-15x+120$）。切片が120で、右下がりの直線（$x=8$ で $y=0$）"), A("エ", "w20"), 4)
    q2a = Q("(1)", r"点Cの $y$ 座標を求めなさい。", W(r"Cは $y=-x-3$ 上で $x=-2$　$y=2-3$"), A("$-1$", "w20"), 8)
    q2b = Q("(2)", r"$a$ の値を求めなさい。", W(r"C$(-2,\ -1)$ は $y=ax+5$ 上にあるので　$-1=-2a+5$　$2a=6$"), A(r"$a=3$", "w20"), 8)
    q2c = Q("(3)", "△ABCの面積を求めなさい。", W(r"A$(0,\ 5)$、B$(0,\ -3)$ で AB＝8。高さはCの $x$ 座標から2　$\dfrac12\times8\times2$"), A("8", "w20"), 10)
    return f"""<section class="page">{header("大問3　一次関数")}
<div class="lead">次の1、2の問いに答えなさい。</div>
{q1}
<div class="flex"><div class="grow"><div class="q"><div class="qt"><span class="no">2</span>図のように、2つの直線 $y=ax+5$、$y=-x-3$ があり、$y$ 軸との交点をそれぞれA、Bとする。また、この2つの直線の交点をCとする。点Cの $x$ 座標が $-2$ であるとき、次の(1)〜(3)の問いに答えなさい。</div></div>{q2a}{q2b}{q2c}</div>
<div class="fig">{lines_svg()}</div></div>
</section>"""


# ================= 大問4 平面図形 =================
def d4():
    q1 = Q("1", "△ABD≡△BCEであることを証明しなさい。",
           lines("△ABDと△BCEで、<br>正三角形の辺なので　AB＝BC……①<br>正三角形の角なので　∠ABD＝∠BCE＝60°……②<br>仮定より　BD＝CE……③<br>①、②、③より、2組の辺とその間の角がそれぞれ等しいので　△ABD≡△BCE", 34), "", 0)
    q2 = Q("2", "∠BAD＝47°のとき、∠BECの大きさを求めなさい。",
           W(r"1より ∠CBE＝∠BAD＝47°。△BCEで　$180^\circ-60^\circ-47^\circ$"), A("73°", "w20"), 12)
    q3a = Q("(1)", "AEの長さを求めなさい。", W(r"CE＝BD＝3cm、AC＝AB＝6cm　$6-3$"), A("3cm", "w20"), 8)
    q3b = Q("(2)", "∠BEAの大きさを求めなさい。",
           W("AE＝EC＝3cmなので、EはACの中点。正三角形（二等辺三角形）の頂点BとACの中点を結ぶ線は、ACに垂直"), A("90°", "w20"), 10)
    return f"""<section class="page">{header("大問4　平面図形（合同の証明）")}
<div class="flex"><div class="grow"><div class="lead">下の図のように、正三角形ABCの辺BC、AC上に、BD＝CEとなるようにそれぞれ点D、Eをとり、BEとADの交点をFとする。このとき、次の1〜3の問いに答えなさい。</div>{q1}</div>
<div class="fig">{eq_svg()}</div></div>
{q2}
<div class="q"><div class="qt"><span class="no">3</span>AB＝6cm、BD＝3cmのとき、次の(1)、(2)の問いに答えなさい。</div></div>
{q3a}{q3b}
</section>"""


# ================= 大問5 円柱 =================
def d5():
    q1 = Q("1", "図Ⅰにおいて、ABの長さを求めなさい。", W("ABは側面の長方形のたての辺で、円柱の高さと同じ"), A("8cm", "w20"), 8)
    q2 = Q("2", "図Ⅰにおいて、ADの長さとして適切なものを、次のア〜エから1つ選び、記号で答えなさい。"
           r'<div class="ch">ア　$3\pi$ cm　　イ　$6\pi$ cm　　ウ　$8\pi$ cm　　エ　$9\pi$ cm</div>',
           W(r"ADは底面の円周と同じ長さ　$2\pi\times3=6\pi$"), A("イ", "w20"), 6)
    q3 = Q("3", "図Ⅰの展開図を組み立ててできる立体を、円柱Pとする。このとき、円柱Pの体積を求めなさい。", W(r"$\pi\times3^2\times8$"), A(r"$72\pi$ cm³", "w20"), 10)
    q4 = Q("4", "図Ⅱのように、円柱Pを、底面の中心角が120°のおうぎ形になるように垂直な平面で切ったものを立体Qとする。このとき、立体Qの表面積を求めなさい。",
           W(r"底面（おうぎ形）2つ：$\pi\times3^2\times\dfrac{120}{360}\times2=6\pi$<br>"
             r"曲がった側面：$6\pi\times\dfrac{120}{360}\times8=16\pi$<br>切り口の長方形2つ：$3\times8\times2=48$　合計 $6\pi+16\pi+48$"),
           A(r"$(22\pi+48)$ cm²", "w30"), 22)
    return f"""<section class="page tight">{header("大問5　空間図形（円柱）")}
<div class="flex"><div class="grow"><div class="lead">図Ⅰは、底面の半径が3cm、高さが8cmの円柱の展開図である。このとき、次の1〜4の問いに答えなさい。ただし、円周率はπとする。</div>{q1}{q2}</div>
<div class="fig">図Ⅰ<br>{net_svg()}</div></div>
{q3}
<div class="flex"><div class="grow">{q4}</div><div class="fig">図Ⅱ<br>{prism_svg()}</div></div>
</section>"""


JOBS = [("c2_jitsu_r301_d1", d1), ("c2_jitsu_r301_data", d2a), ("c2_jitsu_r301_renritsu", d2b),
        ("c2_jitsu_r301_ichiji", d3), ("c2_jitsu_r301_zukei", d4), ("c2_jitsu_r301_kuukan", d5)]

if __name__ == "__main__":
    run(JOBS)
