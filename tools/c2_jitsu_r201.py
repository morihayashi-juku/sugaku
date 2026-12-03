"""実力テスト 令和2年度 2年・1月（大問1〜5）。test id は r2-2-01。

  大問1    小問集合                          c2_jitsu_r201_d1
  大問2-1  データの活用（度数分布表）         c2_jitsu_r201_data
  大問2-2  文字式の利用（規則性・ランニング） c2_jitsu_r201_moji
  大問3    一次関数（台形と動点）             c2_jitsu_r201_ichiji
  大問4    平面図形（正方形・合同の証明）     c2_jitsu_r201_zukei
  大問5    空間図形（円錐）                   c2_jitsu_r201_kuukan
"""
from fractions import Fraction as F
import math
from c2_jitsu_lib import A, W, BX, Q, lines, T, L, right_mark, _arc, make_header, svg, dot, poly, perp_bis, run

# ================= 答えの確認 =================
assert -9 - (-3) == -6 and F(8, 3) / -12 == F(-2, 9) and 150 == 2 * 3 * 5 ** 2
assert 5 * 2 - (-5) == 15 and 4 * 2 + 3 * -5 == -7 and 180 * 7 // 9 == 140
Y1, Y2 = [2, 10, 15, 17, 6, 0], [2, 17, 8, 16, 12, 5]
cum = lambda v: [sum(v[:i + 1]) for i in range(len(v))]
assert cum(Y1)[1] < 25 and cum(Y1)[2] >= 26 and cum(Y2)[2] < 30 and cum(Y2)[3] >= 31
assert F(27, 50) == F(54, 100) and F(27, 60) == F(45, 100)
cyc = ["朝", "夕方", "休み", "朝", "休み"]
day = lambda d: cyc[(d - 1) % 5]
assert day(21) == "朝" and day(31) == "朝" and [d for d in range(1, 60) if day(d) == "夕方"][9] == 47
assert "日月火水木金土"[(47 - 1) % 7] == "木"


def area(x):
    if x <= 6:
        return F(1, 2) * x * 4
    if x <= 10:
        return F(1, 2) * (10 - x) * 6
    return F(1, 2) * (x - 10) * 4


assert area(3) == 6 and area(12) == 4 and [x for x in [F(k, 3) for k in range(31)] if area(x) == 4] == [2, F(26, 3)]
assert all(area(x) == -3 * x + 30 for x in range(6, 11)) and all(area(x) == 2 * x - 20 for x in range(10, 14))
AB = 6 * math.sqrt(3)
assert abs(math.hypot(AB, 6) - 12) < 1e-9 and F(6 * 6, 2) == 18 and 6 / 2 == 3
assert F(360 * 4, 5) == 288 and 5 * 4 == 20 and F(1, 3) * 9 * 4 == 12
assert 20 - 20 * F(9, 25) == F(64, 5)

TAG = "令和2年度　2年・1月"
header = make_header(TAG)


def rect_svg():
    A_, B_, C_, D_ = (20, 16), (20, 116), (150, 116), (150, 16)
    M_ = (20, 52)
    s = poly([A_, B_, C_, D_]) + dot(M_, 2) + T(A_[0] - 9, A_[1] + 4, "A") + T(B_[0] - 9, B_[1] + 4, "B") + T(C_[0] + 9, C_[1] + 4, "C") + T(D_[0] + 9, D_[1] + 4, "D") + T(M_[0] - 10, M_[1] + 4, "M")
    c, u, v = perp_bis(M_, C_, 90, 0.75, "#c00")
    c += L(M_, C_, 0.8, True, "#c00")
    return svg(176, 136, s + f'<g class="cons">{c}</g>')


def trap_svg(p=None):
    k = 22
    P = lambda x, y: (16 + x * k, 110 - y * k)
    A_, B_, C_, D_ = P(3, 4), P(0, 0), P(6, 0), P(6, 4)
    s = poly([A_, B_, C_, D_]) + right_mark(C_, (-1, 0), (0, -1), 6) + right_mark(D_, (-1, 0), (0, 1), 6)
    s += T(A_[0] - 6, A_[1] - 4, "A") + T(B_[0] - 8, B_[1] + 4, "B") + T(C_[0] + 8, C_[1] + 4, "C") + T(D_[0] + 8, D_[1] - 2, "D")
    s += T((B_[0] + C_[0]) / 2, B_[1] + 14, "6cm", "sm") + T(D_[0] + 6, (C_[1] + D_[1]) / 2 + 4, "4cm", "sm", "start") + T((A_[0] + D_[0]) / 2, A_[1] - 4, "3cm", "sm")
    s += L(B_, D_)
    if p:
        Pp = P(*p)
        s += L(D_, Pp) + L(B_, Pp) + dot(Pp, 2) + T(Pp[0] + 2, Pp[1] + 13, "P", "sm")
    return svg(180, 128, s, 0, 0)


def sq_svg():
    k = 13
    s3 = math.sqrt(3)
    a = 6 * s3
    P = lambda x, y: (16 + x * k, 12 + (a - y) * k)
    A_, B_, C_, D_ = P(0, a), P(0, 0), P(a, 0), P(a, a)
    E_, F_ = P(6, 0), P(a, 6)
    G_ = P(6 * 0.75, 6 * 0.75 * s3 / 3 * s3 / s3 * 1)
    # G：AE と BF の交点
    def inter(p1, p2, p3, p4):
        d1, d2 = (p2[0] - p1[0], p2[1] - p1[1]), (p4[0] - p3[0], p4[1] - p3[1])
        den = d1[0] * d2[1] - d1[1] * d2[0]
        t = ((p3[0] - p1[0]) * d2[1] - (p3[1] - p1[1]) * d2[0]) / den
        return (p1[0] + t * d1[0], p1[1] + t * d1[1])
    G_ = inter(A_, E_, B_, F_)
    s = poly([A_, B_, C_, D_]) + L(A_, E_) + L(B_, F_) + L(E_, F_)
    s += T(A_[0] - 8, A_[1] - 2, "A") + T(B_[0] - 8, B_[1] + 6, "B") + T(C_[0] + 8, C_[1] + 6, "C") + T(D_[0] + 8, D_[1] - 2, "D")
    s += T(E_[0], E_[1] + 13, "E") + T(F_[0] + 8, F_[1], "F") + T(G_[0] - 2, G_[1] - 7, "G", "sm")
    return svg(170, 162, s)


def tri_svg():
    k = 22
    P = lambda x, y: (16 + x * k, 84 - y * k)
    B_, C_, A_ = P(0, 0), P(4, 0), P(4, 3)
    s = poly([A_, B_, C_]) + right_mark(C_, (-1, 0), (0, -1), 6)
    s += T(A_[0] + 6, A_[1] - 2, "A") + T(B_[0] - 8, B_[1] + 4, "B") + T(C_[0] + 8, C_[1] + 6, "C")
    s += T((A_[0] + B_[0]) / 2 - 10, (A_[1] + B_[1]) / 2 - 2, "5cm", "sm") + T((B_[0] + C_[0]) / 2, B_[1] + 13, "4cm", "sm") + T(C_[0] + 6, (A_[1] + C_[1]) / 2 + 4, "3cm", "sm", "start")
    return svg(140, 100, s)


def cone_svg(r=56, h=28, cut=None):
    cx, base = 70, 18 + h + 30
    s = f'<path d="M{cx - r} {base} A{r} {r * 0.25} 0 0 0 {cx + r} {base}" fill="none" stroke="#000"/>'
    s += f'<path d="M{cx - r} {base} A{r} {r * 0.25} 0 0 1 {cx + r} {base}" fill="none" stroke="#000" stroke-dasharray="3 2"/>'
    s += L((cx - r, base), (cx, base - h - 10), 1.2) + L((cx + r, base), (cx, base - h - 10), 1.2) + dot((cx, base), 1.6)
    return svg(150, base + r * 0.25 + 8, s)


def freq_table(show_cum=False):
    rows = [("0 〜 20", 2, 2), ("20 〜 40", 10, 17), ("40 〜 60", 15, 8), ("60 〜 80", 17, 16), ("80 〜 100", 6, 12), ("100 〜 120", 0, 5)]
    h = '<table class="tb" style="font-size:9pt;margin:1mm 0"><tr><th rowspan="2">時間(分)</th><th>1年生</th><th>2年生</th></tr><tr><th>度数(人)</th><th>度数(人)</th></tr><tr><td style="font-size:7.5pt">以上　未満</td><td></td><td></td></tr>'
    h += "".join(f"<tr><td>{a}</td><td>{b}</td><td>{c}</td></tr>" for a, b, c in rows)
    return h + "<tr><td>合計</td><td>50</td><td>60</td></tr></table>"


# ================= 大問1 =================
def d1():
    c = [Q("(1)", r"$-9-(-3)$ を計算しなさい。", W(r"$-9+3$"), A("$-6$"), 6),
         Q("(2)", r"$\dfrac83\div(-12)$ を計算しなさい。", W(r"$\dfrac83\times\left(-\dfrac1{12}\right)$"), A(r"$-\dfrac29$"), 6),
         Q("(3)", r"$2(3x+5)+3(x-6)$ を計算しなさい。", W(r"$6x+10+3x-18$"), A(r"$9x-8$"), 6),
         Q("(4)", "150を素因数分解しなさい。", W(r"$150=2\times75=2\times3\times25$"), A(r"$2\times3\times5^2$"), 6),
         Q("(5)", r"連立方程式 $\begin{cases}5x-y=15\\4x+3y=-7\end{cases}$ を解きなさい。",
           W(r"上の式を3倍してたす　$15x-3y=45$<br>$19x=38$　$x=2$　$y=10-15=-5$"), A(r"$x=2,\ y=-5$"), 8),
         Q("(6)", r'$y$ は $x$ に反比例し、$x$ に対応する $y$ の値が右の表のようになるとき、$y$ を $x$ の式で表しなさい。'
           r'<table class="tb" style="font-size:9pt;margin-top:1mm"><tr><th>$x$</th><td>…</td><td>3</td><td>6</td><td>9</td><td>…</td></tr><tr><th>$y$</th><td>…</td><td>6</td><td>3</td><td>2</td><td>…</td></tr></table>',
           W(r"$xy=3\times6=18$"), A(r"$y=\dfrac{18}x$"), 6),
         Q("(7)", "正九角形の1つの内角の大きさを求めなさい。", W(r"内角の和 $180^\circ\times7=1260^\circ$　$1260^\circ\div9$"), A("140°"), 6)]
    c8 = ('<div class="q"><div class="flex"><div class="grow"><div class="qt"><span class="no">(8)</span>右の図の長方形ABCDで、頂点Cが辺AB上の点Mに重なるように折るとき、その折り目となる線分を、コンパスと定規を使って作図しなさい。作図に用いた線は消さずに残しておくこと。</div>'
          + W("折り目は、重なる2点C・Mから等しい距離にある点の集まり → 線分CMの垂直二等分線。M・Cを中心に同じ半径の円をかき、2つの交点を結ぶ（長方形の中の部分が折り目）")
          + f'</div><div class="fig">{rect_svg()}</div></div></div>')
    return f"""<section class="page">{header("大問1　小問集合")}
<div class="lead">次の(1)〜(8)の問いに答えなさい。</div>
<div class="grid2">{"".join(c)}</div>
{c8}
</section>"""


# ================= 大問2-1 データ =================
def d2a():
    q1 = Q("(1)", "読書時間が80分である1年生がふくまれる階級の度数を答えなさい。", W("80分は「80分以上100分未満」の階級にふくまれる"), A("6人", "w20"), 6)
    q2 = Q("(2)", "度数分布表から、1年生と2年生を比較したときのわかることを述べた文として正しいものを、次のア〜エから1つ選び、記号で答えなさい。"
           '<div class="ch">ア　休日の読書時間の最頻値は、ともに等しい。<br>イ　休日の読書時間の最頻値は、1年生よりも2年生の方が大きい。<br>'
           'ウ　休日の読書時間の中央値がふくまれる階級の階級値は、ともに等しい。<br>エ　休日の読書時間の中央値がふくまれる階級の階級値は、1年生よりも2年生の方が大きい。</div>',
           W("最頻値：1年生 70分（60〜80が17人）、2年生 30分（20〜40が17人）<br>"
             "中央値：1年生は25・26番目 → 40〜60の階級（階級値50分）、2年生は30・31番目 → 60〜80の階級（階級値70分）"),
           A("エ", "w20"), 8)
    talk = ('<div class="frame" style="font-size:9.4pt;line-height:1.8">まなと：休日の読書時間が60分未満の人は、1年生と2年生ではどちらが多いのかな。<br>'
            'ふみか：度数分布表から読書時間が60分未満の人は、1年生でも2年生でも27人であることがわかるね。<br>'
            'まなと：ということは、<u>うちの中学校の1年生と2年生では、休日の読書時間が60分未満の累積相対度数はともに等しいといえるね。</u></div>')
    q3 = Q("(3)", "まなとさんとふみかさんは、度数分布表を見て、次のように話し合った。しかし、下線部の考えは正しくない。まなとさんの考えが正しくない理由を、それぞれの累積相対度数を求めて説明しなさい。" + talk,
           lines(r"60分未満の累積相対度数は、1年生は $27\div50=0.54$、2年生は $27\div60=0.45$ である。<br>"
                 r"人数（累積度数）は同じ27人でも、全体の人数がちがうので累積相対度数は等しくない（1年生のほうが大きい）。", 26), "", 0)
    return f"""<section class="page">{header("大問2-1　データの活用")}
<div class="flex"><div class="grow"><div class="lead"><b>1</b>　右の表は、ある中学校の1年生と2年生に対して、休日の読書時間を調べ、度数分布表に整理したものである。このとき、下の(1)〜(3)の問いに答えなさい。</div>{q1}</div>
<div class="fig"><div style="text-align:center;font-weight:700;font-size:9pt">休日の読書時間</div>{freq_table()}</div></div>
{q2}{q3}
</section>"""


# ================= 大問2-2 規則性 =================
def d2b():
    days = "日月火水木金土"
    tb = '<table class="tb" style="font-size:8.6pt;margin:1mm auto"><tr>' + "".join(f"<th>{d}</th>" for d in days) + "</tr>"
    for w in range(3):
        tb += "<tr>" + "".join(f"<td>{w * 7 + i + 1}日目<br>{day(w * 7 + i + 1)}</td>" for i in range(7)) + "</tr>"
    tb += "<tr>" + "<td>…</td>" * 7 + "</tr></table>"
    talk = ('<div class="frame" style="font-size:9.4pt;line-height:1.9"><b>【会話】</b><br>ゆうや：表から、21日目のランニングは朝だったことがわかるね。<br>'
            'みつき：ということは、31日目のランニングは ' + BX("①", "朝") + ' になるのかな。<br>'
            'ゆうや：そうだね。また、夕方にランニングをするのは2日目、7日目、12日目、…だということもわかるよ。<br>'
            'みつき：本当だ。じゃあ、10回目に夕方ランニングをするのは47日目ということになるね。<br>ゆうや：その日は ' + BX("②", "木") + ' 曜日だね。<br>'
            r'みつき：<u>ということは、$n$ 回目に夕方ランニングをするのは何日目であるかについても表すことができそうだね。</u></div>')
    q1 = Q("(1)", "【会話】の中の①には朝、夕方、休みのどれが当てはまるか、答えなさい。また、②には当てはまる曜日を、答えなさい。",
           W(r"5日で1回りする（朝→夕方→休み→朝→休み）。31日目は $31=5\times6+1$ で、1日目と同じ「朝」<br>"
             r"曜日は7日で1回り。$47=7\times6+5$ で、5日目（木曜日）と同じ曜日"),
           "①" + A("朝", "w20") + "　②" + A("木曜日", "w20"), 10)
    q2 = Q("(2)", r"【会話】の中の下線部について、$n$ 回目に夕方ランニングをするのは何日目であるか、$n$ を用いて表しなさい。",
           W(r"夕方は2、7、12、…と5日ずつふえる。$n$ 回目は $2+5(n-1)=5n-3$（10回目：$50-3=47$ で合う）"),
           A(r"$5n-3$（日目）", "w30"), 12)
    return f"""<section class="page">{header("大問2-2　文字式の利用（規則性）")}
<div class="lead"><b>2</b>　ゆうやさんは、次のような順序をくり返してランニングをすることにしている。</div>
<div class="frame" style="text-align:center">1日目 朝　→　2日目 夕方　→　3日目 休み　→　4日目 朝　→　5日目 休み</div>
<div class="lead">ゆうやさんはある週の日曜日からランニングを始めた。下の表は、ランニングを始めた日を1日目として、その順序を曜日ごとにまとめたものである。</div>
{tb}{talk}{q1}{q2}
</section>"""


# ================= 大問3 一次関数（動点） =================
def d3():
    q1 = Q("1", "点PがBを出発してから3秒後の△DPBの面積を求めなさい。", W(r"BP＝3cm、高さはDC＝4cm　$\dfrac12\times3\times4$"), A("6cm²", "w20"), 8)
    kk = ('<div class="frame"><div class="flex"><div class="grow" style="line-height:2"><b>【考え方】</b><br>DPの長さを、$x$ を用いて表すと、DP＝(' + BX("", r"$10-x$") + ')cm<br>'
          '△DPBでDPを底辺と考えると<br>$y=\\dfrac12\\times\\mathrm{DP}\\times\\mathrm{BC}$<br>$=\\dfrac12\\times($' + BX("", r"$10-x$") + r'$)\times6$</div>'
          f'<div class="fig">{trap_svg((6, 2.6))}</div></div></div>')
    q2 = Q("2", r"点Pが辺CD上を動くとき、下のような考え方で $y$ を $x$ の式で表すことにした。□に当てはまる式を書きなさい。ただし、□には同じ答えが入るものとする。" + kk,
           W(r"P は6秒でCに着き、そこからCDを上る。CP＝$x-6$、DP＝$4-(x-6)=10-x$"), "", 4)
    ex = ('<div class="frame" style="line-height:2">△DPBの面積 $y$ は、$x$ の変域によって、次のように表される。<br>'
          r'$0\leqq x\leqq6$ のとき、$y=$' + BX("①", r"$2x$") + r' となり、<br>$6\leqq x\leqq10$ のとき、$y=$' + BX("②", r"$-3x+30$") + r' となり、<br>$10\leqq x\leqq13$ のとき、$y=2x-20$ となる。</div>')
    q3 = Q("3", r"$x$ と $y$ の関係について、次の①、②に当てはまる式を書き、【説明】を完成させなさい。" + ex,
           W(r"① BP＝$x$、高さDC＝4　$\dfrac12\times x\times4=2x$　② 2の式を整理　$3(10-x)=-3x+30$"), "", 6)
    q4 = Q("4", "点PがBを出発してから12秒後の△DPBの面積と等しくなるのは、点PがBを出発してから10秒後までの間に2回ある。何秒後と何秒後か、それぞれ求めなさい。",
           W(r"12秒後：$y=2\times12-20=4$<br>$0\leqq x\leqq6$：$2x=4$ → $x=2$　$6\leqq x\leqq10$：$-3x+30=4$ → $x=\dfrac{26}3$"),
           A("2秒後", "w20") + "と" + A(r"$\dfrac{26}{3}$秒後", "w20"), 16)
    return f"""<section class="page tight">{header("大問3　一次関数（動点）")}
<div class="flex"><div class="grow"><div class="lead">右の図の台形ABCDにおいて、BC＝6cm、CD＝4cm、AD＝3cm、∠ADC＝∠BCD＝90°である。点PはBを出発し、毎秒1cmの速さで、辺BC、CD、DA上を動き、Aで停止する。点PがBを出発してから $x$ 秒後の△DPBの面積を $y$ cm²とする。このとき、次の1〜4の問いに答えなさい。</div></div>
<div class="fig">{trap_svg((2.4, 0))}</div></div>
{q1}{q2}{q3}{q4}
</section>"""


# ================= 大問4 平面図形 =================
def d4():
    q1 = Q("1", "△ABE≡△BCFであることを証明しなさい。",
           lines("△ABEと△BCFで、<br>正方形の辺なので　AB＝BC……①<br>正方形の角なので　∠ABE＝∠BCF＝90°……②<br>仮定より　BE＝CF……③<br>①、②、③より、2組の辺とその間の角がそれぞれ等しいので　△ABE≡△BCF", 34), "", 0)
    q2 = Q("2", "∠EGFの大きさを求めなさい。",
           W(r"1より ∠CBF＝∠BAE＝30°。∠ABG＝$90^\circ-30^\circ=60^\circ$。△ABGで ∠AGB＝$180^\circ-30^\circ-60^\circ=90^\circ$<br>∠EGF は ∠AGB の対頂角"),
           A("90°", "w20"), 12)
    q3 = Q("3", "△BEFの面積を求めなさい。", W(r"底辺BE＝6、高さはFからBCまでの距離＝CF＝BE＝6　$\dfrac12\times6\times6$"), A("18cm²", "w20"), 10)
    q4 = Q("4", "線分EGの長さを求めなさい。",
           W(r"△BGEで ∠GBE＝30°、∠BGE＝90°。30°・60°・90°の直角三角形では、30°の向かいの辺は斜辺の半分　EG＝$6\div2$"),
           A("3cm", "w20"), 12)
    return f"""<section class="page">{header("大問4　平面図形（合同の証明）")}
<div class="flex"><div class="grow"><div class="lead">右の図のように、正方形ABCDの辺BC上に点E、辺CD上に点Fを、BE＝CFとなるようにとり、点EとFを結ぶ。線分AEと線分BFの交点をGとする。AE＝12cm、BE＝6cm、∠BAE＝30°であるとき、次の1〜4の問いに答えなさい。</div></div>
<div class="fig">{sq_svg()}</div></div>
{q1}{q2}{q3}{q4}
</section>"""


# ================= 大問5 円錐 =================
def d5():
    q1 = Q("1", "円錐Pを頂点と底面の円の中心を通る1つの平面で切ると、切り口はどのような図形になるか。最も適切な名称で答えなさい。",
           W("切り口は、母線2本と底面の直径でできる三角形。母線の長さは等しい"), A("二等辺三角形", "w30"), 6)
    q2 = Q("2", "円錐Pの展開図について述べた文として正しいものを、次のア〜ウから1つ選び、記号で答えなさい。"
           '<div class="ch">ア　底面積は16cm²である。<br>イ　側面になるおうぎ形の中心角は288°である。<br>ウ　側面積は25π cm²である。</div>',
           W(r"円錐Pは 半径4cm（BC）・高さ3cm（AC）・母線5cm（AB）<br>ア 底面積は $16\pi$ cm²　イ 中心角は $360^\circ\times\dfrac45=288^\circ$ ○　ウ 側面積は $\pi\times5\times4=20\pi$ cm²"),
           A("イ", "w20"), 8)
    q3 = Q("3", "図Ⅰの直角三角形を、辺BCを回転の軸として1回転させてできる立体を円錐Qとする。このとき、円錐Qの体積を求めなさい。",
           W(r"円錐Qは 半径AC＝3cm、高さBC＝4cm　$\dfrac13\times\pi\times3^2\times4$"), A(r"$12\pi$ cm³", "w20"), 10)
    q4 = Q("4", "図Ⅲは、図Ⅱの円錐Pを底面に平行な平面で切り、円錐Rと立体Sに分けたもので、円錐Rの母線の長さは3cmであった。このとき、立体Sの側面積を求めなさい。",
           W(r"円錐Rは円錐Pを $\dfrac35$ にちぢめた形なので、側面積は $\left(\dfrac35\right)^2=\dfrac9{25}$ 倍<br>"
             r"円錐Pの側面積 $20\pi$、円錐Rの側面積 $20\pi\times\dfrac9{25}=\dfrac{36}5\pi$（半径 $\dfrac{12}5$、母線3 で $\pi\times3\times\dfrac{12}5$ と同じ）<br>"
             r"立体Sの側面積 $20\pi-\dfrac{36}5\pi$"),
           A(r"$\dfrac{64}{5}\pi$ cm²", "w20"), 16)
    return f"""<section class="page tight">{header("大問5　空間図形（円錐）")}
<div class="flex"><div class="grow"><div class="lead">図Ⅰのような直角三角形ABCがあり、AB＝5cm、BC＝4cm、CA＝3cmである。図Ⅱは、図Ⅰの直角三角形を、辺ACを回転の軸として1回転させてできる円錐Pである。次の1〜4の問いに答えなさい。ただし、円周率はπとする。</div></div>
<div class="fig">図Ⅰ<br>{tri_svg()}</div><div class="fig">図Ⅱ 円錐P<br>{cone_svg()}</div></div>
{q1}{q2}{q3}{q4}
</section>"""


JOBS = [("c2_jitsu_r201_d1", d1), ("c2_jitsu_r201_data", d2a), ("c2_jitsu_r201_moji", d2b),
        ("c2_jitsu_r201_ichiji", d3), ("c2_jitsu_r201_zukei", d4), ("c2_jitsu_r201_kuukan", d5)]

if __name__ == "__main__":
    run(JOBS)
