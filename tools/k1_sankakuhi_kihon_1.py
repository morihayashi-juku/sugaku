"""高1 三角比の復習（基本からていねいに）。12/25 先生の依頼「高1の三角比の復習は丁寧にやりたい」。
A4 縦・6ページ：①直角三角形の三角比 ②鈍角の三角比 ③相互関係 ④正弦定理 ⑤余弦定理 ⑥面積とまとめ。
どのページも ポイント → 例題（解き方つき）→ 穴うめ → 自分で解く の順。1ページだけでも使える。
穴うめは $…$ の中に ‹答え› と書く（問題＝空の枠、こたえ＝枠の中に赤で答え）。数は SymPy、図は座標で検算。
問題 pdf/k1_sankakuhi_kihon_1.pdf と、赤で書きこんだ pdf/k1_sankakuhi_kihon_1_ans.pdf。
  cd tools && python3 k1_sankakuhi_kihon_1.py
"""
import math, re
from sympy import sqrt, simplify, sin, cos, tan, pi, Rational as Q
from playwright.sync_api import sync_playwright
import k1_zukei_teiki_1 as Z
import k1_fukushuu_1gakki as G
from k1_zukei_teiki_1 import P, tri_sides, angle_at, ok
import k1_en_naisetsu_1 as N1
from texlib import tex, doc as texdoc

NAME = "k1_sankakuhi_kihon_1"
D = lambda d: d*pi/180
NUM = [0]
def eq(*pairs):
    """(左, 右) がどれも等しいことを確かめる。"""
    for a, b in pairs:
        assert simplify(a - b) == 0, (a, b); NUM[0] += 1

# ---------- 図 ----------
class F(N1.F):
    def val(self, s): return (s, s in ("a", "b", "c"))

def right_tri(a, b, la="", lb="", lc="", ang=None, w=90):
    """∠C=90°・BC=a・AC=b。A が左下、C が右下、B が上。"""
    A, C, B = P(0, 0), P(b, 0), P(b, a); f = F(w/max(b, a*1.25))
    f.poly(A, B, C); f.right(C, A, B); f.name(A, "A", (-1, -.4)); f.name(C, "C", (1, -.4)); f.name(B, "B", (.3, 1))
    if la: f.lab(B, C, la)
    if lb: f.lab(A, C, lb)
    if lc: f.lab(A, B, lc)
    if ang: ok("角A", angle_at(A, B, C), float(ang.rstrip("°"))); f.angmark(A, C, B, ang)
    return f.svg()

def tri(a, b, c, la="", lb="", lc="", w=88, **angs):
    """BC=a, CA=b, AB=c の三角形。angs は A="60°" など（図の角と合うか確かめる）。"""
    a, b, c = float(a), float(b), float(c); A, B, C = tri_sides(a, b, c)
    xs = [A[0], B[0], C[0]]; f = F(min(w/(max(xs)-min(xs)), 72/A[1])); f.poly(A, B, C)
    f.name(A, "A", (0, 1)); f.name(B, "B", (-1, -.4)); f.name(C, "C", (1, -.4))
    if la: f.lab(B, C, la)
    if lb: f.lab(C, A, lb)
    if lc: f.lab(A, B, lc)
    V = dict(A=(A, B, C), B=(B, A, C), C=(C, A, B))
    for k, s in angs.items():
        d = float(s.rstrip("°")); ok("角"+k, angle_at(*V[k]), d)
        f.angmark(*V[k], s if d < 100 else None, .3)   # 大きい角は弧だけ（数字が辺に重なるため）
    return f.svg()

def half(deg, px="", py="", level=None):
    """単位円の上半分と、角 deg の点 P。level は横の点線（sinθ＝… の図）。"""
    f = F(44); s = f.s
    f.seg(P(-1.35, 0), P(1.4, 0), 1); f.seg(P(0, -.12), P(0, 1.3), 1)
    f.el.append(f'<path d="M{-s},0 A{s},{s} 0 0 1 {s},0" fill="none" stroke="#000" stroke-width="1.4"/>')
    f.text(P(1.5, -.02), "x", 13, True); f.text(P(.13, 1.3), "y", 13, True); f.text(P(.02, -.24), "O", 12); f.text(P(1.02, -.24), "1", 12); f.text(P(-1.02, -.24), "−1", 12)
    for i, d in enumerate(deg if isinstance(deg, tuple) else (deg,)):
        p = P(math.cos(math.radians(d)), math.sin(math.radians(d)))
        f.seg(P(0, 0), p, 1.6); f.dot(p, r=2.6)
        if level is None:
            f.seg(p, P(p[0], 0), 1, True); f.text(P(p[0]*1.18, p[1]*1.16), "P", 13); f.angmark(P(0, 0), P(1, 0), p, None, .28); f.text(P(.55, .22), f"{d}°", 12)
    if level is not None: f.seg(P(-1.2, level), P(1.2, level), 1, True)
    return f.svg()

# ---------- 問題：fig, q（問題文）, g（穴うめの行）, s（途中式）, a（答え） ----------
def I(q, fig="", g=(), s=(), a=""): return dict(q=q, fig=fig, g=g, s=s, a=a)
def R(x): return r"\mathrm{%s}" % x
SQ = math.sqrt

def pages():
    out = []
    # ---- 1 ----
    eq((5**2+12**2, 13**2), (2**2+1, 5), (4**2-3**2, 7), (8*sin(D(30)), 4), (8*cos(D(30)), 4*sqrt(3)), (6/cos(D(45)), 6*sqrt(2)),
       (tan(D(30)), 1/sqrt(3)), (tan(D(60)), sqrt(3)), (sin(D(45)), 1/sqrt(2)), (cos(D(60)), Q(1, 2)), (sin(D(60)), sqrt(3)/2), (cos(D(30)), sqrt(3)/2), (sin(D(30)), Q(1, 2)))
    table = ('<table class="tb"><tr><th></th><th>$30^\\circ$</th><th>$45^\\circ$</th><th>$60^\\circ$</th></tr>'
             + "".join(f'<tr><th>${n}$</th>' + "".join(f'<td>$«{v}»$</td>' for v in vs) + '</tr>' for n, vs in (
                 (r"\sin", (r"\frac{1}{2}", r"\frac{1}{\sqrt{2}}", r"\frac{\sqrt{3}}{2}")), (r"\cos", (r"\frac{\sqrt{3}}{2}", r"\frac{1}{\sqrt{2}}", r"\frac{1}{2}")),
                 (r"\tan", (r"\frac{1}{\sqrt{3}}", "1", r"\sqrt{3}")))) + '</table>')
    out.append(dict(title="① 直角三角形の三角比",
      point=r"角 A から見て，<b>斜辺</b>＝直角の向かい，<b>対辺</b>＝A の向かい，<b>となりの辺</b>＝A と直角の間。<br>"
            r"<span class=nw>$\sin A=\dfrac{\text{対辺}}{\text{斜辺}}$</span>　<span class=nw>$\cos A=\dfrac{\text{となりの辺}}{\text{斜辺}}$</span>　<span class=nw>$\tan A=\dfrac{\text{対辺}}{\text{となりの辺}}$</span>",
      ex=(r"右の図で，$\sin A$，$\cos A$，$\tan A$ を求めよ。", right_tri(3, 4, "3", "4", "5"),
          [r"① 辺の名前を決める：斜辺 $5$，対辺 $3$，となりの辺 $4$", r"② あてはめる：$\sin A=\dfrac{3}{5}$，$\cos A=\dfrac{4}{5}$，$\tan A=\dfrac{3}{4}$"]),
      items=[
       I(r"□をうめよ。<br>斜辺 $‹13›$　対辺 $‹5›$　となりの辺 $‹12›$", right_tri(5, 12, "5", "12", "13"), [r"$\sin A=‹\frac{5}{13}›$", r"$\cos A=‹\frac{12}{13}›$", r"$\tan A=‹\frac{5}{12}›$"]),
       I(r"□をうめよ。", right_tri(1, 2, "1", "2"), [r"$\mathrm{AB}=\sqrt{2^2+1^2}=‹\sqrt{5}›$", r"$\sin A=‹\frac{1}{\sqrt{5}}›$", r"$\cos A=‹\frac{2}{\sqrt{5}}›$", r"$\tan A=‹\frac{1}{2}›$"]),
       I(r"$\sin A$，$\cos A$，$\tan A$ を求めよ。", right_tri(3, SQ(7), "3", "", "4"), s=[r"$\mathrm{AC}=\sqrt{4^2-3^2}=\sqrt{7}$"],
         a=r"\sin A=\dfrac{3}{4},\ \cos A=\dfrac{\sqrt{7}}{4},\ \tan A=\dfrac{3}{\sqrt{7}}"),
       I(r"表をうめよ。（三角定規の辺の比 $1:2:\sqrt{3}$ と $1:1:\sqrt{2}$）", g=[table]),
       I(r"BC と AC の長さを求めよ。", right_tri(4, 4*SQ(3), "", "", "8", "30°"), s=[r"$\mathrm{BC}=8\sin30^\circ$（$8\times\dfrac{1}{2}$）", r"$\mathrm{AC}=8\cos30^\circ$（$8\times\dfrac{\sqrt{3}}{2}$）"],
         a=r"\mathrm{BC}=4,\ \mathrm{AC}=4\sqrt{3}"),
       I(r"AB の長さを求めよ。", right_tri(6, 6, "", "6", "", "45°"), s=[r"$\cos45^\circ=\dfrac{6}{\mathrm{AB}}$", r"$\mathrm{AB}=6\div\dfrac{1}{\sqrt{2}}=6\times\sqrt{2}$"], a=r"\mathrm{AB}=6\sqrt{2}"),
      ]))
    # ---- 2 ----
    eq((sin(D(120)), sqrt(3)/2), (cos(D(120)), -Q(1, 2)), (tan(D(120)), -sqrt(3)), (sin(D(135)), 1/sqrt(2)), (cos(D(135)), -1/sqrt(2)), (tan(D(135)), -1),
       (sin(D(150)), Q(1, 2)), (cos(D(150)), -sqrt(3)/2), (tan(D(150)), -1/sqrt(3)))
    for d in (110,): assert abs(math.sin(math.radians(d))-math.sin(math.radians(180-d))) < 1e-12 and abs(math.cos(math.radians(d))+math.cos(math.radians(180-d))) < 1e-12
    table = ('<table class="tb"><tr><th></th><th>$0^\\circ$</th><th>$90^\\circ$</th><th>$180^\\circ$</th></tr>'
             + "".join(f'<tr><th>${n}$</th>' + "".join('<td>なし</td>' if v is None else f'<td>$«{v}»$</td>' for v in vs) + '</tr>' for n, vs in (
                 (r"\sin", ("0", "1", "0")), (r"\cos", ("1", "0", "-1")), (r"\tan", ("0", None, "0")))) + '</table>')
    eq((sin(0), 0), (cos(0), 1), (sin(pi/2), 1), (cos(pi/2), 0), (sin(pi), 0), (cos(pi), -1), (tan(pi), 0))
    out.append(dict(title="② 鈍角の三角比",
      point=r"半径 $1$ の円の上の点 $\mathrm{P}(x,\ y)$ で　<span class=nw>$\sin\theta=y$</span>　<span class=nw>$\cos\theta=x$</span>　<span class=nw>$\tan\theta=\dfrac{y}{x}$</span>。鈍角では <b>cos，tan は負</b>。<br>"
            r"<span class=nw>$\sin(180^\circ-\theta)=\sin\theta$</span>　<span class=nw>$\cos(180^\circ-\theta)=-\cos\theta$</span>　<span class=nw>$\tan(180^\circ-\theta)=-\tan\theta$</span>",
      ex=(r"$\sin120^\circ$，$\cos120^\circ$，$\tan120^\circ$ の値を求めよ。", half(120),
          [r"① $180^\circ$ からひく：$180^\circ-120^\circ=60^\circ$　→　$60^\circ$ の値を使う", r"② 符号をつける（sin はプラス，cos と tan はマイナス）：",
           r"　 $\sin120^\circ=\dfrac{\sqrt{3}}{2}$，$\cos120^\circ=-\dfrac{1}{2}$，$\tan120^\circ=-\sqrt{3}$"]),
      items=[
       I(r"$135^\circ$ の三角比。□をうめよ。", half(135), [r"$180^\circ-135^\circ=‹45^\circ›$", r"$\sin135^\circ=‹\frac{1}{\sqrt{2}}›$", r"$\cos135^\circ=‹-\frac{1}{\sqrt{2}}›$", r"$\tan135^\circ=‹-1›$"]),
       I(r"$\sin150^\circ$，$\cos150^\circ$，$\tan150^\circ$ の値を求めよ。", half(150), s=[r"$180^\circ-150^\circ=30^\circ$"],
         a=r"\dfrac{1}{2},\ -\dfrac{\sqrt{3}}{2},\ -\dfrac{1}{\sqrt{3}}"),
       I(r"表をうめよ。（$0^\circ$ は $(1,0)$，$90^\circ$ は $(0,1)$，$180^\circ$ は $(-1,0)$）", g=[table]),
       I(r"鋭角の三角比で表せ。□には角か符号（$+$，$-$）を入れよ。", g=[r"$\sin110^\circ=‹+›\sin‹70^\circ›$", r"$\cos110^\circ=‹-›\cos‹70^\circ›$", r"$\tan110^\circ=‹-›\tan‹70^\circ›$"]),
       I(r"$0^\circ\leqq\theta\leqq180^\circ$ で $\sin\theta=\dfrac{1}{2}$ をみたす $\theta$。□をうめよ。", half((30, 150), level=.5), [r"$y=\dfrac{1}{2}$ の点は $‹2›$ つ", r"鋭角の方は $‹30^\circ›$", r"もう1つは", r"$180^\circ-‹30^\circ›=‹150^\circ›$"]),
       I(r"$0^\circ\leqq\theta\leqq180^\circ$ で，次をみたす $\theta$ を求めよ。<br>㋐ $\cos\theta=-\dfrac{1}{\sqrt{2}}$　㋑ $\tan\theta=-\sqrt{3}$",
         s=[r"㋐ $\cos45^\circ=\dfrac{1}{\sqrt{2}}$ だから $180^\circ-45^\circ$", r"㋑ $\tan60^\circ=\sqrt{3}$ だから $180^\circ-60^\circ$"], a=r"㋐\ 135^\circ\quad ㋑\ 120^\circ"),
      ]))
    # ---- 3 ----
    def trig(c, s_, t): eq((c**2+s_**2, 1), (s_/c, t))
    trig(Q(4, 5), Q(3, 5), Q(3, 4)); trig(Q(5, 13), Q(12, 13), Q(12, 5)); trig(-sqrt(5)/3, Q(2, 3), -2/sqrt(5)); trig(-Q(1, 4), sqrt(15)/4, -sqrt(15))
    trig(1/sqrt(3), sqrt(2)/sqrt(3), sqrt(2)); eq((sqrt(2)/sqrt(3), sqrt(6)/3)); trig(-2/sqrt(5), 1/sqrt(5), -Q(1, 2))
    out.append(dict(title="③ 三角比の相互関係",
      point=r"1つの値がわかれば，残りの2つも求められる。<br><span class=nw>$\sin^2\theta+\cos^2\theta=1$</span>　<span class=nw>$\tan\theta=\dfrac{\sin\theta}{\cos\theta}$</span>　<span class=nw>$1+\tan^2\theta=\dfrac{1}{\cos^2\theta}$</span>　　"
            r"<b>最後に符号</b>：鈍角なら $\cos\theta<0$，$\tan\theta<0$",
      ex=(r"$\theta$ は鋭角，$\sin\theta=\dfrac{3}{5}$ のとき，$\cos\theta$ と $\tan\theta$ を求めよ。", "",
          [r"① 2乗の式に入れる：$\cos^2\theta=1-\sin^2\theta=1-\dfrac{9}{25}=\dfrac{16}{25}$", r"② 符号を決める：鋭角だから $\cos\theta>0$　→　$\cos\theta=\dfrac{4}{5}$",
           r"③ わり算：$\tan\theta=\dfrac{\sin\theta}{\cos\theta}=\dfrac{3}{5}\div\dfrac{4}{5}=\dfrac{3}{4}$"]),
      items=[
       I(r"$\theta$ は鋭角，$\cos\theta=\dfrac{5}{13}$ のとき。□をうめよ。", g=[r"$\sin^2\theta=1-‹\frac{25}{169}›=‹\frac{144}{169}›$", r"鋭角だから $\sin\theta=‹\frac{12}{13}›$", r"$\tan\theta=\sin\theta\div\cos\theta=‹\frac{12}{5}›$"]),
       I(r"$\theta$ は鈍角，$\sin\theta=\dfrac{2}{3}$ のとき。□をうめよ。", g=[r"$\cos^2\theta=1-‹\frac{4}{9}›=‹\frac{5}{9}›$", r"鈍角だから $\cos\theta=‹-\frac{\sqrt{5}}{3}›$", r"$\tan\theta=\dfrac{2}{3}\div\cos\theta=‹-\frac{2}{\sqrt{5}}›$"]),
       I(r"$\theta$ は鈍角，$\cos\theta=-\dfrac{1}{4}$ のとき，$\sin\theta$ と $\tan\theta$ を求めよ。", s=[r"$\sin^2\theta=1-\dfrac{1}{16}=\dfrac{15}{16}$，$\sin\theta>0$", r"$\tan\theta=\dfrac{\sqrt{15}}{4}\div\left(-\dfrac{1}{4}\right)$"],
         a=r"\sin\theta=\dfrac{\sqrt{15}}{4},\ \tan\theta=-\sqrt{15}"),
       I(r"$\theta$ は鋭角，$\tan\theta=\sqrt{2}$ のとき。□をうめよ。", g=[r"$\dfrac{1}{\cos^2\theta}=1+‹2›=‹3›$　$\cos^2\theta=‹\frac{1}{3}›$", r"鋭角だから $\cos\theta=‹\frac{1}{\sqrt{3}}›$", r"$\sin\theta=\tan\theta\times\cos\theta=‹\frac{\sqrt{6}}{3}›$"]),
       I(r"$\theta$ は鈍角，$\tan\theta=-\dfrac{1}{2}$ のとき，$\cos\theta$ と $\sin\theta$ を求めよ。", s=[r"$\dfrac{1}{\cos^2\theta}=1+\dfrac{1}{4}=\dfrac{5}{4}$，$\cos^2\theta=\dfrac{4}{5}$，$\cos\theta<0$", r"$\sin\theta=-\dfrac{1}{2}\times\left(-\dfrac{2}{\sqrt{5}}\right)$"],
         a=r"\cos\theta=-\dfrac{2}{\sqrt{5}},\ \sin\theta=\dfrac{1}{\sqrt{5}}"),
       I(r"$\theta$ は鋭角，$\cos\theta=\dfrac{1}{5}$ のとき，$\sin\theta$ と $\tan\theta$ を求めよ。", s=[r"$\sin^2\theta=1-\dfrac{1}{25}=\dfrac{24}{25}$，$\sin\theta>0$", r"$\tan\theta=\dfrac{2\sqrt{6}}{5}\div\dfrac{1}{5}$"],
         a=r"\sin\theta=\dfrac{2\sqrt{6}}{5},\ \tan\theta=2\sqrt{6}"),
      ]))
    trig(Q(1, 5), 2*sqrt(6)/5, 2*sqrt(6))
    # ---- 4 ----
    S = lambda d: sin(D(d)); sd = lambda d: math.sin(math.radians(d))
    eq((3*S(45)/S(30), 3*sqrt(2)), (3/S(60), 2*sqrt(3)), (6*S(60)/S(45), 3*sqrt(6)), (2*S(135)/S(30), 2*sqrt(2)), (sqrt(6)*S(60)/S(45), 3), (S(45)/sqrt(2), Q(1, 2)), (8*S(150), 4))
    k = lambda A, B, C, m=1: (m*sd(A), m*sd(B), m*sd(C))
    out.append(dict(title="④ 正弦定理",
      point=r"$\dfrac{a}{\sin A}=\dfrac{b}{\sin B}=\dfrac{c}{\sin C}=2R$（$R$ は外接円の半径）<br><b>使うとき</b>：<b>角とその向かいの辺</b>のペアがわかっているとき。わかっているペアと，求めたいペアで式を作る。",
      ex=(r"$A=30^\circ$，$B=45^\circ$，$a=3$ のとき，$b$ を求めよ。", tri(*k(30, 45, 105), "3", "b", "", A="30°", B="45°"),
          [r"① ペアをさがす：$A$ と $a$（わかっている），$B$ と $b$（求めたい）", r"② 式を作る：$\dfrac{3}{\sin30^\circ}=\dfrac{b}{\sin45^\circ}$",
           r"③ $b=3\div\sin30^\circ\times\sin45^\circ=3\times2\times\dfrac{\sqrt{2}}{2}=3\sqrt{2}$"]),
      items=[
       I(r"$A=60^\circ$，$a=3$ のとき，$R$ を求める。□をうめよ。", tri(*k(60, 70, 50), "3", A="60°"), [r"$2R=\dfrac{‹3›}{\sin‹60^\circ›}=3\div\dfrac{\sqrt{3}}{2}$", r"$\phantom{2R}=‹2\sqrt{3}›$", r"だから $R=‹\sqrt{3}›$"]),
       I(r"$A=45^\circ$，$C=60^\circ$，$a=6$ のとき，$c$ を求める。□をうめよ。", tri(*k(45, 75, 60), "6", "", "c", A="45°", C="60°"), [r"$\dfrac{6}{\sin‹45^\circ›}=\dfrac{c}{\sin‹60^\circ›}$", r"$c=6\div\dfrac{\sqrt{2}}{2}\times‹\frac{\sqrt{3}}{2}›$", r"$\phantom{c}=‹3\sqrt{6}›$"]),
       I(r"$B=30^\circ$，$C=135^\circ$，$b=2$ のとき，$c$ を求めよ。", tri(*k(15, 30, 135), "", "2", "c", C="135°"), s=[r"$\dfrac{2}{\sin30^\circ}=\dfrac{c}{\sin135^\circ}$", r"$c=2\times2\times\dfrac{\sqrt{2}}{2}$"], a=r"c=2\sqrt{2}"),
       I(r"$A=75^\circ$，$B=60^\circ$，$c=\sqrt{6}$ のとき，$b$ を求める。□をうめよ。", tri(*k(75, 60, 45), "", "b", "√6", B="60°"), [r"残りの角 $C=‹45^\circ›$", r"$\dfrac{b}{\sin60^\circ}=\dfrac{\sqrt{6}}{\sin‹45^\circ›}$", r"$b=\sqrt{6}\div\dfrac{\sqrt{2}}{2}\times\dfrac{\sqrt{3}}{2}$", r"$\phantom{b}=‹3›$"]),
       I(r"$A=45^\circ$，$a=\sqrt{2}$，$b=1$ のとき，$B$ を求めよ。", tri(*k(45, 30, 105), "√2", "1", "", A="45°"), s=[r"$\dfrac{\sqrt{2}}{\sin45^\circ}=\dfrac{1}{\sin B}$", r"$\sin B=\dfrac{1}{2}$", r"$150^\circ$ は $A+B>180^\circ$ で×"], a=r"B=30^\circ"),
       I(r"$C=150^\circ$，$R=4$ のとき，$c$ を求めよ。", tri(*k(12, 18, 150), "", "", "c", C="150°"), s=[r"$\dfrac{c}{\sin150^\circ}=2R=8$", r"$c=8\times\dfrac{1}{2}$"], a=r"c=4"),
      ]))
    # ---- 5 ----
    law = lambda b, c, A: b**2+c**2-2*b*c*cos(D(A))
    cosl = lambda a, b, c: (b**2+c**2-a**2)/(2*b*c)
    eq((law(4, 3, 60), 13), (law(5, 2, 60), 19), (law(2, 4, 120), 28), (law(3*sqrt(2), 4, 45), 10),
       (cosl(sqrt(21), 4, 5), cos(D(60))), (cosl(sqrt(37), 3, 4), cos(D(120))), (cosl(sqrt(5), 1, sqrt(2)), cos(D(135))))
    out.append(dict(title="⑤ 余弦定理",
      point=r"<span class=nw>$a^2=b^2+c^2-2bc\cos A$</span>　角を求めるときは　<span class=nw>$\cos A=\dfrac{b^2+c^2-a^2}{2bc}$</span><br>"
            r"<b>使うとき</b>：<b>2辺とその間の角</b>（→ 残りの辺），<b>3辺</b>（→ 角）。左辺の辺と cos の角は，いつも向かい合う。",
      ex=(r"$b=4$，$c=3$，$A=60^\circ$ のとき，$a$ を求めよ。", tri(SQ(13), 4, 3, "a", "4", "3", A="60°"),
          [r"① 2辺とその間の角 → 余弦定理", r"② $a^2=4^2+3^2-2\times4\times3\times\cos60^\circ=16+9-24\times\dfrac{1}{2}=13$", r"③ $a>0$ だから $a=\sqrt{13}$"]),
      items=[
       I(r"$b=5$，$c=2$，$A=60^\circ$ のとき，$a$ を求める。□をうめよ。", tri(SQ(19), 5, 2, "a", "5", "2", A="60°"), [r"$a^2=‹5›^2+‹2›^2$", r"$\phantom{a^2=}-2\cdot5\cdot2\cdot‹\frac{1}{2}›$", r"$\phantom{a^2}=29-‹10›=‹19›$", r"$a=‹\sqrt{19}›$"]),
       I(r"$a=2$，$c=4$，$B=120^\circ$ のとき，$b$ を求める。□をうめよ。", tri(2, SQ(28), 4, "2", "b", "4", B="120°"), [r"$b^2=2^2+4^2$", r"$\phantom{b^2=}-2\cdot2\cdot4\cdot\left(‹-\frac{1}{2}›\right)$", r"$\phantom{b^2}=20+‹8›=‹28›$", r"$b=‹2\sqrt{7}›$"]),
       I(r"$a=3\sqrt{2}$，$b=4$，$C=45^\circ$ のとき，$c$ を求めよ。", tri(3*SQ(2), 4, SQ(10), "3√2", "4", "c", C="45°"), s=[r"$c^2=18+16$", r"$\phantom{c^2=}-2\cdot3\sqrt{2}\cdot4\cdot\dfrac{\sqrt{2}}{2}$", r"$\phantom{c^2}=34-24=10$"], a=r"c=\sqrt{10}"),
       I(r"$a=\sqrt{21}$，$b=4$，$c=5$ のとき，$A$ を求める。□をうめよ。", tri(SQ(21), 4, 5, "√21", "4", "5"), [r"$\cos A=\dfrac{16+25-‹21›}{2\cdot4\cdot5}$", r"$\phantom{\cos A}=\dfrac{20}{40}=‹\frac{1}{2}›$", r"$A=‹60^\circ›$"]),
       I(r"$a=\sqrt{37}$，$b=3$，$c=4$ のとき，$A$ を求めよ。", tri(SQ(37), 3, 4, "√37", "3", "4"), s=[r"$\cos A=\dfrac{9+16-37}{2\cdot3\cdot4}$", r"$\phantom{\cos A}=\dfrac{-12}{24}=-\dfrac{1}{2}$"], a=r"A=120^\circ"),
       I(r"$a=1$，$b=\sqrt{5}$，$c=\sqrt{2}$ のとき，$B$ を求めよ。", tri(1, SQ(5), SQ(2), "1", "√5", "√2"), s=[r"$\cos B=\dfrac{1+2-5}{2\cdot1\cdot\sqrt{2}}$", r"$\phantom{\cos B}=-\dfrac{1}{\sqrt{2}}$"], a=r"B=135^\circ"),
      ]))
    # ---- 6 ----
    ar = lambda b, c, A: Q(1, 2)*b*c*sin(D(A))
    eq((ar(4, 5, 30), 5), (ar(6, 4, 60), 6*sqrt(3)), (ar(5, 6, 150), Q(15, 2)), (cosl(4, 5, 6), Q(3, 4)), (1-Q(9, 16), (sqrt(7)/4)**2), (Q(1, 2)*30*sqrt(7)/4, 15*sqrt(7)/4),
       (law(3, 8, 60), 49), (ar(3, 8, 60), 6*sqrt(3)), (7/sin(D(60))/2, 7/sqrt(3)), (6*sqrt(3)/9, 2*sqrt(3)/3), (3+7+8, 18))
    tb = ('<table class="tb w"><tr><th>わかっているもの</th><th>求めるもの</th><th>使う定理</th></tr>'
          + "".join(f'<tr><td>{x}</td><td>{y}</td><td>$«\\text{{{z}定理}}»$</td></tr>' for x, y, z in (
              ("3辺", "角", "余弦"), ("2つの角と1辺", "ほかの辺", "正弦"), ("2辺とその間の角", "残りの辺", "余弦"), ("1辺とその向かいの角", "$R$", "正弦"))) + '</table>')
    big = tri(7, 3, 8, "", "3", "8", A="60°")
    out.append(dict(title="⑥ 面積とまとめ",
      point=r"<b>面積</b> <span class=nw>$S=\dfrac{1}{2}bc\sin A$</span>（2辺とその間の角）　<b>3辺だけ</b>なら $\cos A$ → $\sin A$ → $S$ の順。<br>"
            r"<b>内接円の半径</b> $r$ は <span class=nw>$S=\dfrac{1}{2}r(a+b+c)$</span> から求める。",
      ex=(r"$b=4$，$c=5$，$A=30^\circ$ のとき，△ABC の面積 $S$ を求めよ。", tri(math.sqrt(41-20*SQ(3)), 4, 5, "", "4", "5", A="30°"),
          [r"① 2辺とその間の角がそろっているか確かめる", r"② $S=\dfrac{1}{2}\times4\times5\times\sin30^\circ=10\times\dfrac{1}{2}=5$"]),
      items=[
       I(r"$b=6$，$c=4$，$A=60^\circ$ のとき，$S$ を求める。□をうめよ。", tri(SQ(28), 6, 4, "", "6", "4", A="60°"), [r"$S=\dfrac{1}{2}\cdot‹6›\cdot‹4›$", r"$\phantom{S=}\times\sin‹60^\circ›$", r"$\phantom{S}=12\times‹\frac{\sqrt{3}}{2}›$", r"$\phantom{S}=‹6\sqrt{3}›$"]),
       I(r"$a=5$，$c=6$，$B=150^\circ$ のとき，$S$ を求めよ。", tri(5, SQ(61+30*SQ(3)), 6, "5", "", "6", B="150°"), s=[r"$S=\dfrac{1}{2}\cdot5\cdot6\cdot\sin150^\circ$", r"$\phantom{S}=15\times\dfrac{1}{2}$"], a=r"S=\dfrac{15}{2}"),
       I(r"$a=4$，$b=5$，$c=6$ のとき，$S$ を求める。□をうめよ。", g=[r"$\cos A=\dfrac{25+36-16}{2\cdot5\cdot6}=‹\frac{3}{4}›$", r"$\sin A=\sqrt{1-‹\frac{9}{16}›}=‹\frac{\sqrt{7}}{4}›$", r"$S=\dfrac{1}{2}\cdot5\cdot6\cdot\sin A=‹\frac{15\sqrt{7}}{4}›$"]),
       I(r"どちらの定理を使うか。正弦定理か余弦定理かを書け。", g=[tb]),
       I(r"$b=3$，$c=8$，$A=60^\circ$ のとき，$a$，$S$，$R$ を求めよ。", big, s=[r"$a^2=9+64-24=49$", r"$S=\dfrac{1}{2}\cdot3\cdot8\cdot\dfrac{\sqrt{3}}{2}$", r"$2R=\dfrac{7}{\sin60^\circ}=\dfrac{14}{\sqrt{3}}$"],
         a=r"a=7,\ S=6\sqrt{3},\ R=\dfrac{7}{\sqrt{3}}"),
       I(r"(5) の △ABC の内接円の半径 $r$ を求める。□をうめよ。", g=[r"$a+b+c=‹18›$", r"$S=\dfrac{1}{2}r(a+b+c)$ より $‹6\sqrt{3}›=‹9›\,r$", r"$r=‹\frac{2\sqrt{3}}{3}›$"]),
      ]))
    return out

CSS = G.CSS.replace("repeat(4,1fr)", "repeat(3,minmax(0,1fr))") + r"""
.ex{border:1pt solid #000;border-radius:2mm;padding:2mm 3mm;margin:0 0 2.5mm;display:flex;gap:3mm;font-size:10.5pt}.ex .b{flex:1}.ex .lb{font-weight:600;border:1pt solid #000;border-radius:1mm;padding:0 1.5mm;margin-right:2mm}
.ex .b>div{margin-top:1.3mm}.ex .f{align-self:center;flex:none}
.q{font-size:11pt}.f1{float:right;margin:1mm 0 1mm 2mm}.g>div{margin:2.2mm 0;font-size:10.5pt}.sol{font-size:10pt;margin-top:1mm}.sol>div{margin:1.2mm 0}.g .katex,.sol .katex{font-size:1.1em}
.tb{border-collapse:collapse;margin:1mm auto 0;font-size:10.5pt}.tb th,.tb td{border:.8pt solid #000;width:18mm;height:9.5mm;text-align:center;font-weight:400;padding:.5mm}.tb.w th,.tb.w td{width:auto;padding:.5mm 2mm;height:9mm}
"""
def fill(h, ans):
    h = re.sub(r"«(.+?)»", (lambda m: r"\textcolor{#d40000}{%s}" % m.group(1)) if ans else (lambda m: r"\phantom{0}"), h)
    box = (lambda m: r"\boxed{\textcolor{#d40000}{%s}}" % m.group(1)) if ans else (lambda m: r"\boxed{\rule[-0.35em]{0pt}{1.35em}\hspace{%s}}" % ("1.3em" if len(m.group(1)) < 3 else "1.9em"))
    return re.sub(r"‹(.+?)›", box, h)

def html(ans):
    out = ""
    for i, Pg in enumerate(pages()):
        nm = '<span style="color:#d40000;font-weight:600">【解答】</span>' if ans else ('1年(　)組(　)番 名前(　　　　　　)' if i == 0 else '名前(　　　　　　)')
        q, fig, st = Pg["ex"]
        out += (f'<div class="page"><div class="hd"><div class="t">高1 三角比の復習（基本から）　{Pg["title"]}</div><div class="n">{nm}</div></div>'
                f'<div class="pt"><span class="lb">ポイント</span>{Pg["point"]}</div>'
                f'<div class="ex"><div class="b"><span class="lb">例題</span>{q}' + "".join(f"<div>{x}</div>" for x in st) + f'</div><div class="f">{fig}</div></div><div class="grid">')
        for n, it in enumerate(Pg["items"]):
            out += f'<div class="cell"><div class="q"><span class="no">({n+1})</span>{it["q"]}</div><div>' + (f'<div class="f1">{it["fig"]}</div>' if it["fig"] else "")
            if it["g"]: out += '<div class="g">' + "".join(f"<div>{x}</div>" for x in it["g"]) + '</div>'
            if it["s"] and ans: out += '<div class="sol">' + "".join(f"<div>{x}</div>" for x in it["s"]) + '</div>'
            out += '</div>'
            if it["a"]: out += f'<div class="ans">答　<span class="v">{"$"+it["a"]+"$" if ans else ""}</span></div>'
            out += '</div>'
        out += f'</div><div class="foot">-{i+1}-</div></div>'
    return re.sub(r"\$(.+?)\$", lambda m: tex(m.group(1)), fill(out, ans))

if __name__ == "__main__":
    bad = 0
    with sync_playwright() as pw:
        br = pw.chromium.launch(); pg = br.new_page()
        for ans, name in [(False, NAME), (True, NAME + "_ans")]:
            Z.CHK.clear(); NUM[0] = 0
            pg.set_content(texdoc(CSS, html(ans))); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(400)
            over = pg.evaluate("""()=>[...document.querySelectorAll('.cell,.page')].filter(e=>e.scrollHeight>e.clientHeight+1||e.scrollWidth>e.clientWidth+1).map(e=>e.textContent.slice(0,25))""")
            if over: bad += 1; print("!! はみ出し", name, over)
            pg.pdf(path=str(Z.OUT / f"{name}.pdf"), prefer_css_page_size=True, print_background=True)
            print(name + ".pdf", "検算（式）", NUM[0], "件・（図の角）", len(Z.CHK), "件OK")
        br.close()
    if bad: raise SystemExit("はみ出しあり")
