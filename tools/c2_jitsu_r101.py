"""実力テスト 令和元年度 2年・1月（大問1〜5）を、大問1／単元別の PDF にする。test id は r1-2-01。

  大問1        小問集合                         c2_jitsu_r101_d1
  大問2-1      連立方程式の利用（生徒数の増減）  c2_jitsu_r101_renritsu
  大問2-2      データの活用（最頻値・中央値）    c2_jitsu_r101_data
  大問3-1・2   文字式の利用（偶数・連続する整数）c2_jitsu_r101_moji
  大問3-3      平面図形（合同の証明）            c2_jitsu_r101_zukei
  大問4        一次関数（2直線と三角形）         c2_jitsu_r101_ichiji
  大問5        空間図形（立方体・正八面体）      c2_jitsu_r101_kuukan

実行：cd tools && python3 c2_jitsu_r101.py
"""
from fractions import Fraction as F
import math
from c2_jitsu_lib import A, W, BX, Q, lines, T, L, right_mark, _arc, make_header, svg, dot, circle, poly, arc_at, circ_x, run

# ================= 答えの確認 =================
assert -2 - (-6) == 4 and F(-3, 4) - F(1, 6) == F(-11, 12) and 54 // -9 == -6
assert 120 * F(150, 200) == 90 and F(18, 6) == 3
assert 540 - (180 - 65) - 90 - (180 - 80) - 110 == 125
x, y = 250, 300
assert x + y == 550 and F(4, 100) * x + F(5, 100) * y == 25
EGG = sorted([60, 63, 58, 62, 60, 64, 62, 63, 60, 61])
assert max(set(EGG), key=EGG.count) == 60 and F(EGG[4] + EGG[5], 2) == F(123, 2)
assert all((n - 1) + n + (n + 1) == 3 * n for n in range(-3, 4))
assert 180 - 90 - 42 == 48
xa = F(11 - 3, 4)
assert (xa, -3 * xa + 11) == (2, 5) and F(1, 2) * (1 - (-3)) * 3 == 6
assert F(6 * 6, 2) == 18 and 2 * F(1, 3) * 18 * 3 == 36

TAG = "令和元年度　2年・1月"
header = make_header(TAG)


# ================= 図 =================
def pent_svg():
    P = {"T": (70, 30), "Lf": (16, 74), "BL": (16, 160), "BR": (196, 160), "R": (206, 102)}
    s = poly([P["T"], P["R"], P["BR"], P["BL"], P["Lf"]])
    d = (P["T"][0] - P["R"][0], P["T"][1] - P["R"][1])
    s += L(P["T"], (P["T"][0] + d[0] * 0.35, P["T"][1] + d[1] * 0.35), 1.2)
    s += L(P["BR"], (P["BR"][0] + 36, P["BR"][1]), 1.2)
    s += right_mark(P["BL"], (1, 0), (0, -1), 7)
    s += T(P["T"][0] - 24, P["T"][1] + 6, "65°", "sm") + T(P["Lf"][0] + 14, P["Lf"][1] + 12, '<tspan class="ax">x</tspan>', "sm")
    s += T(P["R"][0] - 20, P["R"][1] + 10, "110°", "sm") + T(P["BR"][0] + 26, P["BR"][1] - 6, "80°", "sm")
    return svg(250, 176, s)


def bp_svg():
    A_, B_, C_ = (90, 14), (20, 176), (176, 176)
    s = poly([A_, B_, C_]) + T(A_[0], A_[1] - 3, "A") + T(B_[0] - 9, B_[1] + 4, "B") + T(C_[0] + 9, C_[1] + 4, "C")
    r = 148
    # 円と AC の交点
    def on_ac(t):
        return (A_[0] + (C_[0] - A_[0]) * t, A_[1] + (C_[1] - A_[1]) * t)
    ts = []
    for i in range(20001):
        t = i / 20000
        p = on_ac(t)
        if abs(math.dist(B_, p) - r) < 0.05:
            if not ts or t - ts[-1] > 0.05:
                ts.append(t)
    E_, D_ = on_ac(ts[0]), on_ac(ts[-1])
    s += _arc(B_, r, math.degrees(math.atan2(-(E_[1] - B_[1]), E_[0] - B_[0])) + 4, math.degrees(math.atan2(-(D_[1] - B_[1]), D_[0] - B_[0])) - 4)
    s += T(E_[0] + 9, E_[1] - 2, "E", "sm") + T(D_[0] + 9, D_[1] + 2, "D", "sm")
    P_ = circ_x(E_, 70, D_, 70, True) if False else None
    # P：D・E から同じ半径の円の交点（AC の外側）
    mid = ((E_[0] + D_[0]) / 2, (E_[1] + D_[1]) / 2)
    n = (mid[0] - B_[0], mid[1] - B_[1])
    k = math.hypot(*n)
    P_ = (mid[0] + n[0] / k * 40, mid[1] + n[1] / k * 40)
    s += arc_at(E_, math.dist(E_, P_), P_, 7) + arc_at(D_, math.dist(D_, P_), P_, 7) + T(P_[0] + 8, P_[1] - 2, "P", "sm")
    c = L(B_, (B_[0] + (P_[0] - B_[0]) * 1.08, B_[1] + (P_[1] - B_[1]) * 1.08), 1.1, False, "#c00") + right_mark(mid, (-n[0] / k, -n[1] / k), ((C_[0] - A_[0]) / math.dist(A_, C_), (C_[1] - A_[1]) / math.dist(A_, C_)), 6)
    return svg(230, 190, s + f'<g class="cons">{c}</g>')


def lines_svg():
    sx = 20
    ox, oy = 110, 150
    X = lambda v: ox + v * sx
    Y = lambda v: oy - v * sx * 0.62
    s = L((X(-5), Y(0)), (X(4.5), Y(0)), 1) + L((X(0), Y(-2)), (X(0), Y(12.5)), 1)
    s += T(X(4.5) + 6, Y(0) + 4, '<tspan class="ax">x</tspan>', "pl") + T(X(0) + 4, Y(12.5) + 2, '<tspan class="ax">y</tspan>', "pl", "start") + T(X(0) + 7, Y(0) + 12, "O", "sm")
    s += L((X(-0.4), Y(12.2)), (X(4.3), Y(-1.9)), 1.2) + L((X(-4.8), Y(-1.8)), (X(4.4), Y(7.4)), 1.2)
    s += T(X(-0.6), Y(12.2) - 2, "①", "sm") + T(X(4.4) + 8, Y(7.4) - 2, "②", "sm")
    s += dot((X(2), Y(5))) + dot((X(0), Y(11))) + dot((X(0), Y(3))) + dot((X(-3), Y(0)))
    s += T(X(2) + 9, Y(5) - 2, "A") + T(X(0) - 9, Y(11), "B") + T(X(0) - 9, Y(3) - 3, "C") + T(X(-3) - 2, Y(0) + 13, "D")
    c = L((X(-0.6), Y(4.8)), (X(1.6), Y(-1.8)), 1.1, False, "#c00") + dot((X(1), Y(0)), 2.4, "#c00") + T(X(1) + 6, Y(0) + 13, "E", "sm")
    c += poly([(X(0), Y(3)), (X(-3), Y(0)), (X(1), Y(0))], 1, "rgba(204,0,0,0.12)", "#c00")
    return svg(220, 172, s + f'<g class="cons">{c}</g>')


def cube(S, extra="", ox=20, oy=24):
    P = lambda x, y, z: (ox + x * S + y * S * 0.5, oy + (1 - z) * S + (1 - y) * S * 0.32)
    V = {"A": (0, 0, 1), "B": (1, 0, 1), "C": (1, 1, 1), "D": (0, 1, 1), "E": (0, 0, 0), "F": (1, 0, 0), "G": (1, 1, 0), "H": (0, 1, 0)}
    p = {n: P(*v) for n, v in V.items()}
    s = "".join(L(p[a], p[b], 1.2) for a, b in ["AB", "BC", "CD", "DA", "AE", "BF", "CG", "EF", "FG"])
    s += "".join(L(p[a], p[b], 0.8, True) for a, b in ["DH", "HE", "HG"])
    off = {"A": (-9, 3), "B": (8, 10), "C": (8, -2), "D": (-3, -5), "E": (-9, 6), "F": (4, 13), "G": (9, 4), "H": (8, -4)}
    s += "".join(T(p[n][0] + dx, p[n][1] + dy, n, "sm") for n, (dx, dy) in off.items())
    return s, P


def cube_mn_svg():
    s, P = cube(96)
    M, N, E = P(0.5, 0, 1), P(0, 0.5, 1), P(0, 0, 0)
    s += L(E, M, 1.1) + L(E, N, 1.1) + L(M, N, 1.1) + T(M[0] + 2, M[1] - 5, "M", "sm") + T(N[0] - 9, N[1] - 3, "N", "sm")
    return svg(186, 172, s)


def octa_svg():
    s, P = cube(110)
    C = {"P": P(.5, .5, 1), "U": P(.5, .5, 0), "Q": P(0, .5, .5), "S": P(1, .5, .5), "R": P(.5, 0, .5), "T": P(.5, 1, .5)}
    s = s.replace('stroke="#000"', 'stroke="#999"')
    for a, b in ["PQ", "PR", "PS", "PT", "UQ", "UR", "US", "UT", "QR", "RS", "ST", "TQ"]:
        s += L(C[a], C[b], 1.3)
    off = {"P": (0, -5), "U": (0, 14), "Q": (-9, 4), "S": (9, 4), "R": (-6, 13), "T": (6, -5)}
    s += "".join(T(C[n][0] + dx, C[n][1] + dy, n, "sm") for n, (dx, dy) in off.items())
    return svg(210, 190, s)


def sq_svg():
    s = '<rect x="20" y="16" width="120" height="120" fill="none" stroke="#999" stroke-dasharray="2 2"/>'
    pts = [(80, 16), (140, 76), (80, 136), (20, 76)]
    s += poly(pts, 1.3) + T(80, 11, "T") + T(150, 80, "S") + T(80, 150, "R") + T(10, 80, "Q")
    c = L(pts[0], pts[2], 0.9, True, "#c00") + L(pts[1], pts[3], 0.9, True, "#c00") + T(96, 50, "6cm", "sm") + T(108, 72, "6cm", "sm")
    return svg(170, 158, s + f'<g class="cons">{c}</g>')


def para_svg():
    A_, B_, C_ = (80, 14), (16, 100), (150, 100)
    M_ = ((B_[0] + C_[0]) / 2, 100)
    D_ = (2 * M_[0] - A_[0], 2 * M_[1] - A_[1])
    s = poly([A_, B_, C_]) + L(A_, D_) + L(B_, D_)
    s += T(A_[0], A_[1] - 3, "A") + T(B_[0] - 9, B_[1] + 4, "B") + T(C_[0] + 9, C_[1] + 4, "C") + T(M_[0] + 9, M_[1] + 13, "M", "sm") + T(D_[0], D_[1] + 13, "D")
    return svg(176, D_[1] + 20, s)


# ================= 大問1 =================
def d1():
    c = [Q("(1)", r"$-2-(-6)$ を計算しなさい。", W(r"$-2+6$"), A("4"), 6),
         Q("(2)", r"$-\dfrac34-\dfrac16$ を計算しなさい。", W(r"$-\dfrac9{12}-\dfrac2{12}$"), A(r"$-\dfrac{11}{12}$"), 6),
         Q("(3)", r"$54\div(-3^2)$ を計算しなさい。", W(r"$-3^2=-9$（$-(3\times3)$）　$54\div(-9)$"), A("$-6$"), 6),
         Q("(4)", r"$(3x-5)+(9-6x)$ を計算しなさい。", W(r"$3x-6x-5+9$"), A(r"$-3x+4$"), 6),
         Q("(5)", "小麦粉200gと砂糖150gを使って作るケーキを、同じ配分で小麦粉120gを使って作るとき、砂糖は何g必要か求めなさい。",
           W(r"砂糖を $x$ g とすると　$200:150=120:x$　$200x=18000$　$x=90$"), A("90g"), 8),
         Q("(6)", r"$y$ は $x$ に反比例していて、$x=2$ のとき $y=9$ である。$x=6$ のときの $y$ の値を求めなさい。",
           W(r"$xy=2\times9=18$　$y=\dfrac{18}6$"), A(r"$y=3$"), 8)]
    c7 = ('<div class="q"><div class="flex"><div class="grow"><div class="qt"><span class="no">(7)</span>右の図で、∠<span class="ax">x</span> の大きさを求めなさい。</div>'
          + W(r"五角形の内角の和は $180^\circ\times(5-2)=540^\circ$<br>65°と80°は外角なので、内角は $180^\circ-65^\circ=115^\circ$、$180^\circ-80^\circ=100^\circ$<br>"
              r"$x=540^\circ-(115^\circ+90^\circ+100^\circ+110^\circ)$")
          + f'<div class="al">答　{A("125°", "w20")}</div></div><div class="fig">{pent_svg()}</div></div></div>')
    c8 = ('<div class="q"><div class="flex"><div class="grow"><div class="qt"><span class="no">(8)</span>右の図の△ABCにおいて、下の①、②、③の手順で直線BPを作図する。'
          '<div class="frame" style="font-size:9.3pt">① 点Bを中心として、辺ACと2点で交わる円をかき、辺ACとの交点をそれぞれD、Eとする。<br>② 点D、Eをそれぞれ中心として、等しい半径の円をかき、その交点の1つをPとする。<br>③ 点Bと点Pを通る直線をひく。</div>'
          '直線BPについて常に成り立つことがらを、次のア〜エから1つ選び、記号で答えなさい。'
          '<div class="ch">ア　辺ACの垂直二等分線　　イ　頂点Bを通り辺ACに垂直な直線<br>ウ　∠ABCの二等分線　　エ　頂点Bと辺ACの中点を通る直線</div></div>'
          + W("BD＝BE、PD＝PE なので、B と P はどちらも線分DEの垂直二等分線の上にある。DEはAC上にあるので、直線BPは点Bを通るACの垂線（Bから辺ACへひいた垂線の作図と同じ）")
          + f'<div class="al">答　{A("イ", "w20")}</div></div><div class="fig">{bp_svg()}</div></div></div>')
    return f"""<section class="page tight">{header("大問1　小問集合")}
<div class="lead">次の(1)〜(8)の問いに答えなさい。</div>
<div class="grid2">{"".join(c)}</div>
{c7}{c8}
</section>"""


# ================= 大問2-1 連立方程式 =================
def d2a():
    tb = ('<table class="tb" style="margin:2mm auto"><tr><th></th><th>去年の生徒数(人)</th><th>減少した人数(人)</th><th>今年の生徒数(人)</th></tr>'
          '<tr><th>男　子</th><td><span class="ax">x</span></td><td>' + A(r"$0.04x$", "w20") + r'</td><td>$0.96x$</td></tr>'
          r'<tr><th>女　子</th><td><span class="ax">y</span></td><td>$0.05y$</td><td>$0.95y$</td></tr></table>')
    q1 = Q("(1)", r"次の表は、去年の男子、女子の生徒数をそれぞれ $x$ 人、$y$ 人としたときに、去年の生徒数と減少した人数と今年の生徒数をまとめたものである。表の空らんに当てはまる式を、$x$ を用いて書きなさい。" + tb,
           W(r"男子は4％減少したので　$x\times\dfrac{4}{100}=0.04x$"), "", 4)
    q2 = Q("(2)", "去年の男子、女子の生徒数をそれぞれ求めなさい。",
           W(r"$\begin{cases}x+y=550\\0.04x+0.05y=25\end{cases}$　下の式を100倍して $4x+5y=2500$<br>"
             r"上の式を4倍して $4x+4y=2200$　ひくと $y=300$、$x=550-300=250$"),
           "男子" + A("250人", "w20") + "　女子" + A("300人", "w20"), 40)
    return f"""<section class="page">{header("大問2-1　連立方程式の利用")}
<div class="lead"><b>1</b>　ある学校の去年の生徒数は550人で、去年に比べて今年は男子が4％、女子が5％減少したので、全体で25人少なくなった。このとき、次の(1)、(2)の問いに答えなさい。</div>
{q1}{q2}
</section>"""


# ================= 大問2-2 データ =================
def d2b():
    q1 = Q("(1)", "10個のたまごの重さの最頻値を求めなさい。",
           W("小さい順に並べると　58、60、60、60、61、62、62、63、63、64　いちばん多いのは60g（3個）"), A("60g", "w20"), 10)
    box = ('<div class="frame">10個のたまごの重さの中央値は ' + BX("①", "61.5") + ' gであり、61gは ' + BX("①", "61.5") + ' gより ' + BX("②", "軽い")
           + '。<br>よって、10個のうちでは ' + BX("②", "軽い") + ' ほうであると考えることができる。</div>')
    q2 = Q("(2)", "重さが61gのたまごは、10個のうちでは軽いほうか、それとも重いほうかについて、まどかさんは次のように説明した。①、②に当てはまる数やことばとして適切なものを、次のア〜カからそれぞれ1つずつ選び、記号で答えなさい。"
           + box + '<div class="ch">ア 60　　イ 60.5　　ウ 61.5　　エ 62　　オ 重い　　カ 軽い</div>',
           W(r"10個なので、中央値は5番目と6番目の平均　$\dfrac{61+62}2=61.5$（g）。61gは61.5gより軽い"),
           "①" + A("ウ", "w20") + "　②" + A("カ", "w20"), 10)
    return f"""<section class="page">{header("大問2-2　データの活用")}
<div class="lead"><b>2</b>　下の資料は、ある10個のたまごの重さを調べたものである。このとき、次の(1)、(2)の問いに答えなさい。</div>
<div class="frame" style="display:inline-block;margin-left:8mm">60、63、58、62、60、64、62、63、60、61　（単位はg）</div>
{q1}{q2}
</section>"""


KAIWA = ('<div class="frame" style="font-size:9.4pt;line-height:1.8"><b>【会話】</b><br>'
         'かおるさん：2年生になってから「文字式の利用」と「図形の証明」を学習したよね。<br>'
         'ひなたさん：たとえば、<u>①偶数</u>、奇数と一言で言ってもたくさんあるから、すべての場合を調べるのは大変だけど、文字を使うと説明することができるよね。その条件にあてはまるあらゆる場合にそのことがらが成り立つかについて証明することを「論証」と言うんだって。<br>'
         'かおるさん：予想したことがらが必ず成り立つかどうか示すという点で、<u>②文字式を使って説明すること</u>と、<u>③図形の性質を使って証明すること</u>は共通しているね。</div>')


# ================= 大問3-1・2 文字式の利用 =================
def d3a():
    q1 = Q("1", r"下線部①について、偶数であるものを、次のア〜エからすべて選び、記号で答えなさい。ただし、$m$、$n$ は整数とする。"
           r'<div class="ch">ア　$2m$　　イ　$2n+1$　　ウ　$\dfrac{m+n}2$　　エ　$2(2n+1)$</div>',
           W(r"2×（整数）の形なら偶数。ア・エは2×（整数）。イは奇数。ウは $m+n$ が奇数のとき整数にもならない（例：$m=1,\ n=0$ で $\dfrac12$）"),
           A("ア、エ", "w20"), 10)
    box = ('<div class="frame" style="line-height:2"><b>【かおるさんの説明】</b><br>'
           r'$n$ を整数とし、連続する3つの整数のうち、最も小さい整数を $n-1$ とすると、中央の整数は $n$、最も大きい整数は ' + BX("ⓐ", r"$n+1$") + ' と表される。<br>'
           r'したがって、連続する3つの整数の和は　$(n-1)+n+($' + BX("ⓐ", r"$n+1$") + r'$)$<br>＝' + BX("ⓑ", r"$3n$") + '<br>'
           r'$n$ は整数だから、' + BX("ⓑ", r"$3n$") + ' は3の倍数である。<br>よって、連続する3つの整数の和は、いつでも3の倍数になる。</div>')
    q2 = Q("2", r"下線部②について、「連続する3つの整数の和は、いつでも3の倍数になる」ことを、かおるさんは次のように説明した。ⓐ、ⓑに $n$ を用いた最も簡単な式をそれぞれ書き、【かおるさんの説明】を完成させなさい。" + box,
           W(r"$(n-1)+n+(n+1)=3n$　$3n$ は $3\times$（整数）なので3の倍数"), "", 4)
    return f"""<section class="page">{header("大問3-1・2　文字式の利用")}
<div class="lead">次の【会話】は、かおるさんとひなたさんによる説明や証明についての会話である。このとき、次の1、2の問いに答えなさい。</div>
{KAIWA}{q1}{q2}
</section>"""


# ================= 大問3-3 合同の証明 =================
def d3b():
    prob = (f'<div class="frame"><div class="flex"><div class="grow"><b>【問題】</b><br>右の図Ⅰのように、<u>④△ABCの辺BCの中点をMとし、点Bを通り辺ACに平行な直線と直線AMとの交点をDとする。</u>このとき、AC＝DBであることを証明しなさい。</div>'
            f'<div class="fig">図Ⅰ<br>{para_svg()}</div></div></div>')
    pr = ('<div class="frame" style="line-height:1.9"><b>【証明】</b>　△ACMと△DBMで、'
          + lines("仮定より　CM＝BM……①<br>対頂角は等しいので　∠AMC＝∠DMB……②<br>AC∥BD より、錯角は等しいので　∠ACM＝∠DBM……③<br>"
                  "①、②、③より、1組の辺とその両端の角がそれぞれ等しいので", 30)
          + '△ACM≡△DBM<br>合同な図形では、対応する ' + BX("(b)", "辺") + ' は等しいので、AC＝DB</div>')
    q1 = Q("(1)", "ひなたさんは、AC＝DBであることを次のように証明した。(a) には△ACM≡△DBMの証明の過程を、(b) には当てはまることばを書き、【証明】を完成させなさい。" + pr, "", "", 0)
    q2 = Q("(2)", "ひなたさんは、図Ⅰに、∠BAM＝∠CAM＝42°という条件を加えた。このとき、∠ABMの大きさを求めなさい。",
           W(r"AC∥BD の錯角で ∠BDM＝∠CAM＝42°。△ABDで ∠BAD＝∠BDA＝42° なので AB＝DB。(1)より DB＝AC なので AB＝AC<br>"
             r"△ABCは二等辺三角形で、Mは底辺BCの中点なので AM⊥BC。△ABMで　$180^\circ-90^\circ-42^\circ$"),
           A("48°", "w20"), 20)
    q3 = Q("(3)", "かおるさんは下線部④の条件のまま、点Aと点Dの位置を変えてもAC＝DBとなるかどうか考えた。次のア〜エから適切なものを1つ選び、記号で答えなさい。"
           '<div class="ch">ア　位置を変えた場合も、AC＝DBであることは、すでに(1)の証明で示されている。<br>イ　位置を変えた場合は、AC＝DBであることを、改めて証明する必要がある。<br>'
           'ウ　位置を変えた場合は、AC＝DBであることを、それぞれ辺の長さを測って確認しなければならない。<br>エ　位置を変えた場合は、AC＝DBではない。</div>',
           W("(1)の証明は、④の条件（MはBCの中点、BD∥AC）だけを使っているので、形が変わっても同じ証明がそのまま成り立つ"),
           A("ア", "w20"), 6)
    return f"""<section class="page tight">{header("大問3-3　平面図形（合同の証明）")}
<div class="lead"><b>3</b>　【会話】の下線部③（図形の性質を使って証明すること）について、2人は図形の証明問題について考えることにした。このとき、次の(1)〜(3)の問いに答えなさい。</div>
{prob}{q1}{q2}{q3}
</section>"""


# ================= 大問4 一次関数 =================
def d4():
    q = [Q("1", r"点Bの $y$ 座標を求めなさい。", W(r"Bは直線①と $y$ 軸の交点。①の切片"), A("11", "w20"), 8),
         Q("2", "点Aの座標を求めなさい。", W(r"$-3x+11=x+3$　$-4x=-8$　$x=2$　$y=2+3=5$"), A(r"$(2,\ 5)$", "w20"), 12),
         Q("3", "点Cを通り、直線①に平行な直線の式を求めなさい。", W(r"平行な直線は傾きが等しいので傾き $-3$。C$(0,\ 3)$ を通るので切片3"), A(r"$y=-3x+3$", "w30"), 12),
         Q("4", r"3の直線と $x$ 軸との交点をEとするとき、△CDEの面積を求めなさい。",
           W(r"E：$0=-3x+3$ より $x=1$、E$(1,\ 0)$。D：$0=x+3$ より $x=-3$、D$(-3,\ 0)$<br>DE＝$1-(-3)=4$、高さはCの $y$ 座標3　$\dfrac12\times4\times3$"),
           A("6", "w20"), 16)]
    return f"""<section class="page">{header("大問4　一次関数")}
<div class="flex"><div class="grow"><div class="lead">右の図で、直線①、②の式はそれぞれ $y=-3x+11$、$y=x+3$ である。直線①、②の交点をA、直線①、②と $y$ 軸との交点をそれぞれB、C、直線②と $x$ 軸との交点をDとするとき、次の1〜4の問いに答えなさい。</div>{q[0]}</div>
<div class="fig">{lines_svg()}</div></div>
{q[1]}{q[2]}{q[3]}
</section>"""


# ================= 大問5 空間図形 =================
def d5():
    q1 = Q("1", "辺AEと平行な面をすべて答えなさい。", W("AEをふくむ面（ABFE・AEHD）以外で、AEと交わらない面。AEは面BFGC・面CGHDの辺BF・DHと平行"),
           A("面BFGC、面CGHD", "w30"), 8)
    q2 = Q("2", "図Ⅱは、図Ⅰの立方体において、辺AB、ADの中点をそれぞれM、Nとし、点EとM、Nをそれぞれ結んだものである。このとき、△EMNの最も適切な名称を答えなさい。",
           W(r"△AEMと△AENは、AE＝6、AM＝AN＝3、∠EAM＝∠EAN＝90° で合同なので EM＝EN<br>（EM＝$\sqrt{6^2+3^2}=3\sqrt5$、MN＝$3\sqrt2$ で正三角形ではない）"),
           A("二等辺三角形", "w30"), 10)
    q3a = Q("(1)", "図Ⅲの立体を点Q、R、S、Tを含む平面で切ると、切り口は下の図のようになる。このとき、四角形QRSTの面積を求めなさい。"
            f'<div style="margin-left:10mm">{sq_svg()}</div>',
            W(r"QRSTは正方形で、対角線QS・TRはどちらも立方体の1辺と同じ6cm　ひし形（正方形）の面積＝対角線×対角線÷2　$6\times6\div2$"),
            A("18cm²", "w20"), 4)
    q3b = Q("(2)", "正八面体PQRSTUの体積を求めなさい。",
            W(r"正方形QRSTを底面とする四角すいP−QRSTとU−QRSTを合わせた形。高さはそれぞれ $6\div2=3$<br>$\dfrac13\times18\times3\times2$"),
            A("36cm³", "w20"), 12)
    return f"""<section class="page tight">{header("大問5　空間図形")}
<div class="lead">図Ⅰのように、1辺の長さが6cmの立方体ABCD−EFGHがある。このとき、次の1〜3の問いに答えなさい。</div>
<div class="flex"><div class="grow">{q1}{q2}</div><div class="fig">図Ⅰ・図Ⅱ<br>{cube_mn_svg()}</div></div>
<div class="flex"><div class="grow"><div class="q"><div class="qt"><span class="no">3</span>図Ⅲのように、図Ⅰの立方体の各面の対角線の交点を結んで正八面体PQRSTUをつくる。このとき、次の(1)、(2)の問いに答えなさい。</div></div>{q3a}</div>
<div class="fig">図Ⅲ<br>{octa_svg()}</div></div>
{q3b}
</section>"""


JOBS = [("c2_jitsu_r101_d1", d1), ("c2_jitsu_r101_renritsu", d2a), ("c2_jitsu_r101_data", d2b), ("c2_jitsu_r101_moji", d3a),
        ("c2_jitsu_r101_zukei", d3b), ("c2_jitsu_r101_ichiji", d4), ("c2_jitsu_r101_kuukan", d5)]

if __name__ == "__main__":
    run(JOBS)
