"""中3前半 R 専用：展開・因数分解の練習③（定着用・4ページ）＋こたえ（赤で書き込み）

  cd tools && python3 c3_r_tenkai3.py

- c3_r_tenkai1（基本）・c3_r_tenkai2（練習と計算）と同じ紙面・同じ部品で、数を変えた定着用（12/14 月曜の授業用）。
  その1＝展開の練習（①〜④の形を見分ける）／その2＝因数分解の練習（共通因数・①〜④）／
  その3＝展開と因数分解のまぜ（かっこがある→展開、ない→因数分解。まず形を見分ける）／
  その4＝くふうして計算（c3_r_tenkai2 の ALL_PAGES に残してあったページ。式の値より R にやさしいので）
- ①・②と同じ問題（同じ式）は出さない（check で確かめる）。書きこみ欄のヒント（たして・かけて など）は数から作る。
- 答えは SymPy で確かめる（check）：答えの式（印刷する文字列）を読みもどして、問題の式と等しいか・因数分解が最後までできているか。
- 出力：pdf/c3_r_tenkai3.pdf と c3_r_tenkai3_ans.pdf
"""
import sympy as sp
from sympy.parsing.sympy_parser import implicit_multiplication_application, parse_expr, standard_transformations

import c3_r_tenkai1 as R1
import c3_r_tenkai2 as R2
from c3_r_tenkai1 import A, box
from c3_r_tenkai2 import CSS, FORM, ALL_PAGES
from texlib import doc, tex as T, write_pdfs

FILE = "c3_r_tenkai3"
TR = standard_transformations + (implicit_multiplication_application,)
x, y, a = sp.symbols("x y a")
V = {"x": x, "y": y, "a": a}


def n(k):
    """ヒントの数（負の数は {-8} のようにかっこでまとめる）"""
    return f"{{{k}}}" if k < 0 else f"{k}"


def ptex(e, v):
    """1つの文字の多項式を 2x^2+7x-4 の形の tex にする"""
    s = ""
    for (d,), c in sorted(sp.Poly(sp.expand(e), V[v]).terms(), reverse=True):
        c = int(c)
        sg = "-" if c < 0 else ("+" if s else "")
        m = abs(c)
        body = {0: f"{m}", 1: f"{'' if m == 1 else m}{v}", 2: f"{'' if m == 1 else m}{v}^2"}[d]
        s += sg + body
    return s


def lin(v, p):
    return f"{v}{p:+d}"


# ---- 展開（問題 tex, 問題式, 形, 途中式 tex[], 答え tex） ----
def e1(v, p, q):
    """① (v+p)(v+q)：たして・かけて"""
    X = V[v]
    e = (X + p) * (X + q)
    return (f"({lin(v, p)})({lin(v, q)})", e, 1, [rf"!たして\ {n(p + q)},\ \ かけて\ {n(p * q)}"], ptex(e, v))


def e2(v, p):
    """② (v+p)²：2倍・2乗"""
    X = V[v]
    e = (X + p)**2
    return (f"({lin(v, p)})^2", e, 2, [rf"!2倍\ {n(2 * p)},\ \ 2乗\ {p * p}"], ptex(e, v))


def e3(v, p, minus_first=False):
    """③ (v+p)(v−p)：2乗−2乗"""
    X = V[v]
    e = (X + p) * (X - p)
    q = f"({v}-{p})({v}+{p})" if minus_first else f"({v}+{p})({v}-{p})"
    return (q, e, 3, [f"{v}^2-{p}^2"], ptex(e, v))


def e4(q, e, st, v="x"):
    """④ そのほか（4回かける）"""
    return (q, e, 4, st, ptex(e, v))


# ---- 因数分解（問題 tex, 問題式, 形, 途中式 tex[], 答え tex） ----
def f1(v, e, c, ans):
    """① 共通な数・文字でくくる"""
    return (ptex(e, v), e, 1, [rf"!共通な数・文字\ {c}"], ans)


def f2(v, m, k):
    """② x²+px+q → (x+m)(x+k)"""
    X = V[v]
    e = sp.expand((X + m) * (X + k))
    return (ptex(e, v), e, 2, [rf"!かけて\ {n(m * k)},\ たして\ {n(m + k)}\ \rightarrow\ {n(m)},\ {n(k)}"],
            f"({lin(v, m)})({lin(v, k)})")


def f3(v, p):
    """③ x²−a² → (x+a)(x−a)"""
    X = V[v]
    e = X**2 - p**2
    return (ptex(e, v), e, 3, [f"{v}^2-{p}^2"], f"({v}+{p})({v}-{p})")


def f4(v, p):
    """④ x²+2ax+a² → (x+a)²"""
    X = V[v]
    e = sp.expand((X + p)**2)
    pp = f"({p})" if p < 0 else f"{p}"
    return (ptex(e, v), e, 4, [rf"!{p * p}={pp}^2,\ \ {2 * p}=2\times{pp}"], f"({lin(v, p)})^2")


TENKAI_Q = [
    e1("x", 4, 5),
    e2("x", 6),
    e3("x", 5),
    e1("x", -8, 3),
    e2("x", -3),
    e1("x", -2, -9),
    e3("a", 8, minus_first=True),
    e4("(2x+3)(x-1)", (2 * x + 3) * (x - 1), ["2x^2-2x+3x-3"]),
]

INSUU_Q = [
    f1("x", 4 * x + 28, "4", "4(x+7)"),
    f2("x", 3, 6),
    f3("x", 1),
    f4("x", 2),
    f1("x", x**2 + 3 * x, "x", "x(x+3)"),
    f2("x", -4, 2),
    f4("x", -4),
    f3("a", 7),
]

MAZE_Q = [
    ("展開", e1("x", 8, -2)),
    ("因数分解", f2("x", 1, 4)),
    ("展開", e2("x", 4)),
    ("因数分解", f1("x", 2 * x**2 - 6 * x, "2x", "2x(x-3)")),
    ("展開", e3("y", 6)),
    ("因数分解", f2("x", -5, 2)),
    ("展開", e4("(3x-1)(x+2)", (3 * x - 1) * (x + 2), ["3x^2+6x-x-2"])),
    ("因数分解", f4("x", 5)),
]


def ku(q, v, form, st, ans):
    return (T(q), v, [("どの形にする？", form)], st, ans, sp.Integer(ans))


KUFU = [
    ku(r"103^2", 103**2, "(100+3)^2", [r"100^2+2\times3\times100+3^2", "10000+600+9"], "10609"),
    ku(r"97^2", 97**2, "(100-3)^2", [r"100^2-2\times3\times100+3^2", "10000-600+9"], "9409"),
    ku(r"52\times48", 52 * 48, "(50+2)(50-2)", ["50^2-2^2", "2500-4"], "2496"),
    ku(r"101\times99", 101 * 99, "(100+1)(100-1)", ["100^2-1^2", "10000-1"], "9999"),
    ku(r"49^2", 49**2, "(50-1)^2", [r"50^2-2\times1\times50+1^2", "2500-100+1"], "2401"),
    ku(r"64^2-36^2", 64**2 - 36**2, "(64+36)(64-36)", [r"100\times28"], "2800"),
    ku(r"55^2-45^2", 55**2 - 45**2, "(55+45)(55-45)", [r"100\times10"], "1000"),
    ku(r"26^2-24^2", 26**2 - 24**2, "(26+24)(26-24)", [r"50\times2"], "100"),
]


# ページの部品の形（c3_r_tenkai2 と同じ：問題 html, 問題の値, 書きこみ欄 [(ラベル, tex)], 途中式, 答え tex, 答えの値）
def row(item, kind=None):
    q, e, f, st, ans = item
    sc = [("どの形？", FORM[f])]
    if kind:
        sc = [("展開？因数分解？", rf"\text{{{kind}}}")] + sc
    return (T(q), e, sc, st, ans, e)


TENKAI = [row(i) for i in TENKAI_Q]
INSUU = [row(i) for i in INSUU_Q]
MAZE = [row(i, k) for k, i in MAZE_Q]

PAGES = [
    ("展開の練習", "次の式を展開しなさい。まず，どの形か（①〜④）を書く。",
     ["①" + T("(x+a)(x+b)") + "：たして・かけて　②" + T("(x+a)^2") + "：2倍・2乗　③" + T("(x+a)(x-a)") + "：2乗−2乗",
      "④ そのほか：前の1つ1つを，後ろの1つ1つにかける（4回かける）。"],
     [r"(x+3)(x-4)\ は\ \text{①}\quad たして\ {-1},\ かけて\ {-12}\quad =x^2-x-12"], TENKAI),
    ("因数分解の練習", "次の式を因数分解しなさい。まず，どの形か（①〜④）を書く。",
     ["① 共通な数・文字でくくる　② " + T("x^2+px+q") + "：かけて " + T("q") + "・たして " + T("p"),
      "③ " + T("x^2-a^2=(x+a)(x-a)") + "　④ " + T("x^2+2ax+a^2=(x+a)^2") + "（最後が○², 真ん中が2×○）"],
     [r"x^2+5x-14\ は\ \text{②}\quad かけて\ {-14},\ たして\ 5\ \rightarrow\ 7,\ {-2}\quad =(x+7)(x-2)"], INSUU),
    ("展開と因数分解のまぜ", "かっこのある式は展開し，かっこのない式は因数分解しなさい。まず，どちらか・どの形かを書く。",
     ["<b>かっこがある → 展開</b>　①" + T("(x+a)(x+b)") + "　②" + T("(x+a)^2") + "　③" + T("(x+a)(x-a)") + "　④ そのほか",
      "<b>かっこがない → 因数分解</b>　① 共通因数　②" + T("x^2+px+q") + "　③" + T("x^2-a^2") + "　④" + T("x^2+2ax+a^2")],
     [r"(x-6)^2\ は\ 展開\text{②}\quad =x^2-12x+36",
      r"x^2-4\ は\ 因数分解\text{③}\quad =(x+2)(x-2)"], MAZE),
    (ALL_PAGES[2][0], ALL_PAGES[2][1], ALL_PAGES[2][2], ALL_PAGES[2][3], KUFU),
]

W_BOX = dict(R2.W_BOX)
W_BOX["展開？因数分解？"] = 22


def P(s):
    """印刷する答え（tex）を SymPy の式に読みもどす"""
    return parse_expr(s.replace("^", "**"), local_dict=V, transformations=TR)


def is_factored(s):
    """答えが最後まで因数分解できているか（積の1つ1つが1次式か数・文字）"""
    f = parse_expr(s.replace("^", "**"), local_dict=V, transformations=TR, evaluate=False)
    if not isinstance(f, (sp.Mul, sp.Pow)):
        return False
    for m in sp.Mul.make_args(f):
        b = m.base if isinstance(m, sp.Pow) else m
        if sp.Poly(sp.expand(b), *V.values()).total_degree() > 1:
            return False
    return True


def check():
    # 1) 答え（印刷する文字列）が問題の式と等しい
    for its in (TENKAI_Q, INSUU_Q, [i for _, i in MAZE_Q]):
        for q, e, f, st, ans in its:
            assert sp.expand(P(q.replace(")(", ")*(")) - e) == 0, ("問題", q)
            assert sp.expand(P(ans) - e) == 0, ("答え", q, ans)
    # 2) 展開の答えはかっこなし、因数分解の答えは最後まで因数分解できている
    for q, e, f, st, ans in TENKAI_Q:
        assert "(" not in ans, q
    for q, e, f, st, ans in INSUU_Q:
        assert is_factored(ans), q
    for k, (q, e, f, st, ans) in MAZE_Q:
        assert ("(" in q) == (k == "展開"), ("かっこのある・なし", q)
        if k == "展開":
            assert "(" not in ans, q
        else:
            assert is_factored(ans), q
    # 3) くふうして計算：答え・使う形
    for q, v, sc, st, ans, av in KUFU:
        assert v == av, q
        assert sp.sympify(sc[0][1].replace("^", "**").replace(")(", ")*(")) == v, ("形", q)
    # 4) ①・②と同じ問題を出していない（例もふくめる）。この中で問題どうしが同じでもない
    old = []
    for ps in (R1.P1, R1.P2, R1.P3, R1.P4):
        old += [R1.E(it[1]) for it in ps]
    old += [R1.E(s) for s in ["3*x*(x-2)", "(x+2)*(x+5)", "(x+2)*(x-5)", "(x+3)**2", "(x-4)**2", "(x+4)*(x-4)",
                              "x**2+7*x+10", "3*x+6"]]
    old += [it[1] for it in R2.TENKAI + R2.INSUU] + [(x - 2)**2, x**2 - 16]
    old_set = {sp.srepr(sp.expand(o)) + ("F" if o == sp.expand(o) else "E") for o in old}
    new = [i[1] for i in TENKAI_Q + INSUU_Q] + [i[1] for _, i in MAZE_Q]
    for e in new:
        key = sp.srepr(sp.expand(e)) + ("F" if e == sp.expand(e) else "E")
        assert key not in old_set, ("①②と同じ", e)
    assert len({sp.srepr(sp.expand(e)) for e in new}) == len(new), "③の中で同じ式"
    assert not ({q for q, *_ in KUFU} & {q for q, *_ in R2.P3}), "くふうして計算が②と同じ"
    print("確認OK")


def head(no, title, ans):
    kai = "<span class=kai>【解答】</span>" if ans else ""
    return (f"<div class=head><b>中3数学 展開・因数分解の練習③ その{no}</b><span class=sub>{title}</span>{kai}"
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
    pages = lambda ans: "".join(page(n_, ans) for n_ in range(1, 5))
    write_pdfs([(doc(CSS, pages(False)), f"{FILE}.pdf"), (doc(CSS, pages(True)), f"{FILE}_ans.pdf")])
