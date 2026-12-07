"""尚志館高等学校 入試（数学）大問1・大問2 の「別バージョン」（予想問題①）。A4 4ページ。
令和3〜8年度の大問1（計算6問）・大問2（小問集合）の出題の型をそろえて、数値・場面を変えた類題にした。
問題（pdf/c3_shishikan_yosou1.pdf）と、問題に赤字で答え・解説を書き込んだ「解答・解説」（_ans.pdf）。
サイトでは「尚志館入試過去問」のタブの「小問集合（大問1・大問2）」に入れる。test の id は shi-yosou1（令和9年度 予想問題①）。

  1ページ目  大問1 計算（6問）
  2〜4ページ目 大問2 小問集合（12問）

実行：cd tools && python3 c3_shishikan_yosou1.py
"""
from fractions import Fraction as F
from itertools import product
import math
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from c3_jitsu_test import A, W, Q, OUT  # noqa: E402
from c3_jitsu2_test import build, _arc  # noqa: E402
from c3_jitsu3_test import T, L, right_mark  # noqa: E402
from c3_shishikan_r8 import header as _header, svg, dot  # noqa: E402

# ================= 答えの確認 =================
# 大問1
assert 2027 - 6 * 128 == 1259
assert F(5, 6) - F(3, 4) + F(1, 3) == F(5, 12)
for a in range(-3, 4):
    for b in range(-3, 4):
        assert F(2 * a + b, 3) - F(a - b, 2) == F(a + 5 * b, 6)
        if a and b:
            assert F(12 * a ** 3 * b ** 2, (-2 * a * b) ** 2) * (-b) == -3 * a * b
s3 = math.sqrt(3)
assert abs(math.sqrt(48) - 3 * s3 + 6 / s3 - 3 * s3) < 1e-12
assert all((x + 5) ** 2 - (x + 2) * (x + 8) == 9 for x in range(-5, 6))
# 大問2
assert all((x - 2) ** 2 + 5 * (x - 2) - 6 == 0 for x in (-4, 3))
x2 = math.sqrt(7) + 3
assert abs(x2 ** 2 - 6 * x2 + 9 - 7) < 1e-9
assert 3 * 3 * 5 == 45 < 49 == 7 * 7
assert min(n for n in range(1, 100) if math.isqrt(24 * n) ** 2 == 24 * n) == 6
assert min(n for n in range(100, 1000) if n % 8 == 3 and n % 12 == 3) == 123
a_, b_ = 3, 1
assert a_ * 2 + b_ * 1 == 7 and b_ * 2 - a_ * 1 == -1
boys = 300
assert F(5, 100) * boys - F(4, 100) * (600 - boys) == 3 and boys * F(105, 100) == 315
dice = [(a, b) for a, b in product(range(1, 7), repeat=2) if a * b % 6 == 0]
assert F(len(dice), 36) == F(5, 12)
data = [3, 5, 6, 8, 9, 10, 12, 14, 15, 17, 20]
assert data == sorted(data) and len(data) == 11
q1, q2, q3 = data[2], data[5], data[8]                         # 前半5個の中央値・全体の中央値・後半5個の中央値
assert (q1, q2, q3) == (6, 10, 15) and q3 - q1 == 9
assert F(150, 4) * (60 - 4) == 2100
# 円周角：AB は直径、∠CAB＝28° → ∠ACB＝90°、∠ABC＝62°、∠ADC＝∠ABC
assert 180 - 90 - 28 == 62
# 正三角形：1辺6、BD＝2 → AD＝√(27＋1)＝2√7
assert abs(math.hypot(3 * s3, 1) - 2 * math.sqrt(7)) < 1e-12

TAG = "尚志館　令和9年度 予想問題①"


def header(title, page=None):
    return _header(title, page).replace("尚志館　令和8年度　本試験", TAG)


def fq(no, text, work, ans, fig, sp=0):
    """図のある問題（図は右）"""
    return (f'<div class="q"><div class="flex"><div class="grow"><div class="qt"><span class="no">{no}</span>{text}</div>'
            f'<div class="sp" style="min-height:{sp}mm">{work}</div>'
            f'<div class="al">答　{ans}</div></div><div class="fig">{fig}</div></div></div>')


# ================= 図 =================
def circle_svg():
    """(11) AB は円Oの直径。∠CAB＝28°、∠ADC＝x"""
    k = 66
    O_ = (90, 82)
    P = lambda deg: (O_[0] + k * math.cos(math.radians(deg)), O_[1] - k * math.sin(math.radians(deg)))
    A_, B_, C_, D_ = P(180), P(0), P(56), P(245)
    s = f'<circle cx="{O_[0]}" cy="{O_[1]}" r="{k}" fill="none" stroke="#000" stroke-width="1"/>'
    s += L(A_, B_) + L(A_, C_) + L(B_, C_) + L(A_, D_) + L(D_, C_)
    s += dot(O_, 1.8) + T(O_[0] - 2, O_[1] + 14, "O", "sm")
    s += T(A_[0] - 9, A_[1] + 4, "A") + T(B_[0] + 9, B_[1] + 4, "B") + T(C_[0] + 6, C_[1] - 5, "C") + T(D_[0] - 4, D_[1] + 15, "D")
    ang = lambda p, q: math.degrees(math.atan2(-(q[1] - p[1]), q[0] - p[0]))
    s += _arc(A_, 20, ang(A_, C_), ang(A_, B_)) + T(A_[0] + 32, A_[1] - 4, "28°", "sm")
    s += _arc(D_, 14, ang(D_, C_), ang(D_, A_)) + T(D_[0] - 2, D_[1] - 20, '<tspan class="ax">x</tspan>', "sm")
    c = _arc(B_, 16, ang(B_, A_), ang(B_, C_)).replace('stroke="#000"', 'stroke="#c00"') + T(B_[0] - 26, B_[1] - 6, "62°", "sm")
    c = f'<g class="cons" fill="#c00">{c}</g>'
    return svg(184, 166, s + c)


def tri_svg():
    """(12) 1辺6cmの正三角形ABC、BD＝2cm"""
    S = 22
    B_, C_ = (16, 150), (16 + 6 * S, 150)
    A_ = (16 + 3 * S, 150 - 3 * s3 * S)
    D_ = (16 + 2 * S, 150)
    M_ = (16 + 3 * S, 150)
    s = f'<polygon points="{A_[0]},{A_[1]:.1f} {B_[0]},{B_[1]} {C_[0]},{C_[1]}" fill="none" stroke="#000" stroke-width="1.2"/>'
    s += L(A_, D_) + dot(D_, 1.8)
    s += T(A_[0], A_[1] - 5, "A") + T(B_[0] - 8, B_[1] + 6, "B") + T(C_[0] + 8, C_[1] + 6, "C") + T(D_[0], D_[1] + 14, "D")
    s += T((B_[0] + D_[0]) / 2, B_[1] + 14, "2cm", "sm")
    c = L(A_, M_, 0.9, True, "#c00") + right_mark(M_, (1, 0), (0, -1), 6).replace('stroke="#000"', 'stroke="#c00"')
    c += T(M_[0] + 7, M_[1] + 14, "M", "sm")
    return svg(C_[0] + 22, 172, s + f'<g class="cons">{c}</g>')


# ================= 大問1 =================
def d1():
    c = [Q("(1)", r"$2027-6\times128$", W(r"かけ算が先　$2027-768$"), A("1259"), 44),
         Q("(2)", r"$\dfrac56-\dfrac34+\dfrac13$", W(r"分母を12にそろえる　$\dfrac{10}{12}-\dfrac9{12}+\dfrac4{12}$"), A(r"$\dfrac5{12}$"), 44),
         Q("(3)", r"$\dfrac{2a+b}{3}-\dfrac{a-b}{2}$",
           W(r"分母を6にそろえる<br>$\dfrac{2(2a+b)-3(a-b)}{6}=\dfrac{4a+2b-3a+3b}{6}$<br>（ひく分数の分子はかっこをつけて分配）"), A(r"$\dfrac{a+5b}{6}$"), 44),
         Q("(4)", r"$12a^3b^2\div(-2ab)^2\times(-b)$",
           W(r"$(-2ab)^2=4a^2b^2$<br>$12a^3b^2\times\dfrac{1}{4a^2b^2}\times(-b)=-\dfrac{12a^3b^3}{4a^2b^2}$"), A(r"$-3ab$"), 44),
         Q("(5)", r"$\sqrt{48}-3\sqrt3+\dfrac6{\sqrt3}$",
           W(r"$\sqrt{48}=4\sqrt3$、$\dfrac6{\sqrt3}=\dfrac{6\sqrt3}{3}=2\sqrt3$<br>$4\sqrt3-3\sqrt3+2\sqrt3$"), A(r"$3\sqrt3$"), 44),
         Q("(6)", r"$(x+5)^2-(x+2)(x+8)$",
           W(r"$(x^2+10x+25)-(x^2+10x+16)$<br>$=25-16$"), A("9"), 44)]
    return f"""<section class="page">{header("大問1　計算")}
<div class="lead">次の(1)〜(6)の計算をしなさい。</div>
<div class="grid2">{"".join(c)}</div>
</section>"""


# ================= 大問2 =================
def d2():
    p1 = [Q("(1)", r"2次方程式 $(x-2)^2+5(x-2)-6=0$ を解きなさい。",
            W(r"$x-2=t$ とおくと　$t^2+5t-6=0$　$(t+6)(t-1)=0$　$t=-6,\ 1$<br>"
              r"$x-2=-6$ より $x=-4$、$x-2=1$ より $x=3$"), A(r"$x=-4,\ 3$"), 42),
          Q("(2)", r"$x=\sqrt7+3$ のとき、$x^2-6x+9$ の値を求めなさい。",
            W(r"$x^2-6x+9=(x-3)^2$ と因数分解する。$x-3=\sqrt7$ なので　$(\sqrt7)^2$"), A("7"), 42),
          Q("(3)", r"$3\sqrt5$ と7のうち、大きい数はどちらか答えなさい。",
            W(r"$3\sqrt5=\sqrt{9\times5}=\sqrt{45}$、$7=\sqrt{49}$。$45\lt49$ なので $\sqrt{45}\lt\sqrt{49}$"), A("7"), 42),
          Q("(4)", r"$\sqrt{24n}$ が整数となるような、最も小さい自然数 $n$ の値を求めなさい。",
            W(r"$24n=2^3\times3\times n$ が（整数の）2乗になればよい<br>"
              r"$n=2\times3=6$ のとき　$24\times6=144=12^2$"), A(r"$n=6$"), 42)]
    p2 = [Q("(5)", "8で割っても12で割っても3余る3けたの自然数のうち、最も小さいものを求めなさい。",
            W(r"3をひくと8でも12でも割り切れる → 8と12の最小公倍数24の倍数に3をたした数<br>"
              r"$24\times4+3=99$（2けた）、$24\times5+3=123$（3けた）"), A("123"), 34),
          Q("(6)", r"連立方程式 $\begin{cases}ax+by=7\\ bx-ay=-1\end{cases}$ の解が $x=2$、$y=1$ であるとき、$a$、$b$ の値を求めなさい。",
            W(r"代入すると　$\begin{cases}2a+b=7\\ 2b-a=-1\end{cases}$<br>"
              r"2つめの式から $a=2b+1$。1つめに代入して $2(2b+1)+b=7$　$5b=5$　$b=1$、$a=3$"), A(r"$a=3,\ b=1$"), 34),
          Q("(7)", "ある中学校の昨年の生徒数は600人であった。今年は、男子が5％増え、女子が4％減ったので、全体では3人増えた。今年の男子の人数を求めなさい。",
            W(r"昨年の男子を $x$ 人、女子を $(600-x)$ 人とする。増えた人数で式をつくる<br>"
              r"$0.05x-0.04(600-x)=3$　$0.09x-24=3$　$0.09x=27$　$x=300$<br>"
              r"今年の男子は　$300\times1.05=315$（人）（「今年の」人数を聞かれているので注意）"), A("315人"), 34),
          Q("(8)", r"大小2つのさいころを同時に投げ、大きいさいころの出た目の数を $a$、小さいさいころの出た目の数を $b$ とする。このとき、$ab$ が6の倍数になる確率を求めなさい。",
            W(r"目の出方は全部で $6\times6=36$（通り）<br>"
              r"どちらかが6：$6\times6-5\times5=11$（通り）。6を出さずに積が6の倍数（2か4と3の組）：(2,3)(3,2)(3,4)(4,3) の4通り<br>"
              r"$\dfrac{11+4}{36}=\dfrac{15}{36}$"), A(r"$\dfrac5{12}$"), 34)]
    p3 = [Q("(9)", "次のデータは、ある中学生11人の1か月の読書冊数を、小さい順に並べたものである。第1四分位数、第3四分位数、四分位範囲を求めなさい。<br>　3、5、6、8、9、10、12、14、15、17、20（冊）",
            W(r"11個なので、中央値（第2四分位数）は6番目の10<br>"
              r"第1四分位数は前半5個（3、5、6、8、9）の中央値 → 6、第3四分位数は後半5個（12、14、15、17、20）の中央値 → 15<br>"
              r"四分位範囲＝第3四分位数−第1四分位数＝$15-6$"),
            "第1四分位数" + A("6冊", "w20") + "　第3四分位数" + A("15冊", "w20") + "　四分位範囲" + A("9冊", "w20"), 32),
          Q("(10)", "箱の中に大量の白球が入っている。この箱に、白球と同じ大きさの赤球を150個入れ、よく混ぜた後、60個の球を無作為に取り出したところ、赤球が4個ふくまれていた。箱の中の白球は、およそ何個と推定できるか。",
            W(r"取り出した60個のうち、赤球4個、白球56個。箱の中でも 赤：白＝4：56＝1：14 と考える<br>"
              r"白球を $x$ 個とすると　$150:x=1:14$　$x=150\times14$"), A("およそ2100個"), 32),
          fq("(11)", r"右の図で、線分ABは円Oの直径であり、2点C、Dは円O上の点である。∠CAB＝28°のとき、∠ADC＝$x$ の大きさを求めなさい。",
             W(r"ABは直径なので　∠ACB＝90°（半円の弧に対する円周角）<br>"
               r"△ABCで　∠ABC＝$180^\circ-90^\circ-28^\circ=62^\circ$<br>"
               r"∠ADCと∠ABCは、どちらも弧ACに対する円周角なので等しい"),
             A(r"$62^\circ$", "w20"), circle_svg(), 30),
          fq("(12)", "右の図のように、1辺の長さが6cmの正三角形ABCの辺BC上に、BD＝2cmとなる点Dをとる。このとき、線分ADの長さを求めなさい。",
             W(r"AからBCに垂線AMをひくと、MはBCの中点で BM＝3cm、DM＝$3-2=1$cm<br>"
               r"△ABMは30°・60°・90°の直角三角形なので　AM＝$3\sqrt3$cm<br>"
               r"△ADMで三平方の定理より　AD＝$\sqrt{(3\sqrt3)^2+1^2}=\sqrt{28}$"),
             A(r"$2\sqrt7$ cm", "w20"), tri_svg(), 30)]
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


NAME = "c3_shishikan_yosou1"

if __name__ == "__main__":
    from playwright.sync_api import sync_playwright
    body = d1() + d2()
    with sync_playwright() as pw:
        br = pw.chromium.launch()
        for mode, suffix in [("mondai", ""), ("kaitou", "_ans")]:
            hp = pathlib.Path(f"/tmp/{NAME}_{mode}.html")
            hp.write_text(build(body, mode), encoding="utf-8")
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
