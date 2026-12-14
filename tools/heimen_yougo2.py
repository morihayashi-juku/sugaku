"""中1 図形の用語・記号を覚える（3回目・思い出しテスト）＋（U・N）比例の定着／（K）加減と乗除がまざった計算（木 12/17）と宿題（12/18 金〜12/23 水）

  python3 heimen_yougo2.py        # tools/ で実行

木 12/10 の heimen_yougo（写す・かくして書く・使う）と月 12/14 の自習 B のあと、覚えたかを確かめる回（記録 12/7「3人とも用語・記号をまだ覚えていない」から）。
- 1ページ目（3人共通）：A 思い出しテスト（図だけ見て、12個ぜんぶのことばと書き方・記号。順番を入れかえた）→ B まちがえたものを正しく2回書く
- 2ページ目（3人共通）：使う問題8問（文字・数を変えた）
- 3・4ページ目：U・N＝比例の定着（式がある問題・式を完成させる問題。a が分数・負の数も。前の問題はよける）
                K＝加減と乗除がまざった計算（正の数。前の問題はよける）
- 宿題（1日1ページ・プリントに直接書く・6日分）：左＝図形の用語（ことばの問題3問）、右＝N 比例3問／K 計算4問
- こたえは問題に赤で書きこんだ形。比例のこたえは先生の手順の順。
- 出力：pdf/heimen_yougo2_{un,k}.pdf・_ans、pdf/heimen_yougo2_hw_{n,k}.pdf・_ans
"""
import random
from fractions import Fraction as Fr

import heimen_yougo as hy
import heimen_yougo_b as hb
import junjo_jojo as jj
from heimen_kihon import fcell, fpage
from heimen_kihon_b import hirei_known, hirei_make
from mathlib import head, write_pdfs

TITLE = "図形の用語・記号を覚える（3回目）"

# ------------------------------------------------------------ 1ページ目：思い出しテスト（12個ぜんぶ）
TEST_IDX = (7, 10, 1, 4, 9, 0, 11, 3, 6, 2, 8, 5)   # 木 12/10・月 12/14 と順番を変えた
SHORT = dict(hb.SHORT_B)
SHORT[1] = "AからBまで"


def test_table():
    def tb(idx):
        rows = "".join(f"<tr><td class=fg>{hy.fg(hy.ITEMS[i][0])}</td><td class=bl><span class=hv>{hy.ITEMS[i][1]}</span></td>"
                       f"<td class=bl><span class=hv>{SHORT.get(i, hy.ITEMS[i][2])}</span></td></tr>" for i in idx)
        return f"<table class='yt yt2 yt3'><tr><th>図</th><th>ことば</th><th>書き方・記号</th></tr>{rows}</table>"
    return f"<div class=two>{tb(TEST_IDX[:6])}{tb(TEST_IDX[6:])}</div>"


def page1(answer):
    hd = (head(f"{TITLE} その1<span class=ans-tag>こたえ</span>", "思い出しテスト（見ないで12個）", name=False) if answer
          else head(f"{TITLE} その1", "思い出しテスト（見ないで12個）", score=12))
    tip = ("<div class=tip>前に写した用語・記号の表を<b>見ないで</b>、図だけを見てことばと書き方・記号を書こう。"
           "書けたら先生と丸つけ。まちがえたものは下の B に正しく2回書く。</div>")
    redo = "".join("<div class=redo></div>" for _ in range(5))
    return (f"<div class=page>{hd}{tip}<div class=sub>A　図を見て、ことばと書き方・記号を書こう</div>{test_table()}"
            f"<div class=sub>B　まちがえたものを、正しく2回書こう</div>{redo}</div>")


# ------------------------------------------------------------ 2ページ目：使う
USE2 = [hy.t_line("seg", "G", "H"), hy.t_angle("C", "B", "D"), hy.t_tri("K", "L", "M"), hy.t_perp("AC", "BD"),
        hy.t_par("PS", "QR"), hy.t_mid("G", "H", "M", 16), hy.t_circ("chord", "C", "D"), hy.t_tanperp("O", "A")]


def page2(answer):
    hd = (head(f"{TITLE} その2<span class=ans-tag>こたえ</span>", "使ってみよう", name=False) if answer
          else head(f"{TITLE} その2", "使ってみよう", score=8))
    tip = "<div class=tip>ことばと記号を<b>見ないで</b>使おう。わからなかった所は、1ページ目のこたえを見て赤で直す。</div>"
    cells = "".join(fcell(i, p) for i, p in enumerate(USE2))
    return f"<div class=page>{hd}{tip}<div class='use use2'>{cells}</div></div>"


# ------------------------------------------------------------ 比例（U・N）
P3_SPEC = [("k", (3, "x", -7)), ("k", (-6, "y", 24)), ("m", (4, 8, "x", -5)), ("m", (-5, 20, "y", -12)),
           ("k", (2, "y", -11)), ("k", (-9, "x", 2)), ("m", (3, 2, "x", 9)), ("m", (6, -4, "y", 8))]
P4_SPEC = [("k", (5, "y", -35)), ("m", (2, -12, "x", 5)), ("k", (7, "x", -3)), ("m", (-4, -24, "y", 30)),
           ("k", (-5, "y", 8)), ("m", (4, 3, "y", -9)), ("k", (8, "y", -12)), ("m", (-10, 5, "x", 8))]
HW_N_SPEC = [
    [("k", (4, "x", -6)), ("k", (-2, "y", 16)), ("m", (3, -9, "x", 4))],
    [("k", (9, "y", 27)), ("m", (5, 10, "y", -14)), ("m", (-2, 6, "x", -5))],
    [("k", (-3, "x", -8)), ("m", (6, 2, "x", -9)), ("k", (6, "y", -4))],
    [("m", (4, -20, "y", 15)), ("k", (5, "x", -4)), ("m", (8, -6, "x", 12))],
    [("k", (-8, "y", -40)), ("m", (-3, -12, "x", -2)), ("k", (2, "y", -3))],
    [("m", (10, -5, "y", 4)), ("k", (-7, "y", 14)), ("m", (9, 3, "x", -6))],
]
USED = hb.USED | set(hb.P3_SPEC) | set(hb.P4_SPEC)


def build_hirei(spec):
    out = []
    for kind, args in spec:
        assert (kind, args) not in USED, ("前に出た問題", kind, args)
        USED.add((kind, args))                     # この回の中でも同じものを出さない
        p = hirei_known(*args) if kind == "k" else hirei_make(*args)
        var, v = hb.hirei_answer(kind, args)
        print(f"  比例 {kind}{args} → {var}={v}")
        out.append(p)
    return out


TIP_HIREI = ("式はわかる？ →（わからなければ y＝ax に x・y を代入して a）→ 式 → 聞かれているもの → わかっていること → 代入。"
             "a が分数のときも同じ手順。1行ずつ書こう。")


# ------------------------------------------------------------ 計算（K）
def k_seen():
    """12/10 の木曜・宿題、12/14 の自習 B と同じ順で作って、よける"""
    seen = hy.k_seen()
    rng = random.Random(1210)
    jj.gen(rng, hy.K3, seen)
    jj.gen(rng, hy.K4, seen)
    for sh in (["a+b*c", "a*b-c", "a-b/c", "a/b+c"], ["a+b/c", "a*b+c", "a-b*c", "a/b-c"],
               ["a+b*c-d", "a*b+c*d", "a-b/c+d", "a/b+c"], ["a*b-c/d", "a+b/c*d", "a-b*c", "a/b+c*d"],
               ["a+b*c", "a-b*c/d", "(a+b)*c-d", "a*b-c"], ["a/b-c", "a+b*c-d", "a*b+c*d", "a-b/c+d"]):
        jj.gen(rng, sh, seen)
    rng = random.Random(1214)
    jj.gen(rng, ["a-b*c", "a+b*c", "a*b-c", "a/b+c", "a-b/c", "a*b+c", "a/b-c", "a+b/c"], seen)
    jj.gen(rng, ["a*b+c*d", "a-b/c+d", "a+b*c-d", "a/b+c*d", "a*b-c/d", "a-b*c/d", "(a+b)*c-d", "a+b/c*d"], seen)
    return seen


def check_k(probs, before):
    for q, st in probs:
        assert q not in before, ("前に出た問題", q)
        v = Fr(eval(q.replace("/", "*Fr(1)/")))
        assert v.denominator == 1 and v >= 0, (q, v)
        for s in st:
            assert Fr(eval(s.replace("/", "*Fr(1)/"))) == v, (q, s)
        print(f"  K {q} = {' = '.join(st)}")


K3 = ["a*b-c", "a+b/c", "a-b*c", "a/b+c", "a+b*c", "a/b-c", "a-b/c", "a*b+c"]
K4 = ["a-b/c+d", "a*b+c*d", "a/b-c+d", "a+b*c-d", "a*b-c/d", "(a-b)*c+d", "a/b+c*d", "a+b*c/d"]
K_HW = (["a+b*c", "a-b/c", "a*b-c", "a/b+c"], ["a*b+c", "a+b/c", "a/b-c", "a-b*c"],
        ["a*b+c*d", "a-b/c+d", "a+b*c-d", "a/b+c"], ["a+b/c*d", "a*b-c/d", "a-b*c", "a/b+c*d"],
        ["(a+b)*c-d", "a-b*c/d", "a+b*c", "a*b-c"], ["a+b*c-d", "a/b-c", "a*b+c*d", "a-b/c+d"])
TIPS_K = [("その3", "加減と乗除がまざった計算③", "＋−と×÷がまざったら、<b>×÷を先に</b>。×÷の所に下線を引いてから計算しよう。"),
          ("その4", "加減と乗除がまざった計算④", "×÷が2か所あったら、<b>どちらも先に</b>計算してから、＋−を左から。( ) があれば ( ) の中がいちばん先。")]


def kpage(tip, probs, start, answer):
    lab, name, t = tip
    L = "".join(jj.cell(start + j, q, st if answer else None) for j, (q, st) in enumerate(probs[:4]))
    R = "".join(jj.cell(start + 4 + j, q, st if answer else None) for j, (q, st) in enumerate(probs[4:]))
    hd = head(f"{TITLE} {lab}<span class=ans-tag>こたえ</span>", name, name=False) if answer else head(f"{TITLE} {lab}", name, score=8)
    return f"<div class=page>{hd}<div class=tip>{t}</div><div class=grid><div class=col>{L}</div><div class=col>{R}</div></div></div>"


# ------------------------------------------------------------ 宿題
HW_FIG = [
    [hy.t_line("line", "C", "D"), hy.t_angle("R", "Q", "S"), hy.t_circ("arc", "E", "F")],
    [hy.t_line("seg", "K", "L"), hy.t_perp("CD", "EF"), hy.t_circ("radius", "C", "D", "O")],
    [hy.t_tri("S", "T", "U"), hy.t_par("KL", "MN"), hy.t_circ("tan")],
    [hy.t_mid("P", "R", "M", 20), hy.t_dist("C", "H"), hy.t_circ("chord", "G", "H")],
    [hy.t_line("ray", "Q", "R"), hy.t_tanperp("O", "Q"), hy.t_circ("diam")],
    [hy.t_angle("L", "K", "M"), hy.t_perp("ST", "UV"), hy.t_circ("tanpt")],
]
YOUBI = ["金", "土", "日", "月", "火", "水"]
HW_RULE = ("<div class=rule>やり方：1日1ページ。<b>プリントに直接書く</b>。終わったら<b>こたえを見て自分で丸つけ</b>して、まちがえたら正しい答えを赤で書く。"
           "図形のことばがわからなければ、12/10 のプリントの1ページ目を見よう。</div>")


def hw_pages(right, answer, right_name, kmode=False):
    pages = []
    for d in range(6):
        band = f"<div class=band>{d + 1}日目（{YOUBI[d]}）<span class=ck>丸つけした</span></div>"
        extra = (HW_RULE if d == 0 else "") + band
        hd = (head(f"宿題 図形のことば＋{right_name}<span class=ans-tag>こたえ</span>", f"{d + 1}日目（{YOUBI[d]}）", name=False) if answer
              else head(f"宿題 図形のことば＋{right_name}", f"{d + 1}日目（{YOUBI[d]}）", score=7 if kmode else 6, date=True))
        L = "".join(fcell(i, p) for i, p in enumerate(HW_FIG[d]))
        if kmode:
            R = "".join(jj.cell(3 + j, q, st if answer else None) for j, (q, st) in enumerate(right[d]))
            Rcol = f"<div class=col>{R}</div>"
        else:
            R = "".join(fcell(3 + i, p) for i, p in enumerate(right[d]))
            Rcol = f"<div class=fcol style='grid-template-rows: repeat(3, 1fr)'>{R}</div>"
        pages.append(f"<div class=page>{hd}{extra}<div class=fgrid><div class=fcol style='grid-template-rows: repeat(3, 1fr)'>{L}</div>{Rcol}</div></div>")
    return pages


EXTRA2 = """
.yt3 td { height: 22mm; }
.yt3 td.bl { font-size: 10pt; }
.redo { height: 11mm; border-bottom: .6pt solid #999; }
.use2 { margin-top: 3mm; }
"""


def doc(pages, answer):
    return hy.doc(pages, answer).replace("</style>", EXTRA2 + "</style>", 1)


if __name__ == "__main__":
    print("U・N その3"); p3 = build_hirei(P3_SPEC)
    print("U・N その4"); p4 = build_hirei(P4_SPEC)
    print("N 宿題"); hw_n = [build_hirei(d) for d in HW_N_SPEC]
    seen = k_seen()
    before = set(seen)
    rng = random.Random(1217)
    k3, k4 = jj.gen(rng, K3, seen), jj.gen(rng, K4, seen)
    hw_k = [jj.gen(rng, sh, seen) for sh in K_HW]
    print("K その3・4"); check_k(k3 + k4, before)
    print("K 宿題"); check_k([p for d in hw_k for p in d], before)
    docs = []
    for answer in (False, True):
        suf = "_ans" if answer else ""
        un = [page1(answer), page2(answer),
              fpage(TITLE, "その3", "比例の定着③", TIP_HIREI, p3, 8, answer),
              fpage(TITLE, "その4", "比例の定着④", TIP_HIREI, p4, 16, answer)]
        k = [page1(answer), page2(answer), kpage(TIPS_K[0], k3, 8, answer), kpage(TIPS_K[1], k4, 16, answer)]
        docs += [(doc(un, answer), f"heimen_yougo2_un{suf}.pdf"), (doc(k, answer), f"heimen_yougo2_k{suf}.pdf"),
                 (doc(hw_pages(hw_n, answer, "比例"), answer), f"heimen_yougo2_hw_n{suf}.pdf"),
                 (doc(hw_pages(hw_k, answer, "計算", kmode=True), answer), f"heimen_yougo2_hw_k{suf}.pdf")]
    write_pdfs(docs)
