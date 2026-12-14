"""中1 月 12/21 の自習（U・K）：図形の用語・記号を覚える（3回目）B ＋（U）比例の定着／（K）加減と乗除がまざった計算

  python3 heimen_yougo2_b.py        # tools/ で実行

木 12/17 の heimen_yougo2_{un,k}（パターンA）と同じ形の自習用 B（月曜の自習＝木曜の類題）。
- 1ページ目：思い出しテスト（12個・木曜と順番を変えた）→ まちがえたものを2回書く
- 2ページ目：使う8問（文字・数を変えた）
- 3・4ページ目：U＝比例の定着、K＝加減と乗除がまざった計算（どちらも木曜・宿題・前の問題はよける）
- 出力：pdf/heimen_yougo2_{un,k}_b.pdf・_ans
"""
import random

import heimen_yougo as hy
import heimen_yougo2 as h2
import junjo_jojo as jj
from heimen_kihon import fcell, fpage
from mathlib import head, write_pdfs

TITLE = "図形の用語・記号を覚える（3回目）B"
TEST_IDX_B = (2, 9, 5, 0, 7, 11, 4, 8, 1, 10, 6, 3)   # 木 12/17（7,10,1,4,9,0,11,3,6,2,8,5）と順番を変えた
USE_B = [hy.t_line("ray", "M", "N"), hy.t_angle("E", "F", "G"), hy.t_tri("A", "D", "E"), hy.t_par("BC", "DE"),
         hy.t_perp("KL", "MN"), hy.t_mid("S", "T", "M", 18), hy.t_circ("arc", "G", "H"), hy.t_dist("D", "K")]
P3_SPEC = [("k", (4, "y", -28)), ("k", (-3, "x", 9)), ("m", (5, 15, "y", -21)), ("m", (-6, 18, "x", 4)),
           ("k", (6, "y", 15)), ("k", (-2, "x", -9)), ("m", (4, 6, "x", -6)), ("m", (9, -6, "y", 4))]
P4_SPEC = [("k", (8, "x", -2)), ("m", (3, -15, "y", 25)), ("k", (-4, "y", -36)), ("m", (-2, -16, "x", 3)),
           ("k", (10, "y", -4)), ("m", (6, 4, "y", -10)), ("k", (-6, "x", 5)), ("m", (-8, 6, "x", 12))]


def table_b():
    def tb(idx):
        rows = "".join(f"<tr><td class=fg>{hy.fg(hy.ITEMS[i][0])}</td><td class=bl><span class=hv>{hy.ITEMS[i][1]}</span></td>"
                       f"<td class=bl><span class=hv>{h2.SHORT.get(i, hy.ITEMS[i][2])}</span></td></tr>" for i in idx)
        return f"<table class='yt yt2 yt3'><tr><th>図</th><th>ことば</th><th>書き方・記号</th></tr>{rows}</table>"
    return f"<div class=two>{tb(TEST_IDX_B[:6])}{tb(TEST_IDX_B[6:])}</div>"


def page1(answer):
    hd = (head(f"{TITLE} その1<span class=ans-tag>こたえ</span>", "思い出しテスト（見ないで12個）", name=False) if answer
          else head(f"{TITLE} その1", "思い出しテスト（見ないで12個）", score=12))
    tip = ("<div class=tip>木曜と同じテストを、順番を変えてもう一度。表を<b>見ないで</b>書こう。"
           "書けたら<b>こたえを見て自分で丸つけ</b>。まちがえたものは下の B に正しく2回書く。</div>")
    redo = "".join("<div class=redo></div>" for _ in range(5))
    return (f"<div class=page>{hd}{tip}<div class=sub>A　図を見て、ことばと書き方・記号を書こう</div>{table_b()}"
            f"<div class=sub>B　まちがえたものを、正しく2回書こう</div>{redo}</div>")


def page2(answer):
    hd = (head(f"{TITLE} その2<span class=ans-tag>こたえ</span>", "使ってみよう", name=False) if answer
          else head(f"{TITLE} その2", "使ってみよう", score=8))
    tip = "<div class=tip>ことばと記号を<b>見ないで</b>使おう。書けたら自分で丸つけ。まちがえた所は赤で直す。</div>"
    cells = "".join(fcell(i, p) for i, p in enumerate(USE_B))
    return f"<div class=page>{hd}{tip}<div class='use use2'>{cells}</div></div>"


def kpage(tip, probs, start, answer):
    lab, name, t = tip
    L = "".join(jj.cell(start + j, q, st if answer else None) for j, (q, st) in enumerate(probs[:4]))
    R = "".join(jj.cell(start + 4 + j, q, st if answer else None) for j, (q, st) in enumerate(probs[4:]))
    hd = head(f"{TITLE} {lab}<span class=ans-tag>こたえ</span>", name, name=False) if answer else head(f"{TITLE} {lab}", name, score=8)
    return f"<div class=page>{hd}<div class=tip>{t}</div><div class=grid><div class=col>{L}</div><div class=col>{R}</div></div></div>"


if __name__ == "__main__":
    # 木 12/17 と宿題の問題も「出た問題」に入れてからよける
    for sp in (h2.P3_SPEC + h2.P4_SPEC + [x for d in h2.HW_N_SPEC for x in d]):
        h2.USED.add(sp)
    print("U その3"); p3 = h2.build_hirei(P3_SPEC)
    print("U その4"); p4 = h2.build_hirei(P4_SPEC)
    seen = h2.k_seen()
    rng = random.Random(1217)
    jj.gen(rng, h2.K3, seen); jj.gen(rng, h2.K4, seen)
    for sh in h2.K_HW:
        jj.gen(rng, sh, seen)
    before = set(seen)
    rng = random.Random(1221)
    k3 = jj.gen(rng, ["a+b/c", "a*b-c", "a/b+c", "a-b*c", "a*b+c", "a-b/c", "a+b*c", "a/b-c"], seen)
    k4 = jj.gen(rng, ["a*b-c*d", "a+b/c-d", "a/b+c*d", "a-b*c+d", "(a+b)*c-d", "a*b+c/d", "a+b*c/d", "a/b-c+d"], seen)
    print("K"); h2.check_k(k3 + k4, before)
    tips_k = [("その3", "加減と乗除がまざった計算③（B）", h2.TIPS_K[0][2]), ("その4", "加減と乗除がまざった計算④（B）", h2.TIPS_K[1][2])]
    tip_h = h2.TIP_HIREI.replace("1行ずつ書こう。", "1行ずつ書こう。終わったら自分で丸つけ。")
    docs = []
    for answer in (False, True):
        suf = "_ans" if answer else ""
        un = [page1(answer), page2(answer),
              fpage(TITLE, "その3", "比例の定着③（B）", tip_h, p3, 8, answer),
              fpage(TITLE, "その4", "比例の定着④（B）", tip_h, p4, 16, answer)]
        k = [page1(answer), page2(answer), kpage(tips_k[0], k3, 8, answer), kpage(tips_k[1], k4, 16, answer)]
        docs += [(h2.doc(un, answer), f"heimen_yougo2_un_b{suf}.pdf"), (h2.doc(k, answer), f"heimen_yougo2_k_b{suf}.pdf")]
    write_pdfs(docs)
