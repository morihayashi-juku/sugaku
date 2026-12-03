"""中2 実力テスト対策②（12/3 木）一次関数の利用（グラフ＋図形）：4ページ＋こたえ4ページ（赤で書きこみ）

  cd tools && python3 c2_jitsu_ichiji1.py

1ページ1テーマ・全幅・計算スペース広め。各ページ「ポイント」→「例題（解き方つき）」→「練習」。
  ① 直線の式と交点   ② グラフと三角形の面積   ③ 面積を2等分する直線・面積の条件   ④ 実力テストの形（大問）
- 図はマス目なしの見取り図。点の座標や直線の式は問題文に書く（先生の希望）。
- 答えは分数（Fraction）と SymPy で確かめる（check）。
- 出力：pdf/c2_jitsu_ichiji1.pdf と c2_jitsu_ichiji1_ans.pdf
"""
from fractions import Fraction as F

import sympy as sp

from texlib import doc, tex as T, write_pdfs
from c2_kakuritsu_nyumon import CSS as BASE_CSS, point, example
from c2_teiki_ichiji_riyou_mon import coord_svg

FILE = "c2_jitsu_ichiji1"
ANS = False
RED, BLUE = "#b4232c", "#1f5fbf"
X, Y = T("x"), T("y")


# ---------- 確かめ ----------
def line2(p, q):
    a = F(q[1] - p[1], q[0] - p[0])
    return a, F(p[1]) - a * p[0]


def meet(l, m):
    x = (m[1] - l[1]) / (l[0] - m[0])
    return x, l[0] * x + l[1]


def area(*pts):
    s = 0
    for i in range(len(pts)):
        (x1, y1), (x2, y2) = pts[i], pts[(i + 1) % len(pts)]
        s += F(x1) * y2 - F(x2) * y1
    return abs(s) / 2


def check():
    x = sp.symbols("x")
    # ①
    assert line2((1, 5), (3, 9)) == (2, 3)
    assert (-2, 1 + 2 * 3) == (-2, 7)
    assert line2((-1, -4), (2, 5)) == (3, -1)
    assert line2((0, 4), (2, 0)) == (-2, 4)
    assert F(-1) - F(1, 2) * 4 == -3
    assert meet((2, -3), (-1, 9)) == (4, 5)
    assert sp.solve(sp.Eq(-1, 2 * x + 5), x) == [-3]
    # ② 例題
    A = meet((-1, 6), (2, 0))
    assert A == (2, 4) and area((0, 0), (6, 0), A) == 12
    # ② 練習
    C = meet((-2, 10), (1, 4))
    assert C == (2, 6)
    assert area((0, 10), (0, 4), C) == 6 and area((0, 0), (5, 0), C) == 15
    assert area((0, 0), (0, 4), C, (5, 0)) == 19
    # ③ 例題
    assert line2((2, 6), (3, 0)) == (-6, 18) and area((0, 0), (3, 0), (2, 6)) == area((3, 0), (6, 0), (2, 6))
    # ③ 練習
    P = meet((1, 2), (F(-1, 2), 8))
    assert P == (4, 6)
    A3, B3 = (-2, 0), (16, 0)
    assert area(A3, B3, P) == 54
    M = (7, 0)
    assert line2(P, M) == (-2, 14) and area(A3, M, P) == 27
    Q = (10, 3)
    assert F(-1, 2) * 10 + 8 == 3 and area(A3, B3, Q) == 27
    # ④
    C4 = meet((-1, 8), (F(1, 2), 2))
    assert C4 == (4, 4)
    assert area((0, 8), (0, 2), C4) == 12
    quad = area((0, 0), (0, 2), C4, (8, 0))
    assert quad == 20 and area((0, 0), (0, 8), (8, 0)) - 12 == 20
    E = (3, 0)
    assert area(E, (8, 0), C4) == 10 and line2(C4, E) == (4, -12)
    return True


# ---------- 部品 ----------
def b(w, v=""):
    if ANS:
        return f"<span class='ul fill' style='width:{w}mm'>{v}</span>"
    return f"<span class=ul style='width:{w}mm'></span>"


def q(no, text, ans, work="", grow=1):
    return (f"<div class=sqi style='flex:{grow} 1 0'><div class=qt><span class=no>({no})</span><div>{text}</div></div>"
            f"<div class=work>{work if ANS else ''}</div><div class=ans>答　{ans}</div></div>")


def head(n, title):
    right = ("<span class=kotae>こたえ</span>" if ANS else
             "<span class=cl>（　）組（　）番　名前 <span class=u style='width:34mm'></span></span>")
    return (f"<div class=head><b>中2数学 実力テスト対策② 一次関数の利用</b>"
            f"<span class=sub>{'①②③④'[n - 1]} {title}</span>{right}</div>")


def big(label, text):
    return f"<div class=big><span class=box>{label}</span>{text}</div>"


def pt_(x, y):
    return T(f"({x},\\ {y})")


L = lambda x: T(f"\\ell")


# ---------- ページ ----------
def page1():
    pt = point(f"直線の式は {T('y=ax+b')}（{T('a')}：傾き、{T('b')}：切片）。　傾き＝{T('\\dfrac{y\\text{の増加量}}{x\\text{の増加量}}')}<br>"
               "<b>2点を通る直線</b>：① 傾きを求める → ② 1点の座標を代入して " + T("b") + " を求める。<br>"
               "<b>2直線の交点</b>：2つの式を<b>連立方程式</b>として解く。　<b>平行な直線</b>は傾きが等しい。")
    ex = example("2点 (1, 5)、(3, 9) を通る直線の式を求めなさい。",
                 f"傾きは {T('\\dfrac{9-5}{3-1}=\\dfrac42=2')}。{T('y=2x+b')} に {pt_(1, 5)} を代入して {T('5=2+b')}、{T('b=3')}。"
                 f"　答　{T('y=2x+3')}")
    qs = [
        q(1, f"傾きが {T('-2')} で、点 {pt_(3, 1)} を通る直線の式を求めなさい。", b(40, T("y=-2x+7")),
          f"{T('y=-2x+b')} に代入 {T('1=-6+b')}　{T('b=7')}"),
        q(2, f"2点 {pt_(-1, -4)}、{pt_(2, 5)} を通る直線の式を求めなさい。", b(40, T("y=3x-1")),
          f"傾き {T('\\dfrac{5-(-4)}{2-(-1)}=\\dfrac93=3')}。{T('5=6+b')}　{T('b=-1')}"),
        q(3, f"切片が4で、点 {pt_(2, 0)} を通る直線の式を求めなさい。", b(40, T("y=-2x+4")),
          f"{T('y=ax+4')} に代入 {T('0=2a+4')}　{T('a=-2')}"),
        q(4, f"直線 {T('y=\\dfrac12x+1')} に平行で、点 {pt_(4, -1)} を通る直線の式を求めなさい。", b(40, T("y=\\dfrac12x-3")),
          f"平行なので傾きは {T('\\dfrac12')}。{T('-1=2+b')}　{T('b=-3')}"),
        q(5, f"2直線 {T('y=2x-3')} と {T('y=-x+9')} の交点の座標を求めなさい。", b(30, pt_(4, 5)),
          f"{T('2x-3=-x+9')}　{T('3x=12')}　{T('x=4')}　{T('y=2\\times4-3=5')}"),
        q(6, f"直線 {T('y=ax+5')} が点 {pt_(2, -1)} を通るとき、{T('a')} の値を求めなさい。", f"{T('a')}＝{b(20, T('-3'))}",
          f"{T('-1=2a+5')}　{T('2a=-6')}　{T('a=-3')}"),
    ]
    return (f"<div class=page>{head(1, '直線の式と交点')}{pt}{ex}"
            f"{big('練習', '次の問いに答えなさい。')}<div class=qs>{''.join(qs)}</div></div>")


def page2():
    pt = point("三角形の面積は、<b>座標軸の上にある辺を底辺</b>にすると求めやすい。<br>"
               f"底辺が {X} 軸上 → 高さは頂点の <b>{Y} 座標</b>。　底辺が {Y} 軸上 → 高さは頂点の <b>{X} 座標</b>。<br>"
               "四角形は、対角線などで<b>2つの三角形に分けて</b>たす（または大きい三角形からひく）。")
    exfig = coord_svg((-1, 7.5), (-1, 7.5), 4.2,
                      [(F(-1), F(6), "ℓ", RED, (6.4, 1, -1.4, "start")), (F(2), F(0), "m", BLUE, (3.4, 1.4, 0, "start"))],
                      [("A", (2, 4), 1.8, -.6, "start"), ("B", (6, 0), 0, 5, "middle")], o_pos=(-1.2, 4.6, "end"))
    ex = example(f"右の図で、直線 {T('\\ell')}：{T('y=-x+6')} と直線 {T('m')}：{T('y=2x')} の交点をA、{T('\\ell')} と {X} 軸との交点をBとします。"
                 f"△OABの面積を求めなさい。ただし、座標の1目もりを1cmとします。",
                 f"A：{T('-x+6=2x')} より {T('x=2')}、{T('y=4')}。B：{T('0=-x+6')} より {T('x=6')}。<br>"
                 f"底辺OB＝6（{X} 軸上）、高さはAの {Y} 座標4。{T('\\dfrac12\\times6\\times4=12')}　答　12cm²", exfig)
    fig = coord_svg((-1.2, 7), (-1.2, 11), 4.0,
                    [(F(-2), F(10), "ℓ", RED, (4.6, 1.4, -.6, "start")), (F(1), F(4), "m", BLUE, (5.6, 1.2, 1.6, "start"))],
                    [("A", (0, 10), 1.6, 1, "start"), ("B", (0, 4), -1.4, 1.4, "end"), ("C", (2, 6), 2, -.6, "start"),
                     ("D", (5, 0), 0, 5, "middle")], o_pos=(-1.2, 4.6, "end"))
    story = (f"右の図で、直線 {T('\\ell')} の式は {T('y=-2x+10')}、直線 {T('m')} の式は {T('y=x+4')} です。"
             f"{T('\\ell')}、{T('m')} と {Y} 軸との交点をそれぞれA、B、{T('\\ell')} と {T('m')} の交点をC、{T('\\ell')} と {X} 軸との交点をDとします。"
             f"Oは原点で、座標の1目もりを1cmとします。")
    qs = [
        q(1, "点Cの座標を求めなさい。", f"C{b(28, pt_(2, 6))}", f"{T('-2x+10=x+4')}　{T('-3x=-6')}　{T('x=2')}　{T('y=6')}"),
        q(2, "△ABCの面積を求めなさい。", f"{b(18, '6')}cm²",
          f"A{pt_(0, 10)}、B{pt_(0, 4)}。底辺AB＝6（{Y} 軸上）、高さはCの {X} 座標2。{T('\\dfrac12\\times6\\times2=6')}"),
        q(3, "△OCDの面積を求めなさい。", f"{b(18, '15')}cm²",
          f"D：{T('0=-2x+10')}　{T('x=5')}。底辺OD＝5、高さはCの {Y} 座標6。{T('\\dfrac12\\times5\\times6=15')}"),
        q(4, "四角形OBCDの面積を求めなさい。", f"{b(18, '19')}cm²",
          f"OCで2つに分ける。△OBC＝{T('\\dfrac12\\times4\\times2=4')}、△OCD＝15。{T('4+15=19')}"),
    ]
    return (f"<div class=page>{head(2, 'グラフと三角形の面積')}{pt}{ex}"
            f"{big('練習', '次の問いに答えなさい。')}"
            f"<div class=row><div class=lft><div class=story>{story}</div><div class=qs>{''.join(qs)}</div></div>"
            f"<div class=rgt>{fig}</div></div></div>")


def page3():
    pt = point("<b>頂点を通って三角形の面積を2等分する直線</b> → 向かい合う辺の<b>真ん中の点（中点）</b>を通る。"
               f"中点の座標は {T('\\left(\\dfrac{x_1+x_2}{2},\\ \\dfrac{y_1+y_2}{2}\\right)')}<br>"
               "<b>底辺が同じ三角形</b>は、<b>高さ</b>の比が面積の比になる（高さが半分なら面積も半分）。")
    exfig = coord_svg((-1, 7.5), (-1, 7.5), 4.0, [],
                      [("A", (6, 0), 0, 5, "middle"), ("B", (2, 6), 1.6, -.6, "start"), ("M", (3, 0), 0, 5, "middle")],
                      o_pos=(-1.2, 4.6, "end"))
    exfig = exfig.replace("</svg>", "".join(
        f'<line x1="{(p[0] + 1) * 4:.1f}" y1="{(7.5 - p[1]) * 4:.1f}" x2="{(q_[0] + 1) * 4:.1f}" y2="{(7.5 - q_[1]) * 4:.1f}" stroke="#111" stroke-width=".55"/>'
        for p, q_ in (((0, 0), (2, 6)), ((2, 6), (6, 0)))) +
        f'<line x1="{(2 + 1) * 4:.1f}" y1="{(7.5 - 6) * 4:.1f}" x2="{(3 + 1) * 4:.1f}" y2="{(7.5 - 0) * 4:.1f}" stroke="#555" stroke-width=".5" stroke-dasharray="1.2 .9"/></svg>')
    ex = example("右の図で、O は原点、A(6, 0)、B(2, 6) です。点Bを通り、△OABの面積を2等分する直線の式を求めなさい。",
                 f"OAの中点Mは {pt_(3, 0)}。BとMを通る直線を求める。傾き {T('\\dfrac{0-6}{3-2}=-6')}、"
                 f"{T('0=-6\\times3+b')}　{T('b=18')}　答　{T('y=-6x+18')}", exfig)
    fig = coord_svg((-3, 17), (-1.2, 9), 4.0,
                    [(F(1), F(2), "ℓ", RED, (6.2, 1.2, 0, "start")), (F(-1, 2), F(8), "m", BLUE, (14, 1, -1.6, "start"))],
                    [("A", (-2, 0), -1.2, 5, "end"), ("B", (16, 0), 0, 5, "middle"), ("P", (4, 6), 0, -2, "middle")],
                    o_pos=(-1.2, 4.6, "end"))
    story = (f"下の図で、直線 {T('\\ell')}：{T('y=x+2')} と直線 {T('m')}：{T('y=-\\dfrac12x+8')} の交点をPとします。"
             f"また、{T('\\ell')}、{T('m')} と {X} 軸との交点をそれぞれA、Bとします。座標の1目もりを1cmとします。")
    qs = [
        q(1, "点Pの座標を求めなさい。", f"P{b(28, pt_(4, 6))}",
          f"{T('x+2=-\\dfrac12x+8')}　両辺を2倍 {T('2x+4=-x+16')}　{T('x=4')}　{T('y=6')}"),
        q(2, "△PABの面積を求めなさい。", f"{b(18, '54')}cm²",
          f"A{pt_(-2, 0)}、B{pt_(16, 0)}。AB＝{T('16-(-2)=18')}、高さ6。{T('\\dfrac12\\times18\\times6=54')}"),
        q(3, "点Pを通り、△PABの面積を2等分する直線の式を求めなさい。", b(40, T("y=-2x+14")),
          f"ABの中点 {T('\\left(\\dfrac{-2+16}{2},\\ 0\\right)=(7,\\ 0)')}。傾き {T('\\dfrac{0-6}{7-4}=-2')}、{T('0=-14+b')}　{T('b=14')}"),
        q(4, f"直線 {T('m')} 上の点Pと点Bの間に点Qをとります。△QABの面積が△PABの面積の半分になるとき、点Qの座標を求めなさい。",
          f"Q{b(28, pt_(10, 3))}",
          f"底辺ABが同じなので、高さ（Qの {Y} 座標）がPの半分の3になればよい。{T('3=-\\dfrac12x+8')}　{T('x=10')}", 1.1),
    ]
    return (f"<div class=page>{head(3, '面積を2等分する直線・面積の条件')}{pt}{ex}"
            f"{big('練習', '次の問いに答えなさい。')}<div class=story>{story}</div>"
            f"<div class=cfig>{fig}</div><div class=qs>{''.join(qs)}</div></div>")


def page4():
    pt = point("実力テストのグラフと図形の問題は、<b>(1)で求めた座標や式を、あとの問題で使う</b>ことが多い。"
               "わかった座標はどんどん図に書きこむ。<br>四角形の面積は「大きい三角形 − 小さい三角形」や「2つの三角形に分ける」。")
    fig = coord_svg((-5, 9.5), (-1.2, 9.5), 4.6,
                    [(F(-1), F(8), "ℓ", RED, (7.2, 1.2, 0, "start")), (F(1, 2), F(2), "m", BLUE, (8.6, -1, -1.8, "end"))],
                    [("A", (8, 0), 0, 5, "middle"), ("B", (0, 8), 1.6, -.4, "start"), ("C", (4, 4), 0, -2.2, "middle"),
                     ("D", (0, 2), -1.4, 1.6, "end")], o_pos=(-1.2, 4.6, "end"))
    story = (f"右の図のように、直線 {T('\\ell')}：{T('y=-x+8')} と {X} 軸、{Y} 軸との交点をそれぞれA、Bとします。"
             f"また、直線 {T('m')} は点D{pt_(0, 2)} を通り、傾きが {T('\\dfrac12')} の直線で、{T('\\ell')} と {T('m')} の交点をCとします。"
             f"Oは原点で、座標の1目もりを1cmとします。")
    qs = [
        q(1, f"直線 {T('m')} の式を求めなさい。", b(40, T("y=\\dfrac12x+2")), f"傾き {T('\\dfrac12')}、切片はDの {Y} 座標2"),
        q(2, "点Cの座標を求めなさい。", f"C{b(28, pt_(4, 4))}",
          f"{T('-x+8=\\dfrac12x+2')}　2倍して {T('-2x+16=x+4')}　{T('x=4')}　{T('y=4')}"),
        q(3, "△BDCの面積を求めなさい。", f"{b(18, '12')}cm²",
          f"B{pt_(0, 8)}、D{pt_(0, 2)}。BD＝6、高さはCの {X} 座標4。{T('\\dfrac12\\times6\\times4=12')}"),
        q(4, "四角形ODCAの面積を求めなさい。", f"{b(18, '20')}cm²",
          f"△OAB＝{T('\\dfrac12\\times8\\times8=32')}。四角形ODCA＝△OAB－△BDC＝{T('32-12=20')}"),
        q(5, f"点Cを通り、四角形ODCAの面積を2等分する直線が {X} 軸と交わる点をEとします。点Eの座標を求めなさい。",
          f"E{b(28, pt_(3, 0))}",
          f"△CEA の面積が {T('20\\div2=10')} になればよい。高さはCの {Y} 座標4だから {T('\\dfrac12\\times\\mathrm{EA}\\times4=10')}　EA＝5<br>"
          f"Eの {X} 座標は {T('8-5=3')}", 1.3),
    ]
    return (f"<div class=page>{head(4, '実力テストの形')}{pt}"
            f"{big('大問', '次の問いに答えなさい。')}"
            f"<div class=row style='flex:none'><div class=lft><div class=story>{story}</div></div><div class=rgt>{fig}</div></div>"
            f"<div class=qs>{''.join(qs)}</div></div>")


CSS = BASE_CSS + """
.ans { align-self: flex-end; white-space: nowrap; }
.row { flex: 1; min-height: 0; display: flex; gap: 4mm; margin-top: 1.2mm; }
.lft { flex: 1; min-width: 0; display: flex; flex-direction: column; }
.rgt { flex: none; }
.story { line-height: 1.7; margin-top: 1mm; }
.cfig { display: flex; justify-content: center; margin: 1mm 0; }
.ex { align-items: center; }
"""


def build(ans):
    global ANS
    ANS = ans
    return page1() + page2() + page3() + page4()


if __name__ == "__main__":
    check()
    print("確認OK：交点・面積・2等分の答え")
    write_pdfs([
        (doc(CSS, build(False)), f"{FILE}.pdf"),
        (doc(CSS, build(True)), f"{FILE}_ans.pdf"),
    ])
