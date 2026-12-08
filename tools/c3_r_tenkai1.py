"""中3前半 R 専用：展開と因数分解の基本（4ページ）＋こたえ（赤で書き込み）

  cd tools && python3 c3_r_tenkai1.py

- 12/8 先生の話：中3前半の R が展開・因数分解ができていない → 木曜（12/10）用に R 専用のプリント。
- 各ページの上に「ポイント」と「例」（黒・問題にも出る）。問題は 8 問。
  かっこの書きこみ欄（たして□・かけて□ など）をつけて、例をまねて解けるようにする。
  その1＝分配法則・(a+b)(c+d)／その2＝(x+a)(x+b)／その3＝(x+a)²・(x−a)²・(x+a)(x−a)／その4＝因数分解の入口（共通因数・x²+px+q）
- 答えは SymPy で確かめる（check）。
- 出力：pdf/c3_r_tenkai1.pdf と c3_r_tenkai1_ans.pdf
"""
import sympy as sp

from texlib import doc, tex as T, write_pdfs

FILE = "c3_r_tenkai1"
x, y, a, b = sp.symbols("x y a b")
E = lambda s: sp.sympify(s, locals={"x": x, "y": y, "a": a, "b": b})


def A(s):
    return f"<span class=a>{s}</span>"


def box(v, w=11):
    """書きこみ欄（こたえでは赤で数が入る）"""
    return f"<span class=bx style='min-width:{w}mm'>{A(T(v))}</span>"


# (問題tex, 問題式, 途中式tex[], 答えtex, 答え式, 書きこみ欄)
P1 = [
    ("2x(x+4)", "2*x*(x+4)", ["2x\\times x+2x\\times 4"], "2x^2+8x", "2*x**2+8*x", None),
    ("-3a(a-5)", "-3*a*(a-5)", ["(-3a)\\times a+(-3a)\\times(-5)"], "-3a^2+15a", "-3*a**2+15*a", None),
    ("x(3x-2y)", "x*(3*x-2*y)", ["x\\times 3x+x\\times(-2y)"], "3x^2-2xy", "3*x**2-2*x*y", None),
    ("-2x(4x+y-3)", "-2*x*(4*x+y-3)", ["(-2x)\\times4x+(-2x)\\times y+(-2x)\\times(-3)"], "-8x^2-2xy+6x", "-8*x**2-2*x*y+6*x", None),
    ("(a+3)(b+2)", "(a+3)*(b+2)", ["a\\times b+a\\times2+3\\times b+3\\times2"], "ab+2a+3b+6", "a*b+2*a+3*b+6", None),
    ("(x+4)(y-5)", "(x+4)*(y-5)", ["xy-5x+4y-20"], "xy-5x+4y-20", "x*y-5*x+4*y-20", None),
    ("(2x+1)(x+3)", "(2*x+1)*(x+3)", ["2x^2+6x+x+3"], "2x^2+7x+3", "2*x**2+7*x+3", None),
    ("(x-3)(2x-5)", "(x-3)*(2*x-5)", ["2x^2-5x-6x+15"], "2x^2-11x+15", "2*x**2-11*x+15", None),
]


def p2q(q, e, s1, s2, ans, ae):
    """(x+a)(x+b)：たして・かけて"""
    return (q, e, [], ans, ae, [("たして", s1), ("かけて", s2)])


P2 = [
    p2q("(x+3)(x+4)", "(x+3)*(x+4)", "3+4=7", "3\\times4=12", "x^2+7x+12", "x**2+7*x+12"),
    p2q("(x+6)(x+2)", "(x+6)*(x+2)", "6+2=8", "6\\times2=12", "x^2+8x+12", "x**2+8*x+12"),
    p2q("(x+1)(x+9)", "(x+1)*(x+9)", "1+9=10", "1\\times9=9", "x^2+10x+9", "x**2+10*x+9"),
    p2q("(x-2)(x+7)", "(x-2)*(x+7)", "-2+7=5", "(-2)\\times7=-14", "x^2+5x-14", "x**2+5*x-14"),
    p2q("(x+5)(x-8)", "(x+5)*(x-8)", "5-8=-3", "5\\times(-8)=-40", "x^2-3x-40", "x**2-3*x-40"),
    p2q("(x-4)(x-6)", "(x-4)*(x-6)", "-4-6=-10", "(-4)\\times(-6)=24", "x^2-10x+24", "x**2-10*x+24"),
    p2q("(a-9)(a+2)", "(a-9)*(a+2)", "-9+2=-7", "(-9)\\times2=-18", "a^2-7a-18", "a**2-7*a-18"),
    p2q("(y-7)(y-1)", "(y-7)*(y-1)", "-7-1=-8", "(-7)\\times(-1)=7", "y^2-8y+7", "y**2-8*y+7"),
]


def sq(q, e, s1, s2, ans, ae):
    """(x±a)²：2倍・2乗"""
    return (q, e, [], ans, ae, [("2倍", s1), ("2乗", s2)])


def wa(q, e, s1, ans, ae):
    """(x+a)(x−a)：2乗−2乗"""
    return (q, e, [], ans, ae, [("2乗どうしのひき算", s1)])


P3 = [
    sq("(x+5)^2", "(x+5)**2", "2\\times5=10", "5^2=25", "x^2+10x+25", "x**2+10*x+25"),
    sq("(x-6)^2", "(x-6)**2", "2\\times(-6)=-12", "(-6)^2=36", "x^2-12x+36", "x**2-12*x+36"),
    sq("(a+1)^2", "(a+1)**2", "2\\times1=2", "1^2=1", "a^2+2a+1", "a**2+2*a+1"),
    sq("(x-7)^2", "(x-7)**2", "2\\times(-7)=-14", "(-7)^2=49", "x^2-14x+49", "x**2-14*x+49"),
    wa("(x+2)(x-2)", "(x+2)*(x-2)", "x^2-2^2", "x^2-4", "x**2-4"),
    wa("(x-9)(x+9)", "(x-9)*(x+9)", "x^2-9^2", "x^2-81", "x**2-81"),
    ("(2x+3)^2", "(2*x+3)**2", ["(2x)^2+2\\times3\\times2x+3^2"], "4x^2+12x+9", "4*x**2+12*x+9", None),
    ("(3x+1)(3x-1)", "(3*x+1)*(3*x-1)", ["(3x)^2-1^2"], "9x^2-1", "9*x**2-1", None),
]


def kyou(q, e, c, ans, ae):
    return (q, e, [], ans, ae, [("共通な数・文字", c)])


def kt(q, e, s1, s2, pair, ans, ae):
    return (q, e, [], ans, ae, [("かけて", s1), ("たして", s2), ("2つの数", pair)])


P4 = [
    kyou("3x+12", "3*x+12", "3", "3(x+4)", "3*(x+4)"),
    kyou("x^2-5x", "x**2-5*x", "x", "x(x-5)", "x*(x-5)"),
    kyou("4a^2+6a", "4*a**2+6*a", "2a", "2a(2a+3)", "2*a*(2*a+3)"),
    kt("x^2+5x+6", "x**2+5*x+6", "6", "5", "2,\\ 3", "(x+2)(x+3)", "(x+2)*(x+3)"),
    kt("x^2+9x+14", "x**2+9*x+14", "14", "9", "2,\\ 7", "(x+2)(x+7)", "(x+2)*(x+7)"),
    kt("x^2-7x+12", "x**2-7*x+12", "12", "-7", "-3,\\ -4", "(x-3)(x-4)", "(x-3)*(x-4)"),
    kt("x^2+2x-15", "x**2+2*x-15", "-15", "2", "5,\\ -3", "(x+5)(x-3)", "(x+5)*(x-3)"),
    kt("x^2-4x-21", "x**2-4*x-21", "-21", "-4", "-7,\\ 3", "(x-7)(x+3)", "(x-7)*(x+3)"),
]

PAGES = [
    ("分配法則・" + T("(a+b)(c+d)") + " の展開", "次の式を展開しなさい。",
     ["かっこの外の数・文字を，かっこの中の<b>1つ1つ</b>にかける。",
      T("(a+b)(c+d)") + " は，前の1つ1つを，後ろの1つ1つにかける（4回かける）→ 同類項をまとめる。"],
     ["3x(x-2)=3x\\times x+3x\\times(-2)=3x^2-6x",
      "(x+2)(x+5)=x^2+5x+2x+10=x^2+7x+10"], P1),
    ("乗法公式①　" + T("(x+a)(x+b)"), "次の式を展開しなさい。",
     [T("(x+a)(x+b)=x^2+") + "<b>（たした数）</b>" + T("x+") + "<b>（かけた数）</b>",
      "符号（＋・−）もいっしょに，たす・かける。"],
     ["(x+2)(x-5)\\quad たして\\ 2+(-5)=-3,\\ \\ かけて\\ 2\\times(-5)=-10",
      "=x^2-3x-10"], P2),
    ("乗法公式②③（2乗・和と差の積）", "次の式を展開しなさい。",
     [T("(x+a)^2=x^2+2ax+a^2") + "　（真ん中は「<b>2倍</b>」，最後は「<b>2乗</b>」）",
      T("(x+a)(x-a)=x^2-a^2") + "　（2乗どうしのひき算。真ん中の項は消える）"],
     ["(x+3)^2=x^2+2\\times3\\times x+3^2=x^2+6x+9",
      "(x-4)^2=x^2-8x+16\\qquad (x+4)(x-4)=x^2-16"], P3),
    ("因数分解の入口（展開の逆）", "次の式を因数分解しなさい。",
     ["<b>まず共通な数・文字でくくる</b>：" + T("3x+6=3(x+2)"),
      T("x^2+px+q") + " は，<b>かけて " + T("q") + "・たして " + T("p") + "</b> になる2つの数をさがす（その2の逆）。"],
     ["x^2+7x+10\\quad かけて\\ 10,\\ \\ たして\\ 7\\ \\rightarrow\\ 2\\ と\\ 5",
      "=(x+2)(x+5)\\qquad (確かめ：展開すると元にもどる)"], P4),
]


def check():
    for _, _, _, _, ps in PAGES:
        for q, e, steps, ans, ae, sc in ps:
            assert sp.expand(E(e) - E(ae)) == 0, q
    for q, e, _, ans, ae, _ in P4:
        f = sp.factor(E(e))
        assert sp.expand(f - E(ae)) == 0 and sp.factor(E(ae)) == f, q
    print("確認OK")


CSS = """
@page { size: A4; margin: 0; }
* { box-sizing: border-box; margin: 0; padding: 0; }
body { font-family: 'Noto Sans CJK JP', sans-serif; color: #111; font-size: 10.5pt; }
.page { width: 210mm; height: 297mm; padding: 10mm 13mm 9mm; page-break-after: always; display: flex; flex-direction: column; overflow: hidden; }
.page:last-child { page-break-after: auto; }
.katex { font-size: 1.12em; }
.a, .a .katex { color: #c8102e; }
.hide .a { visibility: hidden; }
.head { display: flex; align-items: baseline; white-space: nowrap; border-bottom: 1.2pt solid #111; padding-bottom: 1.5mm; flex: none; }
.head b { font-size: 14pt; }
.head .sub { margin-left: 2.5mm; font-size: 9.5pt; }
.head .kai { color: #c8102e; font-weight: 700; margin-left: 2mm; }
.head .nm { margin-left: auto; font-size: 9.5pt; }
.head .u { display: inline-block; border-bottom: .7pt solid #111; width: 26mm; }
.pt { flex: none; margin-top: 2.5mm; border: .8pt solid #555; border-radius: 2mm; padding: 2mm 3.5mm; background: #f4f4f4; line-height: 1.75; }
.pt .t { font-weight: 700; margin-right: 2mm; }
.pt .ex { margin-top: 1mm; border-top: .5pt dashed #999; padding-top: 1mm; }
.big { flex: none; font-weight: 700; margin-top: 2.5mm; }
.grid { flex: 1; min-height: 0; display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); grid-template-rows: repeat(4, 1fr); column-gap: 7mm; margin-top: 1mm; }
.cell { display: flex; flex-direction: column; min-height: 0; border-top: .4pt solid #ccc; padding-top: 1.2mm; }
.q { display: flex; align-items: baseline; font-size: 11.5pt; }
.no { flex: none; width: 8mm; font-size: 9.5pt; }
.sc { margin: 1.5mm 0 0 8mm; font-size: 9.5pt; line-height: 2.1; }
.sc .it { display: inline-block; white-space: nowrap; margin-right: 3mm; }
.sc span.l { display: inline-block; margin-right: 1mm; }
.bx { display: inline-block; border-bottom: .7pt solid #111; text-align: center; line-height: 1.5; }
.wk { flex: 1 0 auto; padding-left: 8mm; }
.st { display: block; font-size: 9.5pt; line-height: 1.7; margin-top: 1mm; }
.ln { border-bottom: .9pt solid #111; margin-left: auto; height: 7.5mm; width: 52mm; flex: none; display: flex; align-items: flex-end; justify-content: center; padding-bottom: .5mm; white-space: nowrap; }
"""


# 書きこみ欄の幅（答えの長さで幅が変わらないように、ページ・欄ごとにそろえる）
W_BOX = {(True, "かけて"): 15, (True, "たして"): 15, (True, "2つの数"): 20, (True, "共通な数・文字"): 15,
         (False, "2乗どうしのひき算"): 20}


def head(no, title, ans):
    kai = "<span class=kai>【解答】</span>" if ans else ""
    return (f"<div class=head><b>中3数学 展開と因数分解の基本 その{no}</b><span class=sub>{title}</span>{kai}"
            f"<span class=nm>名前 <span class=u></span></span></div>")


def page(no, ans):
    title, lead, pts, exs, ps = PAGES[no - 1]
    pt = "".join(f"<div>{'<span class=t>ポイント</span>' if i == 0 else '<span class=t style=visibility:hidden>ポイント</span>'}{p}</div>"
                 for i, p in enumerate(pts))
    ex = "".join(f"<div>{'<span class=t>例</span>' if i == 0 else '<span class=t style=visibility:hidden>例</span>'}{T(e)}</div>"
                 for i, e in enumerate(exs))
    c = ""
    for i, (q, _, steps, ans_t, _, sc) in enumerate(ps):
        scs = ""
        if sc:
            scs = "<div class=sc>" + "".join(f"<span class=it><span class=l>{lab}</span>{box(v, W_BOX.get((ps is P4, lab), 28))}</span>" for lab, v in sc) + "</div>"
        stp = "".join(f"<span class=st>{A(T('=' + s))}</span>" for s in steps)
        c += (f"<div class=cell><div class=q><span class=no>({i + 1})</span>{T(q)}</div>{scs}"
              f"<div class=wk>{stp}</div><div class=ln>{A(T('=' + ans_t if not ans_t.startswith('=') else ans_t))}</div></div>")
    return (f"<div class='page{'' if ans else ' hide'}'>{head(no, title, ans)}"
            f"<div class=pt>{pt}<div class=ex>{ex}</div></div>"
            f"<div class=big>{lead}</div><div class=grid>{c}</div></div>")


if __name__ == "__main__":
    check()
    pages = lambda ans: "".join(page(n, ans) for n in range(1, 5))
    write_pdfs([(doc(CSS, pages(False)), f"{FILE}.pdf"), (doc(CSS, pages(True)), f"{FILE}_ans.pdf")])
