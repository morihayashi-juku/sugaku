"""中2 実力テスト対策③（12/10 木）計算・基本問題（大問1）＋連立方程式を解く：4ページ＋こたえ4ページ（赤で書きこみ）

  cd tools && python3 c2_jitsu_kihon1.py

令和8年度 実力テスト 2年・1月 の範囲（数学）：
  1 計算・基本問題（①基本的な計算 ②円 ③平行線と角） 2 連立方程式（①解く ②文章題） 3 データの活用
  4 平面図形・空間図形（①合同の証明 ②直線と平面の位置関係 ③表面積・体積） 5 一次関数（①グラフの特徴 ②利用）
このプリントは 1①②③ と 2① の分。
  ① 計算（中1・中2の基本 12問）  ② 連立方程式を解く（8問）  ③ 円とおうぎ形（6問）  ④ 平行線と角（6問）
- 答えは SymPy で確かめ、角度の図は実際の角度で描いて図から測りなおす（Fig.angle の value）。
- 出力：pdf/c2_jitsu_kihon1.pdf と c2_jitsu_kihon1_ans.pdf
"""
import math
from fractions import Fraction as F

import sympy as sp

from texlib import doc, tex as T, write_pdfs
from c2_kakuritsu_nyumon import CSS as BASE_CSS, point
from c2_teiki_2kimatsu import Fig, u, add, inter, pent, fit

FILE = "c2_jitsu_kihon1"
ANS = False
x, y, a, b_ = sp.symbols("x y a b")


# ---------- 答えの確かめ ----------
def check():
    S = sp.sympify
    assert -3 + 8 - (-5) == 10
    assert F(-6, -2) * (-4) == -12
    assert -4 ** 2 + (-3) ** 2 == -7
    assert sp.expand(3 * (2 * x - 1) - 2 * (x + 4)) == 4 * x - 11
    assert sp.expand(2 * (3 * a - b_) - (a - 5 * b_)) == 5 * a + 3 * b_
    assert sp.simplify(6 * x ** 2 * y / (3 * x * y) * 2 * y) == 4 * x * y
    assert sp.expand((-3 * a) ** 2 * 2 * b_) == 18 * a ** 2 * b_
    assert (3 * x + 2 * y ** 2).subs({x: -2, y: 3}) == 12
    assert sp.solve(3 * x - 7 - (x + 5), x) == [6]
    assert sp.solve((x - 1) / 2 - (x + 4) / 3, x) == [11]
    assert sp.solve(3 * x + 2 * y - 12, y) == [6 - S(3) / 2 * x]
    assert sp.solve(sp.Eq(x * 4, 12 * 3), x) == [9]
    sys = [
        ([x + y - 7, x - y - 3], (5, 2)),
        ([2 * x + 3 * y - 12, x - 3 * y + 3], (3, 2)),
        ([3 * x + 2 * y - 7, 2 * x - 3 * y - 9], (3, -1)),
        ([y - (2 * x - 1), 3 * x + y - 9], (2, 3)),
        ([x - (3 * y + 1), 2 * x - 5 * y - 4], (7, 2)),
        ([2 * (x + y) - y - 7, x + 2 * (y - 1) - 3], (3, 1)),
        ([x / 2 + y / 3 - 3, x - y - 1], (4, 3)),
        ([sp.Rational(3, 10) * x + sp.Rational(1, 5) * y - sp.Rational(13, 10), x + y - 5], (3, 2)),
    ]
    for eqs, (vx, vy) in sys:
        s = sp.solve(eqs, [x, y], dict=True)[0]
        assert (s[x], s[y]) == (vx, vy), (eqs, s)
    pi = sp.pi
    assert (2 * pi * 5, pi * 25) == (10 * pi, 25 * pi)
    assert (2 * pi * 6 * F(60, 360), pi * 36 * F(60, 360)) == (2 * pi, 6 * pi)
    assert (2 * pi * 9 * F(120, 360), pi * 81 * F(120, 360)) == (6 * pi, 27 * pi)
    assert 360 * F(2, 8) == 90 and 360 * F(24, 144) == 60
    assert 360 - 90 - 90 - 50 == 130
    return True


# ---------- 部品 ----------
def b(w, v=""):
    if ANS:
        return f"<span class='ul fill' style='width:{w}mm'>{v}</span>"
    return f"<span class=ul style='width:{w}mm'></span>"


def head(n, title):
    right = ("<span class=kotae>こたえ</span>" if ANS else
             "<span class=cl>（　）組（　）番　名前 <span class=u style='width:34mm'></span></span>")
    return (f"<div class=head><b>中2数学 実力テスト対策③ 計算・基本問題</b>"
            f"<span class=sub>{'①②③④'[n - 1]} {title}</span>{right}</div>")


def big(label, text):
    return f"<div class=big><span class=box>{label}</span>{text}</div>"


def cell(no, text, ans, work=""):
    return (f"<div class=cell><div class=ct><span class=no>({no})</span><div>{text}</div></div>"
            f"<div class=work>{work if ANS else ''}</div><div class=ans>{ans}</div></div>")


def grid(cells, cols=2, rows=None):
    st = f"grid-template-columns:repeat({cols},1fr);" + (f"grid-template-rows:repeat({rows},1fr);" if rows else "")
    return f"<div class=grid style='{st}'>{''.join(cells)}</div>"


# ---------- ① 計算 ----------
def page1():
    pt = point("<b>計算の順序</b>：累乗・かっこの中 → ×・÷ → ＋・−。　符号は −の数の個数（奇数個なら −）で先に決める。<br>"
               f"{T('-4^2=-16')}、{T('(-4)^2=16')} のちがいに注意。　かっこをはずすときは、前の数を<b>全部の項</b>にかける。<br>"
               "分数のある方程式は、両辺に分母の最小公倍数をかけて分母をはらう。")
    items = [
        (T("-3+8-(-5)"), T("10"), T("-3+8+5=10")),
        (T("(-6)\\div(-2)\\times(-4)"), T("-12"), f"符号は −（−が3個）。{T('6\\div2\\times4=12')}"),
        (T("-4^2+(-3)^2"), T("-7"), T("-16+9=-7")),
        (T("3(2x-1)-2(x+4)"), T("4x-11"), T("6x-3-2x-8=4x-11")),
        (T("2(3a-b)-(a-5b)"), T("5a+3b"), T("6a-2b-a+5b=5a+3b")),
        (T("6x^2y\\div3xy\\times2y"), T("4xy"), T("\\dfrac{6x^2y\\times2y}{3xy}=4xy")),
        (T("(-3a)^2\\times2b"), T("18a^2b"), T("9a^2\\times2b=18a^2b")),
        (f"{T('x=-2')}、{T('y=3')} のとき、{T('3x+2y^2')} の値", T("12"), T("3\\times(-2)+2\\times3^2=-6+18=12")),
        (f"方程式 {T('3x-7=x+5')}", T("x=6"), T("2x=12")),
        (f"方程式 {T('\\dfrac{x-1}{2}=\\dfrac{x+4}{3}')}", T("x=11"), f"両辺に6をかけて {T('3(x-1)=2(x+4)')}　{T('3x-3=2x+8')}"),
        (f"等式 {T('3x+2y=12')} を {Y} について解く", T("y=-\\dfrac32x+6"), f"{T('2y=-3x+12')}　両辺を2でわる"),
        (f"比例式 {T('x:12=3:4')}", T("x=9"), f"外側の積＝内側の積　{T('4x=36')}"),
    ]
    cells = [cell(i, t, f"答　{b(32, v)}", w) for i, (t, v, w) in enumerate(items, 1)]
    return (f"<div class=page>{head(1, '計算')}{pt}{big('1', '次の計算をしなさい。また、(8)〜(12)の問いに答えなさい。')}"
            f"{grid(cells, 2, 6)}</div>")


Y = T("y")


# ---------- ② 連立方程式を解く ----------
def page2():
    pt = point("<b>加減法</b>：どちらかの文字の係数の絶対値をそろえて、たすかひく。　<b>代入法</b>：「" + T("y=") + "」「" + T("x=") + "」の形の式があれば代入する。<br>"
               "<b>かっこ</b>はまずはずして整理。<b>分数</b>は分母の最小公倍数を、<b>小数</b>は10や100を両辺にかけて整数にする。<br>"
               "答えが出たら、もとの2つの式に代入して確かめる。")
    L = lambda *xs: "<br>".join(T(t) if not t.startswith("!") else t[1:] for t in xs)
    sysx = [
        ("x+y=7", "x-y=3", "(5, 2)", L("!上＋下", "2x=10", "x=5", "!上に代入", "5+y=7", "y=2")),
        ("2x+3y=12", "x-3y=-3", "(3, 2)", L("!上＋下（" + T("y") + "が消える）", "3x=9", "x=3", "!上に代入", "6+3y=12", "y=2")),
        ("3x+2y=7", "2x-3y=9", "(3, -1)", L("!上×3＋下×2", "9x+6y=21", "4x-6y=18", "!たして " + T("13x=39") + "　" + T("x=3"), "!上に代入 " + T("9+2y=7") + "　" + T("y=-1"))),
        ("y=2x-1", "3x+y=9", "(2, 3)", L("!上を下に代入", "3x+(2x-1)=9", "5x=10", "x=2", "!上に代入 " + T("y=4-1=3"))),
        ("x=3y+1", "2x-5y=4", "(7, 2)", L("!上を下に代入", "2(3y+1)-5y=4", "6y+2-5y=4", "y=2", "!上に代入 " + T("x=6+1=7"))),
        ("2(x+y)-y=7", "x+2(y-1)=3", "(3, 1)", L("!かっこをはずして整理", "2x+y=7", "x+2y=5", "!上×2−下 " + T("3x=9") + "　" + T("x=3"), "!代入 " + T("6+y=7") + "　" + T("y=1"))),
        ("\\dfrac{x}{2}+\\dfrac{y}{3}=3", "x-y=1", "(4, 3)", L("!上×6", "3x+2y=18", "!下×2 " + T("2x-2y=2"), "!たして " + T("5x=20") + "　" + T("x=4"), "!下に代入 " + T("4-y=1") + "　" + T("y=3"))),
        ("0.3x+0.2y=1.3", "x+y=5", "(3, 2)", L("!上×10", "3x+2y=13", "!下×2 " + T("2x+2y=10"), "!ひいて " + T("x=3"), "!下に代入 " + T("3+y=5") + "　" + T("y=2"))),
    ]
    cells = []
    for i, (e1, e2, xy, w) in enumerate(sysx, 1):
        vx, vy = xy.strip("()").split(", ")
        cells.append(cell(i, T(f"\\begin{{cases}} {e1} \\\\ {e2} \\end{{cases}}"),
                          f"答　{T('x')}＝{b(14, T(vx))}、{T('y')}＝{b(14, T(vy))}", w))
    return (f"<div class=page>{head(2, '連立方程式を解く')}{pt}{big('2', '次の連立方程式を解きなさい。')}"
            f"{grid(cells, 2, 4)}</div>")


# ---------- ③ 円とおうぎ形 ----------
def tangent_fig():
    Fg = Fig(62, 44)
    O, r = (16, 22), 13
    P = (O[0] + p_for_50(), 22)
    d = math.dist(O, P)
    th = math.degrees(math.acos(r / d))           # OP と OA のなす角
    A, B = add(O, u(th), r), add(O, u(-th), r)
    c = Fg.m(O)
    Fg.o.append(f'<circle cx="{c[0]:.2f}" cy="{c[1]:.2f}" r="{r}" fill="none" stroke="#111" stroke-width=".5"/>')
    Fg.line(P, A); Fg.line(P, B); Fg.line(O, A); Fg.line(O, B)
    Fg.dot(O)
    for V, Q in ((A, O), (B, O)):                 # 直角の印
        v1 = (Q[0] - V[0], Q[1] - V[1]); n1 = math.hypot(*v1); v1 = (v1[0] / n1 * 2.4, v1[1] / n1 * 2.4)
        v2 = (P[0] - V[0], P[1] - V[1]); n2 = math.hypot(*v2); v2 = (v2[0] / n2 * 2.4, v2[1] / n2 * 2.4)
        p1, p2, p3 = add(V, v1), add(add(V, v1), v2), add(V, v2)
        Fg.line(p1, p2, .35); Fg.line(p2, p3, .35)
    ang_p = round(2 * math.degrees(math.asin(r / d)), 6)
    Fg.angle(P, A, B, "50°", 6, 4.4, round(ang_p, 3))
    Fg.angle(O, A, B, "x", 5, 3.2, round(360 - 180 - ang_p, 3), True)
    for p, t, dx, dy, an in ((O, "O", -1.6, 1.4, "end"), (A, "A", -.5, -1.8, "middle"), (B, "B", -.5, 4.6, "middle"), (P, "P", 1.6, 1.4, "start")):
        Fg.text(p, t, dx, dy, an, 4)
    assert abs(ang_p - 50) < 1e-6, ang_p
    return Fg.svg()


def p_for_50():
    """∠APB＝50° になるように P の位置を決める（r／OP＝sin25°）"""
    return 13 / math.sin(math.radians(25))


def page3():
    pt = point(f"半径 {T('r')} の円：周の長さ {T('2\\pi r')}、面積 {T('\\pi r^2')}<br>"
               f"半径 {T('r')}、中心角 {T('a^\\circ')} のおうぎ形：弧の長さ {T('2\\pi r\\times\\dfrac{a}{360}')}、面積 {T('\\pi r^2\\times\\dfrac{a}{360}')}"
               f"（中心角を求めるときは「全体の何分のいくつか」を考える）<br>"
               "<b>円の接線は、接点を通る半径に垂直</b>である。")
    items = [
        ("半径5cmの円の、周の長さと面積を求めなさい。", f"周{b(22, T('10\\pi'))}cm　面積{b(22, T('25\\pi'))}cm²",
         f"{T('2\\pi\\times5=10\\pi')}、{T('\\pi\\times5^2=25\\pi')}"),
        ("半径6cm、中心角60°のおうぎ形の、弧の長さと面積を求めなさい。", f"弧{b(22, T('2\\pi'))}cm　面積{b(22, T('6\\pi'))}cm²",
         f"{T('2\\pi\\times6\\times\\dfrac{60}{360}=2\\pi')}、{T('\\pi\\times36\\times\\dfrac{60}{360}=6\\pi')}"),
        ("半径9cm、中心角120°のおうぎ形の、弧の長さと面積を求めなさい。", f"弧{b(22, T('6\\pi'))}cm　面積{b(22, T('27\\pi'))}cm²",
         f"{T('2\\pi\\times9\\times\\dfrac{120}{360}=6\\pi')}、{T('\\pi\\times81\\times\\dfrac{1}{3}=27\\pi')}"),
        (f"半径4cm、弧の長さ {T('2\\pi')} cmのおうぎ形の中心角を求めなさい。", f"{b(20, '90')}°",
         f"円周は {T('8\\pi')}。弧は {T('\\dfrac{2\\pi}{8\\pi}=\\dfrac14')} だから {T('360\\times\\dfrac14=90')}"),
        (f"半径12cm、面積 {T('24\\pi')} cm²のおうぎ形の中心角を求めなさい。", f"{b(20, '60')}°",
         f"円の面積は {T('144\\pi')}。{T('\\dfrac{24\\pi}{144\\pi}=\\dfrac16')}、{T('360\\times\\dfrac16=60')}"),
    ]
    cells = [cell(i, t, f"答　{a_}", w) for i, (t, a_, w) in enumerate(items, 1)]
    c6 = (f"<div class='cell wide'><div class=ct><span class=no>(6)</span><div>右の図で、PA、PBは円Oの接線で、A、Bは接点です。"
          f"∠APB＝50°のとき、{T('\\angle x')}（∠AOB）の大きさを求めなさい。</div></div>"
          f"<div class=wrow><div class=work>{('接線は接点を通る半径に垂直だから ∠OAP＝∠OBP＝90°。四角形の内角の和は360°だから '+T('x=360-(90+90+50)=130')) if ANS else ''}</div>"
          f"<div>{tangent_fig()}</div></div><div class=ans>答　{T('\\angle x')}＝{b(16, '130')}°</div></div>")
    return (f"<div class=page>{head(3, '円とおうぎ形')}{pt}{big('3', '次の問いに答えなさい。円周率は ' + T('\\pi') + ' とします。')}"
            f"<div class=grid style='grid-template-columns:1fr;grid-template-rows:repeat(5,1fr) 2.2fr'>{''.join(cells)}{c6}</div></div>")


# ---------- ④ 平行線と角 ----------
W4, H4 = 54, 38


def figs4():
    out = []
    # 1 同位角と一直線
    Fg = Fig(W4, H4)
    A = (22, 30); B = inter(A, 244, (0, 8), 0)
    Fg.line((3, 30), (48, 30)); Fg.line((3, 8), (48, 8)); Fg.line(add(A, u(64), 6), add(B, u(244), 5))
    Fg.par((40, 30)); Fg.par((40, 8))
    Fg.text((49, 30), "ℓ", 1, 1.4, "start", 4.4, True); Fg.text((49, 8), "m", 1, 1.4, "start", 4.4, True)
    Fg.angle(A, add(A, u(0)), add(A, u(64)), "64°", 5, 4, 64)
    Fg.angle(B, add(B, u(180)), add(B, u(64)), "x", 5, 3.2, 116, True)
    out.append((Fg.svg(), f"{T('\\ell\\parallel m')}", 116, f"同位角で下も64°。一直線より {T('x=180-64=116')}"))
    # 2 くの字
    Fg = Fig(W4, H4)
    A = (6, 32); Pp = add(A, u(-28), 13 / math.sin(math.radians(28))); B = inter(Pp, 180 + 47, (0, 6), 0)
    Fg.line((3, 32), (48, 32)); Fg.line((3, 6), (48, 6)); Fg.line(A, Pp); Fg.line(Pp, B)
    Fg.par((42, 32)); Fg.par((42, 6))
    Fg.text((49, 32), "ℓ", 1, 1.4, "start", 4.4, True); Fg.text((49, 6), "m", 1, 1.4, "start", 4.4, True)
    Fg.angle(A, add(A, u(0)), Pp, "28°", 8, 4.2, 28); Fg.angle(B, add(B, u(0)), Pp, "47°", 6, 4.2, 47)
    Fg.angle(Pp, A, B, "x", 4, 3.2, 75, True)
    out.append((Fg.svg(), f"{T('\\ell\\parallel m')}", 75, f"平行線をひいて錯角。{T('x=28+47=75')}"))
    # 3 三角形の外角
    Fg = Fig(W4, H4)
    B, C, D = (4, 4), (32, 4), (50, 4)
    A = inter(B, 71, C, 180 - 57)
    Fg.poly([A, B, C]); Fg.line(C, D)
    Fg.angle(B, C, A, "71°", 5, 4, 71); Fg.angle(A, B, C, "52°", 5, 4, 52); Fg.angle(C, D, A, "x", 5, 3.2, 123, True)
    out.append((Fg.svg(), "", 123, f"外角＝となり合わない2つの内角の和。{T('x=52+71=123')}"))
    # 4 平行線と三角形
    Fg = Fig(W4, H4)
    A = (24, 32); B = inter(A, 180 + 54, (0, 6), 0); C = inter(A, 180 + 54 + 60, (0, 6), 0)
    Fg.line((3, 32), (48, 32)); Fg.line((3, 6), (48, 6)); Fg.line(A, B); Fg.line(A, C)
    Fg.par((42, 32)); Fg.par((42, 6))
    Fg.text((49, 32), "ℓ", 1, 1.4, "start", 4.4, True); Fg.text((49, 6), "m", 1, 1.4, "start", 4.4, True)
    Fg.angle(A, add(A, u(180)), B, "54°", 6, 4.4, 54); Fg.angle(C, B, A, "66°", 5, 4.2, 66)
    Fg.angle(A, B, C, "x", 4, 3.2, 60, True)
    out.append((Fg.svg(), f"{T('\\ell\\parallel m')}", 60, f"錯角で左下も54°。{T('x=180-(54+66)=60')}"))
    # 5 五角形の内角
    ints = [105, 98, 112, 120, 105]
    pts, _ = pent(ints, [30, 22, 26])
    pts = fit(pts, W4, H4, 5)
    Fg = Fig(W4, H4)
    Fg.poly(pts)
    for i, a_ in enumerate(ints):
        lab, it = (f"{a_}°", False) if i < 4 else ("x", True)
        Fg.angle(pts[i], pts[i - 1], pts[(i + 1) % 5], lab, 3.6, 4 if not it else 3, a_, it)
    out.append((Fg.svg(), "五角形", 105, f"内角の和は {T('180\\times3=540')}。{T('540-(105+98+112+120)=105')}"))
    # 6 3本の直線
    Fg = Fig(W4, H4)
    O = (27, 19)
    for d_, Ln in ((0, 24), (35, 17), (115, 16)):
        Fg.line(add(O, u(d_ + 180), Ln), add(O, u(d_), Ln))
    Fg.angle(O, add(O, u(0)), add(O, u(35)), "35°", 6, 4, 35)
    Fg.angle(O, add(O, u(35)), add(O, u(115)), "80°", 4.5, 4, 80)
    Fg.angle(O, add(O, u(295)), add(O, u(360)), "x", 6, 3.2, 65, True)
    out.append((Fg.svg(), "3本の直線が1点で交わる", 65, f"対頂角と一直線。{T('x=180-(35+80)=65')}"))
    return out


def page4():
    pt = point("<b>対頂角</b>は等しい。　<b>平行線の同位角・錯角</b>は等しい。　一直線は180°。<br>"
               "三角形の内角の和は180°、<b>外角＝となり合わない2つの内角の和</b>。　"
               f"{T('n')}角形の内角の和は {T('180^\\circ\\times(n-2)')}、外角の和は360°。<br>"
               "くの字（平行線の間の折れ線）は、折れ曲がった点を通る平行線をひいて錯角で考える。")
    cells = []
    for i, (svg, cap, val, work) in enumerate(figs4(), 1):
        cells.append(f"<div class=cell><div class=ct><span class=no>({i})</span><div>{cap}</div></div>"
                     f"<div class=cfig>{svg}</div><div class=work>{work if ANS else ''}</div>"
                     f"<div class=ans>答　{T('\\angle x')}＝{b(14, str(val))}°</div></div>")
    return (f"<div class=page>{head(4, '平行線と角')}{pt}{big('4', '次の図で、' + T('\\angle x') + ' の大きさを求めなさい。')}"
            f"{grid(cells, 3, 2)}</div>")


CSS = BASE_CSS + """
.grid { flex: 1; min-height: 0; display: grid; gap: 0 6mm; margin-top: 1.2mm; }
.cell { display: flex; flex-direction: column; border-top: .4pt solid #bbb; padding-top: 1.2mm; min-height: 0; }
.ct { display: flex; line-height: 1.6; }
.ct .no { flex: none; width: 7.5mm; font-size: 9pt; }
.cell .work { flex: 1; margin-left: 7.5mm; font-size: 9pt; line-height: 1.55; }
.cell .ans { align-self: flex-end; white-space: nowrap; }
.cfig { display: flex; justify-content: center; margin: .5mm 0; }
.wrow { flex: 1; display: flex; gap: 3mm; align-items: flex-start; }
.wrow .work { flex: 1; }
"""


def build(ans):
    global ANS
    ANS = ans
    return page1() + page2() + page3() + page4()


if __name__ == "__main__":
    check()
    build(False)
    print("確認OK：計算・連立方程式・円・角度の答え")
    write_pdfs([
        (doc(CSS, build(False)), f"{FILE}.pdf"),
        (doc(CSS, build(True)), f"{FILE}_ans.pdf"),
    ])
