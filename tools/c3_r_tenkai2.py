"""中3前半 R 専用：展開・因数分解の練習と計算（4ページ）＋こたえ（赤で書き込み）

  cd tools && python3 c3_r_tenkai2.py

- 12/8 先生の依頼「展開、因数分解を使った計算も。(√7+2)² のようなもの」。c3_r_tenkai1 の続き（同じ紙面）。
  12/8 の作り直し（先生の希望「展開・因数分解の問題2ページ＋計算2ページ」）：
  その1＝展開の練習（①〜④の形を見分ける）／その2＝因数分解の練習（①〜④）／その3＝√ の入った (a+b)²／
  その4＝√ の入った (a+b)(a−b)・(x+a)(x+b)。くふうして計算（P3）・式の値（P4）は ALL_PAGES に残してある（次の回に使える）
- 答えは SymPy で確かめる（check）。
- 出力：pdf/c3_r_tenkai2.pdf と c3_r_tenkai2_ans.pdf
"""
import sympy as sp
from sympy.parsing.sympy_parser import implicit_multiplication_application, parse_expr, standard_transformations

from c3_r_tenkai1 import CSS as CSS1, A, box

CSS = CSS1 + ".head .u { width: 22mm; }\n"
from texlib import doc, tex as T, write_pdfs

FILE = "c3_r_tenkai2"
TR = standard_transformations + (implicit_multiplication_application,)
r = sp.sqrt
x_, y_, a_, b_ = sp.symbols("x y a b")

# (問題 html, 問題の値, 書きこみ欄 [(ラベル, tex)], 途中式 tex[], 答え tex, 答えの値)
P1 = [
    (T(r"(\sqrt{7}+2)^2"), (r(7) + 2)**2, ["7", r"4\sqrt{7}", "4"], [r"7+4\sqrt{7}+4"], r"11+4\sqrt{7}", 11 + 4 * r(7)),
    (T(r"(\sqrt{5}-1)^2"), (r(5) - 1)**2, ["5", r"-2\sqrt{5}", "1"], [r"5-2\sqrt{5}+1"], r"6-2\sqrt{5}", 6 - 2 * r(5)),
    (T(r"(\sqrt{3}+4)^2"), (r(3) + 4)**2, ["3", r"8\sqrt{3}", "16"], [r"3+8\sqrt{3}+16"], r"19+8\sqrt{3}", 19 + 8 * r(3)),
    (T(r"(\sqrt{6}-2)^2"), (r(6) - 2)**2, ["6", r"-4\sqrt{6}", "4"], [r"6-4\sqrt{6}+4"], r"10-4\sqrt{6}", 10 - 4 * r(6)),
    (T(r"(\sqrt{3}+\sqrt{2})^2"), (r(3) + r(2))**2, ["3", r"2\sqrt{6}", "2"], [r"3+2\sqrt{6}+2"], r"5+2\sqrt{6}", 5 + 2 * r(6)),
    (T(r"(\sqrt{5}-\sqrt{3})^2"), (r(5) - r(3))**2, ["5", r"-2\sqrt{15}", "3"], [r"5-2\sqrt{15}+3"], r"8-2\sqrt{15}", 8 - 2 * r(15)),
    (T(r"(2\sqrt{3}+1)^2"), (2 * r(3) + 1)**2, ["12", r"4\sqrt{3}", "1"], [r"!(2\sqrt{3})^2=4\times3=12", r"12+4\sqrt{3}+1"],
     r"13+4\sqrt{3}", 13 + 4 * r(3)),
    (T(r"(3-\sqrt{2})^2"), (3 - r(2))**2, ["9", r"-6\sqrt{2}", "2"], [r"9-6\sqrt{2}+2"], r"11-6\sqrt{2}", 11 - 6 * r(2)),
]
P1 = [(q, v, list(zip(["前の2乗", "2倍", "後ろの2乗"], sc)), st, ans, av) for q, v, sc, st, ans, av in P1]


def wa(q, v, s1, s2, st, ans, av):
    return (T(q), v, [("前の2乗", s1), ("後ろの2乗", s2)], st, ans, av)


def ta(q, v, s0, s1, s2, st, ans, av):
    return (T(q), v, [("前の2乗", s0), ("たして", s1), ("かけて", s2)], st, ans, av)


P2 = [
    wa(r"(\sqrt{5}+2)(\sqrt{5}-2)", (r(5) + 2) * (r(5) - 2), "5", "4", ["5-4"], "1", 1),
    wa(r"(\sqrt{6}+3)(\sqrt{6}-3)", (r(6) + 3) * (r(6) - 3), "6", "9", ["6-9"], "-3", -3),
    wa(r"(\sqrt{7}-\sqrt{2})(\sqrt{7}+\sqrt{2})", (r(7) - r(2)) * (r(7) + r(2)), "7", "2", ["7-2"], "5", 5),
    wa(r"(2\sqrt{3}+1)(2\sqrt{3}-1)", (2 * r(3) + 1) * (2 * r(3) - 1), "12", "1", ["12-1"], "11", 11),
    ta(r"(\sqrt{3}+4)(\sqrt{3}+1)", (r(3) + 4) * (r(3) + 1), "3", r"4+1=5", r"4\times1=4", [r"3+5\sqrt{3}+4"], r"7+5\sqrt{3}", 7 + 5 * r(3)),
    ta(r"(\sqrt{2}-5)(\sqrt{2}+3)", (r(2) - 5) * (r(2) + 3), "2", "-5+3=-2", r"(-5)\times3=-15", [r"2-2\sqrt{2}-15"],
       r"-13-2\sqrt{2}", -13 - 2 * r(2)),
    ta(r"(\sqrt{5}+6)(\sqrt{5}-2)", (r(5) + 6) * (r(5) - 2), "5", "6-2=4", r"6\times(-2)=-12", [r"5+4\sqrt{5}-12"],
       r"-7+4\sqrt{5}", -7 + 4 * r(5)),
    ta(r"(\sqrt{6}-1)(\sqrt{6}-4)", (r(6) - 1) * (r(6) - 4), "6", "-1-4=-5", r"(-1)\times(-4)=4", [r"6-5\sqrt{6}+4"],
       r"10-5\sqrt{6}", 10 - 5 * r(6)),
]


def ku(q, v, form, st, ans):
    return (T(q), v, [("どの形にする？", form)], st, ans, sp.Integer(ans))


P3 = [
    ku(r"102^2", 102**2, "(100+2)^2", [r"100^2+2\times2\times100+2^2", "10000+400+4"], "10404"),
    ku(r"98^2", 98**2, "(100-2)^2", [r"100^2-2\times2\times100+2^2", "10000-400+4"], "9604"),
    ku(r"51\times49", 51 * 49, "(50+1)(50-1)", ["50^2-1^2", "2500-1"], "2499"),
    ku(r"103\times97", 103 * 97, "(100+3)(100-3)", ["100^2-3^2", "10000-9"], "9991"),
    ku(r"99^2", 99**2, "(100-1)^2", [r"100^2-2\times1\times100+1^2", "10000-200+1"], "9801"),
    ku(r"75^2-25^2", 75**2 - 25**2, "(75+25)(75-25)", [r"100\times50"], "5000"),
    ku(r"58^2-42^2", 58**2 - 42**2, "(58+42)(58-42)", [r"100\times16"], "1600"),
    ku(r"37^2-13^2", 37**2 - 13**2, "(37+13)(37-13)", [r"50\times24"], "1200"),
]


def ch(cond, expr, e, sub, fac, st, ans, av):
    """式の値：cond のとき expr の値。e は値を出す式、sub は代入"""
    q = f"{T(cond)} のとき，{T(expr)} の値"
    return (q, e.subs(sub), [("因数分解すると", fac)], st, ans, av)


P4 = [
    ch(r"x=\sqrt{5}+1", "x^2-2x+1", x_**2 - 2 * x_ + 1, {x_: r(5) + 1}, "(x-1)^2", [r"(\sqrt{5}+1-1)^2=(\sqrt{5})^2"], "5", 5),
    ch(r"x=\sqrt{3}-2", "x^2+4x+4", x_**2 + 4 * x_ + 4, {x_: r(3) - 2}, "(x+2)^2", [r"(\sqrt{3}-2+2)^2=(\sqrt{3})^2"], "3", 3),
    ch("x=98", "x^2+4x+4", x_**2 + 4 * x_ + 4, {x_: 98}, "(x+2)^2", ["(98+2)^2=100^2"], "10000", 10000),
    ch("x=27", "x^2-6x+9", x_**2 - 6 * x_ + 9, {x_: 27}, "(x-3)^2", ["(27-3)^2=24^2"], "576", 576),
    ch(r"x=\sqrt{7}+3", "x^2-6x+9", x_**2 - 6 * x_ + 9, {x_: r(7) + 3}, "(x-3)^2", [r"(\sqrt{7}+3-3)^2=(\sqrt{7})^2"], "7", 7),
    ch(r"a=\sqrt{2}+1,\ b=\sqrt{2}-1", "a^2-b^2", a_**2 - b_**2, {a_: r(2) + 1, b_: r(2) - 1}, "(a+b)(a-b)",
       [r"!a+b=2\sqrt{2},\ \ a-b=2", r"(a+b)(a-b)=2\sqrt{2}\times2"], r"4\sqrt{2}", 4 * r(2)),
    ch(r"a=\sqrt{2}+1,\ b=\sqrt{2}-1", "a^2+2ab+b^2", a_**2 + 2 * a_ * b_ + b_**2, {a_: r(2) + 1, b_: r(2) - 1}, "(a+b)^2",
       [r"!a+b=2\sqrt{2}", r"(a+b)^2=(2\sqrt{2})^2=4\times2"], "8", 8),
    ch(r"x=\sqrt{6}+2,\ y=\sqrt{6}-2", "x^2-y^2", x_**2 - y_**2, {x_: r(6) + 2, y_: r(6) - 2}, "(x+y)(x-y)",
       [r"!x+y=2\sqrt{6},\ \ x-y=4", r"(x+y)(x-y)=2\sqrt{6}\times4"], r"8\sqrt{6}", 8 * r(6)),
]

ALL_PAGES = [
    ("√ の入った2乗", "次の計算をしなさい。",
     ["乗法公式 " + T("(a+b)^2=a^2+2ab+b^2") + " を，√ の入った数にも使う。",
      T(r"(\sqrt{7})^2=7") + "（√ の2乗は √ がとれる）。最後に，数どうし・√ どうしをまとめる。"],
     [r"(\sqrt{7}+2)^2=(\sqrt{7})^2+2\times2\times\sqrt{7}+2^2=7+4\sqrt{7}+4=11+4\sqrt{7}"], P1),
    ("√ の入った積", "次の計算をしなさい。",
     [T("(a+b)(a-b)=a^2-b^2") + "　→ √ が消えて，数だけになる。",
      T("(x+a)(x+b)=x^2+(a+b)x+ab") + " の " + T("x") + " が √ になっただけ（たして・かけて）。"],
     [r"(\sqrt{3}+2)(\sqrt{3}-2)=3-4=-1",
      r"(\sqrt{2}+3)(\sqrt{2}+1)=2+4\sqrt{2}+3=5+4\sqrt{2}"], P2),
    ("くふうして計算", "くふうして計算しなさい。",
     ["100 や 50 に近い数は，" + T("(100+2)") + " のように分けて，乗法公式を使う。",
      T("a^2-b^2") + " は " + T("(a+b)(a-b)") + " に因数分解してから計算すると楽。"],
     [r"101^2=(100+1)^2=10000+200+1=10201",
      r"\qquad 65^2-35^2=(65+35)(65-35)=100\times30=3000"], P3),
    ("式の値", "次の式の値を求めなさい。",
     ["そのまま代入しないで，<b>先に因数分解</b>してから代入すると，計算がかんたんになる。",
      T("a^2-b^2") + " は " + T("a+b") + " と " + T("a-b") + " を先に計算しておく。"],
     [r"x=\sqrt{3}+1\ のとき\ x^2-2x+1=(x-1)^2=(\sqrt{3}+1-1)^2=(\sqrt{3})^2=3"], P4),
]


# ---- 12/8 先生の希望「展開・因数分解の問題を2ページ、計算を2ページ」→ その1 展開／その2 因数分解／その3・4 √ の計算 ----
# （くふうして計算 P3・式の値 P4 は今回は使わない。ALL_PAGES に残してある）
x, a = x_, a_
FORM = {1: r"\text{①}", 2: r"\text{②}", 3: r"\text{③}", 4: r"\text{④}"}


def tk(q, e, f, st, ans):
    return (T(q), e, [("どの形？", FORM[f])], st, ans, sp.expand(e))


TENKAI = [
    tk("(x+5)(x+3)", (x + 5) * (x + 3), 1, [r"!たして\ 8,\ \ かけて\ 15"], "x^2+8x+15"),
    tk("(x-4)^2", (x - 4)**2, 2, [r"!2倍\ {-8},\ \ 2乗\ 16"], "x^2-8x+16"),
    tk("(x+7)(x-7)", (x + 7) * (x - 7), 3, ["x^2-7^2"], "x^2-49"),
    tk("(x-6)(x+2)", (x - 6) * (x + 2), 1, [r"!たして\ {-4},\ \ かけて\ {-12}"], "x^2-4x-12"),
    tk("(a+8)^2", (a + 8)**2, 2, [r"!2倍\ 16,\ \ 2乗\ 64"], "a^2+16a+64"),
    tk("(x-3)(x-8)", (x - 3) * (x - 8), 1, [r"!たして\ {-11},\ \ かけて\ 24"], "x^2-11x+24"),
    tk("(y+10)(y-10)", (y_ + 10) * (y_ - 10), 3, ["y^2-10^2"], "y^2-100"),
    tk("(x+4)(2x-1)", (x + 4) * (2 * x - 1), 4, ["2x^2-x+8x-4"], "2x^2+7x-4"),
]


def fk(q, e, f, st, ans, ae):
    return (T(q), e, [("どの形？", FORM[f])], st, ans, ae)


INSUU = [
    fk("5x-20", 5 * x - 20, 1, [r"!共通な数\ 5"], "5(x-4)", 5 * (x - 4)),
    fk("x^2+7x+12", x**2 + 7 * x + 12, 2, [r"!かけて\ 12,\ たして\ 7\ \rightarrow\ 3,\ 4"], "(x+3)(x+4)", (x + 3) * (x + 4)),
    fk("x^2-9", x**2 - 9, 3, ["x^2-3^2"], "(x+3)(x-3)", (x + 3) * (x - 3)),
    fk("x^2+6x+9", x**2 + 6 * x + 9, 4, [r"!9=3^2,\ \ 6=2\times3"], "(x+3)^2", (x + 3)**2),
    fk("x^2-x-20", x**2 - x - 20, 2, [r"!かけて\ {-20},\ たして\ {-1}\ \rightarrow\ {-5},\ 4"], "(x-5)(x+4)", (x - 5) * (x + 4)),
    fk("x^2-10x+25", x**2 - 10 * x + 25, 4, [r"!25=5^2,\ \ -10=2\times(-5)"], "(x-5)^2", (x - 5)**2),
    fk("a^2-36", a**2 - 36, 3, ["a^2-6^2"], "(a+6)(a-6)", (a + 6) * (a - 6)),
    fk("x^2+3x-18", x**2 + 3 * x - 18, 2, [r"!かけて\ {-18},\ たして\ 3\ \rightarrow\ 6,\ {-3}"], "(x+6)(x-3)", (x + 6) * (x - 3)),
]

PAGES = [
    ("展開の練習", "次の式を展開しなさい。まず，どの形か（①〜④）を書く。",
     ["①" + T("(x+a)(x+b)") + "：たして・かけて　②" + T("(x+a)^2") + "：2倍・2乗　③" + T("(x+a)(x-a)") + "：2乗−2乗",
      "④ そのほか：前の1つ1つを，後ろの1つ1つにかける（4回かける）。"],
     [r"(x-2)^2\ は\ \text{②}\quad 2倍\ {-4},\ 2乗\ 4\quad =x^2-4x+4"], TENKAI),
    ("因数分解の練習", "次の式を因数分解しなさい。まず，どの形か（①〜④）を書く。",
     ["① 共通な数・文字でくくる　② " + T("x^2+px+q") + "：かけて " + T("q") + "・たして " + T("p"),
      "③ " + T("x^2-a^2=(x+a)(x-a)") + "　④ " + T("x^2+2ax+a^2=(x+a)^2") + "（最後が○², 真ん中が2×○）"],
     [r"x^2-16\ は\ \text{③}\quad =x^2-4^2=(x+4)(x-4)"], INSUU),
    ALL_PAGES[0],
    ALL_PAGES[1],
]

W_BOX = {"どの形？": 10, "前の2乗": 14, "2倍": 18, "後ろの2乗": 14, "たして": 26, "かけて": 28, "どの形にする？": 32, "因数分解すると": 30}


def check():
    for _, _, _, _, ps in PAGES + ALL_PAGES:
        for q, v, sc, st, ans, av in ps:
            assert sp.simplify(sp.expand(v) - av) == 0, q
    # 書きこみ欄（その1）：前の2乗＋2倍＋後ろの2乗＝答え
    for q, v, sc, st, ans, av in P1:
        s = sum(parse_expr(t.replace("\\sqrt{", "sqrt(").replace("}", ")"), transformations=TR) for _, t in sc)
        assert sp.simplify(s - av) == 0, q
    print("確認OK")


def head(no, title, ans):
    kai = "<span class=kai>【解答】</span>" if ans else ""
    return (f"<div class=head><b>中3数学 展開・因数分解の練習と計算 その{no}</b><span class=sub>{title}</span>{kai}"
            f"<span class=nm>名前 <span class=u></span></span></div>")


def page(no, ans):
    title, lead, pts, exs, ps = PAGES[no - 1]
    hid = "<span class=t style=visibility:hidden>{}</span>"
    pt = "".join(f"<div>{'<span class=t>ポイント</span>' if i == 0 else hid.format('ポイント')}{p}</div>" for i, p in enumerate(pts))
    ex = "".join(f"<div>{'<span class=t>例</span>' if i == 0 else hid.format('例')}{T(e)}</div>" for i, e in enumerate(exs))
    c = ""
    for i, (q, _, sc, steps, ans_t, _) in enumerate(ps):
        scs = "<div class=sc>" + "".join(
            f"<span class=it><span class=l>{lab}</span>{box(v, W_BOX[lab])}</span>" for lab, v in sc) + "</div>"
        stp = "".join(f"<span class=st>{A(T(s[1:] if s.startswith('!') else '=' + s))}</span>" for s in steps)
        c += (f"<div class=cell><div class=q><span class=no>({i + 1})</span><span>{q}</span></div>{scs}"
              f"<div class=wk>{stp}</div><div class=ln>{A(T('=' + ans_t))}</div></div>")
    return (f"<div class='page{'' if ans else ' hide'}'>{head(no, title, ans)}"
            f"<div class=pt>{pt}<div class=ex>{ex}</div></div>"
            f"<div class=big>{lead}</div><div class=grid>{c}</div></div>")


if __name__ == "__main__":
    check()
    pages = lambda ans: "".join(page(n, ans) for n in range(1, 5))
    write_pdfs([(doc(CSS, pages(False)), f"{FILE}.pdf"), (doc(CSS, pages(True)), f"{FILE}_ans.pdf")])
