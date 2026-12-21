"""尚志館高等学校 入試（数学）大問1・大問2 の「別バージョン」⑤（予想問題⑤）。A4 5ページ。
予想問題②（tools/c3_shishikan_yosou2.py）と同じ形の別パターン（12/21 先生の依頼）。数と場面を変え、①〜④と同じ問題はよけた。
  1ページ目  類題の練習(1)：√(an) が整数になる最小の n（3問）＋ 標本調査（3問。3問目は「全体」を聞く）
  2ページ目  類題の練習(2)：正三角形・二等辺三角形の辺上の点と頂点を結ぶ線分（三平方の定理・3問）
  3ページ目  大問1 計算（6問）
  4〜5ページ目 大問2 小問集合（10問）
問題（pdf/c3_shishikan_yosou5.pdf）と、問題に赤字で答え・解説を書き込んだ「解答・解説」（_ans.pdf）。
サイトでは「尚志館入試過去問」のタブの「小問集合（大問1・大問2）」。test の id は shi-yosou5。

実行：cd tools && python3 c3_shishikan_yosou5.py
"""
from fractions import Fraction as F
from itertools import product
import math
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from c3_jitsu_test import A, W, Q, OUT  # noqa: E402
from c3_jitsu2_test import build  # noqa: E402
from c3_shishikan_r8 import header as _header  # noqa: E402
from c3_shishikan_yosou1 import fq  # noqa: E402
from c3_shishikan_yosou2 import point, tri_svg, min_n, seg  # noqa: E402

# ================= 答えの確認 =================
assert [min_n(k) for k in (20, 90, 72)] == [5, 10, 2]
assert math.isqrt(20 * 5) == 10 and math.isqrt(90 * 10) == 30 and math.isqrt(72 * 2) == 12
# 前の予想問題（24・18・60・108・150・126）と同じ数は使わない
assert not {20, 90, 72} & {24, 18, 60, 108, 150, 126}
assert F(200, 8) * (80 - 8) == 1800                            # 白球
assert F(60, 3) * (45 - 3) == 840                              # 白いビーズ
assert F(250 * 100, 10) == 2500                                # 箱の中の球 全部（赤球もふくむ）
assert seg(12, 12, 12, 4) == 112                               # √112＝4√7
assert seg(8, 8, 8, 5) == 49                                   # 7
assert seg(10, 10, 12, 4) == 68                                # √68＝2√17
# 大問1
assert 2027 - 7 * 143 == 1026
assert F(5, 6) - F(4, 9) + F(1, 2) == F(8, 9)
for a in range(-3, 4):
    for b in range(-3, 4):
        assert F(5 * a + b, 6) - F(2 * a - b, 4) == F(4 * a + 5 * b, 12)
        if a and b:
            assert F(15 * a ** 3 * b ** 2, (-5 * a * b) ** 2) * (-10 * b) == -6 * a * b
r2 = math.sqrt(2)
assert abs(math.sqrt(72) - 4 * r2 + 6 / r2 - 5 * r2) < 1e-12
assert all((x + 2) * (x - 6) - (x - 2) ** 2 == -16 for x in range(-5, 6))
# 大問2
assert all((x + 1) ** 2 - 4 * (x + 1) - 12 == 0 for x in (5, -3))
x6, y6 = math.sqrt(6) + 2, math.sqrt(6) - 2
assert abs(x6 ** 2 - 2 * x6 * y6 + y6 ** 2 - 16) < 1e-9
assert [n for n in range(1, 50) if 3 < math.sqrt(2 * n) < 4] == [5, 6, 7]
assert 3 * 2 - 2 * 1 == 4 and 2 * 2 + 3 * 1 == 7                # a＝3、b＝2
assert F(14, 10) * F(75, 100) * 1200 - 1200 == 60
coins = list(product("HT", repeat=3))
assert F(sum("H" in c for c in coins), len(coins)) == F(7, 8)
dd = [2, 4, 4, 5, 6, 6, 6, 8, 9]
assert dd[4] == 6 and dd[-1] - dd[0] == 7
assert 1440 // 180 + 2 == 10
assert F(4 * 360, 2 * 8) == 90 and F(64 * 90, 360) == 16          # π はぶく
assert sum(1 for n in range(1, 101) if n % 6 and n % 8) == 76

TAG = "尚志館　令和9年度 予想問題⑤"


def header(title, page=None):
    return _header(title, page).replace("尚志館　令和8年度　本試験", TAG)


# ================= 1ページ目 =================
def p_ruidai1():
    pt1 = point(r"$\sqrt{\ \ }$ の中を<b>素因数分解</b>して、2乗になっていない素数（指数が奇数の素数）を $n$ にする。"
                r"例　$24n=2^3\times3\times n$ → 2と3が1つずつ足りない → $n=2\times3=6$")
    r = [Q("(1)", r"$\sqrt{20n}$ が整数となるような、最も小さい自然数 $n$ の値を求めなさい。",
           W(r"$20n=2^2\times5\times n$。5が1つ足りない<br>$n=5$ のとき　$20\times5=100=10^2$"), A(r"$n=5$"), 12),
         Q("(2)", r"$\sqrt{90n}$ が整数となるような、最も小さい自然数 $n$ の値を求めなさい。",
           W(r"$90n=2\times3^2\times5\times n$。2と5が1つずつ足りない<br>$n=2\times5=10$ のとき　$90\times10=900=30^2$"), A(r"$n=10$"), 12),
         Q("(3)", r"$\sqrt{72n}$ が整数となるような、最も小さい自然数 $n$ の値を求めなさい。",
           W(r"$72n=2^3\times3^2\times n$。2が1つ足りない（$2^3$ は $2^2\times2$）<br>$n=2$ のとき　$72\times2=144=12^2$"), A(r"$n=2$"), 12)]
    pt2 = point("取り出した中の比 ＝ 全体の比 と考える。聞かれているのが「白球だけ」なのか「全体」なのかに注意。"
                "例　赤球150個を入れて60個取り出し、赤4個 → 赤：白＝4：56＝1：14 → 白は 150×14")
    s = [Q("(4)", "箱の中に大量の白球が入っている。この箱に、白球と同じ大きさの赤球を200個入れ、よく混ぜた後、80個の球を無作為に取り出したところ、赤球が8個ふくまれていた。箱の中の白球は、およそ何個と推定できるか。",
           W(r"取り出した80個のうち、赤球8個、白球72個。赤：白＝8：72＝1：9<br>"
             r"白球を $x$ 個とすると　$200:x=1:9$　$x=200\times9$"), A("およそ1800個"), 12),
         Q("(5)", "袋の中に白いビーズがたくさん入っている。この袋に、同じ大きさの青いビーズを60個入れ、よく混ぜた後、45個のビーズを無作為に取り出したところ、青いビーズが3個ふくまれていた。袋の中の白いビーズは、およそ何個と推定できるか。",
           W(r"取り出した45個のうち、青3個、白42個。青：白＝3：42＝1：14<br>"
             r"白いビーズを $x$ 個とすると　$60:x=1:14$　$x=60\times14$"), A("およそ840個"), 12),
         Q("(6)", "箱の中に白球がたくさん入っている。この箱に、白球と同じ大きさの赤球を250個入れ、よく混ぜた後、100個の球を無作為に取り出したところ、赤球が10個ふくまれていた。箱の中の球は、赤球もふくめて全部でおよそ何個と推定できるか。",
           W(r"こんどは「全部」を聞かれている。赤：全体＝10：100＝1：10<br>"
             r"全部を $x$ 個とすると　$250:x=1:10$　$x=2500$（白球だけなら $2500-250=2250$ 個）"), A("およそ2500個"), 12)]
    return f"""<section class="page">{header("類題の練習", "1")}
<div class="lead"><b>A</b>　√ の中が2乗になる n</div>
{pt1}{"".join(r)}
<div class="lead" style="margin-top:3mm"><b>B</b>　標本調査</div>
{pt2}{"".join(s)}
</section>"""


# ================= 2ページ目 =================
def p_ruidai2():
    pt = point(r"頂点Aから辺BCに垂線AMをひく。正三角形・二等辺三角形では、MはBCの<b>中点</b>。"
               r"正三角形の高さは　1辺 $\times\sqrt3\div2$（1辺6なら $3\sqrt3$）。"
               r"DMの長さを出して、△ADMで<b>三平方の定理</b>　$\mathrm{AD}^2=\mathrm{AM}^2+\mathrm{DM}^2$")
    q = [fq("(1)", "右の図のように、1辺の長さが12cmの正三角形ABCの辺BC上に、BD＝4cmとなる点Dをとる。このとき、線分ADの長さを求めなさい。",
            W(r"AからBCに垂線AMをひくと　BM＝6cm、DM＝$6-4=2$cm<br>"
              r"AM＝$12\times\dfrac{\sqrt3}{2}=6\sqrt3$cm<br>"
              r"AD＝$\sqrt{(6\sqrt3)^2+2^2}=\sqrt{108+4}=\sqrt{112}$"),
            A(r"$4\sqrt7$ cm", "w20"), tri_svg(12, 12, 4, "4cm"), 50),
         fq("(2)", "右の図のように、1辺の長さが8cmの正三角形ABCの辺BC上に、BD＝5cmとなる点Dをとる。このとき、線分ADの長さを求めなさい。",
            W(r"AからBCに垂線AMをひくと　BM＝4cm。DはMよりCの側にあるので　DM＝$5-4=1$cm<br>"
              r"AM＝$8\times\dfrac{\sqrt3}{2}=4\sqrt3$cm<br>"
              r"AD＝$\sqrt{(4\sqrt3)^2+1^2}=\sqrt{48+1}=\sqrt{49}$"),
            A("7 cm", "w20"), tri_svg(8, 8, 5, "5cm"), 50),
         fq("(3)", "右の図のように、AB＝AC＝10cm、BC＝12cmの二等辺三角形ABCの辺BC上に、BD＝4cmとなる点Dをとる。このとき、線分ADの長さを求めなさい。",
            W(r"AからBCに垂線AMをひくと、MはBCの中点で　BM＝6cm、DM＝$6-4=2$cm<br>"
              r"△ABMで三平方の定理より　AM＝$\sqrt{10^2-6^2}=\sqrt{64}=8$cm<br>"
              r"AD＝$\sqrt{8^2+2^2}=\sqrt{68}$"),
            A(r"$2\sqrt{17}$ cm", "w20"), tri_svg(10, 12, 4, "4cm", "10cm", "12cm"), 50)]
    return f"""<section class="page">{header("類題の練習", "2")}
<div class="lead"><b>C</b>　三平方の定理（三角形の頂点と辺上の点を結ぶ線分）</div>
{pt}{"".join(q)}
</section>"""


# ================= 大問1 =================
def d1():
    c = [Q("(1)", r"$2027-7\times143$", W(r"かけ算が先　$2027-1001$"), A("1026"), 44),
         Q("(2)", r"$\dfrac56-\dfrac49+\dfrac12$", W(r"分母を18にそろえる　$\dfrac{15}{18}-\dfrac8{18}+\dfrac9{18}=\dfrac{16}{18}$"), A(r"$\dfrac89$"), 44),
         Q("(3)", r"$\dfrac{5a+b}{6}-\dfrac{2a-b}{4}$",
           W(r"分母を12にそろえる<br>$\dfrac{2(5a+b)-3(2a-b)}{12}=\dfrac{10a+2b-6a+3b}{12}$<br>（ひく分数の分子はかっこをつけて分配）"), A(r"$\dfrac{4a+5b}{12}$"), 44),
         Q("(4)", r"$15a^3b^2\div(-5ab)^2\times(-10b)$",
           W(r"$(-5ab)^2=25a^2b^2$<br>$15a^3b^2\times\dfrac{1}{25a^2b^2}\times(-10b)=-\dfrac{150a^3b^3}{25a^2b^2}$"), A(r"$-6ab$"), 44),
         Q("(5)", r"$\sqrt{72}-4\sqrt2+\dfrac6{\sqrt2}$",
           W(r"$\sqrt{72}=6\sqrt2$、$\dfrac6{\sqrt2}=\dfrac{6\sqrt2}{2}=3\sqrt2$<br>$6\sqrt2-4\sqrt2+3\sqrt2$"), A(r"$5\sqrt2$"), 44),
         Q("(6)", r"$(x+2)(x-6)-(x-2)^2$",
           W(r"$(x^2-4x-12)-(x^2-4x+4)$<br>$=-12-4$"), A(r"$-16$"), 44)]
    return f"""<section class="page">{header("大問1　計算")}
<div class="lead">次の(1)〜(6)の計算をしなさい。</div>
<div class="grid2">{"".join(c)}</div>
</section>"""


# ================= 大問2 =================
def d2():
    p1 = [Q("(1)", r"2次方程式 $(x+1)^2-4(x+1)-12=0$ を解きなさい。",
            W(r"$x+1=t$ とおくと　$t^2-4t-12=0$　$(t-6)(t+2)=0$　$t=6,\ -2$<br>"
              r"$x+1=6$ より $x=5$、$x+1=-2$ より $x=-3$"), A(r"$x=5,\ -3$"), 26),
          Q("(2)", r"$x=\sqrt6+2$、$y=\sqrt6-2$ のとき、$x^2-2xy+y^2$ の値を求めなさい。",
            W(r"$x^2-2xy+y^2=(x-y)^2$ と因数分解してから代入する<br>$x-y=(\sqrt6+2)-(\sqrt6-2)=4$ なので　$4^2$"), A("16"), 26),
          Q("(3)", r"$3\lt\sqrt{2n}\lt4$ を満たす自然数 $n$ をすべて求めなさい。",
            W(r"それぞれ2乗して　$9\lt2n\lt16$　2でわって　$4.5\lt n\lt8$"), A(r"$n=5,\ 6,\ 7$"), 22),
          Q("(4)", r"連立方程式 $\begin{cases}ax-by=4\\ bx+ay=7\end{cases}$ の解が $x=2$、$y=1$ であるとき、$a$、$b$ の値を求めなさい。",
            W(r"代入すると　$\begin{cases}2a-b=4\\ 2b+a=7\end{cases}$<br>"
              r"1つめの式から $b=2a-4$。2つめに代入して $2(2a-4)+a=7$　$5a=15$　$a=3$、$b=2$"), A(r"$a=3,\ b=2$"), 26),
          Q("(5)", "ある品物に、原価の4割の利益を見込んで定価をつけたが、売れなかったので定価の25％引きで売ったところ、60円の利益があった。この品物の原価を求めなさい。",
            W(r"原価を $x$ 円とすると、定価は $1.4x$ 円、売った値段は $1.4x\times0.75=1.05x$（円）<br>"
              r"利益は　$1.05x-x=60$　$0.05x=60$　$x=1200$"), A("1200円"), 26)]
    p2 = [Q("(6)", "3枚の硬貨を同時に投げるとき、少なくとも1枚は表が出る確率を求めなさい。",
            W(r"表と裏の出方は全部で $2\times2\times2=8$（通り）<br>"
              r"「少なくとも1枚は表」＝「3枚とも裏」ではない。3枚とも裏は1通りなので　$1-\dfrac18$"), A(r"$\dfrac78$"), 22),
          Q("(7)", "次のデータは、9人の1週間の読書時間を小さい順に並べたものである。中央値と範囲を求めなさい。<br>　2、4、4、5、6、6、6、8、9（時間）",
            W(r"中央値　9個なので5番目の値 → 6<br>"
              r"範囲　最大値−最小値＝$9-2=7$"),
            "中央値" + A("6時間", "w20") + "　範囲" + A("7時間", "w20"), 22),
          Q("(8)", "内角の和が1440°である多角形は何角形か求めなさい。",
            W(r"$n$ 角形の内角の和は $180^\circ\times(n-2)$<br>$180(n-2)=1440$　$n-2=8$　$n=10$"), A("十角形"), 20),
          Q("(9)", r"半径が8cm、弧の長さが $4\pi$ cmのおうぎ形の中心角の大きさと面積を求めなさい。",
            W(r"中心角を $a^\circ$ とすると　$2\pi\times8\times\dfrac{a}{360}=4\pi$　$a=90$<br>"
              r"面積　$\pi\times8^2\times\dfrac{90}{360}=16\pi$"),
            "中心角" + A(r"$90^\circ$", "w20") + "　面積" + A(r"$16\pi$ cm²", "w20"), 20),
          Q("(10)", "1から100までの自然数のうち、6でも8でも割り切れないものの個数を求めなさい。",
            W(r"6の倍数16個、8の倍数12個、6と8の両方で割り切れる（24の倍数）4個<br>"
              r"6か8で割り切れる数は　$16+12-4=24$（個）　→　$100-24$"), A("76個"), 22)]
    return f"""<section class="page">{header("大問2　小問集合", "1")}
<div class="lead">次の(1)〜(10)の各問いに答えなさい。</div>
{"".join(p1)}
</section>
<section class="page">{header("大問2　小問集合", "2")}
{"".join(p2)}
</section>"""


NAME = "c3_shishikan_yosou5"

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
