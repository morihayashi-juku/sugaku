"""尚志館高等学校 入試（数学）大問1・大問2 の「別バージョン」②（予想問題②）。A4 5ページ。
12/7（月）の予想問題①で中3後半組ができなかった3問の類題（各3問）と、大問1・2の型の問題。
  1ページ目  ①の2ページ目(4)の類題：√(an) が整数になる最小の n（3問）＋ ①の4ページ目(10)の類題：標本調査（3問）
  2ページ目  ①の4ページ目(12)の類題：正三角形（二等辺三角形）の辺上の点と頂点を結ぶ線分（三平方の定理・3問）
  3ページ目  大問1 計算（6問）
  4〜5ページ目 大問2 小問集合（10問）
問題（pdf/c3_shishikan_yosou2.pdf）と、問題に赤字で答え・解説を書き込んだ「解答・解説」（_ans.pdf）。
サイトでは「尚志館入試過去問」のタブの「小問集合（大問1・大問2）」。test の id は shi-yosou2。

実行：cd tools && python3 c3_shishikan_yosou2.py
"""
from fractions import Fraction as F
from itertools import combinations
import math
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from c3_jitsu_test import A, W, Q, OUT  # noqa: E402
from c3_jitsu2_test import build  # noqa: E402
from c3_jitsu3_test import T, L, right_mark  # noqa: E402
from c3_shishikan_r8 import header as _header, svg, dot  # noqa: E402
from c3_shishikan_yosou1 import fq  # noqa: E402

# ================= 答えの確認 =================
def min_n(k):
    return min(n for n in range(1, 1000) if math.isqrt(k * n) ** 2 == k * n)


assert [min_n(k) for k in (18, 60, 108)] == [2, 15, 3]
assert math.isqrt(18 * 2) == 6 and math.isqrt(60 * 15) == 30 and math.isqrt(108 * 3) == 18
assert min_n(24) == 6                                          # ①の(4)と同じ答えにならない
assert F(100, 5) * (50 - 5) == 900                             # 白球
assert F(80, 6) * (60 - 6) == 720                              # 黒の碁石
assert F(120 * 90, 6) == 1800                                  # 池全体の魚（印つきもふくむ）


def seg(side_b, side_c, base, bd):
    """二等辺三角形（AB＝AC＝side、BC＝base）で BD＝bd のときの AD"""
    h2 = side_b ** 2 - F(base, 2) ** 2
    return h2 + (F(base, 2) - bd) ** 2


assert seg(4, 4, 4, 1) == 13                                   # √13
assert seg(8, 8, 8, 6) == 52                                   # √52＝2√13
assert seg(5, 5, 6, 2) == 17                                   # √17
# 大問1
assert 2027 - 4 * 132 == 1499
assert F(3, 4) - F(5, 6) + F(2, 3) == F(7, 12)
for a in range(-3, 4):
    for b in range(-3, 4):
        assert F(3 * a - b, 4) - F(a - 2 * b, 3) == F(5 * a + 5 * b, 12)
        if a and b:
            assert F(18 * a * a * b ** 3, (-3 * a * b) ** 2) * a == 2 * a * b
r2 = math.sqrt(2)
assert abs(math.sqrt(50) - math.sqrt(18) + 8 / r2 - 6 * r2) < 1e-12
assert all((x - 3) ** 2 - (x + 1) * (x - 7) == 16 for x in range(-5, 6))
# 大問2
assert all((x + 3) ** 2 - 2 * (x + 3) - 15 == 0 for x in (2, -6))
a5, b5 = math.sqrt(5) + 1, math.sqrt(5) - 1
assert abs(a5 ** 2 - b5 ** 2 - 4 * math.sqrt(5)) < 1e-12
assert len([n for n in range(1, 100) if 4 < math.sqrt(n) < 5]) == 8
assert 3 * 2 + 2 * 1 == 8 and 3 * 1 + 2 * 2 == 7               # a＝2、b＝1
assert F(13, 10) * F(8, 10) * 1000 - 1000 == 40
balls = ["r1", "r2", "w1", "w2", "w3"]
pairs = list(combinations(balls, 2))
assert F(sum(p[0][0] != p[1][0] for p in pairs), len(pairs)) == F(3, 5)
pts = [3, 5, 6, 6, 7, 7, 7, 8, 9, 10]
assert F(sum(pts), 10) == F(68, 10) and (pts[4] + pts[5]) / 2 == 7
assert 360 // (180 - 140) == 9
assert F(2 * 6 * 120, 360) == 4 and F(36 * 120, 360) == 12        # π はぶく
assert sum(1 for n in range(1, 101) if n % 3 and n % 4) == 50

TAG = "尚志館　令和9年度 予想問題②"


def header(title, page=None):
    return _header(title, page).replace("尚志館　令和8年度　本試験", TAG)


def point(s):
    return f'<div style="border:1.3px solid #555;border-radius:2mm;padding:1.2mm 3mm;margin:0 0 2mm;font-size:9.5pt;line-height:1.65"><b>ポイント</b>　{s}</div>'


# ================= 図 =================
def tri_svg(side, base, bd, lab_bd, lab_side=None, lab_base=None, S=None):
    """AB＝AC＝side、BC＝base の二等辺三角形（正三角形をふくむ）と BC 上の点D"""
    S = S or 132 / base
    h = math.sqrt(side ** 2 - (base / 2) ** 2)
    B_, C_ = (22, 18 + h * S), (22 + base * S, 18 + h * S)
    A_ = (22 + base / 2 * S, 18)
    D_ = (22 + bd * S, B_[1])
    M_ = (A_[0], B_[1])
    s = f'<polygon points="{A_[0]:.1f},{A_[1]:.1f} {B_[0]:.1f},{B_[1]:.1f} {C_[0]:.1f},{C_[1]:.1f}" fill="none" stroke="#000" stroke-width="1.2"/>'
    s += L(A_, D_) + dot(D_, 1.8)
    s += T(A_[0], A_[1] - 5, "A") + T(B_[0] - 8, B_[1] + 6, "B") + T(C_[0] + 8, C_[1] + 6, "C") + T(D_[0], D_[1] + 14, "D")
    if bd <= base / 2:
        s += T((B_[0] + D_[0]) / 2, B_[1] + 14, lab_bd, "sm")
    else:
        s += L((B_[0], B_[1] + 18), (D_[0], B_[1] + 18), 0.7) + L((B_[0], B_[1] + 14), (B_[0], B_[1] + 22), 0.7) + L((D_[0], B_[1] + 14), (D_[0], B_[1] + 22), 0.7)
        s += T((B_[0] + D_[0]) / 2, B_[1] + 30, lab_bd, "sm")
    if lab_side:
        s += T((A_[0] + B_[0]) / 2 - 16, (A_[1] + B_[1]) / 2, lab_side, "sm")
    if lab_base:
        s += T((B_[0] + C_[0]) / 2 + (18 if bd < base / 2 else -18), B_[1] + 26, lab_base, "sm")
    c = L(A_, M_, 0.9, True, "#c00") + right_mark(M_, (1, 0), (0, -1), 6).replace('stroke="#000"', 'stroke="#c00"')
    c += T(M_[0] + (8 if bd < base / 2 else -8), M_[1] + 14, "M", "sm")
    return svg(C_[0] + 24, B_[1] + (34 if lab_base or bd > base / 2 else 22), s + f'<g class="cons">{c}</g>')


# ================= 1ページ目：(4)・(10) の類題 =================
def p_ruidai1():
    pt1 = point(r"$\sqrt{\ \ }$ の中を<b>素因数分解</b>して、2乗になっていない素数（指数が奇数の素数）を $n$ にする。"
                r"例　$24n=2^3\times3\times n$ → 2と3が1つずつ足りない → $n=2\times3=6$")
    r = [Q("(1)", r"$\sqrt{18n}$ が整数となるような、最も小さい自然数 $n$ の値を求めなさい。",
           W(r"$18n=2\times3^2\times n$。2が1つ足りない<br>$n=2$ のとき　$18\times2=36=6^2$"), A(r"$n=2$"), 12),
         Q("(2)", r"$\sqrt{60n}$ が整数となるような、最も小さい自然数 $n$ の値を求めなさい。",
           W(r"$60n=2^2\times3\times5\times n$。3と5が1つずつ足りない<br>$n=3\times5=15$ のとき　$60\times15=900=30^2$"), A(r"$n=15$"), 12),
         Q("(3)", r"$\sqrt{108n}$ が整数となるような、最も小さい自然数 $n$ の値を求めなさい。",
           W(r"$108n=2^2\times3^3\times n$。3が1つ足りない（$3^3$ は $3^2\times3$）<br>$n=3$ のとき　$108\times3=324=18^2$"), A(r"$n=3$"), 12)]
    pt2 = point("取り出した中の比 ＝ 全体の比 と考える。聞かれているのが「白球だけ」なのか「全体」なのかに注意。"
                "例　赤球150個を入れて60個取り出し、赤4個 → 赤：白＝4：56＝1：14 → 白は 150×14")
    s = [Q("(4)", "箱の中に大量の白球が入っている。この箱に、白球と同じ大きさの赤球を100個入れ、よく混ぜた後、50個の球を無作為に取り出したところ、赤球が5個ふくまれていた。箱の中の白球は、およそ何個と推定できるか。",
           W(r"取り出した50個のうち、赤球5個、白球45個。箱の中でも 赤：白＝5：45＝1：9 と考える<br>"
             r"白球を $x$ 個とすると　$100:x=1:9$　$x=100\times9$"), A("およそ900個"), 12),
         Q("(5)", "袋の中に黒い碁石がたくさん入っている。この袋に、同じ大きさの白い碁石を80個入れ、よく混ぜた後、60個の碁石を無作為に取り出したところ、白い碁石が6個ふくまれていた。袋の中の黒い碁石は、およそ何個と推定できるか。",
           W(r"取り出した60個のうち、白6個、黒54個。白：黒＝6：54＝1：9<br>"
             r"黒い碁石を $x$ 個とすると　$80:x=1:9$　$x=80\times9$"), A("およそ720個"), 12),
         Q("(6)", "池にいる魚の数を調べるため、120匹の魚を捕まえて印をつけ、池に戻した。数日後、90匹の魚を捕まえたところ、印のついた魚が6匹いた。池全体の魚は、およそ何匹と推定できるか。",
           W(r"こんどは「印のついた魚」も池全体にふくまれる。印つき：全体＝6：90<br>"
             r"池全体を $x$ 匹とすると　$120:x=6:90$　$6x=10800$　$x=1800$"), A("およそ1800匹"), 12)]
    return f"""<section class="page">{header("類題の練習", "1")}
<div class="lead"><b>A</b>　予想問題①の2ページ目(4)の類題（√ の中が2乗になる n）</div>
{pt1}{"".join(r)}
<div class="lead" style="margin-top:3mm"><b>B</b>　予想問題①の4ページ目(10)の類題（標本調査）</div>
{pt2}{"".join(s)}
</section>"""


# ================= 2ページ目：(12) の類題 =================
def p_ruidai2():
    pt = point(r"頂点Aから辺BCに垂線AMをひく。正三角形・二等辺三角形では、MはBCの<b>中点</b>。"
               r"正三角形の高さは　1辺 $\times\sqrt3\div2$（1辺6なら $3\sqrt3$）。"
               r"DMの長さを出して、△ADMで<b>三平方の定理</b>　$\mathrm{AD}^2=\mathrm{AM}^2+\mathrm{DM}^2$")
    q = [fq("(1)", "右の図のように、1辺の長さが4cmの正三角形ABCの辺BC上に、BD＝1cmとなる点Dをとる。このとき、線分ADの長さを求めなさい。",
            W(r"AからBCに垂線AMをひくと　BM＝2cm、DM＝$2-1=1$cm<br>"
              r"AM＝$4\times\dfrac{\sqrt3}{2}=2\sqrt3$cm<br>"
              r"AD＝$\sqrt{(2\sqrt3)^2+1^2}=\sqrt{12+1}$"),
            A(r"$\sqrt{13}$ cm", "w20"), tri_svg(4, 4, 1, "1cm"), 50),
         fq("(2)", "右の図のように、1辺の長さが8cmの正三角形ABCの辺BC上に、BD＝6cmとなる点Dをとる。このとき、線分ADの長さを求めなさい。",
            W(r"AからBCに垂線AMをひくと　BM＝4cm。DはMよりCの側にあるので　DM＝$6-4=2$cm<br>"
              r"AM＝$8\times\dfrac{\sqrt3}{2}=4\sqrt3$cm<br>"
              r"AD＝$\sqrt{(4\sqrt3)^2+2^2}=\sqrt{48+4}=\sqrt{52}$"),
            A(r"$2\sqrt{13}$ cm", "w20"), tri_svg(8, 8, 6, "6cm"), 50),
         fq("(3)", "右の図のように、AB＝AC＝5cm、BC＝6cmの二等辺三角形ABCの辺BC上に、BD＝2cmとなる点Dをとる。このとき、線分ADの長さを求めなさい。",
            W(r"AからBCに垂線AMをひくと、MはBCの中点で　BM＝3cm、DM＝$3-2=1$cm<br>"
              r"△ABMで三平方の定理より　AM＝$\sqrt{5^2-3^2}=\sqrt{16}=4$cm<br>"
              r"AD＝$\sqrt{4^2+1^2}$"),
            A(r"$\sqrt{17}$ cm", "w20"), tri_svg(5, 6, 2, "2cm", "5cm", "6cm"), 50)]
    return f"""<section class="page">{header("類題の練習", "2")}
<div class="lead"><b>C</b>　予想問題①の4ページ目(12)の類題（三平方の定理）</div>
{pt}{"".join(q)}
</section>"""


# ================= 大問1 =================
def d1():
    c = [Q("(1)", r"$2027-4\times132$", W(r"かけ算が先　$2027-528$"), A("1499"), 44),
         Q("(2)", r"$\dfrac34-\dfrac56+\dfrac23$", W(r"分母を12にそろえる　$\dfrac9{12}-\dfrac{10}{12}+\dfrac8{12}$"), A(r"$\dfrac7{12}$"), 44),
         Q("(3)", r"$\dfrac{3a-b}{4}-\dfrac{a-2b}{3}$",
           W(r"分母を12にそろえる<br>$\dfrac{3(3a-b)-4(a-2b)}{12}=\dfrac{9a-3b-4a+8b}{12}$<br>（ひく分数の分子はかっこをつけて分配）"), A(r"$\dfrac{5a+5b}{12}$"), 44),
         Q("(4)", r"$18a^2b^3\div(-3ab)^2\times a$",
           W(r"$(-3ab)^2=9a^2b^2$<br>$18a^2b^3\times\dfrac{1}{9a^2b^2}\times a=\dfrac{18a^3b^3}{9a^2b^2}$"), A(r"$2ab$"), 44),
         Q("(5)", r"$\sqrt{50}-\sqrt{18}+\dfrac8{\sqrt2}$",
           W(r"$\sqrt{50}=5\sqrt2$、$\sqrt{18}=3\sqrt2$、$\dfrac8{\sqrt2}=\dfrac{8\sqrt2}{2}=4\sqrt2$<br>$5\sqrt2-3\sqrt2+4\sqrt2$"), A(r"$6\sqrt2$"), 44),
         Q("(6)", r"$(x-3)^2-(x+1)(x-7)$",
           W(r"$(x^2-6x+9)-(x^2-6x-7)$<br>$=9+7$"), A("16"), 44)]
    return f"""<section class="page">{header("大問1　計算")}
<div class="lead">次の(1)〜(6)の計算をしなさい。</div>
<div class="grid2">{"".join(c)}</div>
</section>"""


# ================= 大問2 =================
def d2():
    p1 = [Q("(1)", r"2次方程式 $(x+3)^2-2(x+3)-15=0$ を解きなさい。",
            W(r"$x+3=t$ とおくと　$t^2-2t-15=0$　$(t-5)(t+3)=0$　$t=5,\ -3$<br>"
              r"$x+3=5$ より $x=2$、$x+3=-3$ より $x=-6$"), A(r"$x=2,\ -6$"), 26),
          Q("(2)", r"$a=\sqrt5+1$、$b=\sqrt5-1$ のとき、$a^2-b^2$ の値を求めなさい。",
            W(r"$a^2-b^2=(a+b)(a-b)$ と因数分解してから代入する<br>$a+b=2\sqrt5$、$a-b=2$ なので　$2\sqrt5\times2$"), A(r"$4\sqrt5$"), 26),
          Q("(3)", r"$4\lt\sqrt n\lt5$ を満たす自然数 $n$ の個数を求めなさい。",
            W(r"それぞれ2乗して　$16\lt n\lt25$ → $n=17,\ 18,\ \cdots,\ 24$"), A("8個"), 22),
          Q("(4)", r"連立方程式 $\begin{cases}ax+by=8\\ bx+ay=7\end{cases}$ の解が $x=3$、$y=2$ であるとき、$a$、$b$ の値を求めなさい。",
            W(r"代入すると　$\begin{cases}3a+2b=8\\ 3b+2a=7\end{cases}$<br>"
              r"上の式×3−下の式×2：$9a+6b-(4a+6b)=24-14$　$5a=10$　$a=2$、$3\times2+2b=8$ より $b=1$"), A(r"$a=2,\ b=1$"), 26),
          Q("(5)", "ある品物に、原価の3割の利益を見込んで定価をつけたが、売れなかったので定価の2割引きで売ったところ、40円の利益があった。この品物の原価を求めなさい。",
            W(r"原価を $x$ 円とすると、定価は $1.3x$ 円、売った値段は $1.3x\times0.8=1.04x$（円）<br>"
              r"利益は　$1.04x-x=40$　$0.04x=40$　$x=1000$"), A("1000円"), 26)]
    p2 = [Q("(6)", "袋の中に赤玉が2個、白玉が3個入っている。この袋から同時に2個の玉を取り出すとき、2個の玉の色が異なる確率を求めなさい。ただし、どの玉を取り出すことも同様に確からしいものとする。",
            W(r"赤を①②、白を③④⑤とする。2個の取り出し方は全部で10通り<br>"
              r"色が異なる：赤の選び方2通り×白の選び方3通り＝6通り　$\dfrac6{10}$"), A(r"$\dfrac35$"), 22),
          Q("(7)", "次のデータは、10人の小テスト（10点満点）の得点を小さい順に並べたものである。平均値と中央値を求めなさい。<br>　3、5、6、6、7、7、7、8、9、10（点）",
            W(r"平均値　$(3+5+6+6+7+7+7+8+9+10)\div10=68\div10=6.8$<br>"
              r"中央値　10個なので5番目と6番目の平均　$(7+7)\div2=7$"),
            "平均値" + A("6.8点", "w20") + "　中央値" + A("7点", "w20"), 22),
          Q("(8)", r"1つの内角の大きさが140°である正多角形は、正何角形か求めなさい。",
            W(r"1つの外角は　$180^\circ-140^\circ=40^\circ$。外角の和は360°なので　$360^\circ\div40^\circ=9$"), A("正九角形"), 20),
          Q("(9)", "半径が6cm、中心角が120°のおうぎ形の弧の長さと面積を求めなさい。",
            W(r"弧の長さ　$2\pi\times6\times\dfrac{120}{360}=4\pi$　　面積　$\pi\times6^2\times\dfrac{120}{360}=12\pi$"),
            "弧の長さ" + A(r"$4\pi$ cm", "w20") + "　面積" + A(r"$12\pi$ cm²", "w20"), 20),
          Q("(10)", "1から100までの自然数のうち、3でも4でも割り切れないものの個数を求めなさい。",
            W(r"3の倍数33個、4の倍数25個、3と4の両方で割り切れる（12の倍数）8個<br>"
              r"3か4で割り切れる数は　$33+25-8=50$（個）　→　$100-50$"), A("50個"), 22)]
    return f"""<section class="page">{header("大問2　小問集合", "1")}
<div class="lead">次の(1)〜(10)の各問いに答えなさい。</div>
{"".join(p1)}
</section>
<section class="page">{header("大問2　小問集合", "2")}
{"".join(p2)}
</section>"""


NAME = "c3_shishikan_yosou2"

if __name__ == "__main__":
    from playwright.sync_api import sync_playwright
    body = p_ruidai1() + p_ruidai2() + d1() + d2()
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
