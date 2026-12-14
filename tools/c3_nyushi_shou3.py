"""中3 入試対策 小問集合③（2ページ）＋円周角の定理 練習（2ページ）＝4ページ＋こたえ（赤で書き込み）

  cd tools && python3 c3_nyushi_shou3.py

- ②（c3_nyushi_shou2.py）と同じ形・同じ並びで、問題を変えたもの（月 12/14 用）。部品とページの形は①・②から借りる。
  その1＝計算12問／その2＝方程式・関数・確率・図形10問／
  その3＝円周角の定理 練習（3）角度を求める6問／
  その4＝円周角の定理 練習（4）角度4問＋円周角の定理の逆（ある・ない）＋弧の長さ
- 答えは SymPy・Fraction で別に計算して確かめ、円の図は座標から描いて角度を座標で確かめる（CF.mark(val=…)）。
  ①・②・円周角 A・B・C と同じ問題（同じ数と図）がないかも assert で確かめる。
- 出力：pdf/c3_nyushi_shou3.pdf と c3_nyushi_shou3_ans.pdf
"""
import math
from fractions import Fraction as F
from itertools import combinations

import sympy as sp

import c3_en_shuukaku as enA
import c3_en_shuukaku_B as enB
import c3_en_shuukaku_C as enC
import c3_nyushi_shou1 as base
import c3_nyushi_shou2 as s2
from c3_en_shuukaku import CF, O, central
from c3_nyushi_shou1 import ANG, CSS, S, T, X_
from texlib import doc, write_pdfs

FILE = "c3_nyushi_shou3"
KIND = "入試対策 小問集合③"
x, a, b, y = sp.symbols("x a b y")
r = sp.sqrt

# ---------- その1 計算 ----------
KEISAN = [  # (問題の TeX, こたえの途中, こたえの TeX, SymPy で確かめる式, 値)
    ("-8-6\\div(-2)", ["-8+3"], "-5", sp.Integer(-8) - sp.Integer(6) / (-2), -5),
    ("(-3)^2-2^3", ["9-8"], "1", (-3)**2 - 2**3, 1),
    ("\\dfrac{1}{2}-\\dfrac{2}{3}\\times\\dfrac{9}{8}", ["\\dfrac{1}{2}-\\dfrac{3}{4}=\\dfrac{2}{4}-\\dfrac{3}{4}"], "-\\dfrac{1}{4}",
     sp.Rational(1, 2) - sp.Rational(2, 3) * sp.Rational(9, 8), sp.Rational(-1, 4)),
    ("\\dfrac{3x-y}{2}-\\dfrac{x-2y}{3}", ["\\dfrac{3(3x-y)-2(x-2y)}{6}=\\dfrac{9x-3y-2x+4y}{6}"], "\\dfrac{7x+y}{6}",
     (3 * x - y) / 2 - (x - 2 * y) / 3, (7 * x + y) / 6),
    ("8a^3b\\div(-2a)^2", ["8a^3b\\div 4a^2=\\dfrac{8a^3b}{4a^2}"], "2ab", 8 * a**3 * b / (-2 * a)**2, 2 * a * b),
    ("(2x+3)(x-1)", ["2x^2-2x+3x-3"], "2x^2+x-3", (2 * x + 3) * (x - 1), 2 * x**2 + x - 3),
    ("(x+4)(x-2)-(x+1)^2", ["x^2+2x-8-(x^2+2x+1)"], "-9", (x + 4) * (x - 2) - (x + 1)**2, -9),
    ("\\sqrt{48}+\\sqrt{3}-\\sqrt{27}", ["4\\sqrt{3}+\\sqrt{3}-3\\sqrt{3}"], "2\\sqrt{3}", r(48) + r(3) - r(27), 2 * r(3)),
    ("(\\sqrt{6}-\\sqrt{2})^2", ["6-2\\sqrt{12}+2=8-2\\times2\\sqrt{3}"], "8-4\\sqrt{3}", (r(6) - r(2))**2, 8 - 4 * r(3)),
    ("\\sqrt{2}\\times\\sqrt{6}+\\dfrac{9}{\\sqrt{3}}", ["\\sqrt{12}+\\dfrac{9\\sqrt{3}}{3}=2\\sqrt{3}+3\\sqrt{3}"], "5\\sqrt{3}",
     r(2) * r(6) + 9 / r(3), 5 * r(3)),
    ("x^2-x-30", ["かけて−30，たして−1"], "(x-6)(x+5)", x**2 - x - 30, (x - 6) * (x + 5)),
    ("2x^2+4x-30", ["2(x^2+2x-15)"], "2(x+5)(x-3)", 2 * x**2 + 4 * x - 30, 2 * (x + 5) * (x - 3)),
]

# ---------- その2 方程式・関数・確率・図形 ----------
CARDS = [1, 2, 3, 4, 5]
EVEN = F(sum(1 for p in combinations(CARDS, 2) if sum(p) % 2 == 0), len(list(combinations(CARDS, 2))))

HOUTEI = [
    ("一次方程式　" + T(r"\dfrac{x+1}{3}=\dfrac{x-3}{2}") + "　を解きなさい。",
     ["両辺に6をかける：" + T("2(x+1)=3(x-3)"), T("2x+2=3x-9") + "　" + T("-x=-11")], T("x=11")),
    ("連立方程式　" + T(r"\begin{cases}2x+3y=1\\3x-2y=8\end{cases}") + "　を解きなさい。",
     ["上の式×2＋下の式×3：" + T("13x=26") + "　" + T("x=2"), "上の式に代入　" + T("4+3y=1") + "　" + T("y=-1")],
     T("x=2,\\ y=-1")),
    ("二次方程式　" + T("3x^2+x-1=0") + "　を解きなさい。",
     [T(r"x=\dfrac{-1\pm\sqrt{1^2-4\times3\times(-1)}}{2\times3}=\dfrac{-1\pm\sqrt{13}}{6}")], T(r"x=\dfrac{-1\pm\sqrt{13}}{6}")),
    ("二次方程式　" + T("x(x+3)=4(x+5)") + "　を解きなさい。", [T("x^2+3x=4x+20") + "　" + T("x^2-x-20=0"), T("(x-5)(x+4)=0")],
     T("x=5,\\ -4")),
    (f"関数 {T('y=2x^2')} で，{X_} の変域が {T(r'-1\leqq x\leqq 3')} のときの {T('y')} の変域を求めなさい。",
     ["グラフは上に開く放物線，x＝0 のとき最小 " + T("y=0"), T("x=3") + " のとき最大 " + T("y=2\\times3^2=18") + "（" + T("x=-1") + " のときは " + T("y=2") + "）"],
     T(r"0\leqq y\leqq 18")),
    ("1，2，3，4，5 の数字を1つずつ書いた5枚のカードから，同時に2枚取り出すとき，2枚の数の和が偶数になる確率を求めなさい。",
     ["取り出し方は全部で10通り（12，13，…，45）", "和が偶数：13，15，35，24 の4通り", T(r"\dfrac{4}{10}")],
     T(r"\dfrac{2}{5}")),
]
PAR = (50, 28)          # 平行線の図の角（x＝50°＋28°）
ZUKEI = [
    ("右の図で，ℓ ∥ m のとき，∠" + X_ + " の大きさを求めなさい。",
     ["折れ曲がった点を通り ℓ に平行な線をひく（錯角が2つ）", f"x＝{PAR[0]}°＋{PAR[1]}°"], f"{sum(PAR)}°", "par"),
    ("正十角形の1つの内角の大きさを求めなさい。", ["1つの外角は 360°÷10＝36°", "180°－36°"], "144°", None),
    (f"半径 5cm，弧の長さ {T('2\\pi')}cm のおうぎ形の中心角と面積を求めなさい。",
     [T(r"2\pi\times5\times\dfrac{a}{360}=2\pi") + "　" + T("a=72"), T(r"\pi\times5^2\times\dfrac{72}{360}=5\pi")],
     f"中心角 72°，面積 {T('5\\pi')}cm²", None),
    (f"相似な2つの円柱 P，Q があり，相似比は 3：4 です。P の体積が {T('54\\pi')}cm³ のとき，Q の体積を求めなさい。",
     ["体積比は " + T("3^3:4^3=27:64"), T(r"27:64=54\pi:V") + "　" + T(r"V=54\pi\times\dfrac{64}{27}")], f"{T('128\\pi')}cm³", None),
]
MIX = [h + (None,) for h in HOUTEI] + ZUKEI


def head(no, title, ans):
    return base.head(no, title, ans, KIND)


def page2(ans):
    c = ""
    for i, (q, mid, r_, fig) in enumerate(MIX):
        c += base.cell(i + 1, q, base.st(*mid), base.ln(r_, 50 if len(r_) > 40 else 36), s2.fig_parallel(*PAR) if fig else "")
    return (f"<div class='page{'' if ans else ' hide'}'>{head(2, '方程式・関数・確率・図形', ans)}"
            f"<div class=grid style='grid-template-rows:repeat(5,1fr)'>{c}</div></div>")


# ---------- その3・その4 円周角 ----------
class NF(CF):
    """円をかかない図（円周角の定理の逆）"""

    def svg(self, ans_text=None):
        R, pad = self.R, 6.5
        s = super().svg(ans_text)
        circ = f'<circle cx="{pad + R}" cy="{pad + R}" r="{R}" fill="none" stroke="#111" stroke-width=".4"/>'
        assert circ in s
        return s.replace(circ, "")


def off_point(B, C, base_deg, target):
    """原点からの向き base_deg の半直線上で，∠B?C＝target になる点（円の内側）を二分法で探す"""
    t = math.radians(base_deg)
    u = (math.cos(t), math.sin(t))

    def ang(k):
        P = (k * u[0], k * u[1])
        v1, v2 = (B[0] - P[0], B[1] - P[1]), (C[0] - P[0], C[1] - P[1])
        cc = (v1[0] * v2[0] + v1[1] * v2[1]) / (math.hypot(*v1) * math.hypot(*v2))
        return math.degrees(math.acos(cc))
    lo, hi = 0.3, 1.0             # 内側に入るほど角は大きくなる
    assert ang(lo) > target > ang(hi)
    for _ in range(200):
        mid = (lo + hi) / 2
        if ang(mid) > target:
            lo = mid
        else:
            hi = mid
    return ((lo + hi) / 2 * u[0], (lo + hi) / 2 * u[1])


def pt(deg):
    t = math.radians(deg)
    return (math.cos(t), math.sin(t))


DEG = "°"


def en_qs3():
    """円周角の定理 練習（3）：角度を求める6問。各問 (図, 条件, [(ラベル, 答え)], 説明)"""
    q = []
    f = central(205, 333, 80).mark("P", "A", "B", "64°", r=5, val=64).mark("O", "A", "B", "x", val=128)
    q.append((f, "O は円の中心", [(X_ + "＝", "128°")], ["中心角は円周角の2倍", "64°×2"]))
    f = central(220, 300, 260).mark("P", "A", "B", "140°", r=3, d=6.2, val=140).mark("O", "A", "B", "x", r=3.5, d=6, val=80)
    f.lab["P"] = (0, 3.6)
    q.append((f, "O は円の中心，点 P は短いほうの弧の上", [(X_ + "＝", "80°")],
              ["P が見ているのは長いほうの弧", "その中心角は 140°×2＝280°", "x＝360°－280°"]))
    f = CF({"O": O, "A": 180, "B": 0, "C": 54, "D": 250}).seg("AB", "AC", "BC", "DB", "DC")
    f.mark("D", "B", "C", "27°", r=6, val=27).mark("B", "A", "C", "x", r=6, val=63)
    f.lab["O"] = (0, 3.4)
    q.append((f, f"{S('AB')} は直径", [(X_ + "＝", "63°")],
              [f"弧 BC → {ANG('BAC')}＝{ANG('BDC')}＝27°", f"{ANG('ACB')}＝90°（直径）", "x＝180°－90°－27°"]))
    f = CF({"O": O, "A": 208, "B": 332, "C": 90}).seg("OA", "OB", "AB", "CA", "CB")
    f.mark("C", "A", "B", "62°", r=5, val=62).mark("A", "O", "B", "x", r=7, val=28)
    f.lab["O"] = (0, -3.2)
    q.append((f, "O は円の中心", [(X_ + "＝", "28°")], [f"{ANG('AOB')}＝62°×2＝124°", "OA＝OB → x＝(180°－124°)÷2"]))
    f = CF({"A": 150, "B": 225, "C": 341, "D": 74}).seg("AC", "BD", "AB", "CD").inter("E", "A", "C", "B", "D")
    f.mark("B", "A", "D", "38°", r=7, val=38).mark("E", "B", "C", "96°", r=3.5, d=7, val=96)
    f.mark("D", "B", "C", "x", r=6, val=58)
    q.append((f, f"{S('E')} は {S('AC')} と {S('BD')} の交点", [(X_ + "＝", "58°")],
              [f"△ABE の外角 {ANG('BEC')}＝{ANG('BAE')}＋{ANG('ABE')}", f"{ANG('BAC')}＝96°－38°＝58°", f"弧 BC → x＝{ANG('BAC')}"]))
    pts = {chr(65 + k): 90 - 30 * k for k in range(12)}
    f = CF(pts).seg("AF", "BI", "BF").inter("P", "A", "F", "B", "I")
    f.mark("P", "A", "B", "x", r=3, d=5.5, val=60)
    f.lab["P"] = (2.6, 2.6)
    q.append((f, f"円周を12等分した点。{S('P')} は {S('AF')} と {S('BI')} の交点", [(X_ + "＝", "60°")],
              ["弧1つ分の円周角は 360°÷12÷2＝15°", f"{ANG('AFB')}＝15°（弧 AB），{ANG('FBI')}＝15°×3＝45°（弧 FI）",
               "x は △PBF の外角 → 15°＋45°"]))
    return q


def en_qs4():
    """円周角の定理 練習（4）：角度4問（(4) は円周角の定理の逆を使う）＋ある・ない＋弧の長さ"""
    q = []
    f = CF({"O": O, "A": 90, "B": 222, "C": 332}).seg("OA", "OB", "OC", "AB", "AC")
    f.mark("B", "A", "O", "24°", r=7, val=24).mark("C", "A", "O", "31°", r=7, val=31).mark("O", "B", "C", "x", r=4, val=110)
    f.lab["O"] = (-3.4, -0.6)
    q.append((f, "O は円の中心", [(X_ + "＝", "110°")],
              [f"OA＝OB，OA＝OC → {ANG('BAC')}＝24°＋31°＝55°", "x は弧 BC の中心角 → 55°×2"]))
    f = CF({"O": O, "A": 180, "B": 0, "C": 104, "D": 270}).seg("AB", "OC", "DA", "DC")
    f.mark("O", "B", "C", "104°", r=4, d=7.5, val=104).mark("D", "A", "C", "x", r=6, val=38)
    f.lab["O"] = (0, 3.6)
    q.append((f, f"{S('AB')} は直径，O は円の中心", [(X_ + "＝", "38°")], [f"{ANG('AOC')}＝180°－104°＝76°", "x＝76°÷2"]))
    f = CF({"A": 90, "B": 226, "C": 314, "D": 290}).seg("AB", "AC", "BC", "AD", "DB")
    f.mark("A", "B", "C", "44°", r=8, val=44).mark("D", "A", "B", "x", r=6, val=68)
    q.append((f, f"{S('AB')}＝{S('AC')}", [(X_ + "＝", "68°")],
              [f"{ANG('ACB')}＝(180°－44°)÷2＝68°", f"弧 AB → x＝{ANG('ACB')}"]))
    f = NF({"A": 150, "B": 240, "C": 340, "D": 82}).seg("AB", "BC", "CD", "DA", "AC", "BD")
    f.mark("A", "B", "C", "50°", r=6, val=50).mark("D", "B", "C", "50°", r=6, val=50)
    f.mark("B", "A", "D", "34°", r=7, val=34).mark("C", "A", "D", "x", r=7, val=34)
    q.append((f, f"円はかいていない。{ANG('BAC')} と {ANG('BDC')} に注目", [(X_ + "＝", "34°")],
              [f"{ANG('BAC')}＝{ANG('BDC')}＝50° → 円周角の定理の逆で", "4点 A，B，C，D は1つの円周上", f"弧 AD → x＝{ANG('ABD')}"]))
    Bp, Cp = pt(232), pt(308)
    Ap = off_point(Bp, Cp, 140, 42)
    f = NF({"A": Ap, "B": 232, "C": 308, "D": 50}).seg("AB", "AC", "DB", "DC", "AD", "BC")
    f.mark("A", "B", "C", "42°", r=6, val=42).mark("D", "B", "C", "38°", r=7, val=38)
    f.lab["A"] = (-2.8, -1.6)
    q.append((f, "4点 A，B，C，D は1つの円周上にありますか。「ある」「ない」で答えなさい。", [("", "ない")],
              [f"{ANG('BAC')}＝42°，{ANG('BDC')}＝38°", "等しくない → 1つの円周上にない"]))
    f = CF({"O": O, "A": 245, "B": 325, "C": 110}).seg("CA", "CB", "OA", "OB")
    f.mark("C", "A", "B", "40°", r=6, val=40)
    f.lab["O"] = (0, 3.4)
    q.append((f, f"円周の長さが 36cm で，{ANG('ACB')}＝40° のとき，弧 AB の長さを求めなさい（O は中心）。", [("弧 AB＝", "8cm")],
              [f"中心角 {ANG('AOB')}＝40°×2＝80°", T(r"36\times\dfrac{80}{360}=8")]))
    return q


def en_page(no, sub, qs, ans, lead):
    c = ""
    for i, (f, cond, asks, why) in enumerate(qs):
        lines = "".join(base.ln(v, 26 if lab else 22, lab) for lab, v in asks)
        c += (f"<div class=cell><div class=tx><span class=no>({i + 1})</span><div>{cond}</div></div>"
              f"<div class=fg>{f.svg()}</div><div class=wk style='padding-left:0'>{base.st(*why)}</div>{lines}</div>")
    return (f"<div class='page{'' if ans else ' hide'}'>{head(no, '円周角の定理 練習' + sub, ans)}"
            f"<div class=big>{lead}</div>"
            f"<div class='grid c3' style='grid-template-rows:1fr 1fr'>{c}</div></div>")


# ---------- 検算 ----------
def fingerprints(qs_list):
    """図の『あたえた数の組と答え』（同じ問題かどうか）"""
    out = set()
    for qs in qs_list:
        for item in qs:
            f = item[0]
            given = tuple(sorted(m[3] for m in f.marks if m[3] not in ("x", "y")))
            xs = tuple(sorted(round(f.angle(m[0], m[1], m[2])) for m in f.marks if m[3] in ("x", "y")))
            pos = tuple(sorted((round(p[0], 3), round(p[1], 3)) for p in f.p.values()))
            out.add(("g", given, xs, len(f.p)))
            out.add(("p", pos))
    return out


def check():
    for t, _, _, e, v in KEISAN:
        assert sp.simplify(sp.expand(e) - sp.expand(v)) == 0, t
    xx, yy = sp.symbols("x y")
    assert sp.solve(sp.Eq((xx + 1) / 3, (xx - 3) / 2), xx) == [11]
    assert sp.solve([2 * xx + 3 * yy - 1, 3 * xx - 2 * yy - 8], [xx, yy]) == {xx: 2, yy: -1}
    assert set(sp.solve(3 * xx**2 + xx - 1, xx)) == {(-1 + r(13)) / 6, (-1 - r(13)) / 6}
    assert set(sp.solve(xx * (xx + 3) - 4 * (xx + 5), xx)) == {5, -4}
    vals = [2 * F(v)**2 for v in (-1, 0, 3)]          # -1≦x≦3 は 0 をふくむ → 最小は x=0
    assert min(vals) == 0 and max(vals) == 18
    assert EVEN == F(2, 5)
    assert sum(PAR) == 78
    assert 180 - F(360, 10) == 144
    ang = sp.solve(sp.Eq(2 * sp.pi * 5 * xx / 360, 2 * sp.pi), xx)[0]
    assert ang == 72 and sp.simplify(sp.pi * 25 * F(72, 360) - 5 * sp.pi) == 0
    assert F(54) * F(4, 3)**3 == 128
    # 円周角（図の角度は mark(val=…) で座標から確かめている。ここでは答えをもう一度、別の計算で）
    assert 64 * 2 == 128 and 360 - 140 * 2 == 80 and 180 - 90 - 27 == 63
    assert F(180 - 62 * 2, 2) == 28 and 96 - 38 == 58 and F(360, 12) / 2 * (1 + 3) == 60
    assert (24 + 31) * 2 == 110 and F(180 - 104, 2) == 38 and F(180 - 44, 2) == 68 and 50 == 50
    assert F(36) * F(40 * 2, 360) == 8
    q3, q4 = en_qs3(), en_qs4()
    # (4) の4点は同じ円周上（原点からの距離 1）、(5) の A は円の内側
    f4, f5 = q4[3][0], q4[4][0]
    assert all(abs(math.hypot(*f4.p[k]) - 1) < 1e-12 for k in "ABCD")
    assert math.hypot(*f5.p["A"]) < 0.98 and all(abs(math.hypot(*f5.p[k]) - 1) < 1e-12 for k in "BCD")
    # 前の回と同じ問題がないか
    assert not {k[0] for k in KEISAN} & ({k[0] for k in s2.ORIG_KEISAN} | {k[0] for k in s2.KEISAN})
    assert not {h[0] for h in HOUTEI} & ({h[0] for h in s2.ORIG_HOUTEI} | {h[0] for h in s2.HOUTEI})
    assert not {z[0] for z in ZUKEI[1:]} & ({z[0] for z in s2.ZUKEI} | {z[0] for z in base.ZUKEI})
    assert sum(PAR) not in (75, 85)
    old = fingerprints([base.en_qs(), s2.en_qs(), s2.en_qs2(), enA.p1(), enA.p2(), enA.p3(), enA.p4(),
                        enB.p1(), enB.p2(), enB.p3(), enB.p4(), enC.p1(), enC.p2(), enC.p3(), enC.p4()])
    for qs in (q3, q4):
        for item in qs:
            fp = fingerprints([[item]])
            assert not fp & old, (item[1], fp & old)
    print("確認OK：計算・方程式・確率・図形（SymPy・Fraction）と円の図の角度（座標）。前の回と同じ問題なし")


# ①の page1 は base.KEISAN を使う
base.KEISAN = KEISAN

if __name__ == "__main__":
    check()
    lead4 = f"次の図で，{X_} の値を求めなさい。（(5)(6) は問題文にしたがって答えなさい）"
    pages = lambda ans: (base.page1(ans).replace("入試対策 小問集合①", KIND) + page2(ans)
                         + en_page(3, "（3）", en_qs3(), ans, f"次の図で，{X_} の値を求めなさい。")
                         + en_page(4, "（4）", en_qs4(), ans, lead4))
    write_pdfs([(doc(CSS, pages(False)), f"{FILE}.pdf"), (doc(CSS, pages(True)), f"{FILE}_ans.pdf")])
