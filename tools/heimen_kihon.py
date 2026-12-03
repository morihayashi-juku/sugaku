"""中1 平面図形の基本（図形の呼び方・記号）と面積の復習（木 12/3〜）

  python3 heimen_kihon.py        # tools/ で実行

- U・N 用 heimen_kihon_un（4p）：その1・2＝図形の呼び方と記号、その3＝面積の求め方の復習、その4＝比例・反比例の復習（先生の手順で）
- K 用   heimen_kihon_k （4p）：その1〜3 は U・N と同じ、その4＝計算の順序（正の数・×÷の混じった計算）
- 宿題 heimen_hw1（6p）：図形の呼び方と記号の復習（金 12/4〜水 12/9・1日1ページ6問・プリントに直接書く）。N・K 用
- こたえは問題のプリントに赤で書きこんだ形（図にかく問題は図に赤でかく）。面積・比例の値は Fraction で確かめる。
- 出力：pdf/heimen_kihon_{un,k}.pdf・_ans、pdf/heimen_hw1.pdf・_ans
"""
import math
import random
from fractions import Fraction as Fr

import junjo_jojo as jj
from mathlib import ANS_RED, CIRC, CSS, fm, head, tex, write_pdfs
from teiki_lib import fs

FONT = "font-family=\"Noto Sans CJK JP, sans-serif\""


def rm(s):
    return r"\mathrm{" + s + "}"


def T(s):
    return tex(s)


# ------------------------------------------------------------ 図（SVG・1単位＝1mm）
class Fig:
    def __init__(self, w, h):
        self.w, self.h, self.b, self.a = w, h, [], []

    def _o(self, ans):
        return self.a if ans else self.b

    def pt(self, p, lab="", d=(0, -2.2), ans=False):
        self._o(ans).append(f'<circle cx="{p[0]:.2f}" cy="{p[1]:.2f}" r="0.8" fill="currentColor"/>')
        if lab:
            self.text((p[0] + d[0], p[1] + d[1]), lab, ans=ans)

    def text(self, p, s, size=3.8, ans=False, italic=False, anchor="middle"):
        st = ' font-style="italic" font-family="Noto Serif CJK JP, serif"' if italic else f" {FONT}"
        self._o(ans).append(f'<text x="{p[0]:.2f}" y="{p[1] + size * .36:.2f}" font-size="{size}" text-anchor="{anchor}" fill="currentColor"{st}>{s}</text>')

    def seg(self, p, q, w=0.45, dash=False, ans=False):
        da = ' stroke-dasharray="1.2 1"' if dash else ""
        self._o(ans).append(f'<line x1="{p[0]:.2f}" y1="{p[1]:.2f}" x2="{q[0]:.2f}" y2="{q[1]:.2f}" stroke="currentColor" stroke-width="{w}"{da}/>')

    @staticmethod
    def _u(p, q):
        dx, dy = q[0] - p[0], q[1] - p[1]
        n = math.hypot(dx, dy)
        return dx / n, dy / n

    def line(self, p, q, e=9, ans=False):
        u = self._u(p, q)
        self.seg((p[0] - u[0] * e, p[1] - u[1] * e), (q[0] + u[0] * e, q[1] + u[1] * e), ans=ans)

    def ray(self, p, q, e=11, ans=False):
        u = self._u(p, q)
        self.seg(p, (q[0] + u[0] * e, q[1] + u[1] * e), ans=ans)

    def angle(self, v, p, q, r=4.5, ans=False):
        u1, u2 = self._u(v, p), self._u(v, q)
        cr = u1[0] * u2[1] - u1[1] * u2[0]
        s = 1 if cr > 0 else 0
        a = (v[0] + u1[0] * r, v[1] + u1[1] * r)
        b = (v[0] + u2[0] * r, v[1] + u2[1] * r)
        self._o(ans).append(f'<path d="M{a[0]:.2f} {a[1]:.2f} A{r} {r} 0 0 {s} {b[0]:.2f} {b[1]:.2f}" fill="none" stroke="currentColor" stroke-width="0.4"/>')

    def right(self, h, p, q, s=2.2, ans=False):
        u1, u2 = self._u(h, p), self._u(h, q)
        a = (h[0] + u1[0] * s, h[1] + u1[1] * s)
        c = (h[0] + (u1[0] + u2[0]) * s, h[1] + (u1[1] + u2[1]) * s)
        b = (h[0] + u2[0] * s, h[1] + u2[1] * s)
        self._o(ans).append(f'<path d="M{a[0]:.2f} {a[1]:.2f} L{c[0]:.2f} {c[1]:.2f} L{b[0]:.2f} {b[1]:.2f}" fill="none" stroke="currentColor" stroke-width="0.35"/>')

    def circle(self, o, r, ans=False):
        self._o(ans).append(f'<circle cx="{o[0]}" cy="{o[1]}" r="{r}" fill="none" stroke="currentColor" stroke-width="0.45"/>')

    def arc(self, o, r, a1, a2, w=1.3, ans=False):
        """o 中心・半径 r の弧（角度は度・時計回りが正の画面の向き）"""
        p = (o[0] + r * math.cos(math.radians(a1)), o[1] + r * math.sin(math.radians(a1)))
        q = (o[0] + r * math.cos(math.radians(a2)), o[1] + r * math.sin(math.radians(a2)))
        big = 1 if (a2 - a1) % 360 > 180 else 0
        self._o(ans).append(f'<path d="M{p[0]:.2f} {p[1]:.2f} A{r} {r} 0 {big} 1 {q[0]:.2f} {q[1]:.2f}" fill="none" stroke="currentColor" stroke-width="{w}"/>')

    def poly(self, pts, ans=False, fill="none"):
        s = " ".join(f"{x:.2f},{y:.2f}" for x, y in pts)
        self._o(ans).append(f'<polygon points="{s}" fill="{fill}" stroke="currentColor" stroke-width="0.45"/>')

    def svg(self):
        return (f'<svg viewBox="0 0 {self.w} {self.h}" style="width:{self.w}mm;height:{self.h}mm">'
                f'{"".join(self.b)}<g class=hv>{"".join(self.a)}</g></svg>')


def on_circle(o, r, deg):
    return (o[0] + r * math.cos(math.radians(deg)), o[1] + r * math.sin(math.radians(deg)))


def bk(ans, w=24):
    return f"<span class=bk style='min-width:{w}mm'><span class=hv>{ans}</span></span>"


def Q(q, fig=None, al="", note=""):
    return {"q": q, "fig": fig.svg() if fig else "", "al": al, "note": note}


# ------------------------------------------------------------ 呼び方・記号の問題
NAMES = {"seg": "線分", "line": "直線", "ray": "半直線"}


def kinds(order, A="A", B="B"):
    f = Fig(66, 25)
    for i, k in enumerate(order):
        y = 4 + i * 8.5
        f.text((3, y), "（" + "アイウ"[i] + "）", size=3.4, anchor="start")
        a, b = (24, y), (46, y)
        if k == "seg":
            f.seg(a, b)
        elif k == "line":
            f.line(a, b, e=9)
        else:
            f.ray(a, b, e=12)
        f.pt(a, A, d=(0, -2.6))
        f.pt(b, B, d=(0, -2.6))
    al = " ".join(f"（{'アイウ'[i]}）" + bk(NAMES[k] + rm2(A + B), 15) for i, k in enumerate(order))
    return Q(f"図の（ア）〜（ウ）は、それぞれ「直線{A}{B}」「線分{A}{B}」「半直線{A}{B}」のどれですか。", f, al)


def rm2(s):
    return s


def draw(kind, P, Q_, p=(18, 12), q=(42, 12)):
    f = Fig(64, 22)
    f.pt(p, P, d=(0, -2.8))
    f.pt(q, Q_, d=(0, -2.8))
    if kind == "seg":
        f.seg(p, q, w=0.6, ans=True)
    elif kind == "line":
        f.line(p, q, e=12, ans=True)
    else:          # 半直線 PQ：P から Q の向きにのびる
        f.ray(p, q, e=14, ans=True)
    return Q(f"図に<b>{NAMES[kind]}{P}{Q_}</b>をかきなさい。", f, "", "（図に赤でかいてある）")


def length(P, Q_, v):
    return Q(f"線分{P}{Q_}の長さが {v}cm であることを、記号「＝」を使って表しなさい。", None,
             bk(T(rm(P + Q_)) + "＝" + f"{v}cm", 30), "2点間の距離＝線分の長さ")


def angle_q(V, P, Q_, p=(50, 5), v=(14, 20), q=(56, 20)):
    f = Fig(64, 24)
    f.seg(v, p)
    f.seg(v, q)
    f.angle(v, p, q, r=6)
    f.pt(v, V, d=(-2.2, 1.6))
    f.pt(p, P, d=(2.2, -1))
    f.pt(q, Q_, d=(2.4, 1))
    return Q("図の印をつけた角を、記号「∠」と3つの文字を使って表しなさい。", f,
             bk(T(r"\angle " + rm(P + V + Q_)), 26) + f"<span class=sm>（{T(r'\angle ' + rm(Q_ + V + P))} でもよい）</span>".replace("<span class=sm>", "<span class='sm hv'>"))


def tri(X, Y, Z):
    f = Fig(64, 26)
    a, b, c = (32, 4), (12, 22), (54, 22)
    f.poly([a, b, c])
    f.pt(a, X, d=(0, -2.4))
    f.pt(b, Y, d=(-2.4, 1.2))
    f.pt(c, Z, d=(2.4, 1.2))
    return Q("図の三角形を、記号「△」を使って表しなさい。", f, bk(T(r"\triangle " + rm(X + Y + Z)), 26))


def quad_angle(L4, vi):
    """四角形 L4[0..3]（左上から反時計回り）の頂点 vi の角"""
    f = Fig(64, 27)
    P = [(16, 5), (10, 23), (50, 23), (54, 7)]
    f.poly(P)
    ds = [(-2, -2), (-2.4, 1.4), (2.4, 1.4), (2.4, -2)]
    for i in range(4):
        f.pt(P[i], L4[i], d=ds[i])
    v, a, b = P[vi], P[(vi - 1) % 4], P[(vi + 1) % 4]
    f.angle(v, a, b, r=5)
    nm = L4[(vi - 1) % 4] + L4[vi] + L4[(vi + 1) % 4]
    return Q("図の四角形で、印をつけた角を3つの文字を使って表しなさい。", f,
             bk(T(r"\angle " + rm(nm)), 26) + f"<span class='sm hv'>（{T(r'\angle ' + rm(nm[::-1]))} でもよい）</span>")


def count(A, B):
    return Q(f"（1）1点{A}を通る直線は、何本ひけますか。<br>（2）2点{A}, {B}を通る直線は、何本ひけますか。", None,
             f"（1）{bk('いくらでもひける', 28)}　（2）{bk('1本', 14)}")


def perp(l="\\ell", m="m"):
    f = Fig(64, 26)
    o = (30, 14)
    f.line((18, 14), (42, 14), e=8)
    f.line((30, 3), (30, 25), e=0)
    f.right(o, (40, 14), (30, 4))
    f.text((56, 12), l.replace("\\ell", "ℓ"), italic=True)
    f.text((33, 3.5), m, italic=True)
    return Q("図の2直線は垂直です。2直線の関係を、記号を使って表しなさい。", f, bk(T(f"{l}\\perp {m}"), 22))


def par(l="\\ell", m="m"):
    f = Fig(64, 22)
    f.line((12, 6), (52, 6), e=4)
    f.line((12, 17), (52, 17), e=4)
    f.text((60, 4.5), l.replace("\\ell", "ℓ"), italic=True)
    f.text((60, 15.5), m, italic=True)
    return Q("図の2直線は平行です。2直線の関係を、記号を使って表しなさい。", f, bk(T(f"{l}\\,/\\!/\\,{m}"), 22))


def rect(L4, side):
    """長方形 L4（左上 A・左下 B・右下 C・右上 D）。side は 'AD'（上）か 'AB'（左）"""
    f = Fig(64, 24)
    P = [(14, 4), (14, 21), (50, 21), (50, 4)]
    f.poly(P)
    ds = [(-2.2, -1.5), (-2.2, 1.5), (2.2, 1.5), (2.2, -1.5)]
    for i in range(4):
        f.pt(P[i], L4[i], d=ds[i])
    a, b, c, d = L4
    if side == "top":
        s = a + d
        pa = f"{T(rm(a + d) + r'\,/\!/\,' + rm(b + c))}"
        pe = f"{T(rm(a + d) + r'\perp ' + rm(a + b))}、{T(rm(a + d) + r'\perp ' + rm(d + c))}"
    else:
        s = a + b
        pa = f"{T(rm(a + b) + r'\,/\!/\,' + rm(d + c))}"
        pe = f"{T(rm(a + b) + r'\perp ' + rm(a + d))}、{T(rm(a + b) + r'\perp ' + rm(b + c))}"
    return Q(f"長方形{a}{b}{c}{d}で、（1）辺{s}と平行な辺 （2）辺{s}と垂直な辺 を、記号を使って表しなさい。", f,
             f"（1）{bk(pa, 22)}<br>（2）{bk(pe, 40)}")


def mid(A, B, M, L):
    f = Fig(64, 14)
    a, b, m = (10, 8), (54, 8), (32, 8)
    f.seg(a, b)
    f.pt(a, A, d=(0, -2.6))
    f.pt(b, B, d=(0, -2.6))
    f.pt(m, M, d=(0, -2.6))
    f.text((32, 12.5), f"{L}cm", size=3.2)
    return Q(f"線分{A}{B}の長さは {L}cm で、点{M}は{A}{B}の中点です。（1）{A}{M}の長さ （2）{A}{M}を{A}{B}を使って表しなさい。", f,
             f"（1）{bk(f'{Fr(L, 2)}cm'.replace('/', '÷'), 16)}　（2）{bk(T(rm(A + M) + r'=\dfrac{1}{2}' + rm(A + B)), 26)}")


def pt_line(A, H, P, Q_, ah, ap, aq):
    f = Fig(64, 27)
    a, h, p, q = (30, 4), (30, 21), (50, 21), (12, 21)
    f.line((8, 21), (56, 21), e=3)
    f.seg(a, h)
    f.seg(a, p)
    f.seg(a, q)
    f.right(h, p, a)
    for pp, lab, d in ((a, A, (0, -2.4)), (h, H, (0, 3)), (p, P, (0, 3)), (q, Q_, (0, 3))):
        f.pt(pp, lab, d=d)
    f.text((31.2, 15), f"{ah}cm", size=3, anchor="start")
    f.text((42, 11), f"{ap}cm", size=3, anchor="start")
    f.text((19, 11), f"{aq}cm", size=3, anchor="end")
    f.text((60, 19), "ℓ", italic=True)
    return Q(f"点{A}と直線ℓとの距離を表す線分はどれですか。また、その距離は何cmですか。", f,
             f"線分 {bk(rm2(A + H), 12)}　距離 {bk(f'{ah}cm', 14)}")


def par_dist(d, s1, s2):
    f = Fig(64, 24)
    f.line((10, 4), (54, 4), e=3)
    f.line((10, 20), (54, 20), e=3)
    f.seg((22, 4), (22, 20))
    f.right((22, 20), (30, 20), (22, 4))
    f.seg((34, 4), (44, 20))
    f.seg((12, 4), (6, 20))
    f.text((24.5, 12), f"{d}cm", size=3, anchor="start")
    f.text((42, 11), f"{s1}cm", size=3, anchor="start")
    f.text((10.5, 14.5), f"{s2}cm", size=3, anchor="start")
    f.text((60, 2.5), "ℓ", italic=True)
    f.text((60, 18.5), "m", italic=True)
    return Q("図で、ℓ // m です。2直線ℓとmの距離は何cmですか。", f, bk(f"{d}cm", 16))


def circle_parts(O="O", A="A", B="B", diam=False):
    f = Fig(64, 31)
    o, r = (30, 17.5), 12
    f.circle(o, r)
    a, b = on_circle(o, r, 200), on_circle(o, r, 330)
    f.pt(o, O, d=(0, 3))
    f.pt(a, A, d=(-2.4, 0))
    f.pt(b, B, d=(2.6, 0))
    f.arc(o, r, 200, 330, w=1.4)                 # 上の弧（太線）
    f.seg(a, b, w=0.5)
    f.text((30, 2.6), "（ア）", size=3)
    f.text((21, 15.8), "（イ）", size=3)
    if diam:
        c, d = on_circle(o, r, 160), on_circle(o, r, 340)
        f.seg(c, d, w=0.45, dash=True)
        f.text((44, 26.5), "（ウ）", size=3, anchor="start")
        names = ("弧" + A + B, "弦" + A + B, "直径")
    else:
        f.seg(o, on_circle(o, r, 60))
        f.text((40.5, 22.5), "（ウ）", size=3, anchor="start")
        names = ("弧" + A + B, "弦" + A + B, "半径")
    return Q("図の（ア）太い曲線部分、（イ）線分、（ウ）の部分を、それぞれ何といいますか。", f,
             "（ア）" + bk(names[0] + "（" + T(r"\overset{\frown}{" + rm(A + B) + "}") + "）", 22) + "（イ）" + bk(names[1], 12) + "（ウ）" + bk(names[2], 11))


def tangent(O="O", P="P"):
    f = Fig(64, 24)
    o, r = (24, 12), 9
    f.circle(o, r)
    p = (o[0] + r, o[1])
    f.line((p[0], 3), (p[0], 21), e=1)
    f.seg(o, p)
    f.right(p, o, (p[0], 3))
    f.pt(o, O, d=(-2.4, 0))
    f.pt(p, P, d=(2.6, 2))
    f.text((p[0] + 3, 3), "ℓ", italic=True)
    return Q(f"直線ℓは円{O}と点{P}だけで交わっています。（1）ℓを円{O}の何という？（2）点{P}を何という？（3）{O}{P}とℓの関係を記号で表しなさい。", f,
             f"（1）{bk('接線', 11)}（2）{bk('接点', 11)}（3）{bk(T(rm(O + P) + r'\perp \ell'), 16)}")


# ------------------------------------------------------------ 面積
def dim(f, p, q, s, d=(0, 3.2)):
    f.text(((p[0] + q[0]) / 2 + d[0], (p[1] + q[1]) / 2 + d[1]), s, size=3.2)


def area(kind, *v):
    f = Fig(64, 27)
    if kind == "tri":           # 底辺 b・高さ h
        b, h = v
        A, B, C = (24, 4), (8, 22), (52, 22)
        f.poly([A, B, C])
        f.seg(A, (24, 22), dash=True)
        f.right((24, 22), (30, 22), A)
        dim(f, B, C, f"{b}cm")
        f.text((25.5, 13), f"{h}cm", size=3.2, anchor="start")
        s, ans, q = f"{b}*{h}/2", Fr(b * h, 2), "三角形"
    elif kind == "obtuse":      # 高さが外にある三角形
        b, h = v
        A, B, C = (8, 4), (22, 22), (52, 22)
        f.poly([A, B, C])
        f.seg((8, 22), B, dash=True)
        f.seg(A, (8, 22), dash=True)
        f.right((8, 22), B, A)
        dim(f, B, C, f"{b}cm")
        f.text((6.5, 13), f"{h}cm", size=3.2, anchor="end")
        s, ans, q = f"{b}*{h}/2", Fr(b * h, 2), "三角形"
    elif kind == "right":       # 直角三角形 a, b（直角をはさむ辺）、c（斜辺）
        a, b, c = v
        A, B, C = (12, 4), (12, 22), (48, 22)
        f.poly([A, B, C])
        f.right(B, C, A)
        f.text((10, 13), f"{a}cm", size=3.2, anchor="end")
        dim(f, B, C, f"{b}cm")
        f.text((33, 11), f"{c}cm", size=3.2, anchor="start")
        s, ans, q = f"{b}*{a}/2", Fr(a * b, 2), "直角三角形"
    elif kind == "para":
        b, h = v
        P = [(18, 4), (8, 22), (44, 22), (54, 4)]
        f.poly(P)
        f.seg((18, 4), (18, 22), dash=True)
        f.right((18, 22), (24, 22), (18, 4))
        dim(f, P[1], P[2], f"{b}cm")
        f.text((19.5, 13), f"{h}cm", size=3.2, anchor="start")
        s, ans, q = f"{b}*{h}", Fr(b * h), "平行四辺形"
    elif kind == "trap":
        u, d, h = v
        P = [(20, 4), (8, 22), (52, 22), (40, 4)]
        f.poly(P)
        f.seg((40, 4), (40, 22), dash=True)
        f.right((40, 22), (34, 22), (40, 4))
        dim(f, P[0], P[3], f"{u}cm", d=(0, -2.2))
        dim(f, P[1], P[2], f"{d}cm")
        f.text((41.5, 13), f"{h}cm", size=3.2, anchor="start")
        s, ans, q = f"({u}+{d})*{h}/2", Fr((u + d) * h, 2), "台形"
    elif kind == "rhombus":
        p, q2 = v
        P = [(30, 2), (14, 13), (30, 24), (46, 13)]
        f.poly(P)
        f.seg(P[0], P[2], dash=True)
        f.seg(P[1], P[3], dash=True)
        f.text((31.5, 7), f"{p}cm", size=3, anchor="start")
        f.text((20, 11.5), f"{q2}cm", size=3)
        s, ans, q = f"{p}*{q2}/2", Fr(p * q2, 2), "ひし形（対角線が上下・左右）"
    elif kind == "circle":
        r, = v
        f.h = 21
        o = (28, 10.5)
        f.circle(o, 9.5)
        f.seg(o, (37.5, 10.5))
        f.pt(o, "")
        f.text((33, 9), f"{r}cm", size=3.2)
        return Q(f"半径 {r}cm の円の（1）面積 （2）円周の長さ を求めなさい（円周率は π を使う）。", f,
                 f"（1）{bk(T(f'{r}\\times {r}\\times\\pi') + '＝' + T(f'{r * r}\\pi') + 'cm²', 36)}<br>（2）{bk(T(f'2\\times\\pi\\times {r}') + '＝' + T(f'{2 * r}\\pi') + 'cm', 36)}")
    elif kind == "half":
        r, = v
        o = (32, 21)
        f.arc(o, 16, 180, 360, w=0.45)
        f.seg((16, 21), (48, 21))
        f.pt(o, "")
        f.text((40, 24.5), f"{r}cm", size=3.2)
        return Q(f"半径 {r}cm の半円の面積を求めなさい（円周率は π を使う）。", f,
                 f"式 {bk(T(f'{r}\\times {r}\\times\\pi\\div 2'), 30)}　答え {bk(T(f'{Fr(r * r, 2)}\\pi') + 'cm²', 16)}")
    a_s = fs(ans)
    return Q(f"図の{q}の面積を求めなさい。", f, f"式 {bk(fm(s), 26)}　答え {bk(a_s + 'cm²', 16)}")


# ------------------------------------------------------------ 比例・反比例の復習（先生の手順）
def lb(s):
    return f"<span class=lb>{s}</span>"


def hk(kind, *v):
    """比例・反比例の問題と、手順どおりのこたえ（赤）"""
    if kind == "hirei_known":
        a, x = v
        q = f"比例 {fm(f'y={a}x')} で、{fm(f'x={x}')} のときの {fm('y')} の値を求めなさい。"
        rows = [lb("式") + fm(f"y={a}x"), lb("聞かれているもの") + fm("y") + "　" + lb("わかっていること") + fm(f"x={x}"),
                lb("代入") + fm(f"y={a}*({x})" if x < 0 else f"y={a}*{x}")]
        final = fm(f"y={a * x}")
    elif kind == "hirei":         # x0, y0, ask, val
        x0, y0, ask, val = v
        a = Fr(y0, x0)
        sh = "y=" + fs(a) + "x"
        q = f"{fm('y')} は {fm('x')} に比例し、{fm(f'x={x0}')} のとき {fm(f'y={y0}')} です。{fm(f'{ask}={val}')} のときの {fm('x' if ask == 'y' else 'y')} の値を求めなさい。"
        rows = [lb("x・y の値") + fm(f"x={x0}") + "、" + fm(f"y={y0}"),
                lb("y＝ax に代入") + fm(f"{y0}=a*({x0})" if x0 < 0 else f"{y0}=a*{x0}") + "　" + fm(f"a={fs(a)}") + "　" + lb("式") + fm(sh)]
        if ask == "x":
            ans = a * val
            rows += [lb("聞かれているもの") + fm("y") + "　" + lb("わかっていること") + fm(f"x={val}"),
                     lb("代入") + fm(f"y={fs(a)}*({val})" if val < 0 else f"y={fs(a)}*{val}")]
            final = fm(f"y={fs(ans)}")
        else:
            ans = Fr(val) / a
            rows += [lb("聞かれているもの") + fm("x") + "　" + lb("わかっていること") + fm(f"y={val}"),
                     lb("代入") + fm(f"{val}={fs(a)}x") + "　" + fm(f"x={fs(ans)}")]
            final = fm(f"x={fs(ans)}")
        assert ans.denominator == 1
    elif kind == "hanpi_known":
        a, x = v
        q = f"反比例 {fm(f'y={{{a}|x}}')} で、{fm(f'x={x}')} のときの {fm('y')} の値を求めなさい。"
        rows = [lb("式") + fm(f"y={{{a}|x}}"), lb("聞かれているもの") + fm("y") + "　" + lb("わかっていること") + fm(f"x={x}"),
                lb("代入") + fm(f"y={{{a}|{x}}}")]
        final = fm(f"y={fs(Fr(a, x))}")
    elif kind == "hanpi":
        x0, y0, ask, val = v
        a = x0 * y0
        sh = f"y={{{a}|x}}" if a > 0 else f"y=-{{{-a}|x}}"
        q = f"{fm('y')} は {fm('x')} に反比例し、{fm(f'x={x0}')} のとき {fm(f'y={y0}')} です。{fm(f'{ask}={val}')} のときの {fm('x' if ask == 'y' else 'y')} の値を求めなさい。"
        rows = [lb("x・y の値") + fm(f"x={x0}") + "、" + fm(f"y={y0}"),
                lb("y＝a/x に代入") + fm(f"{y0}={{a|{x0}}}") + "　" + fm(f"a={a}") + "　" + lb("式") + fm(sh)]
        if ask == "x":
            ans = Fr(a, val)
            rows += [lb("聞かれているもの") + fm("y") + "　" + lb("わかっていること") + fm(f"x={val}"),
                     lb("代入") + fm(f"y={{{a}|{val}}}")]
            final = fm(f"y={fs(ans)}")
        else:
            ans = Fr(a, val)
            rows += [lb("聞かれているもの") + fm("x") + "　" + lb("わかっていること") + fm(f"y={val}"),
                     lb("代入") + fm(f"{val}={{{a}|x}}") + "　" + fm(f"x={fs(ans)}")]
            final = fm(f"x={fs(ans)}")
        assert ans.denominator == 1
    elif kind == "miwake":
        q = f"次の式で、比例・反比例をそれぞれ選びなさい。<br>ア {fm('y=3x')}　イ {fm('y={8|x}')}　ウ {fm('xy=-6')}　エ {fm('y={x|4}')}"
        return {"q": q, "fig": "", "al": f"比例 {bk('ア・エ', 16)}　反比例 {bk('イ・ウ', 16)}", "note": "",
                "work": f"ウは {fm('y=-{6|x}')}、エは {fm('y={1|4}x')}"}
    return {"q": q, "fig": "", "al": "答え " + bk(final, 22), "note": "", "work": "<br>".join(rows)}


# ------------------------------------------------------------ ページ
PAGE1 = [kinds(["seg", "line", "ray"]), draw("ray", "B", "A", p=(42, 12), q=(18, 12)), draw("line", "C", "D", p=(14, 17), q=(46, 7)),
         length("A", "B", 7), angle_q("B", "A", "C"), tri("D", "E", "F"), quad_angle("ABCD", 0), count("A", "B")]
PAGE2 = [perp(), par(), rect("ABCD", "top"), mid("A", "B", "M", 10), pt_line("A", "H", "P", "Q", 3, 5, 4),
         par_dist(4, 5, 6), circle_parts(), tangent()]
PAGE3 = [area("tri", 8, 5), area("para", 7, 4), area("trap", 4, 8, 5), area("rhombus", 6, 10),
         area("right", 3, 4, 5), area("obtuse", 6, 4), area("circle", 3), area("half", 4)]
PAGE4_UN = [hk("hirei_known", -4, 3), hk("hirei", 2, -10, "x", -3), hk("hirei", -6, 4, "y", 8), hk("hanpi_known", 12, -4),
            hk("hanpi", 3, -6, "x", -2), hk("hanpi", -4, -5, "y", 10), hk("miwake"), hk("hirei", 3, -2, "x", 6)]

TIPS = [
    ("その1", "直線・線分・半直線・角", "直線AB＝両方にのびる　線分AB＝AからBまで　半直線AB＝Aから<b>B</b>の方にのびる。角は「∠ABC」（まん中の文字が頂点）、三角形は「△ABC」。"),
    ("その2", "垂直・平行・中点・距離・円", f"垂直 {T(r'\perp')}　平行 {T(r'/\!/')}　中点＝線分を2等分する点。点と直線の距離＝垂線の長さ。円：弧（{T(r'\overset{\frown}{\mathrm{AB}}')}）・弦・接線・接点。"),
    ("その3", "面積の求め方の復習", "三角形＝底辺×高さ÷2　平行四辺形＝底辺×高さ　台形＝（上底＋下底）×高さ÷2　ひし形＝対角線×対角線÷2　円＝半径×半径×π、円周＝2×π×半径"),
    ("その4", "比例・反比例の復習", "式はわかる？ →（わからなければ y＝ax ／ y＝a/x に代入して a）→ 式 → 聞かれているもの → わかっていること → 代入"),
]
TIP_K4 = ("その4", "計算の順序", "×と÷だけは<b>左から順に</b>。＋−がまざったら×÷が先。( ) があれば ( ) の中がいちばん先。")

EXTRA = """
.tip { font-size: 9.6pt; }
.fgrid { flex: 1; display: grid; grid-template-columns: 1fr 1fr; margin-top: 3mm; min-height: 0; }
.fcol { display: grid; min-height: 0; }
.fcol:first-child { border-right: .8pt dashed #999; padding-right: 5mm; }
.fcol:last-child { padding-left: 5mm; }
.q { border-bottom: .6pt solid #ccc; padding: 2.2mm 0 1.8mm; position: relative; overflow: hidden; }
.fcol .q:last-child { border-bottom: none; }
.qt { font-size: 10pt; line-height: 1.55; }
.qt .no { font-size: 12pt; margin-right: 1.5mm; }
.fig { margin: 1mm 0 0 2mm; color: #111; }
.al { font-size: 10pt; line-height: 2.1; margin-top: .5mm; }
.bk { display: inline-block; border-bottom: .7pt solid #111; text-align: center; font-family: 'Noto Serif CJK JP', serif; padding: 0 1mm; line-height: 1.5; }
.sm { font-size: 8.5pt; }
.nt { font-size: 8.5pt; }
.wk { font-size: 9.6pt; line-height: 1.5; margin-top: 1mm; font-family: 'Noto Serif CJK JP', serif; }
.wk .lb { font-family: 'Noto Sans CJK JP', sans-serif; font-size: 8.6pt; margin-right: 1mm; }
.hv { visibility: hidden; }
.ans-tag { color: #d0021b; font-weight: 700; margin-left: 2mm; }
.rule { margin-top: 2.5mm; font-size: 9.5pt; border: .8pt solid #999; border-radius: 2mm; padding: 1.5mm 3mm; }
.band { margin-top: 2.5mm; background: #fbf3e3; border-radius: 2mm; padding: 1.5mm 3mm; font-weight: 700; display: flex; justify-content: space-between; }
.band .ck::before { content: ""; display: inline-block; width: 3.5mm; height: 3.5mm; border: .8pt solid #333; margin-right: 1mm; vertical-align: -.5mm; }
.band .ck { font-weight: 400; font-size: 9pt; }
"""
ANS = """
.hv { visibility: visible; color: #d0021b; }
.bk .hv { font-weight: 700; }
"""


def fcell(no, p):
    note = f"<span class='nt hv'>{p['note']}</span>" if p.get("note") else ""
    work = f"<div class='wk hv'>{p['work']}</div>" if p.get("work") else ""
    fig = f"<div class=fig>{p['fig']}</div>" if p["fig"] else ""
    al = f"<div class=al>{p['al']}{note}</div>" if (p["al"] or note) else ""
    return f"<div class=q><div class=qt><span class=no>{CIRC[no]}</span>{p['q']}</div>{fig}{work}{al}</div>"


def fpage(title, lab, name, tip, probs, start, answer, rows=4, extra=""):
    cells = [fcell(start + i, p) for i, p in enumerate(probs)]
    h = len(cells) // 2
    hd = head(f"{title} {lab}<span class=ans-tag>こたえ</span>", name, name=False) if answer else head(f"{title} {lab}", name, score=len(probs))
    st = f'style="grid-template-rows: repeat({rows}, 1fr)"'
    return (f"<div class=page>{hd}{extra}<div class=tip>{tip}</div><div class=fgrid><div class=fcol {st}>{''.join(cells[:h])}</div>"
            f"<div class=fcol {st}>{''.join(cells[h:])}</div></div></div>")


def kpage(title, answer, probs):
    """K の4ページ目（計算の順序）：junjo_jojo と同じ形"""
    lab, name, tip = TIP_K4
    L = "".join(jj.cell(24 + j, q, st if answer else None) for j, (q, st) in enumerate(probs[:4]))
    R = "".join(jj.cell(28 + j, q, st if answer else None) for j, (q, st) in enumerate(probs[4:]))
    hd = head(f"{title} {lab}<span class=ans-tag>こたえ</span>", name, name=False) if answer else head(f"{title} {lab}", name, score=8)
    return f"<div class=page>{hd}<div class=tip>{tip}</div><div class=grid><div class=col>{L}</div><div class=col>{R}</div></div></div>"


def doc(pages, answer):
    css = CSS + EXTRA + (ANS_RED + ANS if answer else "")
    return f"<html><head><meta charset=utf-8><style>{css}</style></head><body>{''.join(pages)}</body></html>"


TITLE = "平面図形の基本と面積"


def common_pages(answer):
    return [fpage(TITLE, *TIPS[0], PAGE1, 0, answer), fpage(TITLE, *TIPS[1], PAGE2, 8, answer), fpage(TITLE, *TIPS[2], PAGE3, 16, answer)]


def k_probs():
    """K の計算の順序（A・B・宿題 と同じ問題はよける）"""
    seen = set()
    for seed in (1126, 1130):
        r = random.Random(seed)
        for T_ in (jj.T1, jj.T2, jj.T3, jj.T4):
            jj.gen(r, T_, seen)
    r = random.Random(1127)
    for _, l, rr in jj.HW_DAYS:
        jj.gen(r, l, seen)
        jj.gen(r, rr, seen)
    rng = random.Random(1203)
    return jj.gen(rng, ["a/b*c", "a*b/c", "a/b*c*d", "a/b/c"] + ["a+b/c*d", "a*b/c-d", "(a+b)/c*d", "a/(b*c)"], seen)


# ------------------------------------------------------------ 宿題（N・K・1日1ページ6問）
HW_DAYS = [
    ("金", [kinds(["ray", "seg", "line"], "P", "Q"), draw("ray", "Q", "P", p=(42, 12), q=(18, 12)), length("C", "D", 9),
            angle_q("Q", "P", "R", p=(48, 4), v=(12, 19), q=(56, 22)), tri("X", "Y", "Z"), count("P", "Q")]),
    ("土", [kinds(["line", "ray", "seg"], "C", "D"), draw("line", "E", "F", p=(12, 8), q=(48, 16)), quad_angle("PQRS", 2),
            angle_q("F", "E", "G"), length("E", "F", 4), tri("P", "Q", "R")]),
    ("日", [perp("\\ell", "n"), par("m", "n"), rect("EFGH", "left"), mid("C", "D", "N", 14), pt_line("P", "H", "A", "B", 6, 10, 8), par_dist(5, 6, 7)]),
    ("月", [circle_parts("O", "C", "D", diam=True), tangent("O", "A"), perp("a", "b"), mid("P", "Q", "M", 12), rect("PQRS", "top"), par_dist(3, 4, 5)]),
    ("火", [kinds(["seg", "ray", "line"], "M", "N"), draw("seg", "S", "T", p=(14, 16), q=(50, 8)), angle_q("O", "X", "Y"),
            circle_parts("O", "P", "Q"), tangent("O", "T"), pt_line("C", "H", "D", "E", 4, 5, 6)]),
    ("水", [kinds(["ray", "line", "seg"], "E", "F"), quad_angle("EFGH", 1), rect("WXYZ", "left"), mid("E", "F", "M", 16),
            circle_parts("O", "E", "F", diam=True), count("C", "D")]),
]
HW_RULE = ("<div class=rule>やり方：1日1ページ。<b>プリントに直接書く</b>。終わったら<b>こたえを見て自分で丸つけ</b>して、"
           "まちがえたら正しい答えを赤で書く。わからないときは、授業のプリント（その1・その2）の上のポイントを見よう。</div>")


def hw(answer):
    pages = []
    for d, (youbi, probs) in enumerate(HW_DAYS):
        band = f"<div class=band>{d + 1}日目（{youbi}）<span class=ck>丸つけした</span></div>"
        extra = (HW_RULE if d == 0 else "") + band
        tip = TIPS[1][2] if d in (2, 3) else TIPS[0][2]
        pages.append(fpage("図形の呼び方 宿題", f"{d + 1}日目", "1日6問", tip, probs, 0, answer, rows=3, extra=extra))
    return doc(pages, answer)


if __name__ == "__main__":
    kp = k_probs()
    print("K その4:", [q for q, _ in kp])
    for p in PAGE3:
        pass
    docs = []
    for answer in (False, True):
        suf = "_ans" if answer else ""
        # 12/3 先生の希望：U・N の4ページ目（比例・反比例の復習 PAGE4_UN）は「比例のつまずき対策」（hirei_tsumazuki.py）に差しかえ → 3ページ
        un = common_pages(answer)
        k = common_pages(answer) + [kpage(TITLE, answer, kp)]
        docs += [(doc(un, answer), f"heimen_kihon_un{suf}.pdf"), (doc(k, answer), f"heimen_kihon_k{suf}.pdf"),
                 (hw(answer), f"heimen_hw1{suf}.pdf")]
    write_pdfs(docs)
