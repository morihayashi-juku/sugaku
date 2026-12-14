"""中2 三角形と四角形③ 平行四辺形の性質（12/14 月・学校の進度に合わせた授業）4ページ＋こたえ4ページ（赤で書きこみ）

  cd tools && python3 c2_heikou1.py

  ① 定義と性質（辺・角・対角線の長さ）   ② 角度の問題（となり合う角・錯角・二等辺三角形）
  ③ 性質の証明（穴うめ：対辺・対角が等しい／対角線は中点で交わる）   ④ 証明を書く（OE＝OF・AE＝CF）
- 図は座標から描き、図から長さ・角度を測りなおして問題の数字・答えと合っているか確かめる（Fig.angle の value・assert）。
- 部品は c2_nitouhen1・c2_chokkaku1 のもの（ticks・labels・right_mark・CSS）。
- 出力：pdf/c2_heikou1.pdf と c2_heikou1_ans.pdf
"""
import math

from texlib import doc, tex as T, write_pdfs
from c2_teiki_2kimatsu import Fig, u, add, ang
from c2_kakuritsu_nyumon import point, example
from c2_nitouhen1 import ticks, labels
from c2_chokkaku1 import CSS as CCSS

FILE = "c2_heikou1"
ANS = False
X = T("\\angle x")
PG = "▱"


def b(w, v=""):
    if ANS:
        return f"<span class='ul fill' style='width:{w}mm'>{v}</span>"
    return f"<span class=ul style='width:{w}mm'></span>"


def head(n, title):
    right = ("<span class=kotae>こたえ</span>" if ANS else
             "<span class=cl>（　）組（　）番　名前 <span class=u style='width:34mm'></span></span>")
    return f"<div class=head><b>中2数学 三角形と四角形③</b><span class=sub>{'①②③④'[n - 1]} {title}</span>{right}</div>"


def big(label, text):
    return f"<div class=big><span class=box>{label}</span>{text}</div>"


def red(html):
    return f"<div class=work>{html if ANS else ''}</div>"


# ---------- 図の部品 ----------
def para(B, base, side, angB):
    """B（左下）から BC＝base（右向き）、BA＝side（角 angB）の平行四辺形 A・B・C・D（A 左上・D 右上）"""
    C = (B[0] + base, B[1])
    A = add(B, u(angB), side)
    D = (A[0] + base, A[1])
    return A, B, C, D


def is_para(A, B, C, D):
    """2組の対辺が平行（ベクトル AB＝DC、AD＝BC）であることを確かめる"""
    assert abs((B[0] - A[0]) - (C[0] - D[0])) < 1e-9 and abs((B[1] - A[1]) - (C[1] - D[1])) < 1e-9
    assert abs((D[0] - A[0]) - (C[0] - B[0])) < 1e-9 and abs((D[1] - A[1]) - (C[1] - B[1])) < 1e-9


def plab(Fg, A, B, C, D, extra=()):
    labels(Fg, [("A", A, -1.2, -1.2, "end"), ("B", B, -1.4, 3.4, "end"),
                ("C", C, 1.4, 3.4, "start"), ("D", D, 1.2, -1.2, "start")] + list(extra))


def slab(Fg, P, Q, t, ctr, off=3.4):
    """辺 PQ の外側（ctr と反対）に長さの文字"""
    m = ((P[0] + Q[0]) / 2, (P[1] + Q[1]) / 2)
    dx, dy = m[0] - ctr[0], m[1] - ctr[1]
    d = math.hypot(dx, dy)
    Fg.text((m[0] + dx / d * off, m[1] + dy / d * off), t, 0, 1.3, "middle", 3.6)


def ctr(*ps):
    return (sum(p[0] for p in ps) / len(ps), sum(p[1] for p in ps) / len(ps))


def seg_inter(P1, P2, Q1, Q2):
    """直線 P1P2 と Q1Q2 の交点"""
    (x1, y1), (x2, y2), (x3, y3), (x4, y4) = P1, P2, Q1, Q2
    den = (x1 - x2) * (y3 - y4) - (y1 - y2) * (x3 - x4)
    t = ((x1 - x3) * (y3 - y4) - (y1 - y3) * (x3 - x4)) / den
    return (x1 + t * (x2 - x1), y1 + t * (y2 - y1))


def near(a, b_, eps=1e-6):
    return abs(a - b_) < eps


# ---------- ① 定義と性質 ----------
def page1():
    pt = point("<b>定義</b>：2組の対辺がそれぞれ<b>平行</b>な四角形を<b>平行四辺形</b>という。"
               f"平行四辺形ABCDを {PG}ABCD と書く。<br>"
               "<b>性質</b>　① 2組の<b>対辺</b>はそれぞれ等しい。　② 2組の<b>対角</b>はそれぞれ等しい。"
               "　③ <b>対角線</b>はそれぞれの<b>中点</b>で交わる。<br>"
               "向かい合う辺・角を「対辺」「対角」という。<b>となり合う角の和は180°</b>（AD∥BC の同側の角）。")

    S = 3.4      # 1cm を 3.4mm で描く

    def ex_fig():
        Fg = Fig(50, 30)
        A, B, C, D = para((5, 5), 9 * S, 6 * S, 70)
        is_para(A, B, C, D)
        assert near(math.dist(A, B) / S, 6) and near(math.dist(B, C) / S, 9)
        Fg.poly([A, B, C, D]); plab(Fg, A, B, C, D)
        c = ctr(A, B, C, D)
        slab(Fg, A, B, "6cm", c, 4.6); slab(Fg, B, C, "9cm", c)
        Fg.angle(A, B, D, "110°", 4, 4.4, 110)
        return Fg.svg()

    ex = example(f"右の図の {PG}ABCD で、AB＝6cm、BC＝9cm、∠A＝110° です。辺CD、ADの長さと、∠C、∠Bの大きさを求めなさい。",
                 "対辺は等しいから　CD＝AB＝6cm、AD＝BC＝9cm。　対角は等しいから　∠C＝∠A＝110°。<br>"
                 "となり合う角の和は180°だから　∠B＝180°−110°＝70°",
                 ex_fig())

    # (2) AB＝7、AD＝10、∠B＝60°
    def f2():
        k = 3.2
        Fg = Fig(56, 32)
        A, B, C, D = para((6, 5), 10 * k, 7 * k, 60)
        is_para(A, B, C, D)
        c = ctr(A, B, C, D)
        Fg.poly([A, B, C, D]); plab(Fg, A, B, C, D)
        slab(Fg, A, B, "7cm", c, 6.2); slab(Fg, A, D, "10cm", c)
        Fg.angle(B, C, A, "60°", 5, 4, 60)
        ans = (math.dist(B, C) / k, math.dist(C, D) / k, ang(D, A, C), ang(A, B, D))
        assert all(near(p, q_) for p, q_ in zip(ans, (10, 7, 60, 120))), ans
        return Fg.svg()

    # (3) 対角線の交点 O、OA＝6、OB＝4
    def f3():
        k = 4.0
        Fg = Fig(56, 32)
        O = (28, 15)
        th = 155
        sphi = -6 * math.sin(math.radians(th)) / 4          # A と D の高さをそろえる（AD∥BC を横に）
        phi = 180 + math.degrees(math.asin(-sphi))
        A = add(O, u(th), 6 * k); C = add(O, u(th), -6 * k)
        B = add(O, u(phi), 4 * k); D = add(O, u(phi), -4 * k)
        is_para(A, B, C, D)
        assert near(A[1], D[1]) and near(B[1], C[1])
        Fg.poly([A, B, C, D]); Fg.line(A, C); Fg.line(B, D)
        plab(Fg, A, B, C, D, [("O", O, 2.6, 1.4, "start")])
        Fg.text(add(add(O, u(th), 10), u(th - 90), 3.0), "6cm", 0, 1.3, "middle", 3.6)
        Fg.text(add(add(O, u(phi), 6), u(phi + 90), 3.2), "4cm", 0, 1.3, "middle", 3.6)
        assert near(math.dist(A, C) / k, 12) and near(math.dist(O, D) / k, 4)
        assert near(math.dist(*[seg_inter(A, C, B, D), O]), 0)
        return Fg.svg()

    # (4) ∠D＝125°
    def f4():
        k = 3.2
        Fg = Fig(56, 32)
        A, B, C, D = para((18, 5), 10 * k, 7 * k, 125)
        is_para(A, B, C, D)
        Fg.poly([A, B, C, D]); plab(Fg, A, B, C, D)
        Fg.angle(D, A, C, "125°", 4, 4.6, 125)
        ans = (ang(A, B, D), ang(B, C, A), ang(C, D, B))
        assert all(near(p, q_) for p, q_ in zip(ans, (55, 125, 55))), ans
        return Fg.svg()

    cells = [
        (f"{PG}ABCDで、AB＝7cm、AD＝10cm、∠B＝60°。", f2(),
         [f"BC＝{b(12, '10')}cm　CD＝{b(12, '7')}cm", f"∠D＝{b(12, '60')}°　∠A＝{b(12, '120')}°"],
         "対辺は等しい：BC＝AD、CD＝AB。対角：∠D＝∠B。となり合う角：∠A＝180−60＝120"),
        (f"{PG}ABCDの対角線の交点をOとする。OA＝6cm、OB＝4cm。", f3(),
         [f"AC＝{b(12, '12')}cm", f"OD＝{b(12, '4')}cm"],
         "対角線はそれぞれの中点で交わるから、OC＝OA＝6、OD＝OB＝4。AC＝6＋6＝12"),
        (f"{PG}ABCDで、∠D＝125°。", f4(),
         [f"∠A＝{b(12, '55')}°　∠B＝{b(12, '125')}°", f"∠C＝{b(12, '55')}°"],
         "対角：∠B＝∠D＝125。となり合う角：∠A＝∠C＝180−125＝55"),
    ]
    grid = "".join(
        f"<div class=cell><div class=ct><span class=no>({i})</span><div>{cap}</div></div><div class=cfig>{svg}</div>"
        f"{red(work)}{''.join(f'<div class=ans2>{a_}</div>' for a_ in ans)}</div>"
        for i, (cap, svg, ans, work) in enumerate(cells, 2))
    q1 = (f"<div class=sqi style='flex:none'><div class=qt><span class=no>(1)</span><div>"
          f"2組の対辺がそれぞれ {b(16, '平行')} な四角形を平行四辺形という。平行四辺形では、2組の対辺はそれぞれ {b(16, '等しい')}。"
          f"2組の {b(16, '対角')} はそれぞれ等しい。対角線はそれぞれの {b(16, '中点')} で交わる。</div></div></div>")
    q5 = (f"<div class=sqi style='flex:.6 1 0'><div class=qt><span class=no>(5)</span><div>"
          f"{PG}ABCDの周の長さは30cmで、AB＝6cmです。辺BCの長さを求めなさい。</div></div>"
          f"{red('CD＝AB＝6、AD＝BC だから　6×2＋BC×2＝30　BC×2＝18　BC＝9')}"
          f"<div class=ans style='align-self:flex-end'>答　{b(16, '9')}cm</div></div>")
    assert (30 - 6 * 2) / 2 == 9
    return (f"<div class=page>{head(1, '平行四辺形の定義と性質')}{pt}{ex}"
            f"{big('練習', '次の問いに答えなさい。(2)〜(4)は、それぞれの長さや角の大きさを求めなさい。')}"
            f"<div class=qs>{q1}<div class=fg3>{grid}</div>{q5}</div></div>")


# ---------- ② 角度の問題 ----------
def page2():
    pt = point("<b>となり合う角の和は180°</b>（例：∠A＋∠B＝180°）。　<b>対角は等しい</b>。<br>"
               "AD∥BC、AB∥DC だから、対角線や線をひくと<b>錯角</b>（Z の形）が等しくなる。<br>"
               "角の二等分線をひいたときは、<b>二等辺三角形</b>ができることが多い（2つの角が等しい → 二等辺三角形）。")

    def ex_fig():
        Fg = Fig(56, 34)
        A, B, C, D = para((5, 5), 40, 22, 70)
        E = add(A, u(0), 22)                 # AE＝AB
        is_para(A, B, C, D)
        Fg.poly([A, B, C, D]); Fg.line(B, E)
        plab(Fg, A, B, C, D, [("E", E, 0, -1.6, "middle")])
        Fg.angle(A, B, D, "110°", 4, 4.4, 110)
        Fg.angle(B, A, E, "", 6, 0, 35); Fg.angle(B, E, C, "", 7, 0, 35)
        Fg.angle(E, A, B, "x", 4, 3.2, 35, True)
        assert near(ang(E, A, B), 35) and near(ang(B, E, C), 35)
        return Fg.svg()

    ex = example(f"右の図の {PG}ABCD で、∠A＝110°、BEは∠Bの二等分線です。{X}（∠AEB）の大きさを求めなさい。",
                 "となり合う角の和は180°だから　∠B＝180°−110°＝70°。　∠EBC＝70°÷2＝35°<br>"
                 f"AD∥BC で、錯角は等しいから　{T('\\angle x=\\angle EBC=35^\\circ')}<br>"
                 "（∠ABE＝∠AEB だから、△ABEは AB＝AE の二等辺三角形になっている）",
                 ex_fig())

    def f1():                     # 対角線 AC、∠DAC＝35°、∠B＝70° → ∠BAC＝75°
        Fg = Fig(58, 40)
        BC = 38
        AB = BC * math.sin(math.radians(35)) / math.sin(math.radians(75))
        A, B, C, D = para((4, 5), BC, AB, 70)
        is_para(A, B, C, D)
        Fg.poly([A, B, C, D]); Fg.line(A, C); plab(Fg, A, B, C, D)
        Fg.angle(B, C, A, "70°", 5, 4, 70)
        Fg.angle(A, C, D, "35°", 9, 4.2, 35)
        Fg.angle(A, B, C, "x", 5, 3.2, 75, True)
        return Fg.svg()

    def f2():                     # E は BC 上で AB＝AE、∠D＝70° → ∠BAE＝40°
        Fg = Fig(58, 40)
        A, B, C, D = para((4, 5), 38, 24, 70)
        E = (B[0] + 2 * 24 * math.cos(math.radians(70)), B[1])
        is_para(A, B, C, D)
        assert near(math.dist(A, E), math.dist(A, B)) and B[0] < E[0] < C[0]
        Fg.poly([A, B, C, D]); Fg.line(A, E); plab(Fg, A, B, C, D, [("E", E, 0, 4.6, "middle")])
        ticks(Fg, A, B); ticks(Fg, A, E)
        Fg.angle(D, A, C, "70°", 5, 4.2, 70)
        Fg.angle(A, B, E, "x", 6, 3.2, 40, True)
        return Fg.svg()

    def f3():                     # AE は ∠A の二等分線、∠B＝64° → ∠AEC＝122°
        Fg = Fig(58, 40)
        A, B, C, D = para((4, 5), 38, 22, 64)
        E = (B[0] + 22, B[1])                 # BE＝BA（∠BAE＝∠BEA）
        is_para(A, B, C, D)
        assert near(ang(A, B, E), ang(A, E, D)) and near(ang(A, B, E), 58)
        Fg.poly([A, B, C, D]); Fg.line(A, E); plab(Fg, A, B, C, D, [("E", E, 0, 4.6, "middle")])
        Fg.angle(B, C, A, "64°", 5, 4, 64)
        Fg.angle(A, B, E, "", 7, 0, 58); Fg.angle(A, E, D, "", 8, 0, 58)
        Fg.angle(E, C, A, "x", 5, 3.4, 122, True)
        return Fg.svg()

    cells = [
        ("∠B＝70°、対角線ACと∠DAC＝35°。" + X + "（∠BAC）は？", f1(), "75",
         f"AD∥BC の錯角で {T('\\angle BCA=\\angle DAC=35')}°。△ABCで {T('x=180-(70+35)=75')}"),
        ("Eは辺BC上の点で AB＝AE、∠D＝70°。" + X + "（∠BAE）は？", f2(), "40",
         f"対角で {T('\\angle B=\\angle D=70')}°。AB＝AE だから {T('\\angle AEB=\\angle B=70')}°。{T('x=180-70\\times2=40')}"),
        ("AEは∠Aの二等分線、∠B＝64°。" + X + "（∠AEC）は？", f3(), "122",
         f"{T('\\angle A=180-64=116')}°、{T('\\angle DAE=116\\div2=58')}°。錯角で {T('\\angle AEB=58')}°。"
         f"一直線より {T('x=180-58=122')}"),
    ]
    grid = "".join(
        f"<div class=cell><div class=ct><span class=no>({i})</span><div>{cap}</div></div><div class=cfig>{svg}</div>"
        f"{red(work)}<div class=ans>答　{X}＝{b(14, val)}°</div></div>"
        for i, (cap, svg, val, work) in enumerate(cells, 1))
    return (f"<div class=page>{head(2, '角度の問題')}{pt}{ex}"
            f"{big('練習', '次の ' + PG + 'ABCD で、' + X + ' の大きさを求めなさい。')}"
            f"<div class=qs><div class='fg3 tall'>{grid}</div></div></div>")


# ---------- ③ 証明（穴うめ） ----------
def fig3a():
    Fg = Fig(56, 34)
    A, B, C, D = para((4, 6), 36, 24, 62)
    is_para(A, B, C, D)
    Fg.poly([A, B, C, D]); Fg.line(A, C); plab(Fg, A, B, C, D)
    a1, a2 = ang(A, B, C), ang(C, D, A)            # ∠BAC＝∠DCA
    b1, b2 = ang(C, B, A), ang(A, D, C)            # ∠BCA＝∠DAC
    assert near(a1, a2) and near(b1, b2)
    Fg.angle(A, B, C, "", 6, 0, round(a1, 3)); Fg.angle(C, D, A, "", 6, 0, round(a2, 3))
    for r in (8, 9.2):
        Fg.angle(C, B, A, "", r, 0, round(b1, 3)); Fg.angle(A, D, C, "", r, 0, round(b2, 3))
    return Fg.svg()


def fig3b():
    Fg = Fig(56, 34)
    A, B, C, D = para((4, 6), 36, 24, 62)
    O = seg_inter(A, C, B, D)
    is_para(A, B, C, D)
    assert near(math.dist(O, A), math.dist(O, C)) and near(math.dist(O, B), math.dist(O, D))
    Fg.poly([A, B, C, D]); Fg.line(A, C); Fg.line(B, D)
    plab(Fg, A, B, C, D, [("O", O, 0, -2.4, "middle")])
    assert near(ang(A, O, B), ang(C, O, D)) and near(ang(A, O, B), ang(C, O, D))
    return Fg.svg()


def page3():
    pt = point("平行四辺形の性質は、<b>対角線をひいてできる2つの三角形の合同</b>を使って証明できる。<br>"
               "定義の「AB∥DC、AD∥BC」から<b>平行線の錯角が等しい</b>ことを使う。合同が言えたら「対応する辺・角は等しい」。")
    p1 = ("（証明）対角線ACをひく。△ABCと△CDAにおいて<br>"
          f"AB∥DC で、平行線の錯角は等しいから　∠BAC＝∠{b(14, 'DCA')}　…①<br>"
          f"AD∥BC で、平行線の錯角は等しいから　∠BCA＝∠{b(14, 'DAC')}　…②<br>"
          f"{b(14, 'AC')} は共通　…③<br>"
          f"①、②、③より、{b(46, '1組の辺とその両端の角')} がそれぞれ等しいから<br>△ABC≡△{b(14, 'CDA')}<br>"
          f"合同な図形の対応する辺や角は等しいから<br>AB＝{b(12, 'CD')}、BC＝{b(12, 'DA')}、∠B＝∠{b(10, 'D')}")
    p2 = ("（証明）△OABと△OCDにおいて<br>"
          f"平行四辺形の {b(14, '対辺')} は等しいから　AB＝CD　…①<br>"
          f"AB∥DC で、平行線の {b(14, '錯角')} は等しいから　∠OAB＝∠{b(14, 'OCD')}　…②<br>"
          f"同じように　∠OBA＝∠{b(14, 'ODC')}　…③<br>"
          f"①、②、③より、{b(46, '1組の辺とその両端の角')} がそれぞれ等しいから<br>△OAB≡△{b(14, 'OCD')}<br>"
          f"合同な図形の対応する辺は等しいから　OA＝{b(12, 'OC')}、OB＝{b(12, 'OD')}")
    return (f"<div class=page>{head(3, '性質の証明（穴うめ）')}{pt}"
            f"{big('1', PG + 'ABCDで、AB＝DC、BC＝DA、∠B＝∠D であることを、次のように証明した。空らんをうめなさい。')}"
            f"<table class=row3><tr><td><div class=proof>{p1}</div></td>"
            f"<td class=f3>{fig3a()}</td></tr></table>"
            f"{big('2', PG + 'ABCDの対角線の交点をOとします。OA＝OC、OB＝OD であることを、次のように証明した。空らんをうめなさい。')}"
            f"<table class=row3><tr><td><div class=proof>{p2}</div></td>"
            f"<td class=f3>{fig3b()}</td></tr></table>"
            f"{big('3', '上の証明について答えなさい。')}"
            f"<div class=qs2><div class=pt>(1)　1 の証明で、平行四辺形の<b>定義</b>（2組の対辺がそれぞれ平行）を使っているのは①〜③のどれですか。　{b(24, '①と②')}</div>"
            f"<div class=pt>(2)　2 の証明の①では、平行四辺形のどの性質を使いましたか。　{b(70, '2組の対辺はそれぞれ等しい')}</div>"
            f"<div class=pt>(3)　1 の①、②を使うと、∠A（∠BAD）＝∠C（∠BCD）も言えます。そのわけを説明しなさい。</div>"
            f"<div class=frm2>{('∠BAD＝∠BAC＋∠DAC、∠BCD＝∠DCA＋∠BCA。①より ∠BAC＝∠DCA、②より ∠DAC＝∠BCA だから、'
                               'たした角も等しく ∠BAD＝∠BCD（∠A＝∠C）。') if ANS else ''}</div></div></div>")


# ---------- ④ 証明を書く ----------
def fig4a():
    Fg = Fig(58, 38)
    A, B, C, D = para((4, 6), 38, 26, 62)
    O = seg_inter(A, C, B, D)
    d = u(70)                                       # O を通る直線の向き
    E = seg_inter(O, add(O, d), A, D); F = seg_inter(O, add(O, d), B, C)
    is_para(A, B, C, D)
    assert A[0] < E[0] < D[0] and B[0] < F[0] < C[0]
    assert near(math.dist(O, E), math.dist(O, F))
    Fg.poly([A, B, C, D]); Fg.line(A, C); Fg.line(B, D); Fg.line(E, F)
    plab(Fg, A, B, C, D, [("E", E, 0, -1.6, "middle"), ("F", F, 0, 4.6, "middle"), ("O", O, -1.0, -2.4, "middle")])
    return Fg.svg()


def fig4b():
    Fg = Fig(58, 38)
    A, B, C, D = para((4, 6), 38, 26, 62)
    t = .26
    E = add(B, (D[0] - B[0], D[1] - B[1]), t); F = add(D, (B[0] - D[0], B[1] - D[1]), t)
    is_para(A, B, C, D)
    assert near(math.dist(B, E), math.dist(D, F)) and near(math.dist(A, E), math.dist(C, F))
    Fg.poly([A, B, C, D]); Fg.line(B, D); Fg.line(A, E); Fg.line(C, F)
    ticks(Fg, B, E); ticks(Fg, D, F)
    plab(Fg, A, B, C, D, [("E", E, 1.8, 3.8, "start"), ("F", F, -1.8, -1.4, "end")])
    return Fg.svg()


def page4():
    pt = point("証明の書き方：① どの三角形とどの三角形か　② 等しい辺・角を、理由（仮定から・平行四辺形の〜は等しいから・"
               "錯角・対頂角）をつけて3つ　③ 合同条件　④ 合同から言えること。<br>"
               "平行四辺形の性質（対辺・対角・対角線）は、そのまま理由として使ってよい。")
    a1 = ("（証明）△OAEと△OCFにおいて<br>"
          "平行四辺形の対角線はそれぞれの中点で交わるから　OA＝OC　…①<br>"
          "対頂角は等しいから　∠AOE＝∠COF　…②<br>"
          "AD∥BC で、平行線の錯角は等しいから　∠OAE＝∠OCF　…③<br>"
          "①、②、③より、1組の辺とその両端の角がそれぞれ等しいから　△OAE≡△OCF<br>"
          "合同な図形の対応する辺は等しいから　OE＝OF")
    a2 = ("（証明）△ABEと△CDFにおいて<br>"
          "平行四辺形の対辺は等しいから　AB＝CD　…①<br>"
          "仮定から　BE＝DF　…②<br>"
          "AB∥DC で、平行線の錯角は等しいから　∠ABE＝∠CDF　…③<br>"
          "①、②、③より、2組の辺とその間の角がそれぞれ等しいから　△ABE≡△CDF<br>"
          "合同な図形の対応する辺は等しいから　AE＝CF")
    return (f"<div class=page>{head(4, '証明を書く')}{pt}"
            f"{big('1', PG + 'ABCDの対角線の交点Oを通る直線が、辺AD、BCと交わる点をそれぞれE、Fとします。')}"
            f"<div class=row><div class=lft><div class=pt>OE＝OF であることを証明しなさい。（ヒント：△OAEと△OCF）</div>"
            f"<div class=frm>{a1 if ANS else ''}</div></div><div class=rgt>{fig4a()}</div></div>"
            f"{big('2', PG + 'ABCDの対角線BD上に、BE＝DF となる点E、Fをとります。')}"
            f"<div class=row><div class=lft><div class=pt>AE＝CF であることを証明しなさい。（ヒント：△ABEと△CDF）</div>"
            f"<div class=frm>{a2 if ANS else ''}</div></div><div class=rgt>{fig4b()}</div></div></div>")


CSS = CCSS + """
.fg3.tall .cfig { margin: 2mm 0; }
.row3 { flex: none; width: 100%; border-collapse: collapse; margin-top: 1.5mm; }
.row3 td { vertical-align: middle; padding: 0; }
.row3 td.f3 { width: 60mm; padding-left: 4mm; }
.ans2 { align-self: flex-end; white-space: nowrap; line-height: 2.3; }
"""


def build(ans):
    global ANS
    ANS = ans
    return page1() + page2() + page3() + page4()


if __name__ == "__main__":
    build(False)
    print("確認OK：図の長さ・角度と問題の数字・答え")
    write_pdfs([
        (doc(CSS, build(False)), f"{FILE}.pdf"),
        (doc(CSS, build(True)), f"{FILE}_ans.pdf"),
    ])
