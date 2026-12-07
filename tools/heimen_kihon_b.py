"""中1 月 12/7 の自習（平面図形の基本 B ＋ U・K で別の復習）

  python3 heimen_kihon_b.py        # tools/ で実行

12/7 先生の希望：平面図形の基本は「1ページ目と2ページ目の⑭まで」。残りは
- U（heimen_kihon_un_b・4p）：その3＝分数のかけ算・わり算（片方が整数）、その4＝方程式（答えが分数）・比例
  （比例は「自分で比例の式を完成させる」問題と「問題文に比例の式がある」問題。こたえは先生の手順の順）
- K（heimen_kihon_k_b・4p）：その3・その4＝計算の順序の復習（正の数・×÷。junjo_jojo の形。今までの問題はよける）
図形のページは木 12/3 の heimen_kihon と同じ形で文字・数を変えた。こたえは問題に赤で書きこんだ形。
- 出力：pdf/heimen_kihon_{un,k}_b.pdf・_ans
"""
import random
from fractions import Fraction as Fr

import junjo_jojo as jj
from heimen_kihon import (TIPS, angle_q, bk, count, doc, draw, fpage, kinds, length, lb, mid, par, par_dist, perp,
                          pt_line, quad_angle, rect, tri)
from mathlib import head, fm, write_pdfs

TITLE = "平面図形の基本と復習 B"

PAGE1 = [kinds(["line", "seg", "ray"], "C", "D"), draw("ray", "P", "Q", p=(14, 12), q=(36, 12)),
         draw("seg", "E", "F", p=(12, 18), q=(50, 7)), length("E", "F", 12), angle_q("M", "L", "N"), tri("S", "T", "U"),
         quad_angle("KLMN", 3), count("X", "Y")]
PAGE2 = [perp("p", "q"), par("a", "b"), rect("KLMN", "left"), mid("X", "Y", "M", 18), pt_line("B", "H", "C", "D", 5, 13, 7),
         par_dist(6, 7, 8)]


def F(v):
    v = Fr(v)
    if v.denominator == 1:
        return str(v.numerator)
    return ("-" if v < 0 else "") + "{" + str(abs(v.numerator)) + "|" + str(v.denominator) + "}"


# ------------------------------------------------------------ U その3：分数のかけ算・わり算（片方が整数）
def frac(kind, a, b):
    """kind: 'im'＝整数×分数 'mi'＝分数×整数 'di'＝分数÷整数 'id'＝整数÷分数。b は Fraction"""
    b = Fr(b)
    if kind == "im":
        q, s1, ans = f"{a}*{F(b)}", f"{{{a}|1}}*{F(b)}", a * b
    elif kind == "mi":
        q, s1, ans = f"{F(b)}*{a}", f"{F(b)}*{{{a}|1}}", b * a
    elif kind == "di":
        q, s1, ans = f"{F(b)}/{a}", f"{F(b)}*{{1|{a}}}", b / a
    else:
        q, s1, ans = f"{a}/{F(b)}", f"{{{a}|1}}*{{{b.denominator}|{b.numerator}}}", a / b
    n, d = {"im": (a * b.numerator, b.denominator), "mi": (a * b.numerator, b.denominator),
            "di": (b.numerator, b.denominator * a), "id": (a * b.denominator, b.numerator)}[kind]
    assert Fr(n, d) == ans
    work = fm(f"={s1}") + "　" + fm(f"={{{n}|{d}}}")
    if (n, d) != (ans.numerator, ans.denominator):
        work += "　" + fm(f"={F(ans)}")
    return {"q": fm(q), "fig": "", "work": work, "al": "答え " + bk(fm(F(ans)), 14)}


PAGE3_U = [frac("im", 3, Fr(2, 7)), frac("mi", 4, Fr(4, 9)), frac("im", 6, Fr(5, 8)), frac("mi", 5, Fr(2, 15)),
           frac("di", 2, Fr(3, 4)), frac("id", 6, Fr(2, 5)), frac("di", 4, Fr(8, 9)), frac("id", 5, Fr(10, 3))]
TIP3_U = ("その3", "分数のかけ算・わり算（片方が整数）",
          f"整数は分母が1の分数に（{fm('3={3|1}')}）。わり算は<b>わる数の逆数をかける</b>（{fm('÷{2|5}')} → {fm('*{5|2}')}、{fm('÷4')} → {fm('*{1|4}')}）。約分を忘れずに。")


# ------------------------------------------------------------ U その4：方程式（答えが分数）・比例
def eq(a, b, c=0):
    """a x + c = b を解く（答えが分数）"""
    rhs = b - c
    x = Fr(rhs, a)
    lhs = f"{a}x" + (f"+{c}" if c > 0 else (f"{c}" if c < 0 else ""))
    rows = []
    if c:
        rows.append(fm(f"{a}x={b}-{c}" if c > 0 else f"{a}x={b}+{-c}") + "　" + fm(f"{a}x={rhs}"))
    rows.append(fm(f"x={rhs}*{{1|{a}}}" if a > 0 else f"x={rhs}*(-{{1|{-a}}})") + "　" + fm(f"x={F(x)}"))
    return {"q": f"方程式 {fm(f'{lhs}={b}')} を解きなさい。", "fig": "", "work": "<br>".join(rows), "al": "答え " + bk(fm(f"x={F(x)}"), 16)}


def hirei_known(a, ask, val):
    """問題文に比例の式がある"""
    if ask == "x":       # x＝val のときの y
        y = a * val
        q = f"比例 {fm(f'y={a}x')} で、{fm(f'x={val}')} のときの {fm('y')} の値を求めなさい。"
        rows = [lb("式") + fm(f"y={a}x"), lb("聞かれているもの") + fm("y") + "　" + lb("わかっていること") + fm(f"x={val}"),
                lb("代入") + fm(f"y={a}*({val})" if val < 0 else f"y={a}*{val}")]
        final = fm(f"y={F(y)}")
    else:                # y＝val のときの x
        x = Fr(val, a)
        q = f"比例 {fm(f'y={a}x')} で、{fm(f'y={val}')} のときの {fm('x')} の値を求めなさい。"
        rows = [lb("式") + fm(f"y={a}x"), lb("聞かれているもの") + fm("x") + "　" + lb("わかっていること") + fm(f"y={val}"),
                lb("代入") + fm(f"({val})={a}x") + "　" + fm(f"x={F(x)}")]
        final = fm(f"x={F(x)}")
    return {"q": q, "fig": "", "work": "<br>".join(rows), "al": "答え " + bk(final, 16)}


def hirei_make(x0, y0, ask, val):
    """自分で比例の式を完成させる"""
    a = Fr(y0, x0)
    q = (f"{fm('y')} は {fm('x')} に比例し、{fm(f'x={x0}')} のとき {fm(f'y={y0}')} です。"
         f"{fm(f'{ask}={val}')} のときの {fm('y' if ask == 'x' else 'x')} の値を求めなさい。")
    rows = [lb("x・y の値") + fm(f"x={x0}") + "、" + fm(f"y={y0}"),
            lb("y＝ax に代入") + fm(f"{y0}=a*({x0})" if x0 < 0 else f"{y0}=a*{x0}") + "　" + fm(f"a={F(a)}") + "　" + lb("式") + fm(f"y={F(a)}x")]
    if ask == "x":
        ans = a * val
        rows += [lb("聞かれているもの") + fm("y") + "　" + lb("わかっていること") + fm(f"x={val}"),
                 lb("代入") + fm(f"y={F(a)}*({val})" if val < 0 else f"y={F(a)}*{val}")]
        final = fm(f"y={F(ans)}")
    else:
        ans = Fr(val) / a
        rows += [lb("聞かれているもの") + fm("x") + "　" + lb("わかっていること") + fm(f"y={val}"),
                 lb("代入") + fm(f"({val})={F(a)}x") + "　" + fm(f"x={F(ans)}")]
        final = fm(f"x={F(ans)}")
    return {"q": q, "fig": "", "work": "<br>".join(rows), "al": "答え " + bk(final, 16)}


PAGE4_U = [eq(5, 3), eq(4, 6), eq(8, -6), eq(3, 5, 1),
           hirei_known(6, "y", 9), hirei_known(-2, "x", 5), hirei_make(2, 8, "x", 3), hirei_make(4, -6, "x", 6)]
TIP4_U = ("その4", "方程式（答えが分数）・比例",
          f"方程式：{fm('5x=3')} → 両辺に {fm('{1|5}')} をかける → {fm('x={3|5}')}。比例：式はわかる？ →（わからなければ {fm('y=ax')} に代入して {fm('a')}）→ 式 → 聞かれているもの → わかっていること → 代入")


# ------------------------------------------------------------ K その3・その4：計算の順序の復習
def k_probs():
    """junjo_jojo の A・B・宿題、12/3 の heimen_kihon_k と同じ問題はよける"""
    seen = set()
    for seed in (1126, 1130):
        r = random.Random(seed)
        for T_ in (jj.T1, jj.T2, jj.T3, jj.T4):
            jj.gen(r, T_, seen)
    r = random.Random(1127)
    for _, l, rr in jj.HW_DAYS:
        jj.gen(r, l, seen)
        jj.gen(r, rr, seen)
    jj.gen(random.Random(1203), ["a/b*c", "a*b/c", "a/b*c*d", "a/b/c", "a+b/c*d", "a*b/c-d", "(a+b)/c*d", "a/(b*c)"], seen)
    rng = random.Random(1207)
    p3 = jj.gen(rng, ["a/b*c", "a*b/c", "a/b*c", "a/b/c", "a/b*c*d", "a*b/c*d", "a/b/c*d", "a/b*c/d"], seen)
    p4 = jj.gen(rng, ["a+b/c*d", "a-b*c/d", "a/b*c+d", "a*b/c-d", "(a+b)/c*d", "a/(b*c)", "(a-b)*c/d", "a*(b+c)/d"], seen)
    return p3, p4


TIPS_K = [("その3", "計算の順序の復習（×÷だけ）", "×と÷だけの式は<b>左から順に</b>（×が先ではない）。計算するところに下線を引いて、1回ずつ式を書く。"),
          ("その4", "計算の順序の復習（＋−・( ) もまざる）", "＋−がまざったら<b>×÷が先</b>（×÷どうしは左から）。( ) があれば ( ) の中がいちばん先。")]


def kpage2(title, tip, probs, start, answer):
    lab, name, t = tip
    L = "".join(jj.cell(start + j, q, st if answer else None) for j, (q, st) in enumerate(probs[:4]))
    R = "".join(jj.cell(start + 4 + j, q, st if answer else None) for j, (q, st) in enumerate(probs[4:]))
    hd = head(f"{title} {lab}<span class=ans-tag>こたえ</span>", name, name=False) if answer else head(f"{title} {lab}", name, score=8)
    return f"<div class=page>{hd}<div class=tip>{t}</div><div class=grid><div class=col>{L}</div><div class=col>{R}</div></div></div>"


def common(answer):
    return [fpage(TITLE, *TIPS[0], PAGE1, 0, answer), fpage(TITLE, *TIPS[1], PAGE2, 8, answer, rows=3)]


if __name__ == "__main__":
    p3, p4 = k_probs()
    print("K その3:", [q for q, _ in p3])
    print("K その4:", [q for q, _ in p4])
    docs = []
    for answer in (False, True):
        suf = "_ans" if answer else ""
        un = common(answer) + [fpage(TITLE, *TIP3_U, PAGE3_U, 14, answer), fpage(TITLE, *TIP4_U, PAGE4_U, 22, answer)]
        k = common(answer) + [kpage2(TITLE, TIPS_K[0], p3, 14, answer), kpage2(TITLE, TIPS_K[1], p4, 22, answer)]
        docs += [(doc(un, answer), f"heimen_kihon_un_b{suf}.pdf"), (doc(k, answer), f"heimen_kihon_k_b{suf}.pdf")]
    write_pdfs(docs)
