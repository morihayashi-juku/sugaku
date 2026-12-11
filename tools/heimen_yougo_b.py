"""中1 月 12/14 の自習（U・K）：図形の用語・記号を覚える B ＋（U）比例の定着／（K）加減と乗除がまざった計算

  python3 heimen_yougo_b.py        # tools/ で実行

木 12/10 の heimen_yougo_{un,k}（パターンA）と同じ形の自習用 B（月曜の自習＝木曜の類題）。
- 1ページ目（共通）：用語・記号のまとめ表 → 見て「写す」（2回目）
- 2ページ目（共通）：A かくして書く（木曜と順番を変え、木曜に出なかった線分・弦も入れた）／B 使う問題（文字・数を変えた。点と直線の距離・弧・半径も）
- 3・4ページ目：U＝比例の定着（式がある問題・式を完成させる問題をまぜる。木曜・宿題・12/7 の B と同じ問題はよける）
                K＝加減と乗除がまざった計算（正の数。木曜・宿題・これまでの問題はよける）
- こたえは問題に赤で書きこんだ形。比例のこたえは先生の手順の順。
- 出力：pdf/heimen_yougo_{un,k}_b.pdf・_ans
"""
import random
from fractions import Fraction as Fr

import heimen_yougo as hy
import junjo_jojo as jj
from heimen_kihon import fcell, fpage
from heimen_kihon_b import hirei_known, hirei_make
from mathlib import head, write_pdfs

TITLE = "図形の用語・記号を覚える B"

# ------------------------------------------------------------ 1・2ページ目
HIDE_IDX_B = (9, 4, 1, 6, 11, 8, 0, 5, 2, 7)   # 木曜（3,0,5,8,2,7,10,4,11,6）と順番を変え、線分・弦を入れた
SHORT_B = dict(hy.SHORT)
SHORT_B[9] = "円周上の2点を結ぶ線分"

USE_B = [hy.t_line("line", "P", "Q"), hy.t_angle("Y", "X", "Z"), hy.t_par("AB", "DC"), hy.t_perp("EF", "GH"),
         hy.t_mid("E", "F", "M", 12), hy.t_circ("arc", "P", "Q"), hy.t_circ("radius", "P", "B", "O"), hy.t_dist("A", "H")]


def table2_b():
    def tb(idx):
        rows = "".join(f"<tr><td class=fg>{hy.fg(hy.ITEMS[i][0])}</td><td class=bl><span class=hv>{hy.ITEMS[i][1]}</span></td>"
                       f"<td class=bl><span class=hv>{SHORT_B.get(i, hy.ITEMS[i][2])}</span></td></tr>" for i in idx)
        return f"<table class='yt yt2'><tr><th>図</th><th>ことば</th><th>書き方・記号</th></tr>{rows}</table>"
    return f"<div class=two>{tb(HIDE_IDX_B[:5])}{tb(HIDE_IDX_B[5:])}</div>"


def page1(answer):
    hd = (head(f"{TITLE} その1<span class=ans-tag>こたえ</span>", "見て写す（2回目）", name=False) if answer
          else head(f"{TITLE} その1", "見て写す（2回目）"))
    tip = ("<div class=tip>木曜と同じ表です。図を見ながら「ことば」と「書き方・記号」を声に出して読み、もう一度<b>写そう</b>。"
           "写したら、2ページ目は表を見ないで書く。</div>")
    return f"<div class=page>{hd}{tip}{hy.table1(answer)}</div>"


def page2(answer):
    hd = (head(f"{TITLE} その2<span class=ans-tag>こたえ</span>", "かくして書く・使う", name=False) if answer
          else head(f"{TITLE} その2", "かくして書く・使う", score=8))
    tip = "<div class=tip>1ページ目を<b>見ないで</b>書こう。書けたら自分で丸つけ。まちがえた所は1ページ目を見て赤で直す。</div>"
    cells = "".join(fcell(i, p) for i, p in enumerate(USE_B))
    return (f"<div class=page>{hd}{tip}<div class=sub>A　図を見て、ことばと書き方・記号を書こう</div>{table2_b()}"
            f"<div class=sub>B　使ってみよう</div><div class=use>{cells}</div></div>")


# ------------------------------------------------------------ U：比例の定着（B）
# (種類, 引数)。known(a, ask, val)：y＝ax が書いてある。make(x0, y0, ask, val)：式を完成させる
P3_SPEC = [("k", (4, "x", 6)), ("k", (-5, "y", 30)), ("m", (2, 10, "x", -4)), ("m", (-3, 12, "y", 16)),
           ("k", (3, "y", 7)), ("k", (-8, "x", -2)), ("m", (9, 6, "x", 6)), ("m", (5, -15, "y", 12))]
P4_SPEC = [("k", (6, "y", -42)), ("m", (3, 18, "x", -5)), ("k", (4, "y", 10)), ("m", (-2, -14, "y", 21)),
           ("k", (-4, "x", 7)), ("m", (10, 4, "y", 6)), ("k", (9, "y", -6)), ("m", (-6, 12, "x", 7))]

# 木曜 P3_UN・P4_UN、宿題 HW_N、12/7 の PAGE4_U（比例）と同じものはよける
USED = {("k", (3, "x", 5)), ("k", (-4, "y", 20)), ("m", (3, 12, "x", -2)), ("m", (-2, 10, "y", 15)),
        ("k", (5, "y", 8)), ("k", (-6, "x", -3)), ("m", (6, 4, "x", 9)), ("m", (4, -12, "y", 9)),
        ("k", (7, "y", -21)), ("m", (5, 15, "x", -4)), ("k", (2, "y", 9)), ("m", (-3, -15, "y", 20)),
        ("k", (-3, "x", 4)), ("m", (8, 6, "y", 9)), ("k", (4, "y", -10)), ("m", (-4, 8, "x", 5)),
        ("k", (2, "x", 7)), ("k", (-3, "y", 18)), ("m", (4, 20, "x", -3)), ("k", (6, "y", -30)), ("m", (-2, 14, "x", 4)),
        ("m", (3, 21, "y", -14)), ("k", (5, "y", 7)), ("m", (5, -20, "y", 12)), ("k", (-7, "x", -2)), ("m", (6, 9, "x", 4)),
        ("k", (4, "y", 6)), ("m", (-5, 10, "y", -8)), ("k", (-2, "y", 9)), ("m", (9, 6, "y", 10)), ("k", (8, "x", -3)),
        ("m", (-6, -18, "x", 5)), ("k", (3, "y", -4)), ("m", (10, 4, "y", -6)),
        ("k", (6, "y", 9)), ("k", (-2, "x", 5)), ("m", (2, 8, "x", 3)), ("m", (4, -6, "x", 6))}


def hirei_answer(kind, args):
    """答えを別に計算して確かめる（Fraction）"""
    if kind == "k":
        a, ask, val = args
        return ("y", Fr(a) * val) if ask == "x" else ("x", Fr(val, a))
    x0, y0, ask, val = args
    a = Fr(y0, x0)
    return ("y", a * val) if ask == "x" else ("x", Fr(val) / a)


def build_hirei(spec):
    out = []
    for kind, args in spec:
        assert (kind, args) not in USED, ("前に出た問題", kind, args)
        p = hirei_known(*args) if kind == "k" else hirei_make(*args)
        var, v = hirei_answer(kind, args)
        print(f"  比例 {kind}{args} → {var}={v}")
        out.append(p)
    return out


TIP_HIREI_B = ("式はわかる？ →（わからなければ y＝ax に x・y を代入して a）→ 式 → 聞かれているもの → わかっていること → 代入。"
               "1行ずつ書こう。終わったら自分で丸つけ。")


# ------------------------------------------------------------ K：加減と乗除がまざった計算（B）
def k_probs_b():
    seen = hy.k_seen()
    rng = random.Random(1210)                     # 木曜 12/10 の その3・その4 と宿題を同じ順で作って、よける
    jj.gen(rng, hy.K3, seen)
    jj.gen(rng, hy.K4, seen)
    for sh in (["a+b*c", "a*b-c", "a-b/c", "a/b+c"], ["a+b/c", "a*b+c", "a-b*c", "a/b-c"],
               ["a+b*c-d", "a*b+c*d", "a-b/c+d", "a/b+c"], ["a*b-c/d", "a+b/c*d", "a-b*c", "a/b+c*d"],
               ["a+b*c", "a-b*c/d", "(a+b)*c-d", "a*b-c"], ["a/b-c", "a+b*c-d", "a*b+c*d", "a-b/c+d"]):
        jj.gen(rng, sh, seen)
    before = set(seen)
    rng = random.Random(1214)
    k3 = jj.gen(rng, ["a-b*c", "a+b*c", "a*b-c", "a/b+c", "a-b/c", "a*b+c", "a/b-c", "a+b/c"], seen)
    k4 = jj.gen(rng, ["a*b+c*d", "a-b/c+d", "a+b*c-d", "a/b+c*d", "a*b-c/d", "a-b*c/d", "(a+b)*c-d", "a+b/c*d"], seen)
    for q, st in k3 + k4:                        # 答えと途中式を別に確かめる
        assert q not in before
        v = Fr(eval(q.replace("/", "*Fr(1)/")))
        assert v.denominator == 1 and v >= 0, (q, v)
        for s in st:
            assert Fr(eval(s.replace("/", "*Fr(1)/"))) == v, (q, s)
        print(f"  K {q} = {' = '.join(st)}")
    return k3, k4


if __name__ == "__main__":
    print("U その3"); p3 = build_hirei(P3_SPEC)
    print("U その4"); p4 = build_hirei(P4_SPEC)
    k3, k4 = k_probs_b()
    tips_k = [("その3", "加減と乗除がまざった計算①（B）", hy.TIPS_K[0][2]), ("その4", "加減と乗除がまざった計算②（B）", hy.TIPS_K[1][2])]
    docs = []
    for answer in (False, True):
        suf = "_ans" if answer else ""
        un = [page1(answer), page2(answer),
              fpage(TITLE, "その3", "比例の定着①（B）", TIP_HIREI_B, p3, 8, answer),
              fpage(TITLE, "その4", "比例の定着②（B）", TIP_HIREI_B, p4, 16, answer)]
        k = [page1(answer), page2(answer)]
        for tip, probs, start in ((tips_k[0], k3, 8), (tips_k[1], k4, 16)):
            lab, name, t = tip
            L = "".join(jj.cell(start + j, q, st if answer else None) for j, (q, st) in enumerate(probs[:4]))
            R = "".join(jj.cell(start + 4 + j, q, st if answer else None) for j, (q, st) in enumerate(probs[4:]))
            hd = (head(f"{TITLE} {lab}<span class=ans-tag>こたえ</span>", name, name=False) if answer
                  else head(f"{TITLE} {lab}", name, score=8))
            k.append(f"<div class=page>{hd}<div class=tip>{t}</div><div class=grid><div class=col>{L}</div><div class=col>{R}</div></div></div>")
        docs += [(hy.doc(un, answer), f"heimen_yougo_un_b{suf}.pdf"), (hy.doc(k, answer), f"heimen_yougo_k_b{suf}.pdf")]
    write_pdfs(docs)
