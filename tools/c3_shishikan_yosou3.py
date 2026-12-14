"""尚志館高等学校 入試（数学）大問1・大問2 の「別バージョン」③（予想問題③）。A4 4ページ。
予想問題②の3〜5ページ目（大問1 計算・大問2 小問集合）と同じ型で、数・場面を変えた新しい問題。
予想問題①で中3後半組が苦手だった「√(an) が整数になる n」「標本調査」「正三角形と三平方の定理」を
小問集合の中にそれぞれ1問ずつ入れた（(3)・(8)・(12)）。
  1ページ目  大問1 計算（6問）
  2〜4ページ目 大問2 小問集合（12問）
問題（pdf/c3_shishikan_yosou3.pdf）と、問題に赤字で答え・解説を書き込んだ「解答・解説」（_ans.pdf）。
サイトでは「尚志館入試過去問」のタブの「小問集合（大問1・大問2）」。test の id は shi-yosou3。

実行：cd tools && python3 c3_shishikan_yosou3.py
"""
from fractions import Fraction as F
from itertools import permutations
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
assert 2027 - 9 * 125 == 902
assert F(2, 3) - F(7, 8) + F(5, 6) == F(5, 8)
assert sp.simplify((4 * x - y) / 6 - (2 * x - 3 * y) / 9 - (8 * x + 3 * y) / 18) == 0
assert sp.simplify((-4 * a ** 2 * b) ** 2 / (8 * a ** 3 * b) * (-b) - (-2 * a * b ** 2)) == 0
assert sp.nsimplify(sp.sqrt(75) - 9 / sp.sqrt(3) + sp.sqrt(12)) == 4 * sp.sqrt(3)
assert sp.expand((x + 4) * (x - 4) - (x - 2) ** 2) == 4 * x - 20
# 大問2
sol = sp.solve(2 * x ** 2 - 5 * x + 1, x)                       # (1) 解の公式
assert set(sol) == {(5 + sp.sqrt(17)) / 4, (5 - sp.sqrt(17)) / 4}
xv, yv = 2 + sp.sqrt(3), 2 - sp.sqrt(3)                         # (2)
assert sp.expand(xv ** 2 * yv + xv * yv ** 2) == 4
assert min_n(150) == 6 and math.isqrt(150 * 6) == 30            # (3)
assert 150 not in (18, 60, 108, 24)                             # ①・②と同じ問題ではない
fr = sp.sqrt(30) - 5                                            # (4) √30 の小数部分
assert 5 < math.sqrt(30) < 6 and sp.expand(fr * (fr + 10)) == 5
sol5 = sp.solve([x + y - 15, 120 * x + 80 * y - 1520], [x, y])  # (5)
assert sol5 == {x: 8, y: 7}
assert sp.solve(x / 60 + (2400 - x) / sp.Integer(150) - 25, x) == [900]  # (6)
nums = [10 * p + q for p, q in permutations(range(1, 6), 2)]   # (7)
assert len(nums) == 20 and F(sum(n % 3 == 0 for n in nums), 20) == F(2, 5)
assert F(120, 6) * (70 - 6) == 1280                             # (8) 標本調査
freq = {(0, 5): 4, (5, 10): 10, (10, 15): 14, (15, 20): 8, (20, 25): 4}  # (9)
assert sum(freq.values()) == 40 and F(freq[(10, 15)], 40) == F(35, 100)
mode_cls = max(freq, key=freq.get)
assert F(sum(mode_cls), 2) == F(25, 2)
av = sp.Symbol("av")                                            # (10)
assert sp.solve((av * 3 ** 2 - av * 1 ** 2) / (3 - 1) - 12, av) == [3]
# (12) 1辺12cmの正三角形、BD＝4cm：座標で検算
B12, C12, A12 = sp.Point(0, 0), sp.Point(12, 0), sp.Point(6, 6 * sp.sqrt(3))
assert A12.distance(B12) == 12 and A12.distance(C12) == 12
assert A12.distance(sp.Point(4, 0)) == 4 * sp.sqrt(7)
assert 4 * sp.sqrt(7) != 2 * sp.sqrt(7)                        # ①（1辺6・BD＝2 → 2√7）と別の答え

TAG = "尚志館　令和9年度 予想問題③"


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


CIRC = dict(A=150, B=226, C=346, D=46)       # 円周上の位置（中心角の向き・度）


def _inter(p1, p2, p3, p4):
    (x1, y1), (x2, y2), (x3, y3), (x4, y4) = p1, p2, p3, p4
    den = (x1 - x2) * (y3 - y4) - (y1 - y2) * (x3 - x4)
    t = ((x1 - x3) * (y3 - y4) - (y1 - y3) * (x3 - x4)) / den
    return (x1 + t * (x2 - x1), y1 + t * (y2 - y1))


def _angle_at(v, p, q):
    u1 = (p[0] - v[0], p[1] - v[1])
    u2 = (q[0] - v[0], q[1] - v[1])
    c = (u1[0] * u2[0] + u1[1] * u2[1]) / (math.hypot(*u1) * math.hypot(*u2))
    return math.degrees(math.acos(c))


# (11) の図を座標で検算：∠ACB＝38°、∠DAC＝30° → ∠AEB＝68°
_O, _R = (100, 96), 80
_P = {k: _p(_O, _R, d) for k, d in CIRC.items()}
_E = _inter(_P["A"], _P["C"], _P["B"], _P["D"])
assert abs(_angle_at(_P["C"], _P["A"], _P["B"]) - 38) < 1e-9
assert abs(_angle_at(_P["A"], _P["D"], _P["C"]) - 30) < 1e-9
assert abs(_angle_at(_P["B"], _P["D"], _P["C"]) - 30) < 1e-9       # ∠DBC＝∠DAC
assert abs(_angle_at(_P["D"], _P["A"], _P["B"]) - 38) < 1e-9       # ∠ADB＝∠ACB
assert abs(_angle_at(_E, _P["A"], _P["B"]) - 68) < 1e-9


def circle_svg():
    """(11) 4点A、B、C、Dは円周上。ACとBDの交点E。∠ACB＝38°、∠DAC＝30°、∠AEB＝x"""
    A_, B_, C_, D_, E_ = _P["A"], _P["B"], _P["C"], _P["D"], _E
    s = f'<circle cx="{_O[0]}" cy="{_O[1]}" r="{_R}" fill="none" stroke="#000" stroke-width="1"/>'
    s += L(A_, C_) + L(B_, D_) + L(B_, C_) + L(A_, D_)
    s += dot(E_, 1.6)
    s += T(A_[0] - 9, A_[1] - 2, "A") + T(B_[0] - 7, B_[1] + 13, "B") + T(C_[0] + 10, C_[1] + 6, "C") + T(D_[0] + 6, D_[1] - 5, "D")
    s += T(E_[0] + 2, E_[1] + 17, "E", "sm")
    s += angle_mark(C_, A_, B_, 24, "38°", 46)
    s += angle_mark(A_, D_, C_, 24, "30°", 50)
    s += angle_mark(E_, A_, B_, 12, '<tspan class="ax">x</tspan>', 23)
    c = angle_mark(B_, D_, C_, 22, "30°", 48, "#c00")
    c += angle_mark(D_, A_, B_, 20, "38°", 46, "#c00")
    return svg(204, 192, s + f'<g class="cons" fill="#c00">{c}</g>')


def tri12_svg(S=13):
    """(12) 1辺12cmの正三角形ABC、BD＝4cm（Mは答えだけ）"""
    h = 6 * math.sqrt(3) * S
    B_, C_ = (34, 16 + h), (34 + 12 * S, 16 + h)
    A_, D_, M_ = (34 + 6 * S, 16), (34 + 4 * S, 16 + h), (34 + 6 * S, 16 + h)
    s = f'<polygon points="{A_[0]:.1f},{A_[1]:.1f} {B_[0]:.1f},{B_[1]:.1f} {C_[0]:.1f},{C_[1]:.1f}" fill="none" stroke="#000" stroke-width="1.2"/>'
    s += L(A_, D_) + dot(D_, 1.8)
    s += T(A_[0], A_[1] - 4, "A") + T(B_[0] - 9, B_[1] + 5, "B") + T(C_[0] + 9, C_[1] + 5, "C") + T(D_[0], D_[1] + 15, "D")
    s += T((A_[0] + B_[0]) / 2 - 8, (A_[1] + B_[1]) / 2, "12cm", "sm", "end")
    yb = B_[1] + 22
    s += L((B_[0], yb), (D_[0], yb), 0.7) + L((B_[0], yb - 4), (B_[0], yb + 4), 0.7) + L((D_[0], yb - 4), (D_[0], yb + 4), 0.7)
    s += T((B_[0] + D_[0]) / 2, yb + 13, "4cm", "sm")
    c = L(A_, M_, 0.9, True, "#c00") + right_mark(M_, (1, 0), (0, -1), 6).replace('stroke="#000"', 'stroke="#c00"')
    c += T(M_[0] + 1, M_[1] + 15, "M", "sm")
    return svg(C_[0] + 24, yb + 18, s + f'<g class="cons">{c}</g>')


def freq_table():
    rows = "".join(f"<tr><td>{lo}以上 〜 {hi}未満</td><td>{n}</td></tr>" for (lo, hi), n in freq.items())
    return ('<table class="tb"><tr><th>通学時間（分）</th><th>度数（人）</th></tr>' + rows +
            '<tr><td>合計</td><td>40</td></tr></table>')


# ================= 大問1 =================
def d1():
    c = [Q("(1)", r"$2027-9\times125$", W(r"かけ算が先　$2027-1125$"), A("902"), 44),
         Q("(2)", r"$\dfrac23-\dfrac78+\dfrac56$",
           W(r"分母を24にそろえる　$\dfrac{16}{24}-\dfrac{21}{24}+\dfrac{20}{24}=\dfrac{15}{24}$<br>約分する"), A(r"$\dfrac58$"), 44),
         Q("(3)", r"$\dfrac{4x-y}{6}-\dfrac{2x-3y}{9}$",
           W(r"分母を18にそろえる<br>$\dfrac{3(4x-y)-2(2x-3y)}{18}=\dfrac{12x-3y-4x+6y}{18}$<br>（ひく分数の分子はかっこをつけて分配）"),
           A(r"$\dfrac{8x+3y}{18}$"), 44),
         Q("(4)", r"$(-4a^2b)^2\div8a^3b\times(-b)$",
           W(r"$(-4a^2b)^2=16a^4b^2$<br>$16a^4b^2\times\dfrac{1}{8a^3b}\times(-b)=-\dfrac{16a^4b^3}{8a^3b}$"), A(r"$-2ab^2$"), 44),
         Q("(5)", r"$\sqrt{75}-\dfrac9{\sqrt3}+\sqrt{12}$",
           W(r"$\sqrt{75}=5\sqrt3$、$\dfrac9{\sqrt3}=\dfrac{9\sqrt3}{3}=3\sqrt3$、$\sqrt{12}=2\sqrt3$<br>$5\sqrt3-3\sqrt3+2\sqrt3$"),
           A(r"$4\sqrt3$"), 44),
         Q("(6)", r"$(x+4)(x-4)-(x-2)^2$",
           W(r"$(x^2-16)-(x^2-4x+4)$<br>$=x^2-16-x^2+4x-4$<br>（ひく式はかっこをつけたまま展開してから、符号を変える）"),
           A(r"$4x-20$"), 44)]
    return f"""<section class="page">{header("大問1　計算")}
<div class="lead">次の(1)〜(6)の計算をしなさい。</div>
<div class="grid2">{"".join(c)}</div>
</section>"""


# ================= 大問2 =================
def d2():
    p1 = [Q("(1)", r"2次方程式 $2x^2-5x+1=0$ を解きなさい。",
            W(r"因数分解できないので解の公式　$x=\dfrac{-b\pm\sqrt{b^2-4ac}}{2a}$ に $a=2,\ b=-5,\ c=1$ を代入<br>"
              r"$x=\dfrac{5\pm\sqrt{25-8}}{4}=\dfrac{5\pm\sqrt{17}}{4}$"), A(r"$x=\dfrac{5\pm\sqrt{17}}{4}$"), 40),
          Q("(2)", r"$x=2+\sqrt3$、$y=2-\sqrt3$ のとき、$x^2y+xy^2$ の値を求めなさい。",
            W(r"$x^2y+xy^2=xy(x+y)$ と因数分解してから代入する<br>"
              r"$xy=(2+\sqrt3)(2-\sqrt3)=4-3=1$、$x+y=4$ なので　$1\times4$"), A("4"), 40),
          Q("(3)", r"$\sqrt{150n}$ が整数となるような、最も小さい自然数 $n$ の値を求めなさい。",
            W(r"$150n=2\times3\times5^2\times n$。2と3が1つずつ足りない<br>"
              r"$n=2\times3=6$ のとき　$150\times6=900=30^2$"), A(r"$n=6$"), 40),
          Q("(4)", r"$\sqrt{30}$ の小数部分を $a$ とするとき、$a(a+10)$ の値を求めなさい。",
            W(r"$\sqrt{25}\lt\sqrt{30}\lt\sqrt{36}$ より　$5\lt\sqrt{30}\lt6$。整数部分は5なので　$a=\sqrt{30}-5$<br>"
              r"$a+10=\sqrt{30}+5$　$a(a+10)=(\sqrt{30}-5)(\sqrt{30}+5)=30-25$"), A("5"), 40)]
    p2 = [Q("(5)", "1個120円のりんごと1個80円のみかんを合わせて15個買ったところ、代金の合計は1520円であった。りんごとみかんを、それぞれ何個買ったか求めなさい。",
            W(r"りんごを $x$ 個、みかんを $y$ 個とすると　$\begin{cases}x+y=15\\ 120x+80y=1520\end{cases}$<br>"
              r"下の式を40でわって $3x+2y=38$。上の式×2をひくと　$x=38-30=8$、$y=15-8=7$"),
            "りんご" + A("8個", "w20") + "　みかん" + A("7個", "w20"), 36),
          Q("(6)", "家から2400m離れた駅まで行くのに、はじめは分速60mで歩き、途中から分速150mで走ったところ、全体で25分かかった。歩いた道のりを求めなさい。",
            W(r"歩いた道のりを $x$ m とすると、走った道のりは $(2400-x)$ m。かかった時間（＝道のり÷速さ）で式をつくる<br>"
              r"$\dfrac{x}{60}+\dfrac{2400-x}{150}=25$　両辺に300をかけて　$5x+2(2400-x)=7500$　$3x=2700$　$x=900$"),
            A("900m"), 36),
          Q("(7)", "1、2、3、4、5の数字が1つずつ書かれた5枚のカードがある。このカードをよくきって1枚ずつ続けて2枚取り出し、1枚目を十の位、2枚目を一の位として2けたの整数をつくる。この整数が3の倍数になる確率を求めなさい。",
            W(r"できる整数は全部で　$5\times4=20$（通り）<br>"
              r"3の倍数（各位の数の和が3の倍数）：12、15、21、24、42、45、51、54 の8通り　$\dfrac{8}{20}$"), A(r"$\dfrac25$"), 36),
          Q("(8)", "箱の中に白い玉がたくさん入っている。この箱に、白い玉と同じ大きさの赤い玉を120個入れ、よく混ぜた後、70個の玉を無作為に取り出したところ、赤い玉が6個ふくまれていた。箱の中の白い玉は、およそ何個と推定できるか。",
            W(r"取り出した70個のうち、赤い玉6個、白い玉64個。箱の中でも 赤：白＝6：64＝3：32 と考える<br>"
              r"白い玉を $x$ 個とすると　$120:x=3:32$　$3x=3840$　$x=1280$"), A("およそ1280個"), 36)]
    p3 = [fq("(9)", "右の度数分布表は、ある中学校の3年生40人の通学時間をまとめたものである。10分以上15分未満の階級の相対度数と、最頻値を求めなさい。",
             W(r"相対度数＝その階級の度数÷度数の合計　$14\div40=0.35$<br>"
               r"最頻値は、度数がもっとも多い階級（10分以上15分未満・14人）の階級値　$(10+15)\div2=12.5$"),
             "相対度数" + A("0.35", "w20") + "　最頻値" + A("12.5分", "w20"), freq_table(), 20),
          Q("(10)", r"関数 $y=ax^2$ について、$x$ の値が1から3まで増加するときの変化の割合が12であった。$a$ の値を求めなさい。",
            W(r"$x=1$ のとき $y=a$、$x=3$ のとき $y=9a$<br>"
              r"変化の割合＝$\dfrac{y\text{の増加量}}{x\text{の増加量}}=\dfrac{9a-a}{3-1}=4a$　$4a=12$"), A(r"$a=3$"), 30),
          fq("(11)", r"右の図で、4点A、B、C、Dは1つの円の周上の点であり、線分ACとBDの交点をEとする。∠ACB＝38°、∠DAC＝30°のとき、∠AEB＝$x$ の大きさを求めなさい。",
             W(r"∠DBCと∠DACは、どちらも弧DCに対する円周角なので　∠DBC＝30°<br>"
               r"$x$ は△EBCの外角なので　$x=$∠EBC＋∠ECB＝$30^\circ+38^\circ$<br>"
               r"（∠ADB＝∠ACB＝38° として、△AEDの外角で考えてもよい）"),
             A(r"$68^\circ$", "w20"), circle_svg(), 26),
          fq("(12)", "右の図のように、1辺の長さが12cmの正三角形ABCの辺BC上に、BD＝4cmとなる点Dをとる。このとき、線分ADの長さを求めなさい。",
             W(r"AからBCに垂線AMをひくと、MはBCの中点で BM＝6cm、DM＝$6-4=2$cm<br>"
               r"AM＝$12\times\dfrac{\sqrt3}{2}=6\sqrt3$cm（30°・60°・90°の直角三角形）<br>"
               r"△ADMで三平方の定理より　AD＝$\sqrt{(6\sqrt3)^2+2^2}=\sqrt{108+4}=\sqrt{112}$"),
             A(r"$4\sqrt7$ cm", "w20"), tri12_svg(), 26)]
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


NAME = "c3_shishikan_yosou3"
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
