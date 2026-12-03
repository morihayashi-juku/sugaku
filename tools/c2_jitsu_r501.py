"""実力テスト 令和5年度 2年・1月（大問1〜5）。test id は r5-2-01。

  大問1    小問集合                             c2_jitsu_r501_d1
  大問2-1  データの活用（ヒストグラム）          c2_jitsu_r501_data
  大問2-2  連立方程式の利用（池のまわりを歩く）  c2_jitsu_r501_renritsu
  大問3    一次関数（2直線と三角形）             c2_jitsu_r501_ichiji
  大問4    平面図形（四角形・合同の証明・角）    c2_jitsu_r501_zukei
  大問5    空間図形（円柱）                      c2_jitsu_r501_kuukan
"""
from fractions import Fraction as F
import math
from c2_jitsu_lib import A, W, BX, Q, lines, T, L, right_mark, _arc, make_header, svg, dot, poly, perp_bis, arc_at, circ_x, run

# ================= 答えの確認 =================
assert 4 - (-6) == 10 and (-2) ** 2 * 5 == 20 and 78 == 2 * 3 * 13 and F(27, 10) / F(3, 10) == 9 and 360 // 12 == 30
BOY, GIRL = [0, 6, 3, 3, 3], [1, 3, 4, 1, 1]
assert sum(BOY) == 15 and sum(GIRL) == 10
cum = lambda v: [sum(v[:i + 1]) for i in range(len(v))]
assert cum(BOY)[1] < 8 <= cum(BOY)[2] and cum(GIRL)[1] < 5 and cum(GIRL)[2] >= 6
assert F(cum(BOY)[1], 15) == F(cum(GIRL)[1], 10) == F(2, 5)
x, y = 90, 60
assert 6 * x + 6 * y == 900 and 30 * x - 30 * y == 900
assert 2 * 4 - 2 == 6 and F(6 - 10, 4) == -1 and 10 - (-2) == 12
assert (2 + 10, 2 * -2 - 2) == (12, -6) and F(1, 2) * 18 * 6 == 54
a = 70
assert 180 - 2 * a == 40 and (80 - 40) // 2 == 20
assert 180 - 90 - 15 == 75 and (180 - (80 - 30)) / 2 == 65 and 180 - 75 - 65 == 40
assert 2 * 1 * 3 == 6 and F(1, 3) * 60 * 2 == 40

TAG = "令和5年度　2年・1月"
header = make_header(TAG)


def ang_svg():
    A_ = (20, 150)
    B_ = (190, 150)
    C_ = (A_[0] + 150 * math.cos(math.radians(62)), A_[1] - 150 * math.sin(math.radians(62)))
    s = L(A_, B_, 1.2) + L(A_, C_, 1.2) + T(A_[0] - 8, A_[1] + 4, "A") + T(B_[0] + 8, B_[1] + 4, "B") + T(C_[0] + 2, C_[1] - 5, "C")
    c, u, v = perp_bis(A_, B_, 110, 1.15, "#c00")
    r = 50
    X1, X2 = (A_[0] + r, A_[1]), (A_[0] + r * math.cos(math.radians(62)), A_[1] - r * math.sin(math.radians(62)))
    c += _arc(A_, r, 68, -6)
    Y = circ_x(X1, 46, X2, 46, True)
    Y = Y if math.dist(Y, A_) > r else circ_x(X1, 46, X2, 46, False)
    c += arc_at(X1, 46, Y, 9) + arc_at(X2, 46, Y, 9)
    mx = (A_[0] + B_[0]) / 2
    t = (mx - A_[0]) / (Y[0] - A_[0])
    P_ = (mx, A_[1] + (Y[1] - A_[1]) * t)
    c += L(A_, (A_[0] + (P_[0] - A_[0]) * 1.25, A_[1] + (P_[1] - A_[1]) * 1.25), 1.1, False, "#c00") + dot(P_, 2.8, "#c00") + T(P_[0] + 10, P_[1] - 4, "P")
    return svg(220, 172, s + f'<g class="cons">{c}</g>', 0, -6)


def hist(title, cnt):
    Lx, Tp, Wd, Hh = 28, 22, 130, 96
    xs = lambda v: Lx + v / 10 * Wd
    ys = lambda v: Tp + Hh - v / 6 * Hh
    s = T(Lx + Wd / 2, 14, title, "sm") + T(4, Tp - 4, "(人)", "sm", "start")
    for v in range(0, 7, 2):
        s += L((Lx, ys(v)), (Lx + Wd, ys(v)), 0.5, True, "#888") + T(Lx - 4, ys(v) + 3, str(v), "sm", "end")
    for i, c in enumerate(cnt):
        if c:
            s += f'<rect x="{xs(2 * i):.1f}" y="{ys(c):.1f}" width="{Wd / 5:.1f}" height="{Hh * c / 6:.1f}" fill="#ddd" stroke="#000"/>'
    for v in range(0, 11, 2):
        s += T(xs(v), Tp + Hh + 12, str(v), "sm")
    s += L((Lx, Tp), (Lx, Tp + Hh), 1) + L((Lx, Tp + Hh), (Lx + Wd, Tp + Hh), 1) + T(Lx + Wd + 4, Tp + Hh + 12, "(本)", "sm", "start")
    return svg(190, Tp + Hh + 18, s)


def pond_svg():
    s = '<path d="M120 26 C160 20 178 60 166 92 C190 110 160 150 110 148 C60 146 40 110 56 80 C66 56 84 60 92 52 C96 36 106 28 120 26 Z" fill="none" stroke="#000" stroke-width="1.4"/>'
    s += L((120, 20), (120, 32)) + T(120, 14, "出発点", "sm") + T(108, 100, "池")
    return svg(220, 156, s)


def lines_svg():
    k = 13
    ox, oy = 46, 160
    X = lambda v: ox + v * k
    Y = lambda v: oy - v * k
    s = L((X(-2.6), Y(0)), (X(12), Y(0)), 1) + L((X(0), Y(-7)), (X(0), Y(11.5)), 1)
    s += T(X(12) + 6, Y(0) + 4, '<tspan class="ax">x</tspan>', "pl") + T(X(0) + 4, Y(11.5) + 2, '<tspan class="ax">y</tspan>', "pl", "start") + T(X(0) - 8, Y(0) + 12, "O", "sm")
    s += L((X(-1.4), Y(11.4)), (X(11.6), Y(-1.6)), 1.2) + L((X(-2.4), Y(-6.8)), (X(6.6), Y(11.2)), 1.2)
    s += T(X(-1.6), Y(11.4) - 4, "①", "sm") + T(X(6.6) + 6, Y(11.2) - 2, "②", "sm")
    s += dot((X(4), Y(6))) + dot((X(0), Y(10))) + dot((X(0), Y(-2)))
    s += T(X(0) - 8, Y(10) - 2, "B") + T(X(0) - 8, Y(-2) + 4, "C")
    s += T(X(4) + 10, Y(6) + 2, "A")
    c = L((X(-2), Y(13)), (X(-2), Y(-7)), 0.9, True, "#c00") + poly([(X(4), Y(6)), (X(-2), Y(12)), (X(-2), Y(-6))], 1, "rgba(204,0,0,0.12)", "#c00")
    c += T(X(-2) - 10, Y(12), "D", "sm") + T(X(-2) - 10, Y(-6) + 4, "E", "sm")
    return svg(220, 270, s + f'<g class="cons">{c}</g>', 0, -6)


def kite_svg():
    k = 15
    P = lambda p: (20 + p[0] * k, 160 - p[1] * k)
    pol = lambda r, d: (r * math.cos(math.radians(d)), r * math.sin(math.radians(d)))
    B0, C0, A0 = (0, 0), (10, 0), pol(10, 80)
    D0 = pol(10 / math.cos(math.radians(40)), 40)
    E0, F0 = pol(10 / math.cos(math.radians(15)), 65), pol(10 / math.cos(math.radians(15)), 15)
    A_, B_, C_, D_, E_, F_ = map(P, (A0, B0, C0, D0, E0, F0))
    s = poly([A_, B_, C_, D_]) + L(B_, E_) + L(B_, F_) + L(E_, F_)
    s += T(A_[0] - 6, A_[1] - 4, "A") + T(B_[0] - 8, B_[1] + 6, "B") + T(C_[0] + 6, C_[1] + 10, "C") + T(D_[0] + 8, D_[1] - 2, "D") + T(E_[0] + 2, E_[1] - 5, "E") + T(F_[0] + 8, F_[1] + 4, "F")
    return svg(200, 176, s, 0, 0)


def cyl_svg():
    s = '<ellipse cx="40" cy="22" rx="22" ry="7" fill="none" stroke="#000"/>' + L((18, 22), (18, 94)) + L((62, 22), (62, 94))
    s += '<path d="M18 94 A22 7 0 0 0 62 94" fill="none" stroke="#000"/><path d="M18 94 A22 7 0 0 1 62 94" fill="none" stroke="#000" stroke-dasharray="3 2"/>'
    s += dot((40, 22), 1.6) + dot((24, 26), 1.6) + T(70, 14, "O", "sm") + L((42, 21), (66, 12), 0.6) + T(24, 40, "P", "sm")
    return svg(90, 106, s)


def roll_svg():
    s = poly([(14, 112), (60, 58), (250, 58), (204, 112)], 1.2)
    s += T(8, 118, "A", "sm") + T(56, 52, "D", "sm") + T(256, 52, "C", "sm") + T(210, 120, "B", "sm")
    s += '<ellipse cx="56" cy="92" rx="14" ry="20" fill="#fff" stroke="#000"/>' + L((56, 72), (90, 50)) + L((56, 112), (90, 90))
    s += '<path d="M90 50 A14 20 0 0 1 90 90" fill="none" stroke="#000"/><path d="M90 50 A14 20 0 0 0 90 90" fill="none" stroke="#000" stroke-dasharray="3 2"/>'
    s += dot((56, 92), 1.6) + T(62, 88, "O", "sm") + dot((56, 112), 1.6) + T(60, 124, "P", "sm")
    s += L((120, 32), (180, 32), 1) + '<path d="M180 32 l-6 -3 v6 z"/>'
    return svg(270, 130, s)


def vgraphs_svg():
    def g(kind, ox):
        s = L((ox + 14, 74), (ox + 92, 74), 1) + L((ox + 14, 74), (ox + 14, 10), 1) + T(ox + 10, 86, "O", "sm") + T(ox + 4, 10, kind)
        if kind == "ア":
            s += L((ox + 14, 30), (ox + 46, 30)) + L((ox + 46, 30), (ox + 80, 74))
        elif kind == "イ":
            s += L((ox + 18, 74), (ox + 50, 24)) + L((ox + 50, 24), (ox + 82, 74))
        elif kind == "ウ":
            s += L((ox + 14, 30), (ox + 86, 30))
        else:
            s += L((ox + 14, 74), (ox + 48, 30)) + L((ox + 48, 30), (ox + 86, 30))
        return s
    return svg(420, 92, "".join(g(k, i * 104) for i, k in enumerate("アイウエ")))


# ================= 大問1 =================
def d1():
    c = [Q("(1)", r"$4-(-6)$ を計算しなさい。", W(r"$4+6$"), A("10"), 6),
         Q("(2)", r"$(-2)^2\times5$ を計算しなさい。", W(r"$4\times5$"), A("20"), 6),
         Q("(3)", "78を素因数分解しなさい。", W(r"$78=2\times39=2\times3\times13$"), A(r"$2\times3\times13$"), 6),
         Q("(4)", r"$3(x+y)+4(x-y)$ を計算しなさい。", W(r"$3x+3y+4x-4y$"), A(r"$7x-y$"), 6),
         Q("(5)", r"等式 $V=\dfrac13Sh$ を $h$ について解いた式として適切なものを、次のア〜エから1つ選び、記号で答えなさい。"
           r'<div class="ch">ア $h=3V-S$　イ $h=3SV$　ウ $h=\dfrac13SV$　エ $h=\dfrac{3V}S$</div>',
           W(r"両辺を3倍　$3V=Sh$　両辺を $S$ でわる"), A("エ"), 6),
         Q("(6)", r"方程式 $2.6x-2.7=2.3x$ を解きなさい。", W(r"両辺を10倍　$26x-27=23x$　$3x=27$"), A(r"$x=9$"), 6),
         Q("(7)", "正十二角形の1つの外角の大きさを求めなさい。", W(r"$360^\circ\div12$"), A("30°"), 6)]
    c8 = ('<div class="q"><div class="flex"><div class="grow"><div class="qt"><span class="no">(8)</span>右の図のように、線分ABと線分ACがある。線分ABの垂直二等分線上にあり、線分AB、ACまでの距離が等しい点Pを、コンパスと定規を使って作図しなさい。作図に用いた線は消さずに残しておくこと。</div>'
          + W("① 線分ABの垂直二等分線をひく。<br>② 2つの線分AB、ACまでの距離が等しい点は∠BACの二等分線の上にあるので、∠BACの二等分線をひく。<br>③ ①と②の交点がP。")
          + f'</div><div class="fig">{ang_svg()}</div></div></div>')
    return f"""<section class="page">{header("大問1　小問集合")}
<div class="lead">次の(1)〜(8)の問いに答えなさい。</div>
<div class="grid2">{"".join(c)}</div>
{c8}
</section>"""


# ================= 大問2-1 データ =================
def d2a():
    q1 = Q("(1)", "このヒストグラムから読み取れることとして、<b>正しいといえること</b>を、次のア〜エから1つ選び、記号で答えなさい。"
           '<div class="ch">ア　このバスケットボール部の記録の最小値は2本以上である。<br>イ　男子の最頻値と女子の最頻値は等しい。<br>'
           'ウ　男子の中央値を含む階級と女子の中央値を含む階級は等しい。<br>エ　シュートが10本すべて成功した人は、男子にも女子にもいる。</div>',
           W("ア：女子に0本以上2本未満が1人いる ×　イ：男子 3本（2〜4）、女子 5本（4〜6）×<br>"
             "ウ：男子15人の8番目、女子10人の5・6番目は、どちらも4本以上6本未満の階級 ○　エ：いちばん右は8本以上10本未満の階級で、10本の人がいるとはいえない ×"),
           A("ウ", "w20"), 8)
    q2 = Q("(2)", "れおさんは、このバスケットボール部でシュートが成功した本数が4本未満の人数の割合は、女子より男子の方が大きいと考えた。しかし、この考えはまちがっている。その理由を、シュートが成功した本数が2本以上4本未満の階級の累積相対度数を、男子と女子それぞれについて示し、説明しなさい。",
           lines(r"2本以上4本未満の階級の累積相対度数は、男子が $(0+6)\div15=0.40$、女子が $(1+3)\div10=0.40$ である。<br>"
                 r"どちらも0.40で等しいので、4本未満の人数の割合は女子より男子の方が大きいとはいえない（男女で同じ）。", 26), "", 0)
    return f"""<section class="page">{header("大問2-1　データの活用")}
<div class="lead"><b>1</b>　ある中学校のバスケットボール部の男子15人と女子10人が、フリースローを1人10本ずつ行い、シュートが成功した本数を記録した。図Ⅰは男子について、図Ⅱは女子についての記録をそれぞれヒストグラムに表したものである。例えば、記録が0本以上2本未満の男子は0人、女子は1人であることがわかる。このとき、次の(1)、(2)の問いに答えなさい。</div>
<div style="text-align:center">図Ⅰ {hist("男子の記録", BOY)}　　図Ⅱ {hist("女子の記録", GIRL)}</div>
{q1}{q2}
</section>"""


# ================= 大問2-2 連立方程式 =================
def d2b():
    talk = ('<div class="frame" style="font-size:9.3pt;line-height:1.8"><b>【会話】</b><br>まなみ：私の歩く速さを毎分 <span class="ax">x</span> m、りなさんの歩く速さを毎分 <span class="ax">y</span> mとして考えてみよう。<br>'
            'りな：反対方向に歩いた場合は、同時に出発して出会うまでにそれぞれが歩いた道のりの和がちょうど1周分の道のりと等しくなるね。<br>'
            r'まなみ：そうだね。なので、このときの式は $6x+6y=900$ と表せるよ。同じ方向に進んだ場合はどうなるかな。<br>'
            r'りな：30分後に追い抜かれたから、式は <u>$30x+30y=900$</u> になるのかな。<br>'
            'まなみ：ちょっと待って。同じ方向に進んでいるから、2人が歩いた道のりの和が1周分の道のりと等しくなるわけではないよね。<br>'
            r'りな：あっ、それならこの式はまちがっているね。2人が出発してから30分後に、まなみさんが私を追い抜いたから、同じ方向に進んだ場合の正しい式は ' + BX("", r"$30x-30y$") + ' ＝900 になるかな。<br>'
            r'まなみ：そうだね。この2つの式を連立方程式として解くと、$x$、$y$ の値がそれぞれ求められるよ。<br>'
            'りな：まなみさんの歩く速さは毎分 ' + BX("①", "90") + ' m、私の歩く速さは毎分 ' + BX("②", "60") + ' mだね。</div>')
    q1 = Q("(1)", "【会話】の中で、りなさんは下線部の式がまちがっていることに気づいた。□に当てはまる式を答えなさい。",
           W("同じ方向に歩くとき、追い抜くまでに、まなみさんはりなさんより1周（900m）多く歩いている　（まなみさんの道のり）−（りなさんの道のり）＝900"),
           A(r"$30x-30y$", "w30"), 8)
    q2 = Q("(2)", "【会話】の①、②に当てはまる数を答えなさい。",
           W(r"$\begin{cases}6x+6y=900\\30x-30y=900\end{cases}$　→　$\begin{cases}x+y=150\\x-y=30\end{cases}$<br>たして $2x=180$　$x=90$　$y=60$"),
           "①" + A("90", "w20") + "　②" + A("60", "w20"), 22)
    return f"""<section class="page tight">{header("大問2-2　連立方程式の利用")}
<div class="flex"><div class="grow"><div class="lead"><b>2</b>　まなみさんとりなさんは、図のような池の周りにある1周900mのコースを、それぞれ一定の速さで歩くことにした。同時に同じ場所を出発して、それぞれ反対の方向に歩くと、出発してから6分後にはじめて出会い、同時に同じ場所を出発して、同じ方向に歩くと、出発してから30分後にまなみさんがりなさんをはじめて追い抜いた。あとの【会話】は、2人がそれぞれ毎分何mの速さで歩いていたのかについて話し合っている場面である。このとき、下の(1)、(2)の問いに答えなさい。</div></div>
<div class="fig">{pond_svg()}</div></div>
{talk}{q1}{q2}
</section>"""


# ================= 大問3 一次関数 =================
def d3():
    q = [Q("1", r"点Aの $y$ 座標を求めなさい。", W(r"Aは②の上で $x=4$　$y=2\times4-2$"), A("6", "w20"), 8),
         Q("2", r"$a$ の値を求めなさい。", W(r"A$(4,\ 6)$ は①の上　$6=4a+10$　$4a=-4$"), A(r"$a=-1$", "w20"), 10),
         Q("3", "線分BCの長さを求めなさい。", W(r"B$(0,\ 10)$、C$(0,\ -2)$　$10-(-2)$"), A("12", "w20"), 10),
         Q("4", r"点$(-2,\ 0)$ を通り $y$ 軸に平行な直線をひき、①のグラフと②のグラフとの交点をそれぞれ点D、Eとする。このとき、△ADEの面積を求めなさい。",
           W(r"D：$y=-(-2)+10=12$ → D$(-2,\ 12)$　E：$y=2\times(-2)-2=-6$ → E$(-2,\ -6)$<br>DE＝$12-(-6)=18$、高さはAまでの横の距離 $4-(-2)=6$　$\dfrac12\times18\times6$"),
           A("54", "w20"), 18)]
    return f"""<section class="page">{header("大問3　一次関数")}
<div class="flex"><div class="grow"><div class="lead">右の図のように、関数 $y=ax+10\\ (a\\lt0)$ …①のグラフと関数 $y=2x-2$ …②のグラフが、点Aで交わっている。また、$y$ 軸と①のグラフ、②のグラフとの交点をそれぞれ点B、Cとする。点Aの $x$ 座標は4である。このとき、次の1〜4の問いに答えなさい。</div>{q[0]}{q[1]}{q[2]}</div>
<div class="fig">{lines_svg()}</div></div>
{q[3]}
</section>"""


# ================= 大問4 平面図形 =================
def d4():
    q1 = Q("1", "△ABE≡△CBFであることを証明しなさい。",
           lines("△ABEと△CBFで、<br>仮定より　AB＝CB……①、AE＝CF……②<br>△BEFで ∠BEF＝∠BFE なので、BEFは二等辺三角形で　BE＝BF……③<br>①、②、③より、3組の辺がそれぞれ等しいので　△ABE≡△CBF", 30), "", 0)
    q2a = Q("(1)", r"∠EBFの大きさを、$a$ を使った最も簡単な式で表しなさい。", W(r"△BEFの内角の和　$180^\circ-a^\circ-a^\circ$"), A(r"$(180-2a)^\circ$", "w30"), 8)
    q2b = Q("(2)", r"$a=70$ のとき、∠FBCの大きさを求めなさい。",
            W(r"∠EBF＝$180^\circ-140^\circ=40^\circ$。1より ∠ABE＝∠CBF なので　∠ABE＋∠CBF＝$80^\circ-40^\circ=40^\circ$、∠FBC＝$40^\circ\div2$"),
            A("20°", "w20"), 10)
    q3 = Q("3", "∠ABE＝15°、∠BCF＝90°のとき、∠DEFの大きさを求めなさい。",
           W(r"合同より ∠BAE＝∠BCF＝90°、∠CBF＝∠ABE＝15°。△ABEで ∠AEB＝$180^\circ-90^\circ-15^\circ=75^\circ$<br>"
             r"∠EBF＝$80^\circ-15^\circ-15^\circ=50^\circ$、∠BEF＝$(180^\circ-50^\circ)\div2=65^\circ$<br>∠DEF＝$180^\circ-75^\circ-65^\circ$"),
           A("40°", "w20"), 18)
    return f"""<section class="page">{header("大問4　平面図形（合同の証明）")}
<div class="flex"><div class="grow"><div class="lead">下の図の四角形ABCDにおいて、点E、Fはそれぞれ辺AD、辺CD上の点である。AB＝CB、AE＝CF、∠BEF＝∠BFE、∠ABC＝80°である。このとき、次の1〜3の問いに答えなさい。</div>{q1}</div>
<div class="fig">{kite_svg()}</div></div>
<div class="q"><div class="qt"><span class="no">2</span>∠BEF＝$a$°とするとき、次の(1)、(2)の問いに答えなさい。</div></div>
{q2a}{q2b}{q3}
</section>"""


# ================= 大問5 円柱 =================
def d5():
    q1 = Q("1", "図Ⅰの円柱を、底面に垂直な平面で切るとき、切り口の形はどんな図形か、最も適切な名称を答えなさい。",
           W("底面に垂直に切ると、切り口は上下の辺が底面と平行で、横の辺が高さと同じ長さの四角形（4つの角が直角）"), A("長方形", "w20"), 6)
    q2 = Q("2", "図Ⅰの円柱の側面積を求めなさい。", W(r"側面は たて3cm、横（底面の円周）$2\pi\times1=2\pi$ cm の長方形　$3\times2\pi$"), A(r"$6\pi$ cm²", "w20"), 8)
    q3a = Q("(1)", "5つの点O、A、B、C、Dを結んでできる四角錐OABCDの体積の変化を、横軸を時間、縦軸を体積としてグラフに表すとき、グラフとして適するものを次のア〜エから1つ選び、記号で答えなさい。"
            f'<div style="margin:1mm 0 0 2mm">{vgraphs_svg()}</div>',
            W("Oは底面の円の中心なので、円柱が転がっても平面ABCDからの高さはいつも半径の1cm。底面ABCDも変わらないので体積は一定（$\\dfrac13\\times60\\times1=20$ cm³）"),
            A("ウ", "w20"), 4)
    q3b = Q("(2)", "5つの点P、A、B、C、Dを結んでできる四角錐PABCDの体積が最も大きくなるとき、その体積を求めなさい。",
            W(r"Pの高さがいちばん高いのは、Pが真上にきたとき（直径分の2cm）　底面積 $12\times5=60$　$\dfrac13\times60\times2$"),
            A("40cm³", "w20"), 12)
    return f"""<section class="page tight">{header("大問5　空間図形（円柱）")}
<div class="flex"><div class="grow"><div class="lead">右の図Ⅰのように、底面の半径が1cmで高さが3cmの円柱があり、底面の円の中心をOとし、底面の円周上に点Pをとる。このとき、次の1〜3の問いに答えなさい。ただし、円周率はπとする。</div>{q1}{q2}</div>
<div class="fig">図Ⅰ<br>{cyl_svg()}</div></div>
<div class="flex"><div class="grow"><div class="q"><div class="qt"><span class="no">3</span>図Ⅰの円柱を、図Ⅱのように AB＝12cm、AD＝5cm の長方形ABCDの上に、点Pが平面ABCD上にあり、円柱の底面が辺ABと平行になるように置く。円柱を一定の速さですべることなく矢印の方向へ1回転させる。このとき、次の(1)、(2)の問いに答えなさい。</div></div></div>
<div class="fig">図Ⅱ<br>{roll_svg()}</div></div>
{q3a}{q3b}
</section>"""


JOBS = [("c2_jitsu_r501_d1", d1), ("c2_jitsu_r501_data", d2a), ("c2_jitsu_r501_renritsu", d2b),
        ("c2_jitsu_r501_ichiji", d3), ("c2_jitsu_r501_zukei", d4), ("c2_jitsu_r501_kuukan", d5)]

if __name__ == "__main__":
    run(JOBS)
