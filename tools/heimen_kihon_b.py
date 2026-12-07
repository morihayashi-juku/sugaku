"""中1 平面図形の基本と面積 B（月 12/7 の自習用・木 12/3 の heimen_kihon と同じ形で文字・数を変えた）

  python3 heimen_kihon_b.py        # tools/ で実行

- U 用 heimen_kihon_un_b（3p）：その1 直線・線分・半直線・角／その2 垂直・平行・中点・距離・円／その3 面積
- K 用 heimen_kihon_k_b （4p）：その1〜3 は同じ、その4＝計算の順序（正の数・×÷。今までの問題はよける）
- 宿題 heimen_hw1（N・K）・授業 A と同じ文字の組み合わせはなるべくよけた。
- 出力：pdf/heimen_kihon_{un,k}_b.pdf・_ans
"""
import random

import junjo_jojo as jj
from heimen_kihon import (TIPS, angle_q, area, circle_parts, count, doc, draw, fpage, kinds, kpage, length, mid, par,
                          par_dist, perp, pt_line, quad_angle, rect, tangent, tri)
from mathlib import write_pdfs

TITLE = "平面図形の基本と面積 B"

PAGE1 = [kinds(["line", "seg", "ray"], "C", "D"), draw("ray", "P", "Q", p=(14, 12), q=(36, 12)),
         draw("seg", "E", "F", p=(12, 18), q=(50, 7)), length("E", "F", 12), angle_q("M", "L", "N"), tri("S", "T", "U"),
         quad_angle("KLMN", 3), count("X", "Y")]
PAGE2 = [perp("p", "q"), par("a", "b"), rect("KLMN", "left"), mid("X", "Y", "M", 18), pt_line("B", "H", "C", "D", 5, 13, 7),
         par_dist(6, 7, 8), circle_parts("O", "S", "T", diam=True), tangent("O", "Q")]
PAGE3 = [area("tri", 10, 6), area("para", 9, 5), area("trap", 5, 9, 6), area("rhombus", 8, 12),
         area("right", 6, 8, 10), area("obtuse", 8, 5), area("circle", 5), area("half", 6)]


def k_probs():
    """K の計算の順序（junjo_jojo の A・B・宿題、12/3 の heimen_kihon_k と同じ問題はよける）"""
    seen = set()
    for seed in (1126, 1130):
        r = random.Random(seed)
        for T_ in (jj.T1, jj.T2, jj.T3, jj.T4):
            jj.gen(r, T_, seen)
    r = random.Random(1127)
    for _, l, rr in jj.HW_DAYS:
        jj.gen(r, l, seen)
        jj.gen(r, rr, seen)
    shape = ["a/b*c", "a*b/c", "a/b*c*d", "a/b/c"] + ["a+b/c*d", "a*b/c-d", "(a+b)/c*d", "a/(b*c)"]
    jj.gen(random.Random(1203), shape, seen)         # 12/3 の分
    return jj.gen(random.Random(1207), shape, seen)


def pages(answer):
    return [fpage(TITLE, *TIPS[0], PAGE1, 0, answer), fpage(TITLE, *TIPS[1], PAGE2, 8, answer), fpage(TITLE, *TIPS[2], PAGE3, 16, answer)]


if __name__ == "__main__":
    kp = k_probs()
    print("K その4:", [q for q, _ in kp])
    docs = []
    for answer in (False, True):
        suf = "_ans" if answer else ""
        docs += [(doc(pages(answer), answer), f"heimen_kihon_un_b{suf}.pdf"),
                 (doc(pages(answer) + [kpage(TITLE, answer, kp)], answer), f"heimen_kihon_k_b{suf}.pdf")]
    write_pdfs(docs)
