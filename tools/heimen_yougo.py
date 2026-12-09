"""中1 図形の用語・記号を覚える ＋（U・N）比例の定着／（K）加減と乗除がまざった計算（木 12/10）と宿題（12/11 金〜12/16 水）

  python3 heimen_yougo.py        # tools/ で実行

12/7 の記録：3人とも図形の用語・記号をまだ覚えていない・使い方がわからない。U は比例は計算ミスはあるがだいぶわかってきた。
K は計算の順序はだいぶ覚えた → 次は加減と乗除がまざった式だけ（12/9 先生「乗除だけの計算はいらない」）。
- 1ページ目（3人共通）：用語・記号のまとめ表 → 見て「写す」欄
- 2ページ目（3人共通）：表を見ないで「かくして書く」（図だけ見て、ことばと記号）→ 使う問題（ことばの問題）
- 3・4ページ目：U・N＝比例の定着（式がある問題・式を完成させる問題・分数や負の数も）、K＝加減と乗除がまざった計算（正の数）
- 宿題（1日1ページ・プリントに直接書く・6日分）：左＝図形の用語（ことばの問題3問）、右＝N 比例3問／K 計算4問
- こたえは問題に赤で書きこんだ形。比例のこたえは先生の手順の順。
- 出力：pdf/heimen_yougo_{un,k}.pdf・_ans、pdf/heimen_yougo_hw_{n,k}.pdf・_ans
"""
import random

import junjo_jojo as jj
from heimen_kihon import EXTRA as H_EXTRA, ANS as H_ANS, Fig, bk, fcell, fpage, on_circle, rm, T
from heimen_kihon_b import hirei_known, hirei_make
from mathlib import ANS_RED, CSS, head, write_pdfs

TITLE = "図形の用語・記号を覚える"


# ------------------------------------------------------------ 小さな図
def fg(kind):
    f = Fig(34, 15)
    a, b = (9, 9), (25, 9)
    if kind == "line":
        f.line(a, b, e=6)
        f.pt(a, "A", d=(0, -3)); f.pt(b, "B", d=(0, -3))
    elif kind == "seg":
        f.seg(a, b)
        f.pt(a, "A", d=(0, -3)); f.pt(b, "B", d=(0, -3))
    elif kind == "ray":
        f.ray((6, 9), (20, 9), e=10)
        f.pt((6, 9), "A", d=(0, -3)); f.pt((20, 9), "B", d=(0, -3))
    elif kind == "angle":
        v, p, q = (8, 13), (26, 3), (29, 13)
        f.seg(v, p); f.seg(v, q); f.angle(v, p, q, r=5)
        f.pt(v, "B", d=(-2.2, 0)); f.pt(p, "A", d=(2.4, 0)); f.pt(q, "C", d=(2.4, 0))
    elif kind == "tri":
        A, B, C = (17, 2.5), (7, 13), (28, 13)
        f.poly([A, B, C])
        f.pt(A, "A", d=(2.4, 0)); f.pt(B, "B", d=(-2.4, 0)); f.pt(C, "C", d=(2.4, 0))
    elif kind == "perp":
        f.seg((5, 12), (29, 12)); f.seg((17, 2), (17, 14))
        f.right((17, 12), (25, 12), (17, 4))
        f.text((31.5, 12), "ℓ", italic=True); f.text((19.5, 2.5), "m", italic=True)
    elif kind == "par":
        f.seg((5, 5), (29, 5)); f.seg((5, 12), (29, 12))
        f.text((31.5, 5), "ℓ", italic=True); f.text((31.5, 12), "m", italic=True)
    elif kind == "mid":
        a, b, m = (5, 9), (29, 9), (17, 9)
        f.seg(a, b)
        for p, l in ((a, "A"), (b, "B"), (m, "M")):
            f.pt(p, l, d=(0, -3))
        f.seg((10.5, 7.8), (11.5, 10.2), w=.35); f.seg((22.5, 7.8), (23.5, 10.2), w=.35)
    elif kind in ("arc", "chord", "radius", "tangent"):
        o, r = (15, 8), 6
        f.circle(o, r)
        f.pt(o, "O", d=(-2.2, 1.5))
        if kind == "arc":
            f.arc(o, r, 200, 340, w=1.3)
            f.pt(on_circle(o, r, 200), "A", d=(-2.3, 0)); f.pt(on_circle(o, r, 340), "B", d=(2.4, 0))
        elif kind == "chord":
            a, b = on_circle(o, r, 200), on_circle(o, r, 340)
            f.seg(a, b, w=.7)
            f.pt(a, "A", d=(-2.3, 0)); f.pt(b, "B", d=(2.4, 0))
        elif kind == "radius":
            f.seg(o, on_circle(o, r, 40), w=.7); f.seg(on_circle(o, r, 150), on_circle(o, r, 330), w=.4, dash=True)
            f.pt(on_circle(o, r, 40), "A", d=(2.4, 0))
        else:
            p = (o[0] + r, o[1])
            f.line((p[0], 2), (p[0], 14), e=1); f.seg(o, p); f.right(p, o, (p[0], 2))
            f.pt(p, "P", d=(2.4, 1.5)); f.text((p[0] + 2.5, 2.5), "ℓ", italic=True)
    return f.svg()


# 名前・書き方（記号）
ITEMS = [
    ("line", "直線AB", "両方にのびる"),
    ("seg", "線分AB", "A から B まで"),
    ("ray", "半直線AB", "A から B の方へのびる"),
    ("angle", "角", T(r"\angle " + rm("ABC")) + "（まん中＝頂点）"),
    ("tri", "三角形", T(r"\triangle " + rm("ABC"))),
    ("perp", "垂直", T(r"\ell\perp m")),
    ("par", "平行", T(r"\ell\,/\!/\,m")),
    ("mid", "中点", T(rm("AM") + "=" + rm("MB") + r"=\dfrac{1}{2}" + rm("AB"))),
    ("arc", "弧AB", T(r"\overset{\frown}{" + rm("AB") + "}")),
    ("chord", "弦AB", "円周上の2点を結ぶ線分"),
    ("radius", "半径・直径", "直径＝中心を通る弦（半径の2倍）"),
    ("tangent", "接線・接点", T(r"\mathrm{OP}\perp\ell") + "（接線は半径に垂直）"),
]


def table1(answer):
    rows = "".join(f"<tr><td class=fg>{fg(k)}</td><td class=nm>{n}</td><td class=kg>{w}</td>"
                   f"<td class=cp><span class=hv>{n}　{w}</span></td></tr>" for k, n, w in ITEMS)
    return (f"<table class=yt><tr><th>図</th><th>ことば</th><th>書き方・記号</th><th>見て写そう（ことば・書き方）</th></tr>{rows}</table>")


HIDE_IDX = (3, 0, 5, 8, 2, 7, 10, 4, 11, 6)   # かくして書く（順番を入れかえた）
SHORT = {3: T(r"\angle " + rm("ABC")), 0: "両方にのびる", 2: "Aから Bの方へ", 10: "直径＝半径の2倍", 11: T(r"\mathrm{OP}\perp\ell")}


def table2():
    def tb(idx):
        rows = "".join(f"<tr><td class=fg>{fg(ITEMS[i][0])}</td><td class=bl><span class=hv>{ITEMS[i][1]}</span></td>"
                       f"<td class=bl><span class=hv>{SHORT.get(i, ITEMS[i][2])}</span></td></tr>" for i in idx)
        return f"<table class='yt yt2'><tr><th>図</th><th>ことば</th><th>書き方・記号</th></tr>{rows}</table>"
    return f"<div class=two>{tb(HIDE_IDX[:5])}{tb(HIDE_IDX[5:])}</div>"


# ------------------------------------------------------------ ことばの問題（使う）
def tq(q, ans, w=24):
    return {"q": q, "fig": "", "al": bk(ans, w)}


def t_line(kind, P, Q):
    d = {"seg": (f"点{P}から点{Q}までのまっすぐな線", f"線分{P}{Q}"),
         "ray": (f"点{P}から出て、点{Q}の方へまっすぐのびる線", f"半直線{P}{Q}"),
         "line": (f"2点{P}, {Q}を通って、両方にまっすぐのびる線", f"直線{P}{Q}")}[kind]
    return tq(f"「{d[0]}」を何といいますか。", d[1], 22)


def t_angle(V, P, Q):
    return tq(f"頂点が{V}で、辺{V}{P}と辺{V}{Q}でできる角を、記号∠と3つの文字で表しなさい。", T(r"\angle " + rm(P + V + Q)), 22)


def t_tri(X, Y, Z):
    return tq(f"3点{X}, {Y}, {Z}を頂点とする三角形を、記号で表しなさい。", T(r"\triangle " + rm(X + Y + Z)), 22)


def t_perp(a, b):
    return tq(f"辺{a}と辺{b}が垂直であることを、記号で表しなさい。", T(rm(a) + r"\perp " + rm(b)), 22)


def t_par(a, b):
    return tq(f"辺{a}と辺{b}が平行であることを、記号で表しなさい。", T(rm(a) + r"\,/\!/\," + rm(b)), 22)


def t_mid(P, Q, M, L):
    return {"q": f"線分{P}{Q}の中点を{M}とします。{P}{Q}＝{L}cm のとき、（1）{P}{M}の長さ （2）{P}{M}を{P}{Q}を使って表しなさい。",
            "fig": "", "al": f"（1）{bk(f'{L // 2}cm', 12)}（2）{bk(T(rm(P + M) + r'=\dfrac{1}{2}' + rm(P + Q)), 22)}"}


def t_circ(kind, A="A", B="B", O="O"):
    d = {"chord": (f"円周上の2点{A}, {B}を結んだ線分", f"弦{A}{B}"),
         "arc": (f"円周の一部分で、両はしが{A}, {B}のもの", f"弧{A}{B}（" + T(r"\overset{\frown}{" + rm(A + B) + "}") + "）"),
         "radius": (f"円の中心{O}と、円周上の点{A}を結んだ線分", f"半径{O}{A}"),
         "diam": ("円の中心を通る弦", "直径"),
         "tan": ("円と1点だけで交わる直線", "接線"),
         "tanpt": ("円と接線が交わる点", "接点")}[kind]
    return tq(f"「{d[0]}」を何といいますか。", d[1], 26)


def t_dist(A, H):
    return tq(f"点{A}から直線ℓに垂線をひき、ℓとの交点を{H}とします。点{A}と直線ℓの距離を表す線分は？", f"線分{A}{H}", 16)


def t_tanperp(O, P):
    return tq(f"円{O}の接線ℓと、接点{P}を通る半径{O}{P}の関係を、記号で表しなさい。", T(rm(O + P) + r"\perp\ell"), 18)


USE = [t_line("ray", "A", "B"), t_angle("B", "A", "C"), t_perp("AB", "CD"), t_par("AD", "BC"),
       t_mid("P", "Q", "M", 10), t_circ("chord"), t_circ("tan"), t_tri("D", "E", "F")]


# ------------------------------------------------------------ 比例（U・N）
P3_UN = [hirei_known(3, "x", 5), hirei_known(-4, "y", 20), hirei_make(3, 12, "x", -2), hirei_make(-2, 10, "y", 15),
         hirei_known(5, "y", 8), hirei_known(-6, "x", -3), hirei_make(6, 4, "x", 9), hirei_make(4, -12, "y", 9)]
P4_UN = [hirei_known(7, "y", -21), hirei_make(5, 15, "x", -4), hirei_known(2, "y", 9), hirei_make(-3, -15, "y", 20),
         hirei_known(-3, "x", 4), hirei_make(8, 6, "y", 9), hirei_known(4, "y", -10), hirei_make(-4, 8, "x", 5)]
TIP_HIREI = "式はわかる？ →（わからなければ y＝ax に x・y を代入して a）→ 式 → 聞かれているもの → わかっていること → 代入。計算ミスに注意して、1行ずつ書こう。"


# ------------------------------------------------------------ 計算（K）
def k_seen():
    seen = set()
    for seed in (1126, 1130):
        r = random.Random(seed)
        for T_ in (jj.T1, jj.T2, jj.T3, jj.T4):
            jj.gen(r, T_, seen)
    r = random.Random(1127)
    for _, l, rr in jj.HW_DAYS:
        jj.gen(r, l, seen)
        jj.gen(r, rr, seen)
    shape = ["a/b*c", "a*b/c", "a/b*c*d", "a/b/c", "a+b/c*d", "a*b/c-d", "(a+b)/c*d", "a/(b*c)"]
    jj.gen(random.Random(1203), shape, seen)
    rng = random.Random(1207)
    jj.gen(rng, ["a/b*c", "a*b/c", "a/b*c", "a/b/c", "a/b*c*d", "a*b/c*d", "a/b/c*d", "a/b*c/d"], seen)
    jj.gen(rng, ["a+b/c*d", "a-b*c/d", "a/b*c+d", "a*b/c-d", "(a+b)/c*d", "a/(b*c)", "(a-b)*c/d", "a*(b+c)/d"], seen)
    return seen


K3 = ["a+b*c", "a-b*c", "a*b+c", "a*b-c", "a+b/c", "a-b/c", "a/b+c", "a/b-c"]
K4 = ["a+b*c-d", "a-b/c+d", "a*b+c*d", "a*b-c/d", "a/b+c*d", "a+b/c*d", "a-b*c/d", "(a+b)*c-d"]
TIPS_K = [("その3", "加減と乗除がまざった計算①", "＋−と×÷がまざったら、<b>×÷を先に</b>。×÷の所に下線を引いてから計算しよう。"),
          ("その4", "加減と乗除がまざった計算②", "×÷が2か所あったら、<b>どちらも先に</b>計算してから、＋−を左から。( ) があれば ( ) の中がいちばん先。")]


def kpage(tip, probs, start, answer):
    lab, name, t = tip
    L = "".join(jj.cell(start + j, q, st if answer else None) for j, (q, st) in enumerate(probs[:4]))
    R = "".join(jj.cell(start + 4 + j, q, st if answer else None) for j, (q, st) in enumerate(probs[4:]))
    hd = head(f"{TITLE} {lab}<span class=ans-tag>こたえ</span>", name, name=False) if answer else head(f"{TITLE} {lab}", name, score=8)
    return f"<div class=page>{hd}<div class=tip>{t}</div><div class=grid><div class=col>{L}</div><div class=col>{R}</div></div></div>"


# ------------------------------------------------------------ ページ
EXTRA = H_EXTRA + """
.yt { width: 100%; border-collapse: collapse; margin-top: 2.5mm; font-size: 10pt; }
.yt th { background: #f2f2f2; font-size: 9pt; font-weight: 700; border: .6pt solid #777; padding: 1mm; }
.yt td { border: .6pt solid #777; padding: .6mm 1.5mm; height: 16.5mm; vertical-align: middle; }
.yt td.fg { width: 36mm; text-align: center; color: #111; }
.yt td.nm { width: 24mm; font-weight: 700; font-size: 11pt; }
.yt td.kg { width: 52mm; font-family: 'Noto Serif CJK JP', serif; }
.yt td.cp { font-family: 'Noto Serif CJK JP', serif; }
.two { display: grid; grid-template-columns: 1fr 1fr; column-gap: 4mm; }
.yt2 { font-size: 9pt; }
.yt2 td { height: 15mm; padding: .4mm 1mm; }
.yt2 td.fg { width: 34mm; }
.yt2 td.bl { font-family: 'Noto Serif CJK JP', serif; font-size: 9.5pt; width: 22mm; }
.yt2 td.bl + td.bl { width: auto; }
.use { flex: 1; display: grid; grid-template-columns: 1fr 1fr; grid-template-rows: repeat(4, 1fr); grid-auto-flow: column; column-gap: 8mm; margin-top: 2mm; min-height: 0; }
.use .q { padding: 1.4mm 0; }
.sub { font-weight: 700; margin-top: 2.5mm; font-size: 10.5pt; }
"""
ANS = H_ANS + ".yt .hv { font-weight: 700; }"


def doc(pages, answer):
    css = CSS + EXTRA + (ANS_RED + ANS if answer else "")
    return f"<html><head><meta charset=utf-8><style>{css}</style></head><body>{''.join(pages)}</body></html>"


def page1(answer):
    hd = (head(f"{TITLE} その1<span class=ans-tag>こたえ</span>", "見て写す", name=False) if answer else head(f"{TITLE} その1", "見て写す"))
    tip = "<div class=tip>図を見ながら「ことば」と「書き方・記号」を声に出して読み、右の欄に<b>写そう</b>。写したら、2ページ目は表を見ないで書く。</div>"
    return f"<div class=page>{hd}{tip}{table1(answer)}</div>"


def page2(answer):
    hd = (head(f"{TITLE} その2<span class=ans-tag>こたえ</span>", "かくして書く・使う", name=False) if answer else head(f"{TITLE} その2", "かくして書く・使う", score=8))
    tip = "<div class=tip>1ページ目を<b>見ないで</b>書こう。わからなかった所は、あとで1ページ目を見て赤で直す。</div>"
    cells = "".join(fcell(i, p) for i, p in enumerate(USE))
    return (f"<div class=page>{hd}{tip}<div class=sub>A　図を見て、ことばと書き方・記号を書こう</div>{table2()}"
            f"<div class=sub>B　使ってみよう</div><div class=use>{cells}</div></div>")


def un_pages(answer):
    return [page1(answer), page2(answer),
            fpage(TITLE, "その3", "比例の定着①", TIP_HIREI, P3_UN, 8, answer),
            fpage(TITLE, "その4", "比例の定着②", TIP_HIREI, P4_UN, 16, answer)]


# ------------------------------------------------------------ 宿題
HW_FIG = [
    [t_line("seg", "C", "D"), t_angle("Q", "P", "R"), t_circ("radius", "A", "B", "O")],
    [t_line("ray", "E", "F"), t_tri("P", "Q", "R"), t_circ("arc", "C", "D")],
    [t_perp("PQ", "RS"), t_mid("A", "B", "M", 14), t_circ("chord", "E", "F")],
    [t_par("EF", "GH"), t_dist("P", "H"), t_circ("tanpt")],
    [t_line("line", "M", "N"), t_angle("E", "D", "F"), t_tanperp("O", "T")],
    [t_mid("C", "D", "N", 18), t_perp("AB", "BC"), t_circ("diam")],
]
HW_N = [
    [hirei_known(2, "x", 7), hirei_known(-3, "y", 18), hirei_make(4, 20, "x", -3)],
    [hirei_known(6, "y", -30), hirei_make(-2, 14, "x", 4), hirei_make(3, 21, "y", -14)],
    [hirei_known(5, "y", 7), hirei_make(5, -20, "y", 12), hirei_known(-7, "x", -2)],
    [hirei_make(6, 9, "x", 4), hirei_known(4, "y", 6), hirei_make(-5, 10, "y", -8)],
    [hirei_known(-2, "y", 9), hirei_make(9, 6, "y", 10), hirei_known(8, "x", -3)],
    [hirei_make(-6, -18, "x", 5), hirei_known(3, "y", -4), hirei_make(10, 4, "y", -6)],
]
YOUBI = ["金", "土", "日", "月", "火", "水"]
HW_RULE = ("<div class=rule>やり方：1日1ページ。<b>プリントに直接書く</b>。終わったら<b>こたえを見て自分で丸つけ</b>して、まちがえたら正しい答えを赤で書く。"
           "図形のことばがわからなければ、授業のプリントの1ページ目を見よう。</div>")


def hw_pages(right, answer, right_name, kmode=False):
    pages = []
    for d in range(6):
        band = f"<div class=band>{d + 1}日目（{YOUBI[d]}）<span class=ck>丸つけした</span></div>"
        extra = (HW_RULE if d == 0 else "") + band
        hd = (head(f"宿題 図形のことば＋{right_name}<span class=ans-tag>こたえ</span>", f"{d + 1}日目（{YOUBI[d]}）", name=False) if answer
              else head(f"宿題 図形のことば＋{right_name}", f"{d + 1}日目（{YOUBI[d]}）", score=6 if not kmode else 7, date=True))
        L = "".join(fcell(i, p) for i, p in enumerate(HW_FIG[d]))
        if kmode:
            R = "".join(jj.cell(3 + j, q, st if answer else None) for j, (q, st) in enumerate(right[d]))
            Rcol = f"<div class=col>{R}</div>"
        else:
            R = "".join(fcell(3 + i, p) for i, p in enumerate(right[d]))
            Rcol = f"<div class=fcol style='grid-template-rows: repeat(3, 1fr)'>{R}</div>"
        pages.append(f"<div class=page>{hd}{extra}<div class=fgrid><div class=fcol style='grid-template-rows: repeat(3, 1fr)'>{L}</div>{Rcol}</div></div>")
    return pages


if __name__ == "__main__":
    seen = k_seen()
    rng = random.Random(1210)
    k3, k4 = jj.gen(rng, K3, seen), jj.gen(rng, K4, seen)
    hw_k = [jj.gen(rng, sh, seen) for sh in (["a+b*c", "a*b-c", "a-b/c", "a/b+c"], ["a+b/c", "a*b+c", "a-b*c", "a/b-c"],
                                             ["a+b*c-d", "a*b+c*d", "a-b/c+d", "a/b+c"], ["a*b-c/d", "a+b/c*d", "a-b*c", "a/b+c*d"],
                                             ["a+b*c", "a-b*c/d", "(a+b)*c-d", "a*b-c"], ["a/b-c", "a+b*c-d", "a*b+c*d", "a-b/c+d"])]
    print("K その3:", [q for q, _ in k3])
    print("K その4:", [q for q, _ in k4])
    for day in hw_k:
        print("K 宿題:", [q for q, _ in day])
    docs = []
    for answer in (False, True):
        suf = "_ans" if answer else ""
        k = [page1(answer), page2(answer), kpage(TIPS_K[0], k3, 8, answer), kpage(TIPS_K[1], k4, 16, answer)]
        docs += [(doc(un_pages(answer), answer), f"heimen_yougo_un{suf}.pdf"), (doc(k, answer), f"heimen_yougo_k{suf}.pdf"),
                 (doc(hw_pages(HW_N, answer, "比例"), answer), f"heimen_yougo_hw_n{suf}.pdf"),
                 (doc(hw_pages(hw_k, answer, "計算", kmode=True), answer), f"heimen_yougo_hw_k{suf}.pdf")]
    write_pdfs(docs)
