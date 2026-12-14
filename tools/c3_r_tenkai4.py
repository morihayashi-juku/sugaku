"""中3前半 R 専用：展開・因数分解の練習と計算④（4ページ）＋こたえ（赤で書き込み）

  cd tools && python3 c3_r_tenkai4.py

- 12/14 先生の希望「展開公式の問題1ページ、因数分解の問題1ページ、展開公式を使った計算（ルートあり）2ページ」。
  c3_r_tenkai2 と同じ紙面・同じ部品（ポイント・例・書きこみ欄）で数を変えたもの。
  その1＝展開の練習（①〜④の形を見分ける）／その2＝因数分解の練習（①〜④）／
  その3＝√ の入った (a+b)²（前の2乗・2倍・後ろの2乗）／その4＝√ の入った和と差の積・(x+a)(x+b)
- ①②③（c3_r_tenkai1〜3）と同じ式は出さない（check で確かめる）。答えは SymPy で確かめる。
- 出力：pdf/c3_r_tenkai4.pdf と c3_r_tenkai4_ans.pdf
"""
import re

import sympy as sp
from sympy.parsing.sympy_parser import implicit_multiplication_application, parse_expr, standard_transformations

import c3_r_tenkai1 as R1
import c3_r_tenkai2 as R2
import c3_r_tenkai3 as R3
from c3_r_tenkai2 import fk, ta, tk, wa
from texlib import doc, tex as T, write_pdfs

FILE = "c3_r_tenkai4"
TR = standard_transformations + (implicit_multiplication_application,)
r = sp.sqrt
x, a, y = R2.x_, R2.a_, R2.y_

TENKAI = [
    tk("(x+3)(x+7)", (x + 3) * (x + 7), 1, [r"!たして\ 10,\ \ かけて\ 21"], "x^2+10x+21"),
    tk("(x+9)^2", (x + 9)**2, 2, [r"!2倍\ 18,\ \ 2乗\ 81"], "x^2+18x+81"),
    tk("(x-6)(x+6)", (x - 6) * (x + 6), 3, ["x^2-6^2"], "x^2-36"),
    tk("(x+8)(x-5)", (x + 8) * (x - 5), 1, [r"!たして\ 3,\ \ かけて\ {-40}"], "x^2+3x-40"),
    tk("(a-7)^2", (a - 7)**2, 2, [r"!2倍\ {-14},\ \ 2乗\ 49"], "a^2-14a+49"),
    tk("(x-4)(x-5)", (x - 4) * (x - 5), 1, [r"!たして\ {-9},\ \ かけて\ 20"], "x^2-9x+20"),
    tk("(y+11)(y-11)", (y + 11) * (y - 11), 3, ["y^2-11^2"], "y^2-121"),
    tk("(3x+2)(x-4)", (3 * x + 2) * (x - 4), 4, ["3x^2-12x+2x-8"], "3x^2-10x-8"),
]

INSUU = [
    fk("6x-18", 6 * x - 18, 1, [r"!共通な数\ 6"], "6(x-3)", 6 * (x - 3)),
    fk("x^2+8x+15", x**2 + 8 * x + 15, 2, [r"!かけて\ 15,\ たして\ 8\ \rightarrow\ 3,\ 5"], "(x+3)(x+5)", (x + 3) * (x + 5)),
    fk("x^2-64", x**2 - 64, 3, ["x^2-8^2"], "(x+8)(x-8)", (x + 8) * (x - 8)),
    fk("x^2+14x+49", x**2 + 14 * x + 49, 4, [r"!49=7^2,\ \ 14=2\times7"], "(x+7)^2", (x + 7)**2),
    fk("x^2-3x-28", x**2 - 3 * x - 28, 2, [r"!かけて\ {-28},\ たして\ {-3}\ \rightarrow\ {-7},\ 4"], "(x-7)(x+4)", (x - 7) * (x + 4)),
    fk("x^2-12x+36", x**2 - 12 * x + 36, 4, [r"!36=6^2,\ \ -12=2\times(-6)"], "(x-6)^2", (x - 6)**2),
    fk("y^2-25", y**2 - 25, 3, ["y^2-5^2"], "(y+5)(y-5)", (y + 5) * (y - 5)),
    fk("x^2+4x-21", x**2 + 4 * x - 21, 2, [r"!かけて\ {-21},\ たして\ 4\ \rightarrow\ 7,\ {-3}"], "(x+7)(x-3)", (x + 7) * (x - 3)),
]

SQ = [
    (r"(\sqrt{2}+3)^2", (r(2) + 3)**2, ["2", r"6\sqrt{2}", "9"], [r"2+6\sqrt{2}+9"], r"11+6\sqrt{2}", 11 + 6 * r(2)),
    (r"(\sqrt{7}-1)^2", (r(7) - 1)**2, ["7", r"-2\sqrt{7}", "1"], [r"7-2\sqrt{7}+1"], r"8-2\sqrt{7}", 8 - 2 * r(7)),
    (r"(\sqrt{5}+2)^2", (r(5) + 2)**2, ["5", r"4\sqrt{5}", "4"], [r"5+4\sqrt{5}+4"], r"9+4\sqrt{5}", 9 + 4 * r(5)),
    (r"(\sqrt{3}-5)^2", (r(3) - 5)**2, ["3", r"-10\sqrt{3}", "25"], [r"3-10\sqrt{3}+25"], r"28-10\sqrt{3}", 28 - 10 * r(3)),
    (r"(\sqrt{7}+\sqrt{2})^2", (r(7) + r(2))**2, ["7", r"2\sqrt{14}", "2"], [r"7+2\sqrt{14}+2"], r"9+2\sqrt{14}", 9 + 2 * r(14)),
    (r"(\sqrt{6}-\sqrt{5})^2", (r(6) - r(5))**2, ["6", r"-2\sqrt{30}", "5"], [r"6-2\sqrt{30}+5"], r"11-2\sqrt{30}", 11 - 2 * r(30)),
    (r"(3\sqrt{2}+1)^2", (3 * r(2) + 1)**2, ["18", r"6\sqrt{2}", "1"], [r"!(3\sqrt{2})^2=9\times2=18", r"18+6\sqrt{2}+1"],
     r"19+6\sqrt{2}", 19 + 6 * r(2)),
    (r"(4-\sqrt{3})^2", (4 - r(3))**2, ["16", r"-8\sqrt{3}", "3"], [r"16-8\sqrt{3}+3"], r"19-8\sqrt{3}", 19 - 8 * r(3)),
]
SQ = [(T(q), v, list(zip(["前の2乗", "2倍", "後ろの2乗"], sc)), st, ans, av) for q, v, sc, st, ans, av in SQ]

PROD = [
    wa(r"(\sqrt{7}+3)(\sqrt{7}-3)", (r(7) + 3) * (r(7) - 3), "7", "9", ["7-9"], "-2", -2),
    wa(r"(\sqrt{10}+1)(\sqrt{10}-1)", (r(10) + 1) * (r(10) - 1), "10", "1", ["10-1"], "9", 9),
    wa(r"(\sqrt{5}-\sqrt{3})(\sqrt{5}+\sqrt{3})", (r(5) - r(3)) * (r(5) + r(3)), "5", "3", ["5-3"], "2", 2),
    wa(r"(3\sqrt{2}+2)(3\sqrt{2}-2)", (3 * r(2) + 2) * (3 * r(2) - 2), "18", "4", ["18-4"], "14", 14),
    ta(r"(\sqrt{2}+4)(\sqrt{2}+3)", (r(2) + 4) * (r(2) + 3), "2", "4+3=7", r"4\times3=12", [r"2+7\sqrt{2}+12"], r"14+7\sqrt{2}", 14 + 7 * r(2)),
    ta(r"(\sqrt{3}-6)(\sqrt{3}+2)", (r(3) - 6) * (r(3) + 2), "3", "-6+2=-4", r"(-6)\times2=-12", [r"3-4\sqrt{3}-12"],
       r"-9-4\sqrt{3}", -9 - 4 * r(3)),
    ta(r"(\sqrt{7}+5)(\sqrt{7}-1)", (r(7) + 5) * (r(7) - 1), "7", "5-1=4", r"5\times(-1)=-5", [r"7+4\sqrt{7}-5"], r"2+4\sqrt{7}", 2 + 4 * r(7)),
    ta(r"(\sqrt{5}-2)(\sqrt{5}-3)", (r(5) - 2) * (r(5) - 3), "5", "-2-3=-5", r"(-2)\times(-3)=6", [r"5-5\sqrt{5}+6"],
       r"11-5\sqrt{5}", 11 - 5 * r(5)),
]

# 紙面（ポイント・例）は c3_r_tenkai2 のまま、問題だけ入れかえる
PAGES = [p[:4] + (lst,) for p, lst in zip(R2.PAGES, (TENKAI, INSUU, SQ, PROD))]


def qkey(h):
    m = re.search(r'data-t="([^"]*)"', h)
    return (m.group(1) if m else h).replace(" ", "")


def check():
    R2.check.__globals__["PAGES"], R2.check.__globals__["ALL_PAGES"] = PAGES, []
    R2.check.__globals__["P1"] = SQ
    R2.check()                             # 答え・その3 の書きこみ欄の合計を確かめる
    for q, v, sc, st, ans, ae in INSUU:     # 因数分解は最後までできているか
        assert sp.factor(sp.expand(v)) == sp.factor(ae), q
    old = set()
    for lst in (R1.P1, R1.P2, R1.P3, R1.P4):
        old |= {q.replace(" ", "") for q, *_ in lst}
    for _, _, _, _, lst in R2.PAGES_ORIG + R2.ALL_PAGES + R3.PAGES:
        old |= {qkey(q) for q, *_ in lst}
    new = [qkey(q) for _, _, _, _, lst in PAGES for q, *_ in lst]
    dup = [q for q in new if q in old]
    assert not dup, dup
    assert len(set(new)) == len(new)


def head(no, title, ans):
    kai = "<span class=kai>【解答】</span>" if ans else ""
    return (f"<div class=head><b>中3数学 展開・因数分解の練習と計算④ その{no}</b><span class=sub>{title}</span>{kai}"
            f"<span class=nm>名前 <span class=u></span></span></div>")


R2.PAGES_ORIG = list(R2.PAGES)

if __name__ == "__main__":
    check()
    R2.PAGES, R2.head = PAGES, head
    pages = lambda ans: "".join(R2.page(n, ans) for n in range(1, 5))
    write_pdfs([(doc(R2.CSS, pages(False)), f"{FILE}.pdf"), (doc(R2.CSS, pages(True)), f"{FILE}_ans.pdf")])
