"""中1の復習（やさしめ）（12/24 先生の依頼）

  python3 c1_fukushuu_1.py        # tools/ で実行

A4 4ページ・各8問。こたえは問題に赤で書きこんだ形（比例・反比例は先生の手順の順）。
- その1 基本の計算（計算の順序・分数のたし算とひき算（通分・約分））
- その2 正負の数
- その3 文字の計算と方程式
- その4 比例と反比例
出力：pdf/c1_fukushuu_1.pdf・_ans.pdf
"""
from fractions import Fraction as Fr

import sympy as sp

from heimen_kihon import EXTRA as H_EXTRA, ANS as H_ANS, fpage, hk
from mathlib import CIRC, answer_doc, fm, problem_doc, write_pdfs

TITLE = "中1の復習"
NAME = "c1_fukushuu_1"


def fs(v):
    v = Fr(v)
    if v.denominator == 1:
        return str(v.numerator)
    s = "-" if v < 0 else ""
    return f"{s}{{{abs(v.numerator)}|{v.denominator}}}"


def py(e):
    """{a|b} → Fraction(a,b)、× ÷ は * / のまま"""
    out = e
    while "{" in out:
        i = out.index("{"); j = out.index("}", i)
        a, b = out[i + 1:j].split("|")
        out = out[:i] + f"Fr({a},{b})" + out[j + 1:]
    return out


# ------------------------------------------------------------ その1・その2（式と途中式。値を確かめる）
P1 = [("4+3*5", ["4+15"]), ("(12-4)/2", ["8/2"]),
      ("{2|7}+{3|7}", []), ("{5|8}-{1|8}", ["{4|8}"]),
      ("{1|2}+{1|3}", ["{3|6}+{2|6}"]), ("{3|4}-{1|3}", ["{9|12}-{4|12}"]),
      ("{1|6}+{1|2}", ["{1|6}+{3|6}", "{4|6}"]), ("{5|6}-{3|4}", ["{10|12}-{9|12}"])]
P2 = [("(+5)+(-8)", ["5-8"]), ("(-4)+(-6)", ["-4-6"]), ("(-7)-(+2)", ["-7-2"]), ("(+3)-(-5)", ["3+5"]),
      ("(-4)*(+6)", ["-(4*6)"]), ("(-24)/(-8)", ["+(24/8)"]), ("2-6+3", ["2+3-6"]), ("(-3)*4+5", ["-12+5"])]


def calc_fills(probs):
    fills = []
    for q, steps in probs:
        v = eval(py(q))
        for s in steps:
            assert eval(py(s)) == v, (q, s)
        fills.append(("<br>".join(fm("=" + s) for s in steps), fm(fs(v))))
    return fills


# ------------------------------------------------------------ その3（文字の計算・方程式。sympy で確かめる）
x, a = sp.symbols("x a")
P3 = [("3x+5x", ["8x"], 3 * x + 5 * x), ("9a-4a", ["5a"], 9 * a - 4 * a),
      ("2x+3+4x-1", ["2x+4x+3-1", "6x+2"], 2 * x + 3 + 4 * x - 1), ("3(x+4)", ["3*x+3*4", "3x+12"], 3 * (x + 4))]
E3 = [("x+6=10", ["x=10-6"], 4, (x + 6, 10)), ("4x=20", ["x=20/4"], 5, (4 * x, 20)),
      ("2x-3=9", ["2x=9+3", "2x=12"], 6, (2 * x - 3, 9)), ("5x=2x+12", ["5x-2x=12", "3x=12"], 4, (5 * x, 2 * x + 12))]


def p3_fills():
    fills = []
    for q, steps, e in P3:
        out = steps[-1]
        assert sp.expand(sp.sympify(out.replace("3x", "3*x").replace("6x", "6*x").replace("8x", "8*x").replace("5a", "5*a"))) == sp.expand(e), q
        fills.append(("<br>".join(fm("=" + s) for s in steps[:-1]), fm(out)))
    for q, steps, sol, (l, r) in E3:
        assert sp.solve(sp.Eq(l, r), x) == [sol], q
        fills.append(("<br>".join(fm(s) for s in steps), fm(f"x={sol}")))
    return fills


# ------------------------------------------------------------ その4（比例・反比例）
P4 = [hk("hirei_known", 3, 4), hk("hirei", 2, 8, "x", 5), hk("hirei", 3, 12, "y", 20), hk("hirei_known", -2, 6),
      hk("hanpi_known", 12, 3), hk("hanpi", 2, 6, "x", 4), hk("hanpi", 3, 8, "y", 6), hk("hanpi_known", 18, -3)]

SECS = [
    {"label": "その1", "sub": "基本の計算", "tip": f"×÷が先、( ) があれば ( ) の中が先。分母がちがう分数は<b>通分</b>してから計算し、答えは<b>約分</b>する。例 {fm('{1|2}+{1|4}={2|4}+{1|4}={3|4}')}",
     "probs": [q for q, _ in P1]},
    {"label": "その2", "sub": "正負の数", "tip": "たし算・ひき算は ( ) をはずして、同じ符号ならたす・ちがう符号ならひく。かけ算・わり算は −が1つなら答えは−、2つなら＋。",
     "probs": [q for q, _ in P2]},
    {"label": "その3", "sub": "文字の計算と方程式", "tip": f"同じ文字の項どうし・数どうしをまとめる。方程式は、文字を左・数を右に移項（符号が変わる）→ {fm('x=')} の形にする。例 {fm('2x+1=7')} → {fm('2x=6')} → {fm('x=3')}",
     "probs": [q for q, _, _ in P3] + [q for q, _, _, _ in E3]},
]
TIP4 = "式はわかる？ →（わからなければ y＝ax ／ y＝a/x に x・y を代入して a）→ 式 → 聞かれているもの → わかっていること → 代入"


def build(answer):
    fills = (calc_fills(P1) + calc_fills(P2) + p3_fills()) if answer else None
    html = problem_doc(TITLE, SECS, fills=fills)
    p4 = fpage(TITLE, "その4", "比例と反比例", TIP4, P4, 24, answer)
    css = "<style>" + H_EXTRA.replace(".tip { font-size: 9.6pt; }", "") + (H_ANS if answer else "") + "</style>"
    # その4 の部品の CSS は その4 のページの中だけに効かせる
    css = css.replace(".q {", ".fgrid .q {").replace(".qt", ".fgrid .qt")
    return html.replace("</head>", css + "</head>").replace("</body>", p4 + "</body>")


def answer_sheet():
    """こたえは別紙（12/24 先生の希望「答えは別で」）：問題・途中式・答えの一覧"""
    fills = calc_fills(P1) + calc_fills(P2) + p3_fills()
    secs, n = [], 0
    for sec in SECS:
        rows = []
        for q in sec["probs"]:
            work, final = fills[n]
            ws = [w for w in work.split("<br>") if w]
            if n >= 20:   # 方程式は →（式を変形）でつなぐ
                st = "".join(f"<span class=hint>→</span><span class=st>{w}</span>" for w in ws)
            else:
                st = "".join(f"<span class=st>{w}</span>" for w in ws)
            rows.append(f"<div class=a><div class=row>{CIRC[n]}&nbsp;{fm(q)}&nbsp;{st}<span class=hint>→</span>"
                        f"<span class=res>{final}</span></div></div>")
            n += 1
        secs.append({"label": f"{sec['label']}　{sec['sub']}", "rows": rows})
    rows = []
    for p in P4:
        rows.append(f"<div class=a><div style='font-family:Noto Sans CJK JP;font-size:9.5pt'>{CIRC[n]} {p['q']}</div>"
                    f"<div class=w4>{p['work']}</div><div class=row><span class=res>{p['al']}</span></div></div>")
        n += 1
    secs.append({"label": "その4　比例と反比例（式 → 聞かれているもの → わかっていること → 代入）", "rows": rows})
    html = answer_doc(TITLE, secs, pages=[3])
    css = ("<style>.a .st{color:#111;margin-right:2mm}.a .res{color:#d0021b}.a .res .hv{visibility:visible}"
           ".w4{font-size:10pt;color:#333;line-height:1.7;margin:1mm 0 0 5mm}.w4 .katex{font-size:1em}"
           ".agrid .sec{margin-top:2mm}.a{padding:1.4mm 0}</style>")
    return html.replace("</head>", css + "</head>")


if __name__ == "__main__":
    write_pdfs([(build(False), f"{NAME}.pdf"), (answer_sheet(), f"{NAME}_ans.pdf")])
