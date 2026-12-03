"""中1 比例のつまずき対策（U・N 用・書きこみ式・12/3〜）

  python3 hirei_tsumazuki.py        # tools/ で実行

先生が見た生徒のつまずき（12/3）：
  ・整数のかけ算・わり算はできる ・分数のかけ算ができない（6＝5x で両辺に 1/5 をかけるまではできるが 6×1/5 ができない）
  ・x＝4 のとき y＝2x に代入はできるが、y＝6 のとき y に代入できない ・y＝6 と y＝3x を同じようなものだと思っている
  ・比例定数が何かわかっていない
並び（先生の指定）：① 比例定数（いつもかける数 → y＝ax → y÷x で確かめ）② 整数×分数 ③ y＝6 と y＝3x のちがい
  ④ y への代入（y を□で囲む → (6)＝2x）⑤ 練習（表から探す → 代入した式を書くだけ → x・y のとき をまぜる → 解く）
作り方：説明は短く・例をまねる形。1ページに新しいことは1つ。前半は整数、分数は後半。負の数は後半に少しだけ。
- hirei_tsumazuki（6p）：①〜④ 各1ページ、⑤ 2ページ
- hirei_omoidashi（1p）：毎回の最初の「思い出しテスト」5問×4回分（切って使う）
- こたえは問題のプリントに赤で書きこんだ形。値は Fraction で確かめる。
- 12/3：heimen_kihon_un の4ページ目（比例・反比例の復習）の代わりに使う（先生の希望）。
"""
from fractions import Fraction as Fr

from mathlib import CIRC, CSS, fm, head, tex, write_pdfs


def F(v):
    """Fraction → fm の書き方"""
    v = Fr(v)
    if v.denominator == 1:
        return str(v.numerator)
    return ("-" if v < 0 else "") + "{" + str(abs(v.numerator)) + "|" + str(v.denominator) + "}"


def P(v):
    return f"({F(v)})" if Fr(v) < 0 else F(v)


def bk(ans, w=16):
    return f"<span class=bk style='min-width:{w}mm'><span class=hv>{ans}</span></span>"


def tbl(xs, ys, blank=(), circ=(), arrows=None, hide_all=False):
    """表。blank の位置の y は空らん（こたえは赤）。circ は こたえで○をつける位置。arrows は「↓×a」の行"""
    hx = "".join(f"<td>{fm(str(x))}</td>" for x in xs)
    cells = []
    for i, y in enumerate(ys):
        v = fm(F(y))
        if hide_all or i in blank:
            v = f"<span class=hv>{v}</span>"
        cls = " class=ca" if i in circ else ""
        cells.append(f"<td{cls}><span class=v>{v}</span></td>")
    ar = ""
    if arrows is not None:
        ar = "<tr class=ar><th></th>" + "".join(f"<td>↓{arrows}</td>" for _ in xs) + "</tr>"
    return f"<table class=tb><tr><th>{fm('x')}</th>{hx}</tr>{ar}<tr><th>{fm('y')}</th>{''.join(cells)}</tr></table>"


def Q(body, cls=""):
    return f"<div class='q {cls}'>{body}</div>"


def no(n):
    return f"<span class=no>{CIRC[n - 1]}</span>"


# ------------------------------------------------------------ ① 比例定数
def p1(n, a, xs, neg=False):
    a = Fr(a)
    ys = [a * x for x in xs]
    j = len(xs) - 1
    body = (f"{no(n)}{tbl(xs, ys)}"
            f"<div class=ln>いつもかける数 {bk(fm(F(a)), 12)}　式 {fm('y=')}{bk(fm(F(a) + 'x'), 16)}</div>"
            f"<div class=ln>確かめ {fm('y/x')}：{bk(fm(f'{P(ys[j])}/{P(xs[j])}={F(a)}'), 34)}</div>")
    return Q(body)


PAGE1 = dict(
    title="① 比例定数 ＝ x に「いつもかける数」",
    tip=f"{fm('y')} が {fm('x')} に比例するとき、{fm('x')} に<b>いつも同じ数をかける</b>と {fm('y')} になる。この数が<b>比例定数</b>。式は {fm('y=ax')}（{fm('a')} が比例定数）。",
    ex=(f"<div class=exrow><div>{tbl([1, 2, 3, 4], [3, 6, 9, 12], arrows='×3')}</div>"
        f"<div>どの {fm('x')} にも <b>3 をかける</b>と {fm('y')}<br>→ 比例定数は <b>3</b>　→ 式は <b>{fm('y=3x')}</b><br>"
        f"確かめ：{fm('y/x')}＝{fm('12/4=3')}（どこでわっても 3）</div></div>"),
    probs=[p1(1, 2, [1, 2, 3, 4]), p1(2, 5, [1, 2, 3, 4]), p1(3, 4, [1, 2, 3, 4]), p1(4, 6, [2, 3, 4, 5]),
           p1(5, 7, [1, 2, 3, 4]), p1(6, 3, [2, 4, 6, 8]), p1(7, -2, [1, 2, 3, 4]), p1(8, -5, [1, 2, 3, 4])],
    rows=4, note="⑦⑧ は負の数（−）の比例定数。かける数も − になる。")


# ------------------------------------------------------------ ② 整数×分数
def p2(n, a, b, c, scaffold):
    """a × b/c"""
    v = Fr(a) * Fr(b, c)
    raw = f"{{{a * b}|{c}}}"
    if scaffold:
        mid = (f"{fm(f'{a}*{{{b}|{c}}}')}＝{bk(fm(f'{{{a}|1}}'), 9)}{fm('*')}{fm(f'{{{b}|{c}}}')}"
               f"＝{bk(fm(raw), 10)}")
        if v.denominator != c or a * b != v.numerator:
            mid += f"＝{bk(fm(F(v)), 9)}"
        body = f"{no(n)}<span class=ex2>{mid}</span>"
    else:
        steps = fm(f"{{{a}|1}}*{{{b}|{c}}}={raw}" + (f"={F(v)}" if (v.numerator, v.denominator) != (a * b, c) else ""))
        ans = fm(F(v))
        body = (f"{no(n)}{fm(f'{a}*{{{b}|{c}}}')}＝<span class=wsp><span class=hv>{steps}</span></span>"
                f"　答え {bk(ans, 10)}")
    return Q(body, "short")


def p2eq(n, k, m):
    """k＝m x を、両辺に 1/m をかけて解く"""
    v = Fr(k, m)
    body = (f"{no(n)}{fm(f'{k}={m}x')}　両辺に {fm(f'{{1|{m}}}')} をかける<br>"
            f"{fm('x=')}{bk(fm(f'{k}*{{1|{m}}}'), 14)}＝{bk(fm(f'{{{k}|1}}*{{1|{m}}}'), 16)}＝{bk(fm(F(v)), 10)}")
    return Q(body, "mid")


PAGE2 = dict(
    title="② 整数 × 分数",
    tip=f"整数は <b>分母が 1 の分数</b> にする（{fm('6={6|1}')}）。そのあと <b>分子どうし・分母どうし</b>をかける。約分できたら約分。",
    ex=(f"<div class=exrow><div>{fm('6*{1|5}={6|1}*{1|5}={6*1|1*5}={6|5}')}</div>"
        f"<div>約分あり：{fm('10*{1|5}={10|1}*{1|5}={10|5}=2')}</div></div>"),
    probs=[p2(1, 3, 1, 4, True), p2(2, 2, 3, 7, True), p2(3, 5, 1, 3, True), p2(4, 4, 2, 9, True),
           p2(5, 10, 1, 5, True), p2(6, 12, 1, 4, True), p2(7, 6, 2, 3, False), p2(8, 8, 3, 4, False),
           p2(9, 9, 1, 6, False), p2(10, 4, 1, 6, False), p2eq(11, 6, 5), p2eq(12, 10, 4)],
    rows=6, note="①〜⑥ は□をうめる。⑦〜⑩ は自分で同じように書く。⑪⑫ は方程式で使う。")


# ------------------------------------------------------------ ③ y＝6 と y＝3x のちがい
def p3(n, a, xs, ask):
    """表をうめて、ask＝('y', v) なら y＝v の所に○・そのときの x"""
    ys = [a * x for x in xs]
    k, v = ask
    if k == "y":
        i = ys.index(v)
        q = f"{fm(f'y={v}')} のところを○で囲み、そのときの {fm('x')} を答えなさい。"
        ans = fm(f"x={xs[i]}")
    else:
        i = xs.index(v)
        q = f"{fm(f'x={v}')} の下の {fm('y')} を○で囲み、そのときの {fm('y')} を答えなさい。"
        ans = fm(f"y={ys[i]}")
    body = (f"{no(n)}{fm(f'y={a}x')} の表をうめなさい。{tbl(xs, ys, hide_all=True, circ=(i,))}"
            f"<div class=ln>{q}　{bk(ans, 14)}</div>")
    return Q(body)


PAGE3 = dict(
    title="③ 「y＝3x」と「y＝6 のとき」はちがう",
    tip=f"{fm('y=3x')} は<b>表ぜんぶのきまり</b>（どの {fm('x')} でも {fm('y')} は {fm('x')} の3倍）。「{fm('y=6')} のとき」は<b>表の1か所</b>（1マス）のこと。",
    ex=(f"<div class=exrow><div>{tbl([1, 2, 3, 4, 5], [3, 6, 9, 12, 15], circ=(1,))}"
        f"<div class=sm2>← 表ぜんぶが {fm('y=3x')}</div></div>"
        f"<div>「{fm('y=6')} のとき」は○の1マスだけ<br>→ そのときの {fm('x')} は <b>2</b></div></div>"),
    probs=[p3(1, 2, [1, 2, 3, 4, 5], ("y", 8)), p3(2, 4, [1, 2, 3, 4, 5], ("x", 3)), p3(3, 5, [1, 2, 3, 4, 5], ("y", 15)),
           p3(4, 3, [2, 4, 6, 8, 10], ("y", 18)),
           Q(f"{no(5)}次のうち、「表ぜんぶのきまり」はどれ？「表の1か所」はどれ？<br>"
             f"ア {fm('y=3x')}　イ {fm('y=6')} のとき　ウ {fm('x=4')} のとき　エ {fm('y=-2x')}"
             f"<div class=ln>きまり {bk('ア・エ', 16)}　1か所 {bk('イ・ウ', 16)}</div>"),
           Q(f"{no(6)}{fm('y=2x')} のとき、「{fm('y=10')} のとき」の {fm('x')} はいくつ？表を書かずに考えてもよい。"
             f"<div class=ln>{bk(fm('x=5'), 14)}<span class='hv sm2'>（{fm('2*5=10')}）</span></div>")],
    rows=3, note="")


# ------------------------------------------------------------ ④ y への代入
def p4(n, a, yv):
    x = Fr(yv, a)
    body = (f"{no(n)}{fm(f'y={a}x')} で、{fm(f'y={yv}')} のときの {fm('x')}"
            f"<div class=ln>□で囲む {bk(tex(r'\boxed{y}=' + f'{a}x'), 16)}　取りかえる {bk(fm(f'({yv})={a}x'), 18)}</div>"
            f"<div class=ln>解く {bk(fm(f'{yv}={a}x') + '　' + fm(f'x={F(x)}'), 30)}</div>")
    return Q(body)


PAGE4 = dict(
    title="④ y への代入：y の所を取りかえる",
    tip=f"「{fm('y=6')} のとき」は、式の <b>{fm('y')} と書いてある所</b>を 6 に取りかえる。まず {fm('y')} を<b>□で囲む</b>。",
    ex=(f"<div class=exrow><div>{fm('y=2x')} で {fm('y=6')} のとき</div>"
        f"<div>{tex(r'\boxed{y}=2x')}　→　{fm('(6)=2x')}　→　{fm('6=2x')}　→　{fm('x=3')}</div></div>"
        f"<div class=sm2>x のときも同じ：{fm('y=2x')} で {fm('x=4')} のとき → {fm('y=2*(4)')} → {fm('y=8')}</div>"),
    probs=[p4(1, 3, 12), p4(2, 4, 20), p4(3, 5, 35), p4(4, 2, 18), p4(5, 6, 24), p4(6, 7, 21), p4(7, 8, 32), p4(8, 9, 27)],
    rows=4, note="")


# ------------------------------------------------------------ ⑤ 練習
def p5find(n, a, xs, yv):
    ys = [a * x for x in xs]
    i = ys.index(yv)
    body = (f"{no(n)}{fm(f'y={a}x')} の表です。{fm(f'y={yv}')} のときの {fm('x')} を、表から探しなさい。"
            f"{tbl(xs, ys, circ=(i,))}<div class=ln>{bk(fm(f'x={xs[i]}'), 14)}</div>")
    return Q(body)


def p5write(n, a, k, v):
    if k == "x":
        q, ans = f"{fm(f'y={a}x')} で、{fm(f'x={v}')} のとき", fm(f"y={a}*({v})")
    else:
        q, ans = f"{fm(f'y={a}x')} で、{fm(f'y={v}')} のとき", fm(f"({v})={a}x")
    return Q(f"{no(n)}{q}<div class=ln>代入した式 {bk(ans, 22)}</div>", "short2")


def p5solve(n, a, k, v):
    a = Fr(a)
    if k == "x":
        ans = a * v
        q = f"{fm(f'y={F(a)}x')} で、{fm(f'x={v}')} のときの {fm('y')}"
        work = fm(f"y={F(a)}*({v})") + "　" + fm(f"y={F(ans)}")
        final = fm(f"y={F(ans)}")
    else:
        ans = Fr(v) / a
        q = f"{fm(f'y={F(a)}x')} で、{fm(f'y={v}')} のときの {fm('x')}"
        work = fm(f"({v})={F(a)}x")
        if ans.denominator != 1:
            work += "　" + fm(f"x={v}*{{1|{a}}}")
            if (ans.numerator, ans.denominator) != (v, a):
                work += "　" + fm(f"x={{{v}|{a}}}")
        work += "　" + fm(f"x={F(ans)}")
        final = fm(f"x={F(ans)}")
    return Q(f"{no(n)}{q}<div class=wk><span class=hv>{work}</span></div><div class=al>答え {bk(final, 16)}</div>", "solve")


PAGE5 = dict(
    title="⑤ 練習1：探す・代入した式を書く",
    tip=f"「{fm('x=5')} のとき」なら <b>{fm('x')} を取りかえる</b>。「{fm('y=10')} のとき」なら <b>{fm('y')} を取りかえる</b>。どちらを取りかえるか、よく見よう。ここでは<b>解かなくてよい</b>。",
    ex=(f"<div class=exrow><div>{fm('y=2x')} で {fm('x=5')} のとき → {fm('y=2*(5)')}</div>"
        f"<div>{fm('y=2x')} で {fm('y=10')} のとき → {fm('(10)=2x')}</div></div>"),
    probs=[p5find(1, 4, [1, 2, 3, 4, 5], 12), p5find(2, 3, [1, 2, 3, 4, 5], 15),
           p5write(3, 2, "x", 5), p5write(4, 2, "y", 10), p5write(5, 3, "y", 9), p5write(6, 4, "x", 3),
           p5write(7, 5, "y", 10), p5write(8, 6, "x", 2), p5write(9, 3, "x", 7), p5write(10, 7, "y", 28)],
    rows=5, note="")

PAGE6 = dict(
    title="⑤ 練習2：解く",
    tip=f"① 式を見る → ② {fm('x')} か {fm('y')} か、取りかえる所を□で囲む → ③ 代入した式を書く → ④ 解く。答えが分数になるときは ② のページを見よう。",
    ex=(f"<div class=exrow><div>{fm('y=5x')} で {fm('y=6')} のとき</div>"
        f"<div>{fm('(6)=5x')}　→　{fm('x=6*{1|5}')}　→　{fm('x={6|5}')}</div></div>"),
    probs=[p5solve(1, 3, "x", 4), p5solve(2, 3, "y", 18), p5solve(3, 4, "y", 28), p5solve(4, 5, "x", 6),
           p5solve(5, 2, "y", 7), p5solve(6, 5, "y", 6), p5solve(7, 4, "y", 10), p5solve(8, 3, "y", 2),
           p5solve(9, -2, "x", 3), p5solve(10, -3, "y", 12)],
    rows=5, note="⑤〜⑧ は答えが分数。⑨⑩ は比例定数が負の数。")

PAGES = [PAGE1, PAGE2, PAGE3, PAGE4, PAGE5, PAGE6]

# ------------------------------------------------------------ 思い出しテスト（毎回の最初・5問×4回）
TESTS = [
    [("t", [1, 2, 3], 4), ("m", 3, 1, 5), ("w", 2, "y", 8), ("s", 3, "y", 15), ("s", 4, "x", 2)],
    [("t", [1, 2, 3], 5), ("m", 4, 1, 3), ("w", 5, "y", 20), ("s", 2, "y", 14), ("s", 6, "x", 3)],
    [("t", [2, 4, 6], 3), ("m", 8, 1, 4), ("w", 3, "x", 6), ("s", 4, "y", 6), ("s", -2, "x", 4)],
    [("t", [1, 2, 3], -3), ("m", 2, 3, 5), ("w", 7, "y", 14), ("s", 5, "y", 8), ("s", -3, "y", 9)],
]


def tq(i, item):
    k = item[0]
    if k == "t":
        _, xs, a = item
        return f"{no(i)}比例定数は？{tbl(xs, [a * x for x in xs])}{bk(fm(F(a)), 10)}"
    if k == "m":
        _, a, b, c = item
        return f"{no(i)}{fm(f'{a}*{{{b}|{c}}}')}＝{bk(fm(F(Fr(a * b, c))), 10)}"
    if k == "w":
        _, a, kk, v = item
        ans = fm(f"y={a}*({v})") if kk == "x" else fm(f"({v})={a}x")
        return f"{no(i)}{fm(f'y={a}x')} で {fm(f'{kk}={v}')} のとき、代入した式を書く<br>{bk(ans, 20)}"
    _, a, kk, v = item
    a = Fr(a)
    if kk == "x":
        return f"{no(i)}{fm(f'y={F(a)}x')} で {fm(f'x={v}')} のときの {fm('y')}<br>{bk(fm(f'y={F(a * v)}'), 14)}"
    return f"{no(i)}{fm(f'y={F(a)}x')} で {fm(f'y={v}')} のときの {fm('x')}<br>{bk(fm(f'x={F(Fr(v) / a)}'), 14)}"


def omoidashi(answer):
    strips = []
    for r, items in enumerate(TESTS):
        cells = "".join(f"<div class=tc>{tq(i + 1, it)}</div>" for i, it in enumerate(items))
        strips.append(f"<div class='q strip'><div class=sh>思い出しテスト 第{r + 1}回　<span>月　日　　　／5</span></div><div class=tg>{cells}</div></div>")
    t = "比例 思い出しテスト（毎回の最初に1回分・5問）"
    hd = head(t + "<span class=ans-tag>こたえ</span>", "切って1回分ずつ使う", name=False) if answer else head(t, "切って1回分ずつ使う")
    return doc([f"<div class=page>{hd}<div class=strips>{''.join(strips)}</div></div>"], answer)


EXTRA = """
.tip { font-size: 10pt; }
.ex { margin-top: 2mm; border: 1pt solid #8fb4d9; background: #f2f7fc; border-radius: 2mm; padding: 2mm 3mm; font-size: 10.5pt; }
.ex .lab { font-weight: 700; color: #2b5d8f; margin-right: 2mm; }
.exrow { display: flex; align-items: center; gap: 6mm; flex-wrap: wrap; }
.sm2 { font-size: 9pt; }
.area { flex: 1; display: grid; grid-template-columns: 1fr 1fr; column-gap: 8mm; margin-top: 2mm; min-height: 0; }
.q { border-bottom: .6pt solid #ccc; padding: 1.8mm 0; overflow: hidden; font-size: 10.5pt; line-height: 1.6; }
.no { display: inline-block; min-width: 6mm; font-weight: 700; }
.ln { margin-top: 1.2mm; }
.bk { display: inline-block; border-bottom: .7pt solid #111; text-align: center; padding: 0 1mm; line-height: 1.5; }
.tb { border-collapse: collapse; margin: 1mm 0 0 6mm; font-size: 10.5pt; }
.tb th, .tb td { border: .6pt solid #555; min-width: 9mm; height: 6.5mm; text-align: center; padding: 0 1.2mm; }
.tb th { background: #f2f2f2; }
.tb tr.ar td { border: none; color: #2b5d8f; font-size: 9pt; height: 4.5mm; }
.tb td.ca .v { display: inline-block; min-width: 6mm; border: 1.2pt solid transparent; border-radius: 50%; }
.ex .tb td.ca .v { border-color: #2b5d8f; }
.wsp { display: inline-block; min-width: 40mm; border-bottom: .7pt dotted #999; }
.wk { min-height: 9mm; margin-top: 1mm; }
.al { text-align: right; }
.note { font-size: 9pt; color: #444; margin-top: 1mm; }
.hv { visibility: hidden; }
.ans-tag { color: #d0021b; font-weight: 700; margin-left: 2mm; }
.strips { flex: 1; display: grid; grid-template-rows: repeat(4, 1fr); margin-top: 3mm; }
.strip { border: .8pt dashed #888; border-radius: 2mm; padding: 2mm 3mm; margin-bottom: 3mm; }
.sh { font-weight: 700; display: flex; justify-content: space-between; }
.sh span { font-weight: 400; font-size: 9.5pt; }
.tg { display: grid; grid-template-columns: 1.25fr 1fr 1.3fr 1.2fr 1.2fr; gap: 3mm; margin-top: 1.5mm; font-size: 10pt; }
.tg .tb { margin-left: 0; font-size: 9.5pt; }
.tg .tb th, .tg .tb td { min-width: 6mm; height: 5.5mm; }
"""
ANS = """
.hv { visibility: visible; color: #d0021b; }
.bk .hv { font-weight: 700; }
.tb td.ca .v { border-color: #d0021b; }
.wsp { border-bottom-color: transparent; }
"""


def doc(pages, answer):
    css = CSS + EXTRA + (ANS if answer else "")
    return f"<html><head><meta charset=utf-8><style>{css}</style></head><body>{''.join(pages)}</body></html>"


def page(pg, answer):
    num, sub = pg["title"].split(" ", 1)
    t = "比例のつまずき対策 " + num
    hd = head(t + "<span class=ans-tag>こたえ</span>", sub, name=False) if answer else head(t, sub)
    probs = pg["probs"]
    note = f"<div class=note>{pg['note']}</div>" if pg["note"] else ""
    h = (len(probs) + 1) // 2
    st = f'style="grid-template-rows: repeat({pg["rows"]}, 1fr); grid-auto-flow: column"'
    return (f"<div class=page>{hd}<div class=tip>{pg['tip']}</div><div class=ex><span class=lab>例</span>{pg['ex']}</div>{note}"
            f"<div class=area {st}>{''.join(probs)}</div></div>")


if __name__ == "__main__":
    docs = []
    for answer in (False, True):
        suf = "_ans" if answer else ""
        docs += [(doc([page(p, answer) for p in PAGES], answer), f"hirei_tsumazuki{suf}.pdf"),
                 (omoidashi(answer), f"hirei_omoidashi{suf}.pdf")]
    write_pdfs(docs)
