"""中2 三角形と四角形② 正三角形・直角三角形の合同（12/7 月・学校の進度に合わせた授業）4ページ＋こたえ4ページ（赤で書きこみ）

  cd tools && python3 c2_chokkaku1.py

  ① 正三角形と角度   ② 直角三角形の合同条件（合同な組を見つける）
  ③ 直角三角形の合同の証明（穴うめ）   ④ 証明を書く（角の二等分線・二等辺三角形になることの証明）
- 図は実際の角度・長さで描き、図から測りなおして問題の数字と合っているか確かめる（Fig.angle の value）。
- 部品は c2_nitouhen1（二等辺三角形①）のものを使う。
- 出力：pdf/c2_chokkaku1.pdf と c2_chokkaku1_ans.pdf
"""
import math

from texlib import doc, tex as T, write_pdfs
from c2_teiki_2kimatsu import Fig, u, add, inter
from c2_kakuritsu_nyumon import point, example
from c2_nitouhen1 import CSS as NCSS, ticks, iso, labels

FILE = "c2_chokkaku1"
ANS = False
X = T("\\angle x")


def b(w, v=""):
    if ANS:
        return f"<span class='ul fill' style='width:{w}mm'>{v}</span>"
    return f"<span class=ul style='width:{w}mm'></span>"


def head(n, title):
    right = ("<span class=kotae>こたえ</span>" if ANS else
             "<span class=cl>（　）組（　）番　名前 <span class=u style='width:34mm'></span></span>")
    return f"<div class=head><b>中2数学 三角形と四角形②</b><span class=sub>{'①②③④'[n - 1]} {title}</span>{right}</div>"


def big(label, text):
    return f"<div class=big><span class=box>{label}</span>{text}</div>"


def red(html):
    return f"<div class=work>{html if ANS else ''}</div>"


def right_mark(Fg, V, P, Q, s=2.2):
    """V の直角の印（VP・VQ の向き）"""
    def unit(a, c):
        d = math.dist(a, c)
        return ((c[0] - a[0]) / d * s, (c[1] - a[1]) / d * s)
    p, q_ = unit(V, P), unit(V, Q)
    a1, a2 = add(V, p), add(add(V, p), q_)
    Fg.line(a1, a2, .35); Fg.line(a2, add(V, q_), .35)
    ang = math.degrees(math.acos((p[0] * q_[0] + p[1] * q_[1]) / (s * s)))
    assert abs(ang - 90) < 1e-6, ang


def foot(P, A, B):
    """P から直線 AB へおろした垂線の足"""
    ax, ay = B[0] - A[0], B[1] - A[1]
    t = ((P[0] - A[0]) * ax + (P[1] - A[1]) * ay) / (ax * ax + ay * ay)
    return (A[0] + ax * t, A[1] + ay * t)


def equi(Fg, A, B, C):
    """正三角形の3辺に印（3辺が等しいことも確かめる）"""
    for P, Q in ((A, B), (B, C), (C, A)):
        assert abs(math.dist(P, Q) - math.dist(A, B)) < 1e-9
        ticks(Fg, P, Q)


# ---------- ① 正三角形と角度 ----------
def page1():
    pt = point("<b>定義</b>：3つの辺が等しい三角形を<b>正三角形</b>という。　正三角形は二等辺三角形の特別なもの。<br>"
               "<b>性質</b>：正三角形の<b>3つの角は等しく、どれも60°</b>。"
               "　<b>正三角形になるための条件</b>：3つの角が等しい三角形は正三角形である。<br>"
               "角度の問題では、わかった角（60°など）をどんどん図に書きこむ。一直線180°・外角も使う。")

    def ex_fig():
        Fg = Fig(56, 40)
        A, B, C = iso(60, W=56, hmax=31)
        D = inter(C, 180 - 25 + 0, A, math.degrees(math.atan2(B[1] - A[1], B[0] - A[0])))
        Fg.poly([A, B, C]); Fg.line(C, D)
        equi(Fg, A, B, C)
        labels(Fg, [("A", A, 0, -1.6, "middle"), ("B", B, -1.4, 3.4, "end"), ("C", C, 1.4, 3.4, "start"), ("D", D, -1.6, 0, "end")])
        Fg.angle(C, B, D, "25°", 9, 4, 25)
        Fg.angle(D, C, A, "x", 4, 3.2, 85, True)
        return Fg.svg()

    ex = example(f"右の図で、△ABCは正三角形、点Dは辺AB上の点で、∠DCB＝25°です。{X}（∠ADC）の大きさを求めなさい。",
                 f"正三角形だから ∠B＝60°。∠ADC は△DBCの外角だから　{T('\\angle x=60^\\circ+25^\\circ=85^\\circ')}",
                 ex_fig())

    def f1():
        Fg = Fig(56, 40)
        A, B, C = iso(60, W=56, hmax=31)
        D = inter(A, 255, B, 0)          # ∠DAC＝45°、∠ADB＝105°
        Fg.poly([A, B, C]); Fg.line(A, D)
        equi(Fg, A, B, C)
        labels(Fg, [("A", A, 0, -1.6, "middle"), ("B", B, -1.4, 3.4, "end"), ("C", C, 1.4, 3.4, "start"), ("D", D, 0, 4.6, "middle")])
        Fg.angle(D, A, B, "105°", 4, 4.4, 105)
        Fg.angle(A, D, C, "x", 9, 3.2, 45, True)
        return Fg.svg()

    def f2():
        Fg = Fig(64, 40)
        A, B, C = iso(60, W=34, hmax=28)
        s = math.dist(A, B)
        D = (C[0] + s, C[1])
        Fg.poly([A, B, C]); Fg.line(C, D); Fg.line(A, D)
        equi(Fg, A, B, C); ticks(Fg, C, D)
        labels(Fg, [("A", A, 0, -1.6, "middle"), ("B", B, -1.4, 3.4, "end"), ("C", C, 0, 4.6, "middle"), ("D", D, 1.2, 3.4, "start")])
        Fg.angle(A, B, D, "x", 6, 3.2, 90, True)
        return Fg.svg()

    def f3():
        Fg = Fig(58, 42)
        Aa = (14, 36)
        L = 26
        C = add(Aa, u(-25), L); B = add(Aa, u(-85), L)
        Fg.line((2, Aa[1]), (56, Aa[1])); Fg.line((2, B[1]), (56, B[1]))
        Fg.poly([Aa, B, C]); equi(Fg, Aa, B, C)
        Fg.par((48, Aa[1])); Fg.par((48, B[1]))
        Fg.text((57, Aa[1]), "ℓ", 0, -1.2, "end", 4.4, True); Fg.text((57, B[1]), "m", 0, -1.2, "end", 4.4, True)
        labels(Fg, [("A", Aa, 0, -1.6, "middle"), ("B", B, 0, 4.6, "middle"), ("C", C, 1.6, 1.2, "start")])
        Fg.angle(Aa, add(Aa, u(0)), C, "25°", 7, 4.2, 25)
        Fg.angle(B, add(B, u(0)), C, "x", 7, 3.2, 35, True)
        return Fg.svg()

    cells = [
        ("△ABCは正三角形、Dは辺BC上の点で ∠ADB＝105°。" + X + "（∠DAC）は？", f1(), "45",
         f"一直線だから {T('\\angle ADC=180-105=75')}°。△ADCで {T('x=180-(60+75)=45')}"),
        ("△ABCは正三角形。辺BCをのばした線上に CD＝CA となる点D。" + X + "（∠BAD）は？", f2(), "90",
         f"{T('\\angle ACD=180-60=120')}°。CA＝CD だから {T('\\angle CAD=(180-120)\\div2=30')}°。{T('x=60+30=90')}"),
        (T("\\ell\\parallel m") + "、△ABCは正三角形で、Aは " + T("\\ell") + " 上、Bは " + T("m") + " 上。" + X + " は？", f3(), "35",
         f"{T('\\ell')} とABの角は {T('25+60=85')}°。錯角で、{T('m')} の左側とBAの角も85°。一直線より {T('x=180-(85+60)=35')}"),
    ]
    grid = "".join(
        f"<div class=cell><div class=ct><span class=no>({i})</span><div>{cap}</div></div><div class=cfig>{svg}</div>"
        f"{red(work)}<div class=ans>答　{X}＝{b(14, val)}°</div></div>"
        for i, (cap, svg, val, work) in enumerate(cells, 2))
    q1 = (f"<div class=sqi style='flex:none'><div class=qt><span class=no>(1)</span><div>"
          f"3つの辺が等しい三角形を {b(26, '正三角形')} という。その3つの角はどれも {b(14, '60')}° である。"
          f"また、3つの {b(14, '角')} が等しい三角形は正三角形である。</div></div></div>")
    return (f"<div class=page>{head(1, '正三角形と角度')}{pt}{ex}"
            f"{big('練習', '次の問いに答えなさい。(2)〜(4)は ' + X + ' の大きさを求めなさい。')}"
            f"<div class=qs>{q1}<div class=fg3>{grid}</div></div></div>")


# ---------- ② 直角三角形の合同条件 ----------
SC = 5.4     # 1cm を 4.6mm で描く


def rtri(leg1, leg2, rot, flip=False):
    """直角の頂点 R、ほかの頂点 P（leg1 の先）・Q（leg2 の先）。単位 cm"""
    R = (0, 0); P = (leg1, 0); Q = (0, leg2 * (-1 if flip else 1))
    c, s = math.cos(math.radians(rot)), math.sin(math.radians(rot))
    return [(x * c - y * s, x * s + y * c) for x, y in (R, P, Q)]


def tri_fig(pts_cm, marks):
    """marks: [('side', i, j, 'text', side(+1/-1)), ('ang', v, i, j, 'text', value)]"""
    W, H = 52, 38
    xs = [p[0] for p in pts_cm]; ys = [p[1] for p in pts_cm]
    ox = (W - (max(xs) - min(xs)) * SC) / 2 - min(xs) * SC
    oy = (H - (max(ys) - min(ys)) * SC) / 2 - min(ys) * SC
    P = [(ox + x * SC, oy + y * SC) for x, y in pts_cm]
    Fg = Fig(W, H)
    Fg.poly(P)
    right_mark(Fg, P[0], P[1], P[2])
    cx, cy = sum(p[0] for p in P) / 3, sum(p[1] for p in P) / 3
    for m in marks:
        if m[0] == "side":
            _, i, j, t = m
            mx, my = (P[i][0] + P[j][0]) / 2, (P[i][1] + P[j][1]) / 2
            dx, dy = mx - cx, my - cy
            d = math.hypot(dx, dy)
            q_ = (mx + dx / d * 5.2, my + dy / d * 5.2)
            Fg.text(q_, t, 0, 1.3, "middle", 3.6)
        else:
            _, v, i, j, t, val = m
            Fg.angle(P[v], P[i], P[j], t, 5, 3.8, val)
    return Fg.svg()


def page2():
    pt = point("直角三角形で、直角に対する辺を<b>斜辺</b>という。<br>"
               "<b>直角三角形の合同条件</b>（直角三角形どうしなら、これでも合同といえる）<br>"
               "　① <b>斜辺と1つの鋭角</b>がそれぞれ等しい。　② <b>斜辺と他の1辺</b>がそれぞれ等しい。<br>"
               "ふつうの三角形の合同条件（3組の辺／2組の辺とその間の角／1組の辺とその両端の角）も、もちろん使える。")
    h = lambda a, b_: math.sqrt(a * a + b_ * b_)
    c40, s40 = 5 * math.cos(math.radians(40)), 5 * math.sin(math.radians(40))
    l6 = math.sqrt(36 - 16)
    figs = [
        ("ア", rtri(c40, s40, 0), [("side", 1, 2, "5cm"), ("ang", 1, 0, 2, "40°", 40)]),
        ("イ", rtri(4, l6, 90, True), [("side", 1, 2, "6cm"), ("side", 0, 1, "4cm")]),
        ("ウ", rtri(4.5, 3, 200), [("side", 0, 1, "4.5cm"), ("side", 0, 2, "3cm")]),
        ("エ", rtri(3, 4.5, 30), [("side", 0, 1, "3cm"), ("side", 0, 2, "4.5cm")]),
        ("オ", rtri(l6, 4, 180, True), [("side", 1, 2, "6cm"), ("side", 0, 2, "4cm")]),
        ("カ", rtri(s40, c40, 250), [("side", 1, 2, "5cm"), ("ang", 2, 0, 1, "40°", 40)]),
    ]
    # 確かめ：ア・カ は斜辺5・鋭角40°、イ・オ は斜辺6・他の1辺4、ウ・エ は直角をはさむ2辺 3・4.5
    for nm, pts, _ in figs:
        R, P, Q = pts
        assert abs((P[0] - R[0]) * (Q[0] - R[0]) + (P[1] - R[1]) * (Q[1] - R[1])) < 1e-9
    assert abs(h(c40, s40) - 5) < 1e-9 and abs(h(4, l6) - 6) < 1e-9
    cells = "".join(f"<div class=tcell><div class=tnm>{nm}</div>{tri_fig(p, m)}</div>" for nm, p, m in figs)
    rows = [("ア", "カ", "斜辺と1つの鋭角がそれぞれ等しい"), ("イ", "オ", "斜辺と他の1辺がそれぞれ等しい"),
            ("ウ", "エ", "2組の辺とその間の角がそれぞれ等しい")]
    ansrows = "".join(
        f"<div class=arow>{b(12, a1)} と {b(12, a2)}　合同条件 {b(96, c)}</div>" for a1, a2, c in rows)
    q2 = (f"<div class=pt>(2)　次のうち、2つの直角三角形がいつでも合同になるものに○、そうとはかぎらないものに×を書きなさい。</div>"
          f"<div class=arow>① 斜辺が等しい　{b(12, '×')}　② 斜辺と1つの鋭角が等しい　{b(12, '○')}　"
          f"③ 2つの鋭角がそれぞれ等しい　{b(12, '×')}　④ 直角をはさむ2辺がそれぞれ等しい　{b(12, '○')}</div>"
          f"{red('③は形が同じでも大きさがちがうことがある（反例：3つの角が同じで、斜辺が5cmと10cmの直角三角形）')}")
    return (f"<div class=page>{head(2, '直角三角形の合同条件')}{pt}"
            f"{big('1', '(1)　下の直角三角形ア〜カの中から、合同な三角形の組を3つ見つけ、そのとき使った合同条件を書きなさい。')}"
            f"<div class=tgrid>{cells}</div><div class=note>（図の長さは同じ割合で縮めてかいてあります。向きや裏返しに注意。）</div>"
            f"<div class=ansbox>{ansrows}</div>{q2}</div>")


# ---------- ③ 証明（穴うめ） ----------
def iso_feet():
    A, B, C = iso(44, W=50, hmax=33)
    D = foot(B, A, C)       # B から AC へ
    E = foot(C, A, B)       # C から AB へ
    return A, B, C, D, E


def fig3():
    Fg = Fig(50, 46)
    A, B, C, D, E = iso_feet()
    Fg.poly([A, B, C]); Fg.line(B, D); Fg.line(C, E)
    ticks(Fg, A, B); ticks(Fg, A, C)
    right_mark(Fg, D, B, C); right_mark(Fg, E, C, B)
    labels(Fg, [("A", A, 0, -1.6, "middle"), ("B", B, -1.4, 3.4, "end"), ("C", C, 1.4, 3.4, "start"),
                ("D", D, 1.6, 0, "start"), ("E", E, -1.6, 0, "end")])
    assert abs(math.dist(B, D) - math.dist(C, E)) < 1e-9
    return Fg.svg()


def page3():
    pt = point("直角三角形の合同を証明するときは、<b>「∠○＝∠○＝90°」と、どの辺が斜辺か</b>をはっきり書く。<br>"
               "合同条件は「斜辺と1つの鋭角」「斜辺と他の1辺」のどちらを使ったかを書く。")
    p1 = ("（証明）△DBCと△ECBにおいて<br>"
          f"仮定から　∠BDC＝∠{b(14, 'CEB')}＝90°　…①<br>"
          f"{b(14, 'BC')} は共通　…②<br>"
          f"AB＝ACの二等辺三角形の底角は等しいから　∠DCB＝∠{b(14, 'EBC')}　…③<br>"
          f"①、②、③より、直角三角形の {b(52, '斜辺と1つの鋭角')} がそれぞれ等しいから<br>"
          f"△DBC≡△{b(14, 'ECB')}<br>"
          f"合同な図形の対応する {b(12, '辺')} は等しいから　BD＝{b(14, 'CE')}")
    return (f"<div class=page>{head(3, '直角三角形の合同の証明（穴うめ）')}{pt}"
            f"{big('1', 'AB＝ACの二等辺三角形ABCで、頂点B、Cから辺AC、ABにそれぞれ垂線BD、CEをひきます。')}"
            f"<div class=row style='flex:none'><div class=lft>"
            f"<div class=pt>BD＝CE であることを、次のように証明した。空らんに当てはまることばや記号を書きなさい。</div>"
            f"<div class=proof>{p1}</div></div>"
            f"<div class=rgt>{fig3()}</div></div>"
            f"{big('2', '上の証明について答えなさい。')}"
            f"<div class=qs2><div class=pt>(1)　①で、斜辺はどの辺ですか。　{b(20, 'BC')}</div>"
            f"<div class=pt>(2)　△DBC≡△ECB のとき、∠DBC と等しい角はどれですか。　∠{b(20, 'ECB')}</div>"
            f"<div class=pt>(3)　BD と CE の交点を P とすると、△PBC はどんな三角形になりますか。理由も書きなさい。</div>"
            f"<div class=frm2>{('二等辺三角形（PB＝PC）。(2)より ∠PBC＝∠PCB で、2つの角が等しいから。') if ANS else ''}</div>"
            f"<div class=ans style='align-self:flex-end'>答　{b(40, '二等辺三角形')}</div></div></div>")


# ---------- ④ 証明を書く ----------
def fig4a():
    Fg = Fig(56, 46)
    O = (4, 6)
    th = 50
    Xp, Yp = add(O, u(0), 50), add(O, u(th), 42)
    P = add(O, u(th / 2), 30)
    A_, B_ = foot(P, O, Xp), foot(P, O, Yp)
    Fg.line(O, Xp); Fg.line(O, Yp); Fg.line(O, P, .4); Fg.line(P, A_); Fg.line(P, B_)
    right_mark(Fg, A_, P, Xp); right_mark(Fg, B_, P, Yp)
    Fg.angle(O, A_, P, "", 10, 0, th / 2); Fg.angle(O, P, B_, "", 12, 0, th / 2)
    labels(Fg, [("O", O, -1.4, 1.4, "end"), ("X", Xp, 0, 4.4, "middle"), ("Y", Yp, -1.4, 0, "end"),
                ("P", P, 1.6, 0, "start"), ("A", A_, 0, 4.4, "middle"), ("B", B_, -1.6, -.4, "end")])
    assert abs(math.dist(P, A_) - math.dist(P, B_)) < 1e-9
    return Fg.svg()


def fig4b():
    Fg = Fig(52, 46)
    A, B, C = iso(50, W=52, hmax=32)
    M = ((B[0] + C[0]) / 2, B[1])
    D, E = foot(M, A, B), foot(M, A, C)
    Fg.poly([A, B, C]); Fg.line(M, D); Fg.line(M, E)
    ticks(Fg, B, M); ticks(Fg, M, C); ticks(Fg, M, D, 2); ticks(Fg, M, E, 2)
    right_mark(Fg, D, M, B); right_mark(Fg, E, M, C)
    labels(Fg, [("A", A, 0, -1.6, "middle"), ("B", B, -1.4, 3.4, "end"), ("C", C, 1.4, 3.4, "start"),
                ("M", M, 0, 4.6, "middle"), ("D", D, -1.6, 0, "end"), ("E", E, 1.6, 0, "start")])
    return Fg.svg()


def page4():
    pt = point("証明の書き方：① どの三角形とどの三角形か　② 等しい辺・角を、理由（仮定から・共通・〜だから）をつけて3つ　"
               "③ 合同条件　④ 合同から言えること。<br>"
               "直角三角形の合同条件を使うときは、「<b>直角三角形の</b>斜辺と〜」と書く。")
    a1 = ("（証明）△POAと△POBにおいて<br>"
          "仮定から　∠PAO＝∠PBO＝90°　…①<br>"
          "OPは∠XOYの二等分線だから　∠POA＝∠POB　…②<br>"
          "OPは共通　…③<br>"
          "①、②、③より、直角三角形の斜辺と1つの鋭角がそれぞれ等しいから　△POA≡△POB<br>"
          "合同な図形の対応する辺は等しいから　PA＝PB")
    a2 = ("（証明）△DBMと△ECMにおいて<br>"
          "仮定から　∠BDM＝∠CEM＝90°　…①　　MはBCの中点だから　BM＝CM　…②<br>"
          "仮定から　MD＝ME　…③<br>"
          "①、②、③より、直角三角形の斜辺と他の1辺がそれぞれ等しいから　△DBM≡△ECM<br>"
          "よって　∠B＝∠C　2つの角が等しいから、△ABCは二等辺三角形である。")
    return (f"<div class=page>{head(4, '証明を書く')}{pt}"
            f"{big('1', '∠XOYの二等分線上の点Pから、辺OX、OYに垂線PA、PBをひきます。PA＝PB であることを証明しなさい。')}"
            f"<div class=row><div class=lft><div class=frm>{a1 if ANS else ''}</div></div><div class=rgt>{fig4a()}</div></div>"
            f"{big('2', '△ABCの辺BCの中点Mから、辺AB、ACに垂線MD、MEをひいたところ、MD＝ME になりました。')}"
            f"<div class=row><div class=lft><div class=pt>このとき、△ABCは二等辺三角形であることを証明しなさい。"
            f"（ヒント：まず△DBMと△ECMの合同を示す）</div>"
            f"<div class=frm>{a2 if ANS else ''}</div></div><div class=rgt>{fig4b()}</div></div></div>")


CSS = NCSS + """
.tgrid { display: grid; grid-template-columns: repeat(3, 1fr); gap: 2mm 4mm; margin-top: 2mm; }
.tcell { display: flex; flex-direction: column; align-items: center; border: .5pt solid #bbb; border-radius: 2mm; padding: 1mm 0; }
.tnm { align-self: flex-start; margin-left: 3mm; font-weight: 700; }
.tcell .fig text { font-size: 3.9px; }
.note { font-size: 8.5pt; color: #555; margin-top: 1mm; }
.ansbox { flex: 1; display: flex; flex-direction: column; justify-content: space-around; margin-top: 1mm; }
.arow { line-height: 2.4; margin-left: 7.5mm; }
.qs2 { flex: 1; display: flex; flex-direction: column; gap: 3mm; margin-top: 2mm; }
.frm2 { flex: 1; border: .9pt solid #444; border-radius: 2.5mm; padding: 2mm 3mm; color: #c0141e; line-height: 2; }
"""


def build(ans):
    global ANS
    ANS = ans
    return page1() + page2() + page3() + page4()


if __name__ == "__main__":
    build(False)
    print("確認OK：図の角度・長さと問題の数字")
    write_pdfs([
        (doc(CSS, build(False)), f"{FILE}.pdf"),
        (doc(CSS, build(True)), f"{FILE}_ans.pdf"),
    ])
