"""中3前半 月 12/21：入試対策 確率・データ・文章題①（4ページ）＋こたえ（赤で書き込み）

  cd tools && python3 c3_nyushi_sonota1.py

- 12/21 先生の依頼「入試対策プリント」→ 内容は「確率・データ・文章題」（入試の大問2の型）。前半組だけ。
  その1＝確率（2つのさいころ・表を使う）／その2＝確率（玉・カード）／
  その3＝データの活用（四分位数・箱ひげ図・2つの組を比べる）／その4＝方程式の文章題（1次・連立・2次）
- 紙面は c3_nyushi_kansu1 の page（問題文＋右に図、下に問題と計算スペース・答えの線）。
- 答えはすべて数えあげ・SymPy で確かめる（check）。
- 出力：pdf/c3_nyushi_sonota1.pdf と c3_nyushi_sonota1_ans.pdf
"""
import re
from fractions import Fraction as F
from itertools import combinations, permutations, product

import sympy as sp

import c3_nyushi_kansu1 as K
from c3_nyushi_kansu1 import A
from texlib import doc, tex as T, write_pdfs

FILE = "c3_nyushi_sonota1"
DICE = list(product(range(1, 7), repeat=2))


def S(s):
    """途中式1行：日本語は \\text{} に入れて KaTeX で組む（先頭の ! は目印なので取る）"""
    if s.startswith("#"):      # そのまま KaTeX（\\text を自分で書いた行）
        return T(s[1:])
    s = s.lstrip("!")
    s = re.sub(r"(?<!\\) ", r"\\ ", s)
    s = re.sub(r"([^\x00-\x7f]+)", r"\\text{\1}", s)
    return T(s)


def page(no, title, lead, fig, qs, ans):
    return K.page(no, title, lead, fig, [(n, q, [S(t) for t in st], a_, h) for n, q, st, a_, h in qs], ans)


def fr(f):
    f = F(f)
    return T(rf"\dfrac{{{f.numerator}}}{{{f.denominator}}}") if f.denominator != 1 else T(str(f.numerator))


def p_dice(cond):
    return F(sum(1 for a, b in DICE if cond(a, b)), 36)


# ---------------- その1：2つのさいころ ----------------
P1 = [p_dice(lambda a, b: a + b == 8), p_dice(lambda a, b: a * b % 6 == 0),
      p_dice(lambda a, b: (10 * a + b) % 3 == 0), p_dice(lambda a, b: b == 2 * a),
      p_dice(lambda a, b: a != b and max(a, b) % min(a, b) == 0)]
N1 = [int(p * 36) for p in P1]


def dice_table(ans):
    """6×6 の表（こたえでは (2) の ab が6の倍数のところに赤丸）"""
    s = "<table style='border-collapse:collapse;font-size:8.5pt;text-align:center'>"
    s += "<tr><td style='border:.6pt solid #111;width:7mm;height:6mm;background:#eee'>" + T(r"a\backslash b") + "</td>"
    s += "".join(f"<td style='border:.6pt solid #111;width:7mm;background:#eee'>{j}</td>" for j in range(1, 7)) + "</tr>"
    for i in range(1, 7):
        s += f"<tr><td style='border:.6pt solid #111;height:6mm;background:#eee'>{i}</td>"
        for j in range(1, 7):
            mark = "<span class=a>○</span>" if ans and i * j % 6 == 0 else ""
            s += f"<td style='border:.6pt solid #111'>{mark}</td>"
        s += "</tr>"
    return s + "</table><div style='font-size:8.5pt;margin-top:1mm'>（表を使ってよい。こたえの○は (2)）</div>"


def page1(ans):
    lead = ("大小2つのさいころを同時に投げる。大きいさいころの出た目を " + T("a") + "，小さいさいころの出た目を " + T("b") +
            " とする。<br>どの目が出ることも同様に確からしいものとする。<br>"
            "<span style='font-size:9.3pt'>ポイント：全部で " + T("6\\times6=36") + " 通り。表に印をつけて数える。</span>")
    qs = [
        ("(1)", T("a+b=8") + " となる確率を求めなさい。",
         ["(2,6),(3,5),(4,4),(5,3),(6,2)" , rf"{N1[0]}\ 通り\ \rightarrow\ \dfrac{{{N1[0]}}}{{36}}"], fr(P1[0]), 1),
        ("(2)", T("ab") + " が6の倍数となる確率を求めなさい。",
         [rf"表の○を数えると\ {N1[1]}\ 通り", rf"\dfrac{{{N1[1]}}}{{36}}"], fr(P1[1]), 1),
        ("(3)", "十の位が " + T("a") + "，一の位が " + T("b") + " の2けたの整数が，3の倍数となる確率を求めなさい。",
         [r"!3の倍数 → 各位の数の和 a+b が3の倍数", r"a+b=3,\ 6,\ 9,\ 12\ \rightarrow\ 2+5+4+1=12\ 通り",
          r"\dfrac{12}{36}"], fr(P1[2]), 1.2),
        ("(4)", "座標平面上に点P（" + T("a,\\ b") + "）をとる。点Pが関数 " + T("y=2x") + " のグラフ上にある確率を求めなさい。",
         [r"b=2a\ \rightarrow\ (1,2),(2,4),(3,6)", rf"{N1[3]}\ 通り\ \rightarrow\ \dfrac{{{N1[3]}}}{{36}}"], fr(P1[3]), 1.1),
        ("(5)", T("a") + " と " + T("b") + " がちがう数で，大きいほうが小さいほうでわり切れる確率を求めなさい。",
         [r"!小さいほうが1：5通り×2，2と4・2と6・3と6：3通り×2", rf"(5+3)\times2={N1[4]}\ 通り\ \rightarrow\ \dfrac{{{N1[4]}}}{{36}}"],
         fr(P1[4]), 1.2),
    ]
    return page(1, "2つのさいころ", lead, dice_table(ans), qs, ans)


# ---------------- その2：玉・カード ----------------
BALLS = ["R1", "R2", "W1", "W2", "W3"]
C2 = list(combinations(BALLS, 2))
P2 = [F(sum(1 for c in C2 if all(t[0] == "W" for t in c)), len(C2)),
      F(sum(1 for c in C2 if any(t[0] == "R" for t in c)), len(C2)),
      F(sum(1 for s, t in product(BALLS, repeat=2) if s[0] == "R" and t[0] == "R"), 25)]
CARDS = list(permutations([1, 2, 3, 4, 5], 2))
P2 += [F(sum(1 for s, t in CARDS if t % 2 == 0), len(CARDS)),
       F(sum(1 for s, t in CARDS if (10 * s + t) % 3 == 0), len(CARDS))]
N3 = sum(1 for s, t in CARDS if (10 * s + t) % 3 == 0)


def page2(ans):
    lead = ("<b>A</b>　袋の中に，赤玉が2個，白玉が3個入っている。<br>"
            "<b>B</b>　1，2，3，4，5 の数字を1つずつ書いた5枚のカードがある。<br>"
            "<span style='font-size:9.3pt'>ポイント：同じ色の玉も区別して，赤1・赤2・白1・白2・白3 として樹形図や表で数える。</span>")
    qs = [
        ("A(1)", "袋から同時に2個の玉を取り出すとき，2個とも白玉である確率を求めなさい。",
         [r"!全部：\{赤1赤2,赤1白1,…,白2白3\}\ 10\ 通り", r"!2個とも白：白1白2・白1白3・白2白3\ の3通り"], fr(P2[0]), 1.15),
        ("A(2)", "袋から同時に2個の玉を取り出すとき，少なくとも1個は赤玉である確率を求めなさい。",
         [r"(少なくとも1個は赤)=1-(2個とも白)", r"1-\dfrac{3}{10}"], fr(P2[1]), 1),
        ("A(3)", "袋から1個取り出して色を調べ，袋にもどしてから，もう1回取り出す。2回とも赤玉である確率を求めなさい。",
         [r"!全部：5\times5=25\ 通り，2回とも赤：2\times2=4\ 通り"], fr(P2[2]), 1),
        ("B(1)", "5枚のカードから1枚ずつ続けて2枚取り出し，1枚目を十の位，2枚目を一の位として2けたの整数をつくる。この整数が偶数となる確率を求めなさい。",
         [r"!全部：5\times4=20\ 通り", r"!一の位が2か4：2\times4=8\ 通り", r"\dfrac{8}{20}"], fr(P2[3]), 1.25),
        ("B(2)", "B(1) と同じようにして2けたの整数をつくる。この整数が3の倍数となる確率を求めなさい。",
         [r"!2つの数の和が3の倍数：\{1,2\},\{1,5\},\{2,4\},\{4,5\}", rf"4\times2={N3}\ 通り\ \rightarrow\ \dfrac{{{N3}}}{{20}}"],
         fr(P2[4]), 1.2),
    ]
    return page(2, "玉とカード", lead, "", qs, ans)


# ---------------- その3：データの活用 ----------------
DATA_A = [2, 3, 4, 4, 5, 6, 6, 7, 8, 9, 10]      # A組 11人
DATA_B = [1, 3, 5, 5, 6, 7, 7, 8, 8, 9, 10]      # B組 11人（箱ひげ図だけ見せる）


def five(d):
    d = sorted(d)
    n = len(d)
    med = lambda s: F(s[len(s) // 2]) if len(s) % 2 else F(s[len(s) // 2 - 1] + s[len(s) // 2], 2)
    lo, hi = d[: n // 2], d[(n + 1) // 2:]
    return d[0], med(lo), med(d), med(hi), d[-1]


FA, FB = five(DATA_A), five(DATA_B)


def boxplot(ans):
    W, L, U = 96, 14, 8          # 幅mm・左の余白・1点の幅
    def X(v): return L + U * float(v)
    s = f"<svg width='{W}mm' height='40mm' viewBox='0 0 {W} 40' style='font-size:3.3px'>"
    # 目もり
    s += f"<line x1='{X(0)}' y1='33' x2='{X(10)}' y2='33' stroke='#111' stroke-width='.3'/>"
    for v in range(11):
        s += f"<line x1='{X(v)}' y1='33' x2='{X(v)}' y2='34.3' stroke='#111' stroke-width='.3'/>"
        s += f"<text x='{X(v)}' y='37.6' text-anchor='middle'>{v}</text>"
        s += f"<line x1='{X(v)}' y1='3' x2='{X(v)}' y2='33' stroke='#ccc' stroke-width='.15'/>"
    s += f"<text x='{X(10) + 1.5}' y='37.6'>（点）</text>"

    def box(f, y, col, dash=""):
        mn, q1, md, q3, mx = map(float, f)
        st = f"stroke='{col}' stroke-width='.45' {dash}"
        return (f"<line x1='{X(mn)}' y1='{y}' x2='{X(q1)}' y2='{y}' {st}/><line x1='{X(q3)}' y1='{y}' x2='{X(mx)}' y2='{y}' {st}/>"
                f"<rect x='{X(q1)}' y='{y - 4}' width='{X(q3) - X(q1)}' height='8' fill='none' {st}/>"
                f"<line x1='{X(md)}' y1='{y - 4}' x2='{X(md)}' y2='{y + 4}' {st}/>"
                f"<line x1='{X(mn)}' y1='{y - 2}' x2='{X(mn)}' y2='{y + 2}' {st}/><line x1='{X(mx)}' y1='{y - 2}' x2='{X(mx)}' y2='{y + 2}' {st}/>")
    s += "<text x='1' y='11.5'>A組</text><text x='1' y='25.5'>B組</text>"
    if ans:
        s += box(FA, 10.5, "#c8102e")
    s += box(FB, 24.5, "#111")
    return s + "</svg>"


def page3(ans):
    lead = ("下の数は，A組の生徒11人の小テスト（10点満点）の得点を小さい順に並べたものである。<br>"
            "<b>" + "，".join(str(v) for v in DATA_A) + "</b>（点）<br>"
            "右の図の B組 は，B組の生徒11人の得点を箱ひげ図に表したものである。<br>"
            "<span style='font-size:9.3pt'>ポイント：11人なら中央値は6番目。前半5人の中央値が第1四分位数，後半5人の中央値が第3四分位数。</span>")
    mn, q1, md, q3, mx = FA
    qs = [
        ("(1)", "A組の得点の中央値を求めなさい。", [r"!11人 → 6番目の値"], T(f"{md}") + " 点", 0.8),
        ("(2)", "A組の得点の第1四分位数と第3四分位数を求めなさい。",
         [r"!前半 2,3,4,4,5 の真ん中・後半 6,7,8,9,10 の真ん中"], f"第1 {T(str(q1))} 点，第3 {T(str(q3))} 点", 1),
        ("(3)", "A組の得点の範囲と四分位範囲を求めなさい。",
         [rf"範囲＝{mx}-{mn}，四分位範囲＝{q3}-{q1}"], f"範囲 {T(str(mx - mn))} 点，四分位範囲 {T(str(q3 - q1))} 点", 1),
        ("(4)", "A組の得点の箱ひげ図を，右の図にかき入れなさい。",
         [r"!最小値2・第1四分位数4・中央値6・第3四分位数8・最大値10"], "図に記入", 0.8),
        ("(5)", "A組とB組の箱ひげ図からわかることとして，<b>必ず正しいといえるもの</b>を，次のア〜エからすべて選び，記号で答えなさい。<br>"
                "ア　範囲は，A組のほうが大きい。<br>"
                "イ　四分位範囲は，B組のほうが小さい。<br>"
                "ウ　7点以上の生徒の人数は，B組のほうが多い。<br>"
                "エ　B組の得点の平均値は7点である。",
         [r"!ア　A組 8点，B組 9点 → ×", r"!イ　A組 4点，B組 3点 → ○",
          r"!ウ　B組は中央値（6番目）が7点 → 7点以上が6人以上，A組は4人 → ○",
          r"!エ　箱ひげ図から平均値はわからない → ×"], "イ，ウ", 1.9),
    ]
    return page(3, "四分位数と箱ひげ図", lead, boxplot(ans), qs, ans)


# ---------------- その4：方程式の文章題 ----------------
x, y = sp.symbols("x y")
S4 = [
    sp.solve([x + y - 300, -F(1, 10) * x + F(1, 20) * y + 6], [x, y]),
    sp.solve([x + y - 11, x / 3 + y / 5 - 3], [x, y]),
    [v for v in sp.solve((20 - x) * (30 - x) - 504, x) if 0 < v < 20],
    [v for v in sp.solve(x**2 - 2 * x - 35, x) if v > 0],
    sp.solve(5 * x + 12 - (7 * x - 6), x),
]


def page4(ans):
    lead = ("次の問いに答えなさい。式は計算スペースに書くこと。<br>"
            "<span style='font-size:9.3pt'>ポイント：① 何を " + T("x") + "（" + T("y") + "）にするか書く　② 等しい関係を見つけて式にする"
            "　③ 解く　④ 答えが問題に合うか確かめる（2次方程式は解を2つとも確かめる）</span>")
    s0, s1 = S4[0], S4[1]
    bo, go = s0[x] * F(9, 10), s0[y] * F(21, 20)
    qs = [
        ("(1)", "ある中学校の昨年の生徒数は，男女合わせて300人だった。今年は，昨年と比べて男子が10％減り，女子が5％増えたので，"
                "全体では6人減った。今年の男子と女子の生徒数をそれぞれ求めなさい。",
         [r"!昨年の男子を x 人，女子を y 人とする", r"x+y=300,\ \ -\dfrac{1}{10}x+\dfrac{5}{100}y=-6",
          r"!2つ目を20倍：-2x+y=-120 → ひくと 3x=420", rf"x={s0[x]},\ y={s0[y]}",
          rf"!今年：男子\ {s0[x]}\times0.9={bo}，女子\ {s0[y]}\times1.05={go}"],
         f"男子 {T(str(bo))} 人，女子 {T(str(go))} 人", 1.45),
        ("(2)", "A地点から峠をこえてB地点まで行く道のりは11 kmである。A地点から峠までは時速3 km，峠からB地点までは時速5 kmで歩いたところ，"
                "全体で3時間かかった。A地点から峠までと，峠からB地点までの道のりをそれぞれ求めなさい。",
         [r"#\text{A→峠を }x\text{ km，峠→Bを }y\text{ km とする}", r"x+y=11,\ \ \dfrac{x}{3}+\dfrac{y}{5}=3",
          r"!2つ目を15倍：5x+3y=45，1つ目を5倍：5x+5y=55 → 2y=10", rf"y={s1[y]},\ x={s1[x]}"],
         f"A→峠 {T(str(s1[x]))} km，峠→B {T(str(s1[y]))} km", 1.3),
        ("(3)", "縦20 m，横30 mの長方形の土地に，右下の図のように同じ幅の道を縦と横に1本ずつつくり，残りを花だんにする。"
                "花だんの面積が504 m²になるとき，道の幅を求めなさい。" + road_fig(),
         [r"!道の幅を x m とする。道を端によせると，花だんは縦 (20-x) m，横 (30-x) m",
          r"(20-x)(30-x)=504\ \rightarrow\ x^2-50x+96=0", r"(x-2)(x-48)=0\ \rightarrow\ x=2,\ 48",
          r"!0<x<20 なので x=48 は合わない"], T(f"{S4[2][0]}") + " m", 1.5),
        ("(4)", "ある正の数を2乗するところを，まちがえて2倍したため，正しい答えより35小さくなった。もとの正の数を求めなさい。",
         [r"!もとの数を x とする", r"x^2-2x=35\ \rightarrow\ x^2-2x-35=0", r"(x-7)(x+5)=0\ \rightarrow\ x=7,\ -5",
          r"!x は正の数なので x=7"], T(f"{S4[3][0]}"), 1.2),
    ]
    return page(4, "方程式の文章題", lead, "", qs, ans)


def road_fig():
    return ("<svg width='34mm' height='23mm' viewBox='0 0 34 23' style='float:right;margin:1mm 0 0 2mm;font-size:2.6px'>"
            "<rect x='3' y='2' width='27' height='18' fill='none' stroke='#111' stroke-width='.35'/>"
            "<rect x='13' y='2' width='2.4' height='18' fill='#ccc'/><rect x='3' y='11' width='27' height='2.4' fill='#ccc'/>"
            "<text x='16.5' y='22.6' text-anchor='middle'>30 m</text><text x='.4' y='12' >20</text></svg>")


def check():
    assert N1 == [5, 15, 12, 3, 16] and P1[0] == F(5, 36) and P1[2] == F(1, 3)
    assert P2[:3] == [F(3, 10), F(7, 10), F(4, 25)] and P2[3] == F(2, 5) and N3 == 8 and P2[4] == F(2, 5)
    assert FA == (2, 4, 6, 8, 10) and FB == (1, 5, 7, 8, 10)
    assert sum(1 for v in DATA_A if v >= 7) == 4 and sum(1 for v in DATA_B if v >= 7) >= 6
    assert (FA[4] - FA[0], FB[4] - FB[0], FA[3] - FA[1], FB[3] - FB[1]) == (8, 9, 4, 3)
    assert S4[0] == {x: 140, y: 160} and S4[1] == {x: 6, y: 5} and S4[2] == [2] and S4[3] == [7] and len(S4) == 5
    assert sp.expand((20 - x) * (30 - x) - 504) == x**2 - 50 * x + 96
    print("確認OK")


def head(no, title, ans):
    kai = "<span class=kai>【解答】</span>" if ans else ""
    return (f"<div class=head><b>中3数学 入試対策 確率・データ・文章題① その{no}</b><span class=sub>{title}</span>{kai}"
            f"<span class=nm>名前 <span class=u></span></span></div>")


CSS = K.CSS + ".head b { font-size: 13pt; } .head .u { width: 24mm; } .q .ln { min-width: 70mm; }"

if __name__ == "__main__":
    check()
    K.head = head
    pages = lambda ans: page1(ans) + page2(ans) + page3(ans) + page4(ans)
    write_pdfs([(doc(CSS, pages(False)), f"{FILE}.pdf"), (doc(CSS, pages(True)), f"{FILE}_ans.pdf")])
