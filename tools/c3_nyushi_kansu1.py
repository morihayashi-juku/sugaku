"""中3 入試対策 関数①（宮崎県 一般入試の大問3・4 型・4ページ）＋こたえ（赤で書き込み）

  cd tools && python3 c3_nyushi_kansu1.py

- 12/14 先生の依頼「写真のような関数の問題のプリント」（宮崎県 2021・2022 年などの関数の大問の写真6枚）。
  中3前半の月 12/14（小問集合③ は A さん用、ほかの子はこのプリント）。写真と同じ形で数を変えた類題。
  その1＝y＝ax² と直線・長方形が正方形になるとき（t を使う）
  その2＝2つの放物線・グラフの特徴（○か直す）・面積の比から a
  その3＝反比例・線分上の格子点の個数・面積を2等分する直線
  その4＝y＝−½x²・変域・四角形の面積・原点を通り面積を2等分する直線
- 答えは Fraction・SymPy で計算して確かめる（check）。図は座標から描く（縦横の縮尺はそろえない）。
- 出力：pdf/c3_nyushi_kansu1.pdf と c3_nyushi_kansu1_ans.pdf
"""
from fractions import Fraction as F
from math import gcd

import sympy as sp

from texlib import doc, tex as T, write_pdfs

FILE = "c3_nyushi_kansu1"


def A(s):
    return f"<span class=a>{s}</span>"


def pt(c, name=""):
    """A（−2, −2）のような座標（行の途中で折り返さない）"""
    return f"<span style='white-space:nowrap'>{name}（{T(c)}）</span>"


# ---------------- 図 ----------------
class Fig:
    """座標 → mm。sx, sy は 1 目もりの mm（縦横ちがってよい）"""

    def __init__(self, x0, x1, y0, y1, sx, sy):
        self.x0, self.x1, self.y0, self.y1, self.sx, self.sy = x0, x1, y0, y1, sx, sy
        self.W, self.H = (x1 - x0) * sx, (y1 - y0) * sy
        self.o = []

    def P(self, x, y):
        return (float(x) - self.x0) * self.sx, (self.y1 - float(y)) * self.sy

    def axes(self, olab=(-3.2, 3.6)):
        X0, Y = self.P(self.x0, 0)
        X1, _ = self.P(self.x1, 0)
        X, Y0 = self.P(0, self.y1)
        _, Y1 = self.P(0, self.y0)
        for a, b, c, d in ((X0, Y, X1, Y), (X, Y1, X, Y0)):
            self.o.append(f'<line x1="{a:.2f}" y1="{b:.2f}" x2="{c:.2f}" y2="{d:.2f}" stroke="#111" stroke-width=".3"/>')
        self.text(X1 - 1.5, Y + 3.6, "x", it=True)
        self.text(X + 1.4, Y0 + 2.6, "y", it=True)
        ox, oy = self.P(0, 0)
        self.text(ox + olab[0], oy + olab[1], "O")

    def text(self, x, y, s, it=False, size=3.3, anchor="middle"):
        f = ' font-family="KaTeX_Math" font-style="italic"' if it else ' font-family="Noto Sans CJK JP"'
        self.o.append(f'<text x="{x:.2f}" y="{y:.2f}" font-size="{size}"{f} text-anchor="{anchor}">{s}</text>')

    def curve(self, fn, a, b, n=120, w=.45):
        pts = []
        for i in range(n + 1):
            x = a + (b - a) * i / n
            y = fn(x)
            if self.y0 - 1e-9 <= y <= self.y1 + 1e-9:
                pts.append(self.P(x, y))
        self.o.append('<polyline points="' + " ".join(f"{p:.2f},{q:.2f}" for p, q in pts)
                      + f'" fill="none" stroke="#111" stroke-width="{w}"/>')

    def seg(self, p, q, w=.4, dash=False):
        (a, b), (c, d) = self.P(*p), self.P(*q)
        da = ' stroke-dasharray="1.2,1"' if dash else ""
        self.o.append(f'<line x1="{a:.2f}" y1="{b:.2f}" x2="{c:.2f}" y2="{d:.2f}" stroke="#111" stroke-width="{w}"{da}/>')

    def line(self, m, k, xa, xb):
        """y=mx+k を x の範囲 xa..xb（枠の中だけ）"""
        ys = lambda x: m * x + k
        xs = [xa, xb]
        for yb in (self.y0, self.y1):
            if m:
                xx = (yb - k) / m
                if xa < xx < xb:
                    xs.append(xx)
        pts = sorted(x for x in xs if self.y0 - 1e-9 <= ys(x) <= self.y1 + 1e-9)
        self.seg((pts[0], ys(pts[0])), (pts[-1], ys(pts[-1])))

    def dot(self, x, y, lab="", dx=0, dy=-2.2, it=False):
        X, Y = self.P(x, y)
        self.o.append(f'<circle cx="{X:.2f}" cy="{Y:.2f}" r=".6" fill="#111"/>')
        if lab:
            self.text(X + dx, Y + dy, lab, it=it)

    def svg(self):
        return (f'<svg class=fig width="{self.W:.1f}mm" height="{self.H:.1f}mm" viewBox="0 0 {self.W:.2f} {self.H:.2f}">'
                + "".join(self.o) + "</svg>")


# ---------------- その1：y＝⅛x² と直線・正方形 ----------------
a1 = F(1, 8)
A1, B1 = (-12, a1 * 144), (8, a1 * 64)               # (−12, 18), (8, 8)
m1 = (B1[1] - A1[1]) / (B1[0] - A1[0])               # −1/2
k1 = A1[1] - m1 * A1[0]                              # 12
T1 = 4


def fig1(rect):
    f = Fig(-14, 11, -1.5, 21, 2.45, 2.45)
    f.axes()
    f.curve(lambda x: x * x / 8, -13.2, 10.6)
    f.line(float(m1), float(k1), -14, 11)
    f.dot(*A1, "A", dx=-2.2, dy=-1)
    f.dot(*B1, "B", dx=1.8, dy=-1.6)
    X, Y = f.P(-13.6, 20)
    f.text(X, Y, "ℓ", it=True)
    X, Y = f.P(10.6, 14.6)
    f.text(X, Y + 2, "①", size=3)
    if rect:
        C, D, E, Fp = (T1, m1 * T1 + k1), (T1, a1 * T1 ** 2), (-T1, a1 * T1 ** 2), (-T1, m1 * T1 + k1)
        for p, q in ((C, D), (D, E), (E, Fp), (Fp, C)):
            f.seg(p, q, w=.55)
        f.dot(*C, "C", dx=2, dy=-1.6)
        f.dot(*D, "D", dx=2, dy=2.6)
        f.dot(*E, "E", dx=-2, dy=2.6)
        f.dot(*Fp, "F", dx=-2, dy=-1.6)
    return f.svg()


def page1(ans):
    lead = (f"図のように，関数 {T(r'y=\dfrac{1}{8}x^2')} …① のグラフと直線 {T(r'\ell')} が2点 A，B で交わり，"
            f"点 A，B の {T('x')} 座標は，それぞれ {T('-12')}，{T('8')} である。")
    q3 = (f"直線 {T(r'\ell')} 上に点 C をとり，C を通り {T('y')} 軸に平行な直線と①のグラフの交点を D，"
          f"D を通り {T('x')} 軸に平行な直線と①のグラフの交点を E とし，長方形 CDEF をつくる。"
          f"点 C の {T('x')} 座標を {T('t')}{pt('0<t<8')}とする。")
    qs = [
        ("1", "点 A の " + T("y") + " 座標を求めなさい。",
         [T(r"y=\dfrac{1}{8}\times(-12)^2=\dfrac{144}{8}")], T("18"), 1),
        ("2", "直線 " + T(r"\ell") + " の式を求めなさい。",
         ["B（8，8）　" + T(r"a=\dfrac{8-18}{8-(-12)}=-\dfrac{1}{2}"),
          T(r"y=-\dfrac{1}{2}x+b") + " に (8, 8) を代入　" + T("8=-4+b") + "　" + T("b=12")], T(r"y=-\dfrac{1}{2}x+12"), 1.3),
        ("3(1)", "線分 CD の長さを，" + T("t") + " を用いて表しなさい。",
         ["C の " + T("y") + " 座標 " + T(r"-\dfrac{1}{2}t+12") + "，D の " + T("y") + " 座標 " + T(r"\dfrac{1}{8}t^2"),
          T(r"\mathrm{CD}=\left(-\dfrac{1}{2}t+12\right)-\dfrac{1}{8}t^2")], T(r"-\dfrac{1}{8}t^2-\dfrac{1}{2}t+12"), 1.3),
        ("3(2)", "長方形 CDEF が正方形となるとき，点 C の座標を求めなさい。",
         ["E は D と y 軸について対称 → " + T(r"\mathrm{DE}=2t"),
          T(r"-\dfrac{1}{8}t^2-\dfrac{1}{2}t+12=2t") + "　両辺に " + T("-8") + " をかけて " + T("t^2+20t-96=0"),
          T("(t+24)(t-4)=0") + "　" + T("0<t<8") + " より " + T("t=4") + "　C の " + T("y") + " 座標は " + T("-2+12=10")],
         T(r"(4,\ 10)"), 1.7),
    ]
    return page(1, "放物線と直線・正方形になるとき", lead, fig1(True), qs, ans, q3_lead=q3)


# ---------------- その2：2つの放物線・面積の比 ----------------
a2 = F(1, 2)
A2, B2 = (-2, a2 * 4), (4, a2 * 16)                  # (−2, 2), (4, 8)
m2 = (B2[1] - A2[1]) / (B2[0] - A2[0])               # 1
k2 = A2[1] - m2 * A2[0]                              # 4
C2x = A2[0] + F(2, 3) * (B2[0] - A2[0])              # 2（AC：CB＝2：1）
C2 = (C2x, m2 * C2x + k2)                            # (2, 6)
a_ans2 = C2[1] / C2x ** 2                            # 3/2


def fig2():
    f = Fig(-5, 6.5, -1, 12, 4.6, 3.6)
    f.axes()
    f.curve(lambda x: 1.5 * x * x, -2.8, 2.8)
    f.curve(lambda x: .5 * x * x, -4.8, 4.8)
    f.line(1, 4, -5, 6.5)
    f.dot(*A2, "A", dx=-2.4, dy=-.6)
    f.dot(*B2, "B", dx=2.2, dy=1.2)
    f.dot(*C2, "C", dx=-2.6, dy=-.4)
    X, Y = f.P(2.8, 11.76)
    f.text(X - 1, Y + 3, "①", size=3)
    X, Y = f.P(4.8, 11.52)
    f.text(X + 1.6, Y + 3, "②", size=3)
    X, Y = f.P(6.3, 10.3)
    f.text(X, Y + 3.4, "ℓ", it=True)
    return f.svg()


def page2(ans):
    lead = (f"図のように，2つの関数 {T('y=ax^2')}{pt('a>0')}…①，{T(r'y=\dfrac{1}{2}x^2')} …② のグラフがある。"
            f"2点 A，B は②のグラフ上の点で，その {T('x')} 座標は，それぞれ {T('-2')}，{T('4')} である。"
            f"2点 A，B を通る直線を {T(r'\ell')} とし，{T(r'\ell')} と①のグラフの交点で，点 B に近いほうを C とする"
            f"（C の {T('x')} 座標は 4 より小さい）。")
    feat = ("次の (ア)〜(ウ) は関数①の特徴について述べたものである。下線部が正しければ ○ を書き，"
            "まちがっていれば下線部を正しくなおしなさい。<br>"
            "(ア) グラフは <u>原点を通り，" + T("y") + " 軸について対称</u> な曲線である。<br>"
            "(イ) " + T("x>0") + " のとき，" + T("x") + " の値が増加すると " + T("y") + " の値は <u>減少する</u>。<br>"
            "(ウ) 比例定数 " + T("a") + " の値が小さいほど，グラフの開き方は <u>小さくなる</u>。")
    qs = [
        ("1", feat, ["(ア) 放物線は原点を通り，y 軸について対称", "(イ) a＞0 → 右側は上がっていく", "(ウ) a が小さいほど開き方は大きい"],
         "(ア) ○　(イ) 増加する　(ウ) 大きくなる", 1.9),
        ("2(1)", "直線 " + T(r"\ell") + " の式を求めなさい。",
         ["A（" + T("-2,\\ 2") + "），B（" + T("4,\\ 8") + "）　" + T(r"a=\dfrac{8-2}{4-(-2)}=1"),
          T("y=x+b") + " に (4, 8) を代入　" + T("b=4")], T("y=x+4"), 1.2),
        ("2(2)", "△AOC と △COB の面積の比が 2：1 であるとき，" + T("a") + " の値を求めなさい。",
         ["2つの三角形は高さが同じ（O から直線 ℓ まで）→ 面積の比＝底辺の比 AC：CB＝2：1",
          "C の " + T("x") + " 座標は " + T(r"-2+6\times\dfrac{2}{3}=2") + "　C は ℓ 上 → " + T("y=2+4=6"),
          "C（2，6）を①に代入　" + T(r"6=a\times2^2") + "　" + T(r"a=\dfrac{6}{4}")], T(r"a=\dfrac{3}{2}"), 1.7),
    ]
    return page(2, "2つの放物線・面積の比", lead, fig2(), qs, ans)


# ---------------- その3：反比例 ----------------
a3 = -12
A3, B3, C3 = (-4, 3), (2, -6), (2, 9)
D3 = (2, 0)
area3 = F((C3[1] - B3[1]) * (B3[0] - A3[0]), 2)       # 45
r3 = (area3 / 2) / F(C3[1] * (C3[0] - A3[0]), 2)       # CP/CA
P3 = (C3[0] + r3 * (A3[0] - C3[0]), C3[1] + r3 * (A3[1] - C3[1]))   # (−3, 4)
m3 = (P3[1] - D3[1]) / (P3[0] - D3[0])
k3 = D3[1] - m3 * D3[0]
lat3 = gcd(C3[0] - A3[0], C3[1] - A3[1]) + 1


def fig3():
    f = Fig(-7, 5, -9, 11, 4.2, 2.7)
    f.axes(olab=(-3, 3.8))
    f.curve(lambda x: -12 / x, -7, -1.25)
    f.curve(lambda x: -12 / x, 1.25, 5)
    f.seg(A3, C3)
    f.seg(A3, B3)
    f.seg((2, -9), (2, 11), w=.3)
    f.dot(*A3, "A", dx=-2.4, dy=-1)
    f.dot(*B3, "B", dx=2.4, dy=1.4)
    f.dot(*C3, "C", dx=2.4, dy=0)
    f.dot(*D3, "D", dx=2.4, dy=-1.2)
    X, Y = f.P(-7, 12 / 7)
    f.text(X + 2.5, Y + 4, "①", size=3)
    return f.svg()


def page3(ans):
    lead1 = "次のうち，" + T("y") + " が " + T("x") + " に反比例するものを1つ選び，記号で答えなさい。また，" + T("y") + " を " + T("x") + " の式で表しなさい。<br>" \
        "ア　1辺が " + T("x") + " cm の正方形のまわりの長さ " + T("y") + " cm<br>" \
        "イ　面積が 18 cm² の長方形の，縦の長さ " + T("x") + " cm と横の長さ " + T("y") + " cm<br>" \
        "ウ　300 ページの本を " + T("x") + " ページ読んだときの，残りのページ数 " + T("y") + "<br>" \
        "エ　1個 " + T("x") + " 円のパンを 5 個買ったときの代金 " + T("y") + " 円"
    lead = (f"図のように，関数 {T(r'y=\dfrac{a}{x}')} …① のグラフ上に2点 A，B があり，点 A の座標は{pt('-4,\\ 3')}，"
            f"点 B の {T('x')} 座標は 2 である。また，点 {pt('2,\\ 9', 'C')}をとり，直線 BC と {T('x')} 軸との交点を D とする。"
            "線分 AB，AC をひく。")
    qs = [
        ("1", lead1, ["イ：縦×横＝18 → " + T(r"y=\dfrac{18}{x}") + "（ア " + T("y=4x") + "　ウ " + T("y=-x+300") + "　エ " + T("y=5x") + "）"],
         "イ，" + T(r"y=\dfrac{18}{x}"), 1.7),
        ("2(1)", T("a") + " の値を求めなさい。", ["A（" + T("-4,\\ 3") + "）を代入　" + T(r"3=\dfrac{a}{-4}")], T("a=-12"), 1),
        ("2(2)", "△ABC の辺 AC 上にある点のうち，" + T("x") + " 座標，" + T("y") + " 座標がともに整数である点は，"
                 "頂点 A，C もふくめて，全部で何個あるか求めなさい。",
         ["直線 AC の傾き " + T(r"\dfrac{9-3}{2-(-4)}=1") + " → " + T("x") + " が 1 ふえると " + T("y") + " も 1 ふえる",
          T("x=-4,-3,\\cdots,2") + " のどれでも " + T("y") + " は整数"], f"{lat3} 個", 1.3),
        ("2(3)", "点 D を通り，△ABC の面積を2等分する直線の式を求めなさい。",
         ["B（2，" + T("-6") + "）　△ABC＝" + T(r"\dfrac{1}{2}\times15\times6=45") + "　半分は " + T(r"\dfrac{45}{2}"),
          "△ADC＝" + T(r"\dfrac{1}{2}\times9\times6=27") + " → 直線は辺 AC 上の点 P を通る",
          "△DPC＝" + T(r"\dfrac{45}{2}") + " → CP：CA＝" + T(r"\dfrac{45}{2}:27=5:6") + " → P（" + T("-3,\\ 4") + "）",
          "D（2，0），P（" + T("-3,\\ 4") + "）を通る　" + T(r"a=\dfrac{4-0}{-3-2}=-\dfrac{4}{5}") + "　" + T(r"0=-\dfrac{8}{5}+b")],
         T(r"y=-\dfrac{4}{5}x+\dfrac{8}{5}"), 2.2),
    ]
    return page(3, "反比例・格子点・面積を2等分", lead, fig3(), qs, ans, first_free=True)


# ---------------- その4：y＝−½x²・四角形の面積 ----------------
A4, B4, C4 = (-2, -2), (4, -8), (2, -2)
m4 = F(B4[1] - A4[1], B4[0] - A4[0])                   # −1
k4 = A4[1] - m4 * A4[0]                                # −4
S_OAB = F(abs(A4[0] * B4[1] - B4[0] * A4[1]), 2)       # 12
S_OBC = F(abs(B4[0] * C4[1] - C4[0] * B4[1]), 2)       # 4
S4 = S_OAB + S_OBC
r4 = (S4 / 2) / S_OAB
P4 = (A4[0] + r4 * (B4[0] - A4[0]), A4[1] + r4 * (B4[1] - A4[1]))   # (2, −6)


def fig4():
    f = Fig(-4, 6.5, -10.5, 2, 4.8, 3.4)
    f.axes(olab=(-2.6, -1.6))
    f.curve(lambda x: -.5 * x * x, -4.5, 4.6)
    f.line(-1, -4, -4, 6.5)
    f.dot(*A4, "A", dx=-2.6, dy=-.4)
    f.dot(*B4, "B", dx=2.6, dy=0)
    f.dot(*C4, "C", dx=2.6, dy=-1)
    X, Y = f.P(4.55, -10.35)
    f.text(X + 3, Y, "①", size=3)
    X, Y = f.P(-3.5, -0.5)
    f.text(X, Y, "ℓ", it=True)
    return f.svg()


def page4(ans):
    lead = (f"図のように，関数 {T(r'y=-\dfrac{1}{2}x^2')} …① のグラフと直線 {T(r'\ell')} が2点 {pt('-2,\\ -2', 'A')}，"
            f"{pt('4,\\ -8', 'B')}で交わっている。点 C は①のグラフ上の点で，{T('x')} 座標が 2 である。")
    qs = [
        ("1", "点 C の座標を求めなさい。", [T(r"y=-\dfrac{1}{2}\times2^2=-2")], T(r"(2,\ -2)"), .9),
        ("2", "関数 " + T(r"y=-\dfrac{1}{2}x^2") + " で，" + T("x") + " の変域が " + T(r"-2\leqq x\leqq4") + " のとき，"
              + T("y") + " の変域を求めなさい。",
         [T("x=0") + " をふくむ → 最大は " + T("y=0"), T("x=4") + " のとき最小 " + T("y=-8")], T(r"-8\leqq y\leqq0"), 1.1),
        ("3", "直線 " + T(r"\ell") + " の式を求めなさい。",
         [T(r"a=\dfrac{-8-(-2)}{4-(-2)}=-1") + "　" + T("y=-x+b") + " に (" + T("-2,\\ -2") + ") を代入　" + T("b=-4")],
         T("y=-x-4"), .9),
        ("4", "四角形 OABC の面積を求めなさい。",
         ["対角線 OB で2つに分ける",
          "△OAB：ℓ と " + T("y") + " 軸の交点（0，" + T("-4") + "）→ " + T(r"\dfrac{1}{2}\times4\times(2+4)=12"),
          "△OBC：直線 OB は " + T("y=-2x") + "，C の真下の OB 上の点（2，" + T("-4") + "）→ " + T(r"\dfrac{1}{2}\times2\times4=4")],
         "16", 1.5),
        ("5", "原点 O を通り，四角形 OABC の面積を2等分する直線の式を求めなさい。",
         ["面積の半分は 8　△OAB＝12 ＞ 8 → 直線は辺 AB 上の点 P を通る",
          "△OAP＝8 → AP：AB＝8：12＝2：3 → P の " + T("x") + " 座標 " + T(r"-2+6\times\dfrac{2}{3}=2") + "，P（2，" + T("-6") + "）",
          "O と P（2，" + T("-6") + "）を通る　" + T("y=-3x")], T("y=-3x"), 1.6),
    ]
    return page(4, "放物線と四角形の面積・2等分", lead, fig4(), qs, ans)


# ---------------- 紙面 ----------------
CSS = """
@page { size: A4; margin: 0; }
* { box-sizing: border-box; margin: 0; padding: 0; }
body { font-family: 'Noto Sans CJK JP', sans-serif; color: #111; font-size: 10.3pt; }
.page { width: 210mm; height: 297mm; padding: 10mm 13mm 9mm; page-break-after: always; display: flex; flex-direction: column; overflow: hidden; }
.page:last-child { page-break-after: auto; }
.katex { font-size: 1.08em; }
.a, .a .katex { color: #c8102e; }
.hide .a { visibility: hidden; }
.head { display: flex; align-items: baseline; white-space: nowrap; border-bottom: 1.2pt solid #111; padding-bottom: 1.5mm; flex: none; }
.head b { font-size: 14pt; }
.head .sub { margin-left: 2.5mm; font-size: 9.5pt; }
.head .kai { color: #c8102e; font-weight: 700; margin-left: 2mm; }
.head .nm { margin-left: auto; font-size: 9.5pt; }
.head .u { display: inline-block; border-bottom: .7pt solid #111; width: 30mm; }
.top { display: flex; gap: 4mm; margin-top: 3mm; flex: none; align-items: flex-start; }
.top .ld { flex: 1; line-height: 1.85; }
.top .fg { flex: none; }
.q3 { margin-top: 1.5mm; line-height: 1.85; }
.qs { flex: 1; min-height: 0; display: flex; flex-direction: column; margin-top: 2mm; }
.q { display: flex; flex-direction: column; border-top: .4pt solid #bbb; padding-top: 1.3mm; min-height: 0; }
.q .tx { display: flex; line-height: 1.8; }
.q .no { flex: none; width: 10mm; font-weight: 700; }
.q .wk { flex: 1; padding-left: 10mm; font-size: 9.4pt; line-height: 1.75; }
.q .ln { align-self: flex-end; border-bottom: .9pt solid #111; min-width: 62mm; height: 8mm; display: flex; align-items: flex-end;
         justify-content: center; padding: 0 2mm .6mm; white-space: nowrap; margin-bottom: 1mm; }
"""


def head(no, title, ans):
    kai = "<span class=kai>【解答】</span>" if ans else ""
    return (f"<div class=head><b>中3数学 入試対策 関数① その{no}</b><span class=sub>{title}</span>{kai}"
            f"<span class=nm>名前 <span class=u></span></span></div>")


def page(no, title, lead, fig, qs, ans, q3_lead=None, first_free=False):
    body = ""
    for i, (n, q, steps, a_, h) in enumerate(qs):
        pre = ""
        if q3_lead and n.startswith("3") and n.endswith("(1)"):
            pre = f"<div class=q3><b>3</b>　{q3_lead}</div>"
        stp = "".join(f"<div>{A(s)}</div>" for s in steps)
        body += (f"{pre}<div class=q style='flex:{h} 1 0'><div class=tx><span class=no>{n}</span><div>{q}</div></div>"
                 f"<div class=wk>{stp}</div><div class=ln>{A(a_)}</div></div>")
    if first_free:   # その3：1 は図と関係ない問題なので、図の前に置く
        n, q, steps, a_, h = qs[0]
        first = (f"<div class=q style='flex:none;border-top:none'><div class=tx><span class=no>{n}</span><div>{q}</div></div>"
                 f"<div style='display:flex;align-items:flex-end;gap:4mm'><div class=wk>{''.join(f'<div>{A(s)}</div>' for s in steps)}</div>"
                 f"<div class=ln>{A(a_)}</div></div></div>")
        rest = body.split("</div></div></div>", 1)[1] if False else None
        body2 = ""
        for n, q, steps, a_, h in qs[1:]:
            stp = "".join(f"<div>{A(s)}</div>" for s in steps)
            body2 += (f"<div class=q style='flex:{h} 1 0'><div class=tx><span class=no>{n}</span><div>{q}</div></div>"
                      f"<div class=wk>{stp}</div><div class=ln>{A(a_)}</div></div>")
        return (f"<div class='page{'' if ans else ' hide'}'>{head(no, title, ans)}<div style='margin-top:3mm'>{first}</div>"
                f"<div class=top style='border-top:.4pt solid #bbb;padding-top:2mm'><div class=ld><b>2</b>　{lead}</div>"
                f"<div class=fg>{fig}</div></div><div class=qs>{body2}</div></div>")
    return (f"<div class='page{'' if ans else ' hide'}'>{head(no, title, ans)}"
            f"<div class=top><div class=ld>{lead}</div><div class=fg>{fig}</div></div><div class=qs>{body}</div></div>")


def check():
    t = sp.symbols("t")
    # その1
    assert A1 == (-12, 18) and B1 == (8, 8) and m1 == F(-1, 2) and k1 == 12
    sol = sp.solve(-sp.Rational(1, 8) * t**2 - sp.Rational(1, 2) * t + 12 - 2 * t, t)
    assert [s for s in sol if 0 < s < 8] == [T1] and m1 * T1 + k1 == 10
    assert sp.expand((t + 24) * (t - 4)) == t**2 + 20 * t - 96
    # その2
    assert (m2, k2, C2, a_ans2) == (1, 4, (2, 6), F(3, 2))
    xs = sp.solve(sp.Rational(3, 2) * t**2 - (t + 4), t)
    assert max(xs) == 2                               # B に近いほうの交点が C
    # その3
    assert a3 == A3[0] * A3[1] and B3[1] == F(a3, B3[0])
    assert area3 == 45 and P3 == (-3, 4) and (m3, k3) == (F(-4, 5), F(8, 5)) and lat3 == 7
    assert P3[1] == P3[0] + 7                          # P は AC 上
    # その4
    assert C4[1] == -F(1, 2) * C4[0] ** 2 and B4[1] == -F(1, 2) * 16
    assert (m4, k4, S_OAB, S_OBC, S4, P4) == (-1, -4, 12, 4, 16, (2, -6))
    print("確認OK")


if __name__ == "__main__":
    check()
    pages = lambda ans: page1(ans) + page2(ans) + page3(ans) + page4(ans)
    write_pdfs([(doc(CSS, pages(False)), f"{FILE}.pdf"), (doc(CSS, pages(True)), f"{FILE}_ans.pdf")])
