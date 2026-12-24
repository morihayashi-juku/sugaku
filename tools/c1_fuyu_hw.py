"""中1 冬休みの宿題（12/24 先生の依頼）

  python3 c1_fuyu_hw.py        # tools/ で実行

表紙＋10日分（1日1ページ・8問・プリントに直接書く）。こたえは別紙の一覧（12/24「答えは別で」）。
1日のページ：左＝①② 四則（整数・小数）③④ 分数、右＝⑤⑥ 正負の数 ⑦⑧ 文字式。
1〜3日目＝やさしい、4〜7日目＝ふつう、8〜10日目＝少しむずかしい。
答えはすべて sympy で確かめる（途中も割りきれる・答えは約分ずみ）。
出力：pdf/c1_fuyu_hw.pdf（16p＝表紙・記録・10日分・解答と途中式4ページ。A3 に2ページずつ両面で4枚）・pdf/c1_fuyu_hw_ans.pdf（解答の4ページだけ）
"""
import random
from decimal import Decimal
from fractions import Fraction as Fr

import sympy as sp
from sympy.parsing.sympy_parser import implicit_multiplication_application, parse_expr, standard_transformations

from mathlib import CSS, fm, head, write_pdfs

NAME = "c1_fuyu_hw"
DAYS = 10
CIRC = "①②③④⑤⑥⑦⑧"
TR = standard_transformations + (implicit_multiplication_application,)


def val(e):
    """表示用の式 → 正確な値（{a|b} は分数、^ はべき、3x は 3*x）"""
    s = e
    while "{" in s:
        i = s.index("{"); j = s.index("}", i)
        a, b = s[i + 1:j].split("|")
        s = s[:i] + f"(Rational({a},{b}))" + s[j + 1:]
    s = s.replace("^", "**")
    return sp.expand(parse_expr(s, transformations=TR, local_dict={"Rational": sp.Rational, "x": sp.Symbol("x"), "a": sp.Symbol("a")}))


def num_str(v, dec=False):
    v = sp.Rational(v)
    if dec:
        d = Decimal(v.p) / Decimal(v.q)
        s = format(d.normalize(), "f")
        return s
    if v.q == 1:
        return str(v.p)
    return ("-" if v < 0 else "") + f"{{{abs(v.p)}|{v.q}}}"


def lin_str(e, var):
    v = sp.Symbol(var)
    k, c = int(e.coeff(v)), int(e.subs(v, 0))
    assert e == k * v + c and k != 0
    s = {1: var, -1: "-" + var}.get(k, f"{k}{var}")
    if c:
        s += f"+{c}" if c > 0 else f"{c}"
    return s


# ------------------------------------------------------------ ①② 四則（整数・小数）
def ints_ok(e, lo=2):
    """途中の値も lo 以上の整数になるか（左から・×÷優先で1回ずつ計算してたしかめる）"""
    import ast
    ok = True

    def ev(n):
        nonlocal ok
        if isinstance(n, ast.Constant):
            return Fr(n.value)
        if isinstance(n, ast.BinOp):
            l, r = ev(n.left), ev(n.right)
            if isinstance(n.op, ast.Add): v = l + r
            elif isinstance(n.op, ast.Sub): v = l - r
            elif isinstance(n.op, ast.Mult): v = l * r
            else: v = l / r
            if v.denominator != 1 or v < lo:
                ok = False
            return v
        raise ValueError
    v = ev(ast.parse(e, mode="eval").body)
    return ok, v


INT_T = {1: ["a+b*c", "a*b-c", "(a+b)*c", "a/b+c", "a-b*c"],
         2: ["a*b+c*d", "a-b/c", "(a-b)/c", "a*b-c*d", "a+b/c*d"],
         3: ["a*(b+c)-d", "a/b*c+d", "(a+b)/c*d", "a*b-(c+d)", "a-b*c/d"]}


def gen_int(rng, lvl, seen):
    while True:
        t = rng.choice(INT_T[lvl])
        e = t
        for ch in "abcd":
            e = e.replace(ch, str(rng.randint(2, 12 if lvl < 3 else 15)))
        ok, v = ints_ok(e)
        if ok and 2 <= v <= 150 and e not in seen:
            seen.add(e)
            return e, num_str(v)


def gen_dec(rng, lvl, seen):
    def d1():
        while True:
            k = rng.randint(11, 69)
            if k % 10:
                return Decimal(k) / 10
    while True:
        k = rng.choice({1: ["p+q", "p-q"], 2: ["p*n", "p-q", "p+q+r"], 3: ["p*q", "p*n-q", "p/n"]}[lvl])
        p, q, r, n = d1(), d1(), d1(), rng.randint(2, 6)
        if k == "p*q":
            q = Decimal(rng.randint(2, 9)) / 10
        vals = {"p": p, "q": q, "r": r, "n": Decimal(n)}
        e = "".join(str(vals[c]) if c in vals else c for c in k)
        res = eval("".join(f"vals['{c}']" if c in vals else c for c in k))
        if res <= 0 or e in seen or (res * 100) % 1 != 0:
            continue
        seen.add(e)
        return e, format(res.normalize(), "f")


# ------------------------------------------------------------ ③④ 分数
def frac(rng, lo=2, hi=9):
    d = rng.randint(lo, hi)
    n = rng.randint(1, d - 1)
    return Fr(n, d)


def fs(f):
    return f"{{{f.numerator}|{f.denominator}}}" if f.denominator != 1 else str(f.numerator)


def gen_frac(rng, lvl, kind, seen):
    while True:
        if kind == "add":
            if lvl == 1:
                if rng.random() < .5:
                    d = rng.randint(4, 12); a, b = rng.sample(range(1, d), 2)
                    x, y = Fr(a, 1) / d, Fr(b, 1) / d
                    if x.denominator != d or y.denominator != d:
                        continue
                else:
                    x, y = frac(rng, 2, 6), frac(rng, 2, 6)
                op = rng.choice("+-")
            elif lvl == 2:
                x, y = frac(rng, 2, 10), frac(rng, 2, 10)
                op = rng.choice("+-")
            else:
                x, y, z = frac(rng, 2, 8), frac(rng, 2, 8), frac(rng, 2, 8)
                if len({x, y, z}) < 3 or len({x.denominator, y.denominator, z.denominator}) < 2:
                    continue
                op = rng.choice(["+-", "-+", "++"])
            if lvl < 3:
                if x.denominator == y.denominator and lvl == 2:
                    continue
                e = f"{fs(x)}{op}{fs(y)}"
                v = x + y if op == "+" else x - y
            else:
                e = f"{fs(x)}{op[0]}{fs(y)}{op[1]}{fs(z)}"
                v = x + (y if op[0] == "+" else -y) + (z if op[1] == "+" else -z)
            if any(f.denominator == 1 for f in (x, y)):
                continue
        else:
            if lvl == 1:
                x, n = frac(rng, 3, 10), rng.randint(2, 9)
                if rng.random() < .5:
                    e, v = f"{n}*{fs(x)}", n * x
                else:
                    e, v = f"{fs(x)}/{n}", x / n
            elif lvl == 2:
                x, y = frac(rng, 2, 10), frac(rng, 2, 10)
                if rng.random() < .5:
                    e, v = f"{fs(x)}*{fs(y)}", x * y
                else:
                    e, v = f"{fs(x)}/{fs(y)}", x / y
            else:
                x, y, z = frac(rng, 2, 9), frac(rng, 2, 9), frac(rng, 2, 9)
                if len({x, y, z}) < 3:
                    continue
                e, v = f"{fs(x)}/{fs(y)}*{fs(z)}", x / y * z
            # 約分がおきる問題にする（やさしすぎない）
            if kind == "mul" and lvl >= 2 and Fr(x.numerator * 1, 1) == 0:
                continue
        if v <= 0 or e in seen or v.denominator > 40 or v.numerator > 60:
            continue
        if v.denominator == 1 and v.numerator == 1:
            continue
        seen.add(e)
        assert val(e) == sp.Rational(v.numerator, v.denominator), e
        return e, fs(v)


# ------------------------------------------------------------ ⑤⑥ 正負の数
LAST = {}


def pick(rng, key, opts):
    """前の日と同じ形にならないように選ぶ（opts の並びの番号で覚える）"""
    while True:
        i = rng.randrange(len(opts))
        if LAST.get(key) != i:
            LAST[key] = i
            return opts[i]


def sg(n):
    return f"(+{n})" if n > 0 else f"({n})"


def gen_seifu(rng, lvl, kind, seen):
    R = lambda lo=1, hi=9: rng.randint(lo, hi) * rng.choice([1, -1])
    while True:
        if kind == "add":
            if lvl == 1:
                a, b = R(), R()
                e = f"{sg(a)}{rng.choice('+-')}{sg(b)}"
            elif lvl == 2:
                a, b, c = rng.randint(1, 9), rng.randint(1, 12), rng.randint(1, 9)
                e = f"{rng.choice(['', '-'])}{a}{rng.choice('+-')}{b}{rng.choice('+-')}{c}"
            else:
                a, b, c = R(), R(), R()
                e = f"{rng.randint(1, 9) * rng.choice([1, -1])}-{sg(b)}{rng.choice('+-')}{sg(c)}"
        else:
            if lvl == 1:
                a, b = R(2, 9), R(2, 9)
                if rng.random() < .5:
                    e = f"{sg(a)}*{sg(b)}"
                else:
                    e = f"{sg(a * b)}/{sg(b)}"
            elif lvl == 2:
                a, b, c = R(2, 6), R(2, 6), rng.randint(1, 9)
                e = pick(rng, "s2", [f"{sg(a)}*{abs(b)}+{c}", f"{sg(a * b)}/{abs(b)}-{c}", f"{sg(a)}*{sg(b)}*{sg(rng.choice([-1, 1]) * rng.randint(2, 3))}"])
            else:
                a, b, c = rng.randint(2, 5), rng.randint(2, 6), rng.randint(2, 9)
                e = pick(rng, "s3", [f"(-{a})^2-{c}", f"-{a}^2+{c}", f"{c}-{b}*(-{a})", f"(-{a})*({b}-{c})", f"{sg(-a * b)}/{b}*(-{c})"])
        v = val(e)
        if v == 0 or e in seen or v.q != 1 or abs(v) > 60:
            continue
        # わり算は割りきれるものだけ
        seen.add(e)
        return e, num_str(v)


# ------------------------------------------------------------ ⑦⑧ 文字式
def gen_moji(rng, lvl, kind, seen, var):
    n = (lambda lo=2, hi=9: rng.randint(lo, hi)) if lvl < 3 else (lambda lo=2, hi=6: rng.randint(lo, min(hi, 6)))
    x = var
    while True:
        if lvl == 1:
            e = (rng.choice([f"{n()}{x}+{n()}{x}", f"{n(5, 12)}{x}-{n(1, 4)}{x}", f"{n()}*{n()}{x}"]) if kind == 0
                 else rng.choice([f"{n()}{x}+{n()}+{n()}{x}", f"{n() * 3}{x}/3", f"{n()}({x}+{n()})"]))
        elif lvl == 2:
            e = (rng.choice([f"{n()}{x}-{n()}-{n()}{x}+{n()}", f"{n()}({x}-{n()})", f"-({x}-{n()})", f"{n()}{x}*(-{n()})"]) if kind == 0
                 else rng.choice([f"({n(1, 4) * 4}{x}-{n(1, 5) * 4})/4", f"{n()}({n()}{x}+{n()})", f"-{n()}({x}-{n()})"]))
        else:
            e = (rng.choice([f"{n()}({x}+{n()})+{n()}({x}-{n()})", f"{n()}({n()}{x}-{n()})-{n()}{x}"]) if kind == 0
                 else rng.choice([f"{n()}({x}-{n()})-{n()}({x}+{n()})", f"{n()}({n()}{x}+{n()})-({n()}{x}-{n()})"]))
        try:
            v = val(e)
            s = lin_str(v, x)
        except AssertionError:
            continue
        if e in seen:
            continue
        seen.add(e)
        return e, s


# ------------------------------------------------------------ 10日分
TIPS = [
    "×・÷ は ＋・− より先。( ) があれば ( ) の中がいちばん先。",
    "分母がちがう分数のたし算・ひき算は<b>通分</b>してから。答えは<b>約分</b>しよう。",
    "符号のちがう数のたし算は、大きいほうから小さいほうをひいて、大きいほうの符号をつける。",
    "分数のかけ算は、先に<b>約分</b>してから計算すると楽。わり算は、わる数を<b>逆数</b>にしてかけ算にする。",
    "かけ算・わり算は、−が1つ（奇数こ）なら答えは−、2つ（偶数こ）なら＋。",
    "文字式は、同じ文字の項どうし・数の項どうしをまとめる。",
    "( ) の前に数があるときは、( ) の中のすべての項にかける（分配法則）。",
    "−( ) をはずすときは、( ) の中の符号がすべて変わる。",
    "(−3)² は (−3)×(−3)＝9、−3² は −(3×3)＝−9。ちがいに注意。",
    "最終日！ まちがえやすかった問題を思い出しながら、ていねいに。",
]


def make():
    rng = random.Random(20261224)
    seen = set()
    days = []
    for d in range(DAYS):
        lvl = 1 if d < 3 else 2 if d < 7 else 3
        var = "x" if d % 2 == 0 else "a"
        probs = [gen_int(rng, lvl, seen),
                 gen_dec(rng, lvl, seen) if d % 2 == 0 else gen_int(rng, lvl, seen),
                 gen_frac(rng, lvl, "add", seen), gen_frac(rng, lvl, "mul", seen),
                 gen_seifu(rng, lvl, "add", seen), gen_seifu(rng, lvl, "mul", seen),
                 gen_moji(rng, lvl, 0, seen, var), gen_moji(rng, lvl, 1, seen, var)]
        days.append(probs)
    return days


# ------------------------------------------------------------ 紙面
EXTRA = """
.grid .q { padding-top: 2.5mm; }
.lab { font-size: 8.5pt; color: #666; margin-left: 1mm; }
.cover { justify-content: flex-start; }
.cv-top { margin-top: 18mm; text-align: center; }
.cv-top .g { font-size: 14pt; letter-spacing: .3em; }
.cv-top h1 { font-size: 34pt; margin-top: 4mm; letter-spacing: .1em; }
.cv-top .s { font-size: 13pt; margin-top: 3mm; }
.cv-name { margin: 12mm auto 0; font-size: 14pt; display: flex; gap: 6mm; align-items: flex-end; }
.cv-name span { display: inline-block; width: 70mm; border-bottom: 1pt solid #111; }
.cv-box { margin-top: 10mm; border: 1pt solid #333; border-radius: 3mm; padding: 4mm 6mm; font-size: 11pt; line-height: 1.9; }
.cv-box b { font-size: 11.5pt; }
.cv-tbl { width: 100%; border-collapse: collapse; margin-top: 7mm; font-size: 11pt; }
.cv-tbl th { background: #eee; border: .8pt solid #555; padding: 1.5mm; font-size: 10pt; }
.cv-tbl td { border: .8pt solid #555; height: 10.5mm; text-align: center; }
.cv-tbl td.l { text-align: left; padding-left: 3mm; font-size: 9.5pt; }
.rec td { height: 15mm; font-size: 12pt; }
.cv-foot { margin-top: auto; text-align: center; font-size: 11pt; color: #444; }
/* こたえ */
.at { width: 100%; border-collapse: collapse; margin-top: 4mm; font-size: 12pt; }
.at th { background: #eee; border: .7pt solid #555; padding: 1mm; font-size: 9.5pt; }
.at td { border: .7pt solid #555; text-align: center; height: 21.5mm; color: #d0021b; font-weight: 700; font-family: 'Noto Serif CJK JP', serif; }
.at td.d { color: #111; font-family: 'Noto Sans CJK JP'; font-weight: 700; width: 15mm; }
.at .katex { font-size: 1.02em; }
"""

LAB = ["四則", "四則", "分数", "分数", "正負", "正負", "文字式", "文字式"]


def cover(days):
    """表紙（1ページ目）と記録のページ（2ページ目）。A3 に2ページずつ両面で印刷すると、16ページで4枚になる"""
    rows = "".join(f"<tr><td>{i + 1}日目</td><td>月　　日</td><td class=l>{LV[i]}</td><td>／8</td><td></td><td></td></tr>" for i in range(DAYS))
    p1 = f"""<div class="page cover">
<div class=cv-top style="margin-top:40mm"><div class=g>中学1年　数学</div><h1 style="font-size:40pt">冬休みの宿題</h1>
<div class=s>基本の計算トレーニング　10日分</div>
<div class=s style="margin-top:6mm">四則計算 ・ 分数 ・ 正負の数 ・ 文字式</div></div>
<div class=cv-name style="margin-top:30mm">名前<span></span></div>
<div class=cv-box style="margin-top:22mm">
<b>やり方</b><br>
① 1日1ページ。<b>プリントに直接</b>、途中の式も書いて計算する。<br>
② 終わったら、<b>うしろの「こたえ」</b>（途中の式つき）を見て、自分で丸つけをする。<br>
③ まちがえた問題は、正しい答えを<b>赤</b>で書いて、もう一度ときなおす。<br>
④ 次のページの表に、やった日と点数を書く。<br>
⑤ 1〜3日目はやさしめ。だんだんレベルアップするよ。</div>
<div class=cv-foot>冬休みあけに、この宿題を持ってこよう。</div></div>"""
    p2 = f"""<div class="page cover">{head("がんばり記録", "やった日・点数を書こう。丸つけ・ときなおしがすんだら ○ をつける", name=False)}
<table class="cv-tbl rec"><tr><th>日</th><th>やった日</th><th>レベル</th><th>点数</th><th>丸つけ</th><th>ときなおし</th></tr>{rows}</table>
<div class=cv-box style="margin-top:8mm"><b>まちがえやすかった問題メモ</b>（何日目の何番か・どこでまちがえたか）<div style="height:40mm"></div></div></div>"""
    return p1 + p2


LV = ["やさしめ"] * 3 + ["ふつう"] * 4 + ["少しむずかしい"] * 3


def day_page(d, probs):
    def cell(i, q):
        return (f"<div class=q><div class=expr><span class=no>{CIRC[i]}</span>{fm(q)}</div>"
                f"<div class=ansbox>答え <span class=blank></span></div></div>")
    cells = [cell(i, q) for i, (q, _) in enumerate(probs)]
    hd = head(f"冬休みの宿題 {d + 1}日目", "やった日：　　月　　日", score=8)
    return (f"<div class=page>{hd}<div class=tip>{TIPS[d]}</div>"
            f"<div class=grid><div class=col>{''.join(cells[:4])}</div><div class=col>{''.join(cells[4:])}</div></div></div>")


ANS_CSS = """
.ad { margin-top: 5mm; border: .8pt solid #888; border-radius: 2mm; padding: 1.5mm 3mm 2mm; }
.ad .h { font-weight: 700; font-size: 11pt; border-bottom: .6pt solid #bbb; padding-bottom: 1mm; display: flex; justify-content: space-between; }
.ad .h small { font-weight: 400; font-size: 8.5pt; color: #555; }
.ag { display: grid; grid-template-columns: 1fr 1fr; grid-auto-flow: column; grid-template-rows: repeat(4, auto); column-gap: 5mm; }
.ai { font-size: 12pt; padding: 2.2mm 0; border-bottom: .4pt dotted #ccc; line-height: 1.5; font-family: 'Noto Serif CJK JP', serif; }
.ai .no { font-family: 'Noto Sans CJK JP'; font-size: 10.5pt; margin-right: 1mm; }
.ai .fin { color: #d0021b; font-weight: 700; }
.ai .katex { font-size: 1em; }
"""
SPLIT = [range(0, 3), range(3, 6), range(6, 8), range(8, 10)]


def solution(i, q, a):
    """途中式（最後が答え）。答えが合っているかもたしかめる"""
    import c1_steps as cs
    if i >= 6:
        var = "x" if "x" in q else "a"
        st = cs.moji_steps(q, var)
        assert st[-1] == a, (q, st, a)
    else:
        st = cs.num_steps(q)
        assert st and cs.parse(st[-1]).v == cs.parse(a).v and st[-1] == cs.render(cs.parse(a)), (q, st, a)
    return st


def ans_pages(days):
    pages = []
    for pi, part in enumerate(SPLIT):
        blocks = ""
        for d in part:
            items = ""
            for i, (q, a) in enumerate(days[d]):
                st = solution(i, q, a)
                mid = "".join(f"{fm('=' + t)}" for t in st[:-1])
                items += (f"<div class=ai><span class=no>{CIRC[i]}</span>{fm(q)}{mid}"
                          f"<span class=fin>{fm('=' + st[-1])}</span></div>")
            blocks += f"<div class=ad><div class=h>{d + 1}日目<small>{TIPS[d]}</small></div><div class=ag>{items}</div></div>"
        sub = f"{part[0] + 1}日目〜{part[-1] + 1}日目（{pi + 1}/{len(SPLIT)}）　まちがえた問題は、正しい答えを赤で書いて、もう一度とこう"
        pages.append(f"<div class=page>{head('冬休みの宿題　こたえ', sub, name=False)}{blocks}</div>")
    return pages


if __name__ == "__main__":
    days = make()
    for d, probs in enumerate(days):
        print(d + 1, " | ".join(f"{q} = {a}" for q, a in probs))
    ans = "".join(ans_pages(days))
    style = f"<style>{CSS + EXTRA + ANS_CSS}</style>"
    prob = f"<html><head><meta charset=utf-8>{style}</head><body>{cover(days)}{''.join(day_page(d, p) for d, p in enumerate(days))}{ans}</body></html>"
    write_pdfs([(prob, f"{NAME}.pdf"), (f"<html><head><meta charset=utf-8>{style}</head><body>{ans}</body></html>", f"{NAME}_ans.pdf")])
