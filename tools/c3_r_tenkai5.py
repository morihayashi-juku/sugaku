"""中3前半 R 専用：展開・因数分解の練習と計算⑤（4ページ）＋こたえ（赤で書き込み）

  cd tools && python3 c3_r_tenkai5.py

- 木12/17 用。④（c3_r_tenkai4）と同じ形：展開公式1ページ・因数分解1ページ・展開公式を使った計算（ルートあり）2ページ。
  c3_r_tenkai2 と同じ紙面・同じ部品（ポイント・例・書きこみ欄）で問題だけ入れかえ。
  その1＝展開の練習（①〜④の形を見分ける）／その2＝因数分解の練習（①〜④）／
  その3＝√ の入った (a+b)²（前の2乗・2倍・後ろの2乗）／その4＝√ の入った和と差の積・(x+a)(x+b)
- ①〜④（c3_r_tenkai1〜4）と同じ式は出さない（check で確かめる。文字列が同じもの、
  文字の式は展開すると同じになるもの（展開と因数分解をまたいでも）も出さない）。答えは SymPy で確かめる。
- 出力：pdf/c3_r_tenkai5.pdf と c3_r_tenkai5_ans.pdf
"""
import sympy as sp

import c3_r_tenkai1 as R1
import c3_r_tenkai2 as R2
import c3_r_tenkai3 as R3
import c3_r_tenkai4 as R4
from c3_r_tenkai2 import fk, ta, tk, wa
from c3_r_tenkai4 import qkey
from texlib import doc, tex as T, write_pdfs

FILE = "c3_r_tenkai5"
r = sp.sqrt
x, a, y = R2.x_, R2.a_, R2.y_

TENKAI = [
    tk("(x+2)(x+8)", (x + 2) * (x + 8), 1, [r"!たして\ 10,\ \ かけて\ 16"], "x^2+10x+16"),
    tk("(x+10)^2", (x + 10)**2, 2, [r"!2倍\ 20,\ \ 2乗\ 100"], "x^2+20x+100"),
    tk("(a+4)(a-4)", (a + 4) * (a - 4), 3, ["a^2-4^2"], "a^2-16"),
    tk("(x+9)(x-2)", (x + 9) * (x - 2), 1, [r"!たして\ 7,\ \ かけて\ {-18}"], "x^2+7x-18"),
    tk("(a-5)^2", (a - 5)**2, 2, [r"!2倍\ {-10},\ \ 2乗\ 25"], "a^2-10a+25"),
    tk("(x-2)(x-6)", (x - 2) * (x - 6), 1, [r"!たして\ {-8},\ \ かけて\ 12"], "x^2-8x+12"),
    tk("(y+3)(y-3)", (y + 3) * (y - 3), 3, ["y^2-3^2"], "y^2-9"),
    tk("(2x+5)(x-3)", (2 * x + 5) * (x - 3), 4, ["2x^2-6x+5x-15"], "2x^2-x-15"),
]

INSUU = [
    fk("7x-14", 7 * x - 14, 1, [r"!共通な数\ 7"], "7(x-2)", 7 * (x - 2)),
    fk("x^2+6x+8", x**2 + 6 * x + 8, 2, [r"!かけて\ 8,\ たして\ 6\ \rightarrow\ 2,\ 4"], "(x+2)(x+4)", (x + 2) * (x + 4)),
    fk("x^2-100", x**2 - 100, 3, ["x^2-10^2"], "(x+10)(x-10)", (x + 10) * (x - 10)),
    fk("x^2+16x+64", x**2 + 16 * x + 64, 4, [r"!64=8^2,\ \ 16=2\times8"], "(x+8)^2", (x + 8)**2),
    fk("x^2-2x-15", x**2 - 2 * x - 15, 2, [r"!かけて\ {-15},\ たして\ {-2}\ \rightarrow\ {-5},\ 3"], "(x-5)(x+3)", (x - 5) * (x + 3)),
    fk("x^2-18x+81", x**2 - 18 * x + 81, 4, [r"!81=9^2,\ \ -18=2\times(-9)"], "(x-9)^2", (x - 9)**2),
    fk("y^2-49", y**2 - 49, 3, ["y^2-7^2"], "(y+7)(y-7)", (y + 7) * (y - 7)),
    fk("x^2+2x-24", x**2 + 2 * x - 24, 2, [r"!かけて\ {-24},\ たして\ 2\ \rightarrow\ 6,\ {-4}"], "(x+6)(x-4)", (x + 6) * (x - 4)),
]

SQ = [
    (r"(\sqrt{6}+1)^2", (r(6) + 1)**2, ["6", r"2\sqrt{6}", "1"], [r"6+2\sqrt{6}+1"], r"7+2\sqrt{6}", 7 + 2 * r(6)),
    (r"(\sqrt{2}-4)^2", (r(2) - 4)**2, ["2", r"-8\sqrt{2}", "16"], [r"2-8\sqrt{2}+16"], r"18-8\sqrt{2}", 18 - 8 * r(2)),
    (r"(\sqrt{5}+3)^2", (r(5) + 3)**2, ["5", r"6\sqrt{5}", "9"], [r"5+6\sqrt{5}+9"], r"14+6\sqrt{5}", 14 + 6 * r(5)),
    (r"(\sqrt{7}-2)^2", (r(7) - 2)**2, ["7", r"-4\sqrt{7}", "4"], [r"7-4\sqrt{7}+4"], r"11-4\sqrt{7}", 11 - 4 * r(7)),
    (r"(\sqrt{5}+\sqrt{2})^2", (r(5) + r(2))**2, ["5", r"2\sqrt{10}", "2"], [r"5+2\sqrt{10}+2"], r"7+2\sqrt{10}", 7 + 2 * r(10)),
    (r"(\sqrt{7}-\sqrt{3})^2", (r(7) - r(3))**2, ["7", r"-2\sqrt{21}", "3"], [r"7-2\sqrt{21}+3"], r"10-2\sqrt{21}", 10 - 2 * r(21)),
    (r"(2\sqrt{2}+1)^2", (2 * r(2) + 1)**2, ["8", r"4\sqrt{2}", "1"], [r"!(2\sqrt{2})^2=4\times2=8", r"8+4\sqrt{2}+1"],
     r"9+4\sqrt{2}", 9 + 4 * r(2)),
    (r"(2-\sqrt{5})^2", (2 - r(5))**2, ["4", r"-4\sqrt{5}", "5"], [r"4-4\sqrt{5}+5"], r"9-4\sqrt{5}", 9 - 4 * r(5)),
]
SQ = [(T(q), v, list(zip(["前の2乗", "2倍", "後ろの2乗"], sc)), st, ans, av) for q, v, sc, st, ans, av in SQ]

PROD = [
    wa(r"(\sqrt{6}+2)(\sqrt{6}-2)", (r(6) + 2) * (r(6) - 2), "6", "4", ["6-4"], "2", 2),
    wa(r"(\sqrt{2}+1)(\sqrt{2}-1)", (r(2) + 1) * (r(2) - 1), "2", "1", ["2-1"], "1", 1),
    wa(r"(\sqrt{6}-\sqrt{2})(\sqrt{6}+\sqrt{2})", (r(6) - r(2)) * (r(6) + r(2)), "6", "2", ["6-2"], "4", 4),
    wa(r"(2\sqrt{5}+3)(2\sqrt{5}-3)", (2 * r(5) + 3) * (2 * r(5) - 3), "20", "9", ["20-9"], "11", 11),
    ta(r"(\sqrt{3}+5)(\sqrt{3}+2)", (r(3) + 5) * (r(3) + 2), "3", "5+2=7", r"5\times2=10", [r"3+7\sqrt{3}+10"], r"13+7\sqrt{3}", 13 + 7 * r(3)),
    ta(r"(\sqrt{2}-4)(\sqrt{2}+1)", (r(2) - 4) * (r(2) + 1), "2", "-4+1=-3", r"(-4)\times1=-4", [r"2-3\sqrt{2}-4"],
       r"-2-3\sqrt{2}", -2 - 3 * r(2)),
    ta(r"(\sqrt{6}+3)(\sqrt{6}-1)", (r(6) + 3) * (r(6) - 1), "6", "3-1=2", r"3\times(-1)=-3", [r"6+2\sqrt{6}-3"], r"3+2\sqrt{6}", 3 + 2 * r(6)),
    ta(r"(\sqrt{7}-2)(\sqrt{7}-4)", (r(7) - 2) * (r(7) - 4), "7", "-2-4=-6", r"(-2)\times(-4)=8", [r"7-6\sqrt{7}+8"],
       r"15-6\sqrt{7}", 15 - 6 * r(7)),
]

# 紙面（ポイント・例）は c3_r_tenkai2 のまま、問題だけ入れかえる
PAGES = [p[:4] + (lst,) for p, lst in zip(R2.PAGES, (TENKAI, INSUU, SQ, PROD))]

# ①〜④で使った問題（R2.check が R2 の ALL_PAGES を書きかえる前に集めておく）
OLD_LISTS = [list(l) for l in (R1.P1, R1.P2, R1.P3, R1.P4)]
OLD_PAGES = [p[4] for p in R2.PAGES_ORIG + list(R2.ALL_PAGES) + R3.PAGES + R4.PAGES]
OLD_EXAMPLES = [ex for p in R2.PAGES_ORIG + list(R2.ALL_PAGES) + R3.PAGES for ex in p[3]]


def poly_key(v):
    """文字の式なら展開した形（展開・因数分解をまたいで同じ式を見つける）。数なら None"""
    e = sp.sympify(v, locals={"x": x, "y": y, "a": a, "b": R2.b_}) if isinstance(v, str) else v
    e = sp.expand(e)
    return sp.srepr(e) if e.free_symbols else None


def check():
    # 1) 同じ式を出していない（①〜④の問題の文字列・文字の式は展開した値でも）
    old, old_v = set(), set()
    for lst in OLD_LISTS:
        old |= {q.replace(" ", "") for q, *_ in lst}
        old_v |= {poly_key(it[1]) for it in lst} - {None}
    for lst in OLD_PAGES:
        old |= {qkey(q) for q, *_ in lst}
        old_v |= {poly_key(it[1]) for it in lst} - {None}
    assert len(old) >= 140, len(old)          # 集め忘れがないか（①〜④で 150 種類ほど）
    new = [qkey(q) for _, _, _, _, lst in PAGES for q, *_ in lst]
    dup = [q for q in new if q in old]
    assert not dup, ("①〜④と同じ式", dup)
    assert len(set(new)) == len(new), "⑤の中で同じ式"
    new_v = [poly_key(it[1]) for lst in (TENKAI, INSUU) for it in lst]
    dupv = [qkey(it[0]) for lst in (TENKAI, INSUU) for it in lst if poly_key(it[1]) in old_v]
    assert not dupv, ("①〜④と展開すると同じ式", dupv)
    assert len(set(new_v)) == len(new_v), "⑤の中で展開すると同じ式"
    # 例（ポイントの下の例）と同じ式も出さない
    for e in OLD_EXAMPLES:
        for q in new:
            assert q not in e.replace(" ", ""), ("例と同じ", q)
    # 2) 答え・その3 の書きこみ欄の合計（c3_r_tenkai2 の check を⑤の問題で使う）
    R2.check.__globals__["PAGES"], R2.check.__globals__["ALL_PAGES"] = PAGES, []
    R2.check.__globals__["P1"] = SQ
    R2.check()
    # 3) 展開の答えはかっこなし・因数分解は最後までできている・書きこみ欄の数が合う
    for q, v, sc, st, ans, ae in TENKAI:
        assert "(" not in ans, q
    for q, v, sc, st, ans, ae in INSUU:
        assert sp.factor(sp.expand(v)) == sp.factor(ae), q
        assert sp.expand(ae - v) == 0, q
    for q, v, sc, st, ans, av in PROD:
        labs = dict(sc)
        if "たして" in labs:                    # 前の2乗＋(たして)√○＋かけて＝答え
            s0 = sp.Integer(labs["前の2乗"])
            t = sp.sympify(labs["たして"].split("=")[-1])
            k = sp.sympify(labs["かけて"].split("=")[-1])
            assert sp.simplify(s0 + t * sp.sqrt(s0) + k - av) == 0, q
        else:                                   # 前の2乗−後ろの2乗＝答え
            assert sp.Integer(labs["前の2乗"]) - sp.Integer(labs["後ろの2乗"]) == av, q
    print("⑤ 確認OK（①〜④と同じ式なし）")


def head(no, title, ans):
    kai = "<span class=kai>【解答】</span>" if ans else ""
    return (f"<div class=head><b>中3数学 展開・因数分解の練習と計算⑤ その{no}</b><span class=sub>{title}</span>{kai}"
            f"<span class=nm>名前 <span class=u></span></span></div>")


if __name__ == "__main__":
    check()
    R2.PAGES, R2.head = PAGES, head
    pages = lambda ans: "".join(R2.page(n, ans) for n in range(1, 5))
    write_pdfs([(doc(R2.CSS, pages(False)), f"{FILE}.pdf"), (doc(R2.CSS, pages(True)), f"{FILE}_ans.pdf")])
