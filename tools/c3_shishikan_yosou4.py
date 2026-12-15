"""尚志館高等学校 入試（数学）大問1・大問2 の「別バージョン」④（予想問題④）。A4 4ページ。
予想問題③と同じ型（大問1 計算・大問2 小問集合）で、数・場面を変えた新しい問題（①〜③の問題は使っていない）。
予想問題①で中3後半組が苦手だった「√(an) が整数になる n」「標本調査」「正三角形と三平方の定理」を
小問集合の中にそれぞれ1問ずつ入れた（(3)・(8)・(12)）。
  1ページ目  大問1 計算（6問）
  2〜4ページ目 大問2 小問集合（12問）
問題（pdf/c3_shishikan_yosou4.pdf）と、問題に赤字で答え・解説を書き込んだ「解答・解説」（_ans.pdf）。
サイトでは「尚志館入試過去問」のタブの「小問集合（大問1・大問2）」。test の id は shi-yosou4。
中3後半の木曜12/17 に使う予定。

実行：cd tools && python3 c3_shishikan_yosou4.py
"""
from fractions import Fraction as F
from itertools import product
import math
import pathlib
import re
import sys

import sympy as sp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from c3_jitsu_test import A, W, Q, OUT, KATEX  # noqa: E402
from c3_jitsu2_test import build  # noqa: E402
from c3_jitsu3_test import T, L, right_mark  # noqa: E402
from c3_shishikan_r8 import header as _header, svg, dot  # noqa: E402
from c3_shishikan_yosou1 import fq  # noqa: E402
from c3_shishikan_yosou2 import min_n  # noqa: E402

# ================= 答えの確認（SymPy・Fraction） =================
a, b, x, y = sp.symbols("a b x y")
# 大問1
assert 2027 - 8 * 126 == 1019
assert F(5, 6) + F(3, 8) - F(2, 3) == F(13, 24)
assert sp.simplify((3 * x + 2 * y) / 4 - (2 * x - y) / 6 - (5 * x + 8 * y) / 12) == 0
assert sp.simplify((-3 * a * b ** 2) ** 2 / (6 * a ** 3 * b) * (-2 * a) - (-3 * b ** 3)) == 0
assert sp.nsimplify(sp.sqrt(98) - 12 / sp.sqrt(2) + sp.sqrt(8)) == 3 * sp.sqrt(2)
assert sp.expand((x + 6) * (x - 2) - (x + 3) ** 2) == -2 * x - 21
# 大問2
av = sp.Symbol("av")
assert sp.solve((-3) ** 2 + av * (-3) - 12, av) == [-1]          # (1) 1つの解が −3
assert set(sp.solve(x ** 2 - x - 12, x)) == {-3, 4}
xv, yv = sp.sqrt(3) + 1, sp.sqrt(3) - 1                         # (2)
assert sp.expand(xv ** 2 + xv * yv + yv ** 2) == 10
assert sp.expand(xv + yv) == 2 * sp.sqrt(3) and sp.expand(xv * yv) == 2
assert min_n(126) == 14 and math.isqrt(126 * 14) == 42 and 42 ** 2 == 1764   # (3)
assert 126 not in (18, 60, 108, 24, 150)                        # ①〜③と同じ問題ではない
assert sp.solve(3 * (x + 20) - 8 * x, x) == [12]                # (4) 3:8＝x:(x+20)
m = sp.Symbol("m")                                              # (5) 男子 m 人
assert sp.solve(60 * m + 69 * (36 - m) - 64 * 36, m) == [20]
nn = sp.Symbol("nn")                                            # (6) 真ん中の数 nn
assert sp.solve((nn - 1) * (nn + 1) - (4 * nn + 11), nn) == [-2, 6]
assert 5 * 7 == 4 * 6 + 11
hands = list(product("GCP", repeat=3))                          # (7) じゃんけん
beats = {"G": "C", "C": "P", "P": "G"}


def one_winner(h):
    if len(set(h)) != 2:
        return False
    s1, s2 = sorted(set(h))
    w = s1 if beats[s1] == s2 else s2
    return h.count(w) == 1


assert len(hands) == 27 and F(sum(map(one_winner, hands)), 27) == F(1, 3)
assert F(300 * 200, 15) == 4000                                 # (8) 標本調査（印をつける）
freq = {(10, 14): 2, (14, 18): 5, (18, 22): 7, (22, 26): 4, (26, 30): 2}  # (9)
assert sum(freq.values()) == 20
cum = 0
for (lo, hi), n in freq.items():                                # 10番目・11番目がふくまれる階級
    if cum < 10 and cum + n >= 11:
        med_cls = (lo, hi)
    cum += n
assert med_cls == (18, 22)
assert F(sum(F(lo + hi, 2) * n for (lo, hi), n in freq.items()), 20) == F(198, 10)
fx = lambda t: -F(1, 2) * t ** 2                               # (10) y＝−½x²、−4≦x≦2
vals = [fx(F(t, 10)) for t in range(-40, 21)]
assert min(vals) == -8 and max(vals) == 0
# (12) 1辺16cmの正三角形、BD＝6cm：座標で検算
B12, C12, A12 = sp.Point(0, 0), sp.Point(16, 0), sp.Point(8, 8 * sp.sqrt(3))
assert A12.distance(B12) == 16 and A12.distance(C12) == 16
assert A12.distance(sp.Point(6, 0)) == 14
assert 14 not in (2 * sp.sqrt(7), 4 * sp.sqrt(7))               # ①（2√7）・③（4√7）と別の答え

TAG = "尚志館　令和9年度 予想問題④"


def header(title, page=None):
    return _header(title, page).replace("尚志館　令和8年度　本試験", TAG)


# ================= 図 =================
def _p(c, r, deg):
    t = math.radians(deg)
    return (c[0] + r * math.cos(t), c[1] - r * math.sin(t))


def _ang(p, q):
    return math.degrees(math.atan2(-(q[1] - p[1]), q[0] - p[0]))


def arc(c, r, a1, a2, col="#000"):
    """c を中心に、方向 a1 から反時計回りに a2 までの弧（数学の角度・度）"""
    d = (a2 - a1) % 360
    p1, p2 = _p(c, r, a1), _p(c, r, a1 + d)
    return (f'<path d="M{p1[0]:.1f} {p1[1]:.1f} A{r} {r} 0 {1 if d > 180 else 0} 0 {p2[0]:.1f} {p2[1]:.1f}" '
            f'fill="none" stroke="{col}" stroke-width="1"/>')


def angle_mark(v, p, q, r, lab, dist, col="#000", cls="sm"):
    """頂点 v で、半直線 vp・vq の間（小さいほう）の角の印とラベル"""
    a1, a2 = _ang(v, p), _ang(v, q)
    if (a2 - a1) % 360 > 180:
        a1, a2 = a2, a1
    mid = a1 + ((a2 - a1) % 360) / 2
    lp = _p(v, dist, mid)
    return arc(v, r, a1, a2, col) + T(lp[0], lp[1] + 4, lab, cls)


def _angle_at(v, p, q):
    u1 = (p[0] - v[0], p[1] - v[1])
    u2 = (q[0] - v[0], q[1] - v[1])
    c = (u1[0] * u2[0] + u1[1] * u2[1]) / (math.hypot(*u1) * math.hypot(*u2))
    return math.degrees(math.acos(c))


CIRC = dict(A=105, B=214, C=326)              # 円周上の位置（中心角の向き・度）
_O, _R = (110, 104), 90
_P = {k: _p(_O, _R, d) for k, d in CIRC.items()}
# (11) の図を座標で検算：∠OBC＝34° → ∠BOC＝112°、∠BAC＝56°
assert abs(_angle_at(_P["B"], _O, _P["C"]) - 34) < 1e-9
assert abs(_angle_at(_P["C"], _O, _P["B"]) - 34) < 1e-9
assert abs(_angle_at(_O, _P["B"], _P["C"]) - 112) < 1e-9
assert abs(_angle_at(_P["A"], _P["B"], _P["C"]) - 56) < 1e-9


def circle_svg():
    """(11) 3点A、B、Cは円Oの周上。∠OBC＝34°、∠BAC＝x"""
    A_, B_, C_, O_ = _P["A"], _P["B"], _P["C"], _O
    s = f'<circle cx="{_O[0]}" cy="{_O[1]}" r="{_R}" fill="none" stroke="#000" stroke-width="1"/>'
    s += L(A_, B_) + L(A_, C_) + L(B_, C_) + L(O_, B_) + L(O_, C_)
    s += dot(O_, 1.8)
    s += T(A_[0] - 2, A_[1] - 6, "A") + T(B_[0] - 9, B_[1] + 10, "B") + T(C_[0] + 9, C_[1] + 10, "C")
    s += T(O_[0], O_[1] - 8, "O", "sm")
    s += angle_mark(B_, O_, C_, 16, "", 34) + T(B_[0] + 34, B_[1] - 3, "34°", "sm")   # 角の中で線にかからない位置
    s += angle_mark(A_, B_, C_, 18, '<tspan class="ax">x</tspan>', 30)
    c = angle_mark(C_, O_, B_, 16, "", 34, "#c00") + T(C_[0] - 37, C_[1] - 3, "34°", "sm")
    c += angle_mark(O_, B_, C_, 10, "112°", 24, "#c00")
    return svg(224, 210, s + f'<g class="cons" fill="#c00">{c}</g>')


def tri_svg(side=16, bd=6, S=9.75):
    """(12) 1辺16cmの正三角形ABC、BD＝6cm（Mは答えだけ）"""
    h = side / 2 * math.sqrt(3) * S
    B_, C_ = (34, 16 + h), (34 + side * S, 16 + h)
    A_, D_, M_ = (34 + side / 2 * S, 16), (34 + bd * S, 16 + h), (34 + side / 2 * S, 16 + h)
    s = f'<polygon points="{A_[0]:.1f},{A_[1]:.1f} {B_[0]:.1f},{B_[1]:.1f} {C_[0]:.1f},{C_[1]:.1f}" fill="none" stroke="#000" stroke-width="1.2"/>'
    s += L(A_, D_) + dot(D_, 1.8)
    s += T(A_[0], A_[1] - 4, "A") + T(B_[0] - 9, B_[1] + 5, "B") + T(C_[0] + 9, C_[1] + 5, "C") + T(D_[0], D_[1] + 15, "D")
    s += T((A_[0] + B_[0]) / 2 - 8, (A_[1] + B_[1]) / 2, f"{side}cm", "sm", "end")
    yb = B_[1] + 22
    s += L((B_[0], yb), (D_[0], yb), 0.7) + L((B_[0], yb - 4), (B_[0], yb + 4), 0.7) + L((D_[0], yb - 4), (D_[0], yb + 4), 0.7)
    s += T((B_[0] + D_[0]) / 2, yb + 13, f"{bd}cm", "sm")
    c = L(A_, M_, 0.9, True, "#c00") + right_mark(M_, (1, 0), (0, -1), 6).replace('stroke="#000"', 'stroke="#c00"')
    c += T(M_[0] + 1, M_[1] + 15, "M", "sm")
    return svg(C_[0] + 24, yb + 18, s + f'<g class="cons">{c}</g>')


def freq_table():
    rows = "".join(f"<tr><td>{lo}以上 〜 {hi}未満</td><td>{n}</td></tr>" for (lo, hi), n in freq.items())
    return ('<table class="tb"><tr><th>記録（m）</th><th>度数（人）</th></tr>' + rows +
            '<tr><td>合計</td><td>20</td></tr></table>')


# ================= 大問1 =================
def d1():
    c = [Q("(1)", r"$2027-8\times126$", W(r"かけ算が先　$2027-1008$"), A("1019"), 44),
         Q("(2)", r"$\dfrac56+\dfrac38-\dfrac23$",
           W(r"分母を24にそろえる　$\dfrac{20}{24}+\dfrac{9}{24}-\dfrac{16}{24}$"), A(r"$\dfrac{13}{24}$"), 44),
         Q("(3)", r"$\dfrac{3x+2y}{4}-\dfrac{2x-y}{6}$",
           W(r"分母を12にそろえる<br>$\dfrac{3(3x+2y)-2(2x-y)}{12}=\dfrac{9x+6y-4x+2y}{12}$<br>（ひく分数の分子はかっこをつけて分配）"),
           A(r"$\dfrac{5x+8y}{12}$"), 44),
         Q("(4)", r"$(-3ab^2)^2\div6a^3b\times(-2a)$",
           W(r"$(-3ab^2)^2=9a^2b^4$<br>$9a^2b^4\times\dfrac{1}{6a^3b}\times(-2a)=-\dfrac{18a^3b^4}{6a^3b}$"), A(r"$-3b^3$"), 44),
         Q("(5)", r"$\sqrt{98}-\dfrac{12}{\sqrt2}+\sqrt8$",
           W(r"$\sqrt{98}=7\sqrt2$、$\dfrac{12}{\sqrt2}=\dfrac{12\sqrt2}{2}=6\sqrt2$、$\sqrt8=2\sqrt2$<br>$7\sqrt2-6\sqrt2+2\sqrt2$"),
           A(r"$3\sqrt2$"), 44),
         Q("(6)", r"$(x+6)(x-2)-(x+3)^2$",
           W(r"$(x^2+4x-12)-(x^2+6x+9)$<br>$=x^2+4x-12-x^2-6x-9$<br>（ひく式はかっこをつけたまま展開してから、符号を変える）"),
           A(r"$-2x-21$"), 44)]
    return f"""<section class="page">{header("大問1　計算")}
<div class="lead">次の(1)〜(6)の計算をしなさい。</div>
<div class="grid2">{"".join(c)}</div>
</section>"""


# ================= 大問2 =================
def d2():
    p1 = [Q("(1)", r"2次方程式 $x^2+ax-12=0$ の1つの解が $-3$ である。このとき、$a$ の値と他の解を求めなさい。",
            W(r"$x=-3$ を代入する　$9-3a-12=0$　$-3a=3$　$a=-1$<br>"
              r"もとの式は　$x^2-x-12=0$　$(x+3)(x-4)=0$　$x=-3,\ 4$"),
            r"$a=$" + A(r"$-1$", "w20") + "　他の解" + A(r"$x=4$", "w20"), 40),
          Q("(2)", r"$x=\sqrt3+1$、$y=\sqrt3-1$ のとき、$x^2+xy+y^2$ の値を求めなさい。",
            W(r"$x+y=2\sqrt3$、$xy=(\sqrt3+1)(\sqrt3-1)=3-1=2$<br>"
              r"$x^2+xy+y^2=(x+y)^2-xy$ と変形してから代入する　$(2\sqrt3)^2-2=12-2$"), A("10"), 40),
          Q("(3)", r"$\sqrt{126n}$ が整数となるような、最も小さい自然数 $n$ の値を求めなさい。",
            W(r"$126n=2\times3^2\times7\times n$。2と7が1つずつ足りない<br>"
              r"$n=2\times7=14$ のとき　$126\times14=1764=42^2$"), A(r"$n=14$"), 40),
          Q("(4)", r"比例式 $3:8=x:(x+20)$ を満たす $x$ の値を求めなさい。",
            W(r"外側の項の積＝内側の項の積　$3(x+20)=8x$<br>"
              r"$3x+60=8x$　$-5x=-60$"), A(r"$x=12$"), 40)]
    p2 = [Q("(5)", "あるクラスの生徒36人が数学のテストを受けたところ、クラス全体の平均点は64点、男子の平均点は60点、女子の平均点は69点であった。このクラスの男子の人数を求めなさい。",
            W(r"男子を $x$ 人とすると、女子は $(36-x)$ 人。合計点（＝平均点×人数）で式をつくる<br>"
              r"$60x+69(36-x)=64\times36$　$60x+2484-69x=2304$　$-9x=-180$　$x=20$"),
            A("20人"), 36),
          Q("(6)", "連続する3つの自然数がある。最も小さい数と最も大きい数の積が、真ん中の数の4倍より11大きいとき、この3つの自然数を求めなさい。",
            W(r"真ん中の数を $n$ とすると、3つの数は $n-1,\ n,\ n+1$<br>"
              r"$(n-1)(n+1)=4n+11$　$n^2-4n-12=0$　$(n+2)(n-6)=0$　$n=-2,\ 6$<br>"
              r"$n$ は自然数なので　$n=6$（$n=-2$ は問題にあわない）"),
            A("5、6、7"), 36),
          Q("(7)", "A、B、Cの3人が1回だけじゃんけんをするとき、1人だけが勝つ確率を求めなさい。ただし、3人とも、グー、チョキ、パーのどれを出すことも同様に確からしいものとする。",
            W(r"3人の手の出し方は全部で　$3\times3\times3=27$（通り）<br>"
              r"1人だけが勝つのは、勝つ人がA・B・Cの3通り、勝つ手がグー・チョキ・パーの3通りで<br>$3\times3=9$（通り）　確率は　$\dfrac{9}{27}$"),
            A(r"$\dfrac13$"), 36),
          Q("(8)", "倉庫に同じ形のねじがたくさんある。その中から300本を取り出して印をつけ、倉庫にもどしてよく混ぜた。その後、無作為に200本を取り出したところ、印のついたねじが15本ふくまれていた。倉庫のねじは全部でおよそ何本と推定できるか。",
            W(r"取り出した200本のうち印つきは15本。倉庫全体でも 印つき：全体＝15：200 と考える<br>"
              r"全体を $x$ 本とすると　$300:x=15:200$　$15x=60000$　$x=4000$"), A("およそ4000本"), 36)]
    p3 = [fq("(9)", "右の度数分布表は、ある中学校の3年生20人のハンドボール投げの記録をまとめたものである。中央値がふくまれる階級を答えなさい。また、度数分布表から平均値を求めなさい。",
             W(r"中央値は小さいほうから10番目と11番目の平均。2＋5＝7、7＋7＝14 なので、どちらも18m以上22m未満の階級<br>"
               r"平均値＝（階級値×度数）の合計÷度数の合計<br>"
               r"$(12\times2+16\times5+20\times7+24\times4+28\times2)\div20$<br>$=396\div20=19.8$"),
             "中央値の階級" + A("18m以上22m未満", "w30") + "<br>平均値" + A("19.8m", "w20"), freq_table(), 20),
          Q("(10)", r"関数 $y=-\dfrac12x^2$ について、$x$ の変域が $-4\leqq x\leqq2$ のとき、$y$ の変域を求めなさい。",
            W(r"$x=0$ が変域にふくまれるので、$y$ の最大値は $x=0$ のときの $0$<br>"
              r"最小値は、絶対値が大きい $x=-4$ のとき　$y=-\dfrac12\times16=-8$（$x=2$ のときは $y=-2$）"),
            A(r"$-8\leqq y\leqq0$"), 30),
          fq("(11)", r"右の図で、3点A、B、Cは円Oの周上の点である。∠OBC＝34°のとき、∠BAC＝$x$ の大きさを求めなさい。",
             W(r"OB＝OC（半径）なので△OBCは二等辺三角形　∠OCB＝34°<br>"
               r"∠BOC＝$180^\circ-34^\circ\times2=112^\circ$<br>"
               r"$x$ は弧BCに対する円周角なので、中心角∠BOCの半分　$x=112^\circ\div2$"),
             A(r"$56^\circ$", "w20"), circle_svg(), 26),
          fq("(12)", "右の図のように、1辺の長さが16cmの正三角形ABCの辺BC上に、BD＝6cmとなる点Dをとる。このとき、線分ADの長さを求めなさい。",
             W(r"AからBCに垂線AMをひくと、MはBCの中点で BM＝8cm、DM＝$8-6=2$cm<br>"
               r"AM＝$16\times\dfrac{\sqrt3}{2}=8\sqrt3$cm（30°・60°・90°の直角三角形）<br>"
               r"△ADMで三平方の定理より　AD＝$\sqrt{(8\sqrt3)^2+2^2}=\sqrt{192+4}=\sqrt{196}$"),
             A("14cm", "w20"), tri_svg(), 26)]
    return f"""<section class="page">{header("大問2　小問集合", "1")}
<div class="lead">次の(1)〜(12)の各問いに答えなさい。</div>
{"".join(p1)}
</section>
<section class="page">{header("大問2　小問集合", "2")}
{"".join(p2)}
</section>
<section class="page">{header("大問2　小問集合", "3")}
{"".join(p3)}
</section>"""


NAME = "c3_shishikan_yosou4"
EXTRA_CSS = (".no { margin-right:1mm; }"                      # (10)〜(12) の番号と問題文がくっつかないように
             ".mondai .ans .katex { visibility:hidden; }")    # 問題で答えの √ の線が残らないように


def page_html(body, mode):
    h = build(body, mode).replace("</style>", EXTRA_CSS + "</style>", 1)
    # KaTeX のフォント（KaTeX_Math など）を、どの組版でも確実に読むように文書の中にも入れる
    kcss = (pathlib.Path(str(KATEX)) / "katex.min.css").read_text(encoding="utf-8")
    kcss = kcss.replace("url(fonts/", f"url(file://{KATEX}/fonts/")
    h = h.replace("<style>", f"<style>{kcss}</style><style>", 1)
    if mode == "mondai":                                         # 答えだけの図（.cons）は問題から取りのぞく
        h = re.sub(r'<g class="cons"[^>]*>.*?</g>', "", h, flags=re.S)
    return h

if __name__ == "__main__":
    from playwright.sync_api import sync_playwright
    body = d1() + d2()
    with sync_playwright() as pw:
        br = pw.chromium.launch()
        for mode, suffix in [("mondai", ""), ("kaitou", "_ans")]:
            hp = pathlib.Path(f"/tmp/{NAME}_{mode}.html")
            hp.write_text(page_html(body, mode), encoding="utf-8")
            pg = br.new_page(viewport={"width": 794, "height": 1123})
            pg.goto(f"file://{hp}")
            pg.wait_for_selector("body[data-done]")
            pg.evaluate("document.fonts.ready")
            bad = pg.evaluate("""() => { const r = []; document.querySelectorAll('.page').forEach((p, i) => {
                if (p.scrollHeight > p.clientHeight + 1) r.push('ページ' + (i + 1) + ' はみ出し ' + (p.scrollHeight - p.clientHeight) + 'px'); }); return r; }""")
            if bad:
                print("!!", NAME + suffix, bad)
            pg.pdf(path=str(OUT / f"{NAME}{suffix}.pdf"), format="A4", print_background=True, prefer_css_page_size=True)
            pg.close()
            print("書き出し:", f"{NAME}{suffix}.pdf")
        br.close()
