"""中1 比例の問題の解き方（手順を書き出す）（U・N 用・11/30〜。先生の手順を徹底させるプリント）

  python3 hirei_tejun.py        # tools/ で実行

先生の手順（11/26）：
  式がわかっているか見極める → （わからないとき）y＝ax を書き、x・y の値を書き出して代入し a を求め、式を完成
  → 何を聞かれているか → わかっていること（x＝2 など）を書く → 代入して答え
- 全ページ欄なし・各8問（11/30 先生の希望「まず自分でやらせたい・誘導の文字が多いと圧迫感」）。手順はページ上に1行だけ。\n  （cell(mode=1) は全部の欄、mode=2 は欄の名前だけ。必要になったら build の mode を変えれば使える）
- どのページも「式がわかる問題」と「わからない問題」をまぜる（見極めの練習）。
- こたえは、欄と同じ順で赤で書きこむ。値は Fraction で計算して確かめる。
- 出力：pdf/hirei_tejun_A.pdf・_ans
"""
from fractions import Fraction as Fr

from mathlib import CIRC, CSS, head, write_pdfs
from teiki_lib import fs, t

KEY = "A"


def P(v):
    v = Fr(v)
    return f"({fs(v)})" if v < 0 else fs(v)


def shiki(a):
    a = Fr(a)
    if a == 1:
        return "y=x"
    if a == -1:
        return "y=-x"
    if a.denominator == 1:
        return f"y={a}x"
    s = "-" if a < 0 else ""
    return f"y={s}{{{abs(a.numerator)}|{a.denominator}}}x"


def solve(p):
    """p＝(種類, …)。問題文と、手順ごとの答えを返す"""
    kind = p[0]
    if kind == "U":
        _, x0, y0, gv, val = p
        a = Fr(y0, x0)
        lead = f"{t('y')} は {t('x')} に比例し、{t(f'x={x0}')} のとき {t(f'y={y0}')} です。"
        xy = f"{t(f'x={x0}')}、{t(f'y={y0}')}"
        sub_a = t(f"{y0}=a*{P(x0)}") + "　" + t(f"a={fs(a)}")
    else:
        _, a, gv, val = p
        a = Fr(a)
        lead = (f"比例定数が {t(fs(a))} の比例があります。" if kind == "C" else f"比例 {t(shiki(a))} があります。")
        xy = sub_a = None
    if gv == "x":
        ans_v = a * val
        q = lead + f"{t(f'x={val}')} のときの {t('y')} の値を求めなさい。"
        ask, known = t("y"), t(f"x={val}")
        sub = t(f"y={fs(a)}*{P(val)}".replace("y=-", "y=-") if a.denominator == 1 else f"y={shiki(a)[2:-1]}*{P(val)}")
        final = t(f"y={fs(ans_v)}")
    else:
        ans_v = Fr(val) / a
        q = lead + f"{t(f'y={val}')} のときの {t('x')} の値を求めなさい。"
        ask, known = t("x"), t(f"y={val}")
        sub = t(f"{val}={shiki(a)[2:]}") + "　" + t(f"x={fs(ans_v)}")
        final = t(f"x={fs(ans_v)}")
    assert ans_v.denominator == 1, p
    return {"q": q, "known_shiki": kind != "U", "xy": xy, "sub_a": sub_a, "shiki": t(shiki(a)),
            "ask": ask, "known": known, "sub": sub, "final": final}


# 問題（K＝式がわかる、C＝比例定数がわかる（式もわかる）、U＝式がわからない）
PAGES = [
    [("K", -3, "x", 4), ("U", 2, 6, "x", -3), ("C", 4, "x", -2), ("U", -4, 8, "y", 10),
     ("K", 5, "y", -20), ("U", 3, -12, "x", 2), ("U", 5, -10, "y", 20), ("K", -6, "x", -4)],
    [("U", 5, 15, "x", -4), ("K", -2, "y", 14), ("U", -3, -18, "y", 24), ("K", 6, "x", -3),
     ("C", -5, "y", 30), ("U", 4, -8, "x", -6), ("C", 2, "x", -9), ("U", -3, 9, "y", -12)],
    [("K", 7, "x", -2), ("U", -2, 10, "x", 3), ("U", 6, 24, "y", -16), ("C", -6, "x", -3),
     ("K", -4, "y", -28), ("U", -5, -15, "y", 21), ("U", 4, 6, "x", -2), ("K", 8, "y", -40)],
    [("U", 3, 21, "x", -2), ("K", -9, "x", 2), ("U", -6, 12, "y", -8), ("C", 3, "y", -27),
     ("U", 8, -24, "x", -3), ("K", -5, "x", -6), ("U", 6, -4, "x", 9), ("U", -2, -14, "y", 35)],
]

ORDER = "式はわかる？ →（わからなければ y＝ax に代入して a）→ 式 → 聞かれているもの → わかっていること → 代入"
SECS = [
    ("その1", "比例の問題", f"手順：{ORDER}"),
    ("その2", "比例の問題", f"手順：{ORDER}"),
    ("その3", "比例の問題", f"手順：{ORDER}"),
    ("その4", "まとめ", "手順を自分で思い出して、同じ順で書こう。"),
]

EXTRA = """
.tip { font-size: 9.8pt; }
.tgrid { flex: 1; display: grid; grid-template-columns: 1fr 1fr; margin-top: 3mm; min-height: 0; }
.tcol { display: grid; min-height: 0; }
.tcol:first-child { border-right: .8pt dashed #999; padding-right: 5mm; }
.tcol:last-child { padding-left: 5mm; }
.q { border-bottom: .6pt solid #ccc; padding: 2.5mm 0 2mm; position: relative; overflow: hidden; }
.tcol .q:last-child { border-bottom: none; }
.qt { font-size: 10.5pt; line-height: 1.6; }
.qt .no { font-size: 12pt; margin-right: 1.5mm; }
.fl { display: flex; align-items: flex-end; font-size: 9.5pt; margin-top: 1.6mm; height: 6.4mm; }
.fl .lb { white-space: nowrap; color: #333; margin-right: 1.5mm; }
.fl .lb b { display: inline-block; width: 4.2mm; height: 4.2mm; line-height: 4.2mm; text-align: center; border-radius: 50%; background: #333; color: #fff; font-size: 8pt; margin-right: 1mm; }
.fl .bl { flex: 1; border-bottom: .6pt solid #999; font-family: 'Noto Serif CJK JP', serif; font-size: 11pt; padding-left: 1mm; white-space: nowrap; overflow: hidden; }
.fl .opt { margin-left: 2mm; font-size: 10.5pt; }
.fl .opt span { display: inline-block; padding: 0 1.5mm; border: .9pt solid transparent; border-radius: 3mm; }
.chips { margin-top: 1.5mm; font-size: 8.6pt; color: #555; }
.chips span { display: inline-block; border: .6pt solid #aaa; border-radius: 2mm; padding: 0 1.5mm; margin: 0 1mm .8mm 0; }
.ansline { position: absolute; right: 0; bottom: 2mm; font-size: 10.5pt; background: #fff; padding-left: 2mm; }
.ansline .bk { display: inline-block; min-width: 26mm; border-bottom: .8pt solid #111; text-align: center; font-family: 'Noto Serif CJK JP', serif; }
.wk { margin-top: 1.2mm; font-size: 10pt; line-height: 1.62; font-family: 'Noto Serif CJK JP', serif; }
.wk .lb { font-family: 'Noto Sans CJK JP', sans-serif; font-size: 8.8pt; color: #d0021b; margin-right: 1mm; }
.hv { visibility: hidden; }
.ans-tag { color: #d0021b; font-weight: 700; margin-left: 2mm; }
"""
ANS = """
.hv { visibility: visible; color: #d0021b; }
.fl .opt span.ch { border-color: #d0021b; color: #d0021b; }
.ansline .bk { color: #d0021b; font-weight: 700; }
"""


def work_lines(s):
    """その2〜4 のこたえ：手順の順で赤字"""
    rows = []
    if s["xy"]:
        rows.append(f"<span class=lb>x・y の値</span>{s['xy']}")
        rows.append(f"<span class=lb>y＝ax に代入</span>{s['sub_a']}")
    rows += [f"<span class=lb>式</span>{s['shiki']}",
             f"<span class=lb>聞かれているもの</span>{s['ask']}　<span class=lb>わかっていること</span>{s['known']}",
             f"<span class=lb>代入</span>{s['sub']}"]
    return "<div class='wk hv'>" + "<br>".join(rows) + "</div>"


def cell(no, p, mode):
    s = solve(p)
    head_ = f"<div class=qt><span class=no>{CIRC[no]}</span>{s['q']}</div>"
    if mode == 1:
        known = s["known_shiki"]
        nashi = "なし"
        body = (f"<div class=fl><span class=lb><b>1</b>式はわかる？</span><span class=opt><span class='{'ch' if known else ''}'>わかる</span>・"
                f"<span class='{'' if known else 'ch'}'>わからない</span></span></div>"
                f"<div class=fl><span class=lb><b>2</b>（わからないとき）x・y の値</span><span class=bl><span class=hv>{s['xy'] or nashi}</span></span></div>"
                f"<div class=fl><span class=lb>　 y＝ax に代入して a</span><span class=bl><span class=hv>{s['sub_a'] or nashi}</span></span></div>"
                f"<div class=fl><span class=lb><b>3</b>式</span><span class=bl><span class=hv>{s['shiki']}</span></span></div>"
                f"<div class=fl><span class=lb><b>4</b>聞かれているもの</span><span class=bl><span class=hv>{s['ask']}</span></span></div>"
                f"<div class=fl><span class=lb><b>5</b>わかっていること</span><span class=bl><span class=hv>{s['known']}</span></span></div>"
                f"<div class=fl><span class=lb><b>6</b>代入</span><span class=bl><span class=hv>{s['sub']}</span></span></div>")
    elif mode == 2:
        body = ("<div class=chips><span>（わからないとき）y＝ax に代入して a</span><span>式</span><span>聞かれているもの</span>"
                "<span>わかっていること</span><span>代入</span></div>" + work_lines(s))
    else:
        body = work_lines(s)
    return f"<div class=q>{head_}{body}<div class=ansline>答え <span class=bk><span class=hv>{s['final']}</span></span></div></div>"


def build(answer):
    pages, no = [], 0
    for pi, probs in enumerate(PAGES):
        lab, name, tip = SECS[pi]
        mode = 3   # 11/30 先生の希望：欄なし（自分で書く）を全ページに
        cells = []
        for p in probs:
            cells.append(cell(no, p, mode))
            no += 1
        half = len(cells) // 2
        rows = half
        title = f"比例の問題の解き方（手順）{KEY} {lab}"
        hd = (head(title + "<span class=ans-tag>こたえ</span>", name, name=False) if answer else head(title, name, score=len(probs)))
        pages.append(f"""<div class=page>{hd}<div class=tip>{tip}</div>
<div class=tgrid><div class=tcol style="grid-template-rows: repeat({rows}, 1fr)">{''.join(cells[:half])}</div>
<div class=tcol style="grid-template-rows: repeat({rows}, 1fr)">{''.join(cells[half:])}</div></div></div>""")
    css = CSS + EXTRA + (ANS if answer else "")
    return f"<html><head><meta charset=utf-8><style>{css}</style></head><body>{''.join(pages)}</body></html>"


if __name__ == "__main__":
    for pg in PAGES:
        for p in pg:
            solve(p)
    kinds = [sum(1 for p in pg if p[0] == "U") for pg in PAGES]
    print("式がわからない問題の数（ページごと）:", kinds)
    write_pdfs([(build(False), f"hirei_tejun_{KEY}.pdf"), (build(True), f"hirei_tejun_{KEY}_ans.pdf")])
