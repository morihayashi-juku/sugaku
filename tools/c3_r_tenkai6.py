"""中3前半 R 専用：展開・因数分解の練習と計算⑥（4ページ）＋こたえ（赤で書き込み）

  cd tools && python3 c3_r_tenkai6.py

- 12/17 先生の依頼「1、2ページ目 展開・因数分解、3、4ページ目 展開を使った計算問題。√ が入った問題も混ぜて」。
  その1＝展開の練習（①〜④の形を見分ける）／その2＝因数分解の練習（①〜④）／
  その3＝展開を使った計算①（くふうして計算4問＋√ の入った2乗4問）／
  その4＝展開を使った計算②（式の値4問＋√ の入った和と差の積・(x+a)(x+b) 4問）
- 紙面は c3_r_tenkai2 のまま（ポイント・例・書きこみ欄）。①〜⑤（c3_r_tenkai1〜5）と同じ式は出さない（check）。
- 出力：pdf/c3_r_tenkai6.pdf と c3_r_tenkai6_ans.pdf
"""
import sympy as sp

import c3_r_tenkai1 as R1
import c3_r_tenkai2 as R2
import c3_r_tenkai3 as R3
import c3_r_tenkai4 as R4
import c3_r_tenkai5 as R5
from c3_r_tenkai2 import ch, fk, ku, ta, tk, wa
from c3_r_tenkai4 import qkey
from texlib import doc, tex as T, write_pdfs

FILE = "c3_r_tenkai6"
r = sp.sqrt
x, a, y, b = R2.x_, R2.a_, R2.y_, R2.b_

TENKAI = [
    tk("(x+4)(x+6)", (x + 4) * (x + 6), 1, [r"!たして\ 10,\ \ かけて\ 24"], "x^2+10x+24"),
    tk("(x-8)^2", (x - 8)**2, 2, [r"!2倍\ {-16},\ \ 2乗\ 64"], "x^2-16x+64"),
    tk("(x+12)(x-12)", (x + 12) * (x - 12), 3, ["x^2-12^2"], "x^2-144"),
    tk("(x-9)(x+4)", (x - 9) * (x + 4), 1, [r"!たして\ {-5},\ \ かけて\ {-36}"], "x^2-5x-36"),
    tk("(a+5)^2", (a + 5)**2, 2, [r"!2倍\ 10,\ \ 2乗\ 25"], "a^2+10a+25"),
    tk("(x-3)(x-10)", (x - 3) * (x - 10), 1, [r"!たして\ {-13},\ \ かけて\ 30"], "x^2-13x+30"),
    tk("(y-9)(y+9)", (y - 9) * (y + 9), 3, ["y^2-9^2"], "y^2-81"),
    tk("(2x-3)(x+4)", (2 * x - 3) * (x + 4), 4, ["2x^2+8x-3x-12"], "2x^2+5x-12"),
]

INSUU = [
    fk("8x+24", 8 * x + 24, 1, [r"!共通な数\ 8"], "8(x+3)", 8 * (x + 3)),
    fk("x^2+11x+30", x**2 + 11 * x + 30, 2, [r"!かけて\ 30,\ たして\ 11\ \rightarrow\ 5,\ 6"], "(x+5)(x+6)", (x + 5) * (x + 6)),
    fk("x^2-121", x**2 - 121, 3, ["x^2-11^2"], "(x+11)(x-11)", (x + 11) * (x - 11)),
    fk("x^2+22x+121", x**2 + 22 * x + 121, 4, [r"!121=11^2,\ \ 22=2\times11"], "(x+11)^2", (x + 11)**2),
    fk("x^2-4x-32", x**2 - 4 * x - 32, 2, [r"!かけて\ {-32},\ たして\ {-4}\ \rightarrow\ {-8},\ 4"], "(x-8)(x+4)", (x - 8) * (x + 4)),
    fk("x^2-20x+100", x**2 - 20 * x + 100, 4, [r"!100=10^2,\ \ -20=2\times(-10)"], "(x-10)^2", (x - 10)**2),
    fk("a^2-144", a**2 - 144, 3, ["a^2-12^2"], "(a+12)(a-12)", (a + 12) * (a - 12)),
    fk("x^2+5x-24", x**2 + 5 * x - 24, 2, [r"!かけて\ {-24},\ たして\ 5\ \rightarrow\ 8,\ {-3}"], "(x+8)(x-3)", (x + 8) * (x - 3)),
]


def sq(q, v, s1, s2, s3, st, ans, av):
    return (T(q), v, [("前の2乗", s1), ("2倍", s2), ("後ろの2乗", s3)], st, ans, av)


KUFU_SQ = [
    ku(r"104^2", 104**2, "(100+4)^2", [r"100^2+2\times4\times100+4^2", "10000+800+16"], "10816"),
    ku(r"96^2", 96**2, "(100-4)^2", [r"100^2-2\times4\times100+4^2", "10000-800+16"], "9216"),
    ku(r"61\times59", 61 * 59, "(60+1)(60-1)", ["60^2-1^2", "3600-1"], "3599"),
    ku(r"85^2-15^2", 85**2 - 15**2, "(85+15)(85-15)", [r"100\times70"], "7000"),
    sq(r"(\sqrt{3}+1)^2", (r(3) + 1)**2, "3", r"2\sqrt{3}", "1", [r"3+2\sqrt{3}+1"], r"4+2\sqrt{3}", 4 + 2 * r(3)),
    sq(r"(\sqrt{10}+3)^2", (r(10) + 3)**2, "10", r"6\sqrt{10}", "9", [r"10+6\sqrt{10}+9"], r"19+6\sqrt{10}", 19 + 6 * r(10)),
    sq(r"(\sqrt{7}+\sqrt{5})^2", (r(7) + r(5))**2, "7", r"2\sqrt{35}", "5", [r"7+2\sqrt{35}+5"], r"12+2\sqrt{35}", 12 + 2 * r(35)),
    sq(r"(3\sqrt{3}-1)^2", (3 * r(3) - 1)**2, "27", r"-6\sqrt{3}", "1", [r"!(3\sqrt{3})^2=9\times3=27", r"27-6\sqrt{3}+1"],
       r"28-6\sqrt{3}", 28 - 6 * r(3)),
]

ATAI_PROD = [
    ch(r"x=\sqrt{2}+3", "x^2-6x+9", x**2 - 6 * x + 9, {x: r(2) + 3}, "(x-3)^2", [r"(\sqrt{2}+3-3)^2=(\sqrt{2})^2"], "2", 2),
    ch("x=99", "x^2+2x+1", x**2 + 2 * x + 1, {x: 99}, "(x+1)^2", ["(99+1)^2=100^2"], "10000", 10000),
    ch(r"x=\sqrt{5}-1", "x^2+2x+1", x**2 + 2 * x + 1, {x: r(5) - 1}, "(x+1)^2", [r"(\sqrt{5}-1+1)^2=(\sqrt{5})^2"], "5", 5),
    ch(r"a=\sqrt{3}+2,\ b=\sqrt{3}-2", "a^2-b^2", a**2 - b**2, {a: r(3) + 2, b: r(3) - 2}, "(a+b)(a-b)",
       [r"!a+b=2\sqrt{3},\ \ a-b=4", r"(a+b)(a-b)=2\sqrt{3}\times4"], r"8\sqrt{3}", 8 * r(3)),
    wa(r"(\sqrt{11}+3)(\sqrt{11}-3)", (r(11) + 3) * (r(11) - 3), "11", "9", ["11-9"], "2", 2),
    wa(r"(2\sqrt{2}+1)(2\sqrt{2}-1)", (2 * r(2) + 1) * (2 * r(2) - 1), "8", "1", ["8-1"], "7", 7),
    ta(r"(\sqrt{5}+4)(\sqrt{5}+1)", (r(5) + 4) * (r(5) + 1), "5", "4+1=5", r"4\times1=4", [r"5+5\sqrt{5}+4"], r"9+5\sqrt{5}", 9 + 5 * r(5)),
    ta(r"(\sqrt{3}-5)(\sqrt{3}+3)", (r(3) - 5) * (r(3) + 3), "3", "-5+3=-2", r"(-5)\times3=-15", [r"3-2\sqrt{3}-15"],
       r"-12-2\sqrt{3}", -12 - 2 * r(3)),
]

P3 = ("展開を使った計算①", "次の計算をしなさい。（(1)〜(4) はくふうして計算する）",
      ["100 や 60 に近い数は，" + T("(100+4)") + " のように分けて乗法公式を使う。" + T("a^2-b^2") + " は " + T("(a+b)(a-b)") + " にしてから。",
       "√ の入った2乗も " + T("(a+b)^2=a^2+2ab+b^2") + "。" + T(r"(\sqrt{7})^2=7") + "（√ の2乗は √ がとれる）。"],
     [r"101^2=(100+1)^2=10000+200+1=10201",
      r"(\sqrt{7}+2)^2=(\sqrt{7})^2+2\times2\times\sqrt{7}+2^2=11+4\sqrt{7}"], KUFU_SQ)
P4 = ("展開を使った計算②", "次の式の値を求めなさい（(1)〜(4)）。次の計算をしなさい（(5)〜(8)）。",
      ["式の値：そのまま代入しないで，<b>先に因数分解</b>してから代入する。" + T("a^2-b^2") + " は " + T("a+b") + "，" + T("a-b") + " を先に。",
       "√ の積：" + T("(a+b)(a-b)=a^2-b^2") + " → √ が消える。" + T("(x+a)(x+b)") + " はたして・かけて。"],
     [r"x=\sqrt{3}+1\ のとき\ x^2-2x+1=(x-1)^2=(\sqrt{3})^2=3",
      r"(\sqrt{3}+2)(\sqrt{3}-2)=3-4=-1"], ATAI_PROD)

PAGES = [R2.PAGES_ORIG[0][:4] + (TENKAI,), R2.PAGES_ORIG[1][:4] + (INSUU,), P3, P4]

OLD_LISTS = [list(l) for l in (R1.P1, R1.P2, R1.P3, R1.P4)]
OLD_PAGES = [p[4] for p in R2.PAGES_ORIG + list(R2.ALL_PAGES) + R3.PAGES + R4.PAGES + R5.PAGES]
W_BOX = dict(R2.W_BOX)


def check():
    old, old_v = set(), set()
    for lst in OLD_LISTS:
        old |= {q.replace(" ", "") for q, *_ in lst}
        old_v |= {R5.poly_key(it[1]) for it in lst} - {None}
    for lst in OLD_PAGES:
        old |= {qkey(q) for q, *_ in lst}
        old_v |= {R5.poly_key(it[1]) for it in lst} - {None}
    assert len(old) >= 170, len(old)
    new = [qkey(q) for _, _, _, _, lst in PAGES for q, *_ in lst]
    assert not [q for q in new if q in old], [q for q in new if q in old]
    assert len(set(new)) == len(new)
    newv = [R5.poly_key(it[1]) for lst in (TENKAI, INSUU) for it in lst]
    assert not [v for v in newv if v in old_v], "①〜⑤と同じ式（展開した形）"
    for lst in (TENKAI, INSUU, KUFU_SQ, ATAI_PROD):
        for q, v, sc, st, ans, av in lst:
            assert sp.simplify(sp.expand(v) - av) == 0, q
    for q, v, sc, st, ans, ae in INSUU:
        assert sp.factor(sp.expand(v)) == sp.factor(ae), q
    for q, v, sc, st, ans, av in KUFU_SQ[4:]:       # 書きこみ欄の合計が答え
        from sympy.parsing.sympy_parser import parse_expr
        s = sum(parse_expr(t.replace("\\sqrt{", "sqrt(").replace("}", ")"), transformations=R2.TR) for _, t in sc)
        assert sp.simplify(s - av) == 0, q
    print("確認OK")


def head(no, title, ans):
    kai = "<span class=kai>【解答】</span>" if ans else ""
    return (f"<div class=head><b>中3数学 展開・因数分解の練習と計算⑥ その{no}</b><span class=sub>{title}</span>{kai}"
            f"<span class=nm>名前 <span class=u></span></span></div>")


if __name__ == "__main__":
    check()
    R2.PAGES, R2.head = PAGES, head
    pages = lambda ans: "".join(R2.page(n, ans) for n in range(1, 5))
    write_pdfs([(doc(R2.CSS, pages(False)), f"{FILE}.pdf"), (doc(R2.CSS, pages(True)), f"{FILE}_ans.pdf")])
