"""中2 三角形と四角形① 二等辺三角形（11/30 月・学校の進度に合わせた授業）4ページ＋こたえ4ページ（赤で書きこみ）

  cd tools && python3 c2_nitouhen1.py

  ① 定義と性質・角度の基本   ② 角度の応用（二等辺三角形が2つ・角の二等分線）
  ③ 性質の証明（穴うめ）   ④ ことがらの逆・二等辺三角形になるための条件（証明を書く）
- 図は実際の角度で描き、図から測りなおして問題の数字と合っているか確かめる（Fig.angle の value）。
- 出力：pdf/c2_nitouhen1.pdf と c2_nitouhen1_ans.pdf
"""
import math

from texlib import doc, tex as T, write_pdfs
from c2_teiki_2kimatsu import Fig, u, add, inter
from c2_kakuritsu_nyumon import CSS as BASE_CSS, point, example

FILE = "c2_nitouhen1"
ANS = False


def b(w, v=""):
    if ANS:
        return f"<span class='ul fill' style='width:{w}mm'>{v}</span>"
    return f"<span class=ul style='width:{w}mm'></span>"


def head(n, title):
    right = ("<span class=kotae>こたえ</span>" if ANS else
             "<span class=cl>（　）組（　）番　名前 <span class=u style='width:34mm'></span></span>")
    return f"<div class=head><b>中2数学 三角形と四角形① 二等辺三角形</b><span class=sub>{'①②③④'[n - 1]} {title}</span>{right}</div>"


def big(label, text):
    return f"<div class=big><span class=box>{label}</span>{text}</div>"


def red(html):
    return f"<div class=work>{html if ANS else ''}</div>"


# ---------- 図 ----------
def ticks(Fg, P, Q, n=1):
    """等しい辺の印（辺のまん中に短い線を n 本）"""
    m = ((P[0] + Q[0]) / 2, (P[1] + Q[1]) / 2)
    d = math.degrees(math.atan2(Q[1] - P[1], Q[0] - P[0]))
    for k in range(n):
        c = add(m, u(d), (k - (n - 1) / 2) * 1.3)
        Fg.line(add(c, u(d + 90), 1.6), add(c, u(d - 90), 1.6), .45)


def iso(t, W=58, H=40, y0=5, hmax=30):
    """頂角 t の二等辺三角形 A（上）・B（左下）・C（右下）"""
    h = hmax
    bw = h * math.tan(math.radians(t / 2))
    if bw > W / 2 - 6:
        bw = W / 2 - 6
        h = bw / math.tan(math.radians(t / 2))
    cx = W / 2
    return (cx, y0 + h), (cx - bw, y0), (cx + bw, y0)


def labels(Fg, pts):
    for nm, p, dx, dy, an in pts:
        Fg.text(p, nm, dx, dy, an, 4)


def fig_basic(t, mark):
    Fg = Fig(58, 40)
    A, B, C = iso(t)
    Fg.poly([A, B, C])
    ticks(Fg, A, B); ticks(Fg, A, C)
    labels(Fg, [("A", A, 0, -1.6, "middle"), ("B", B, -1.4, 3.4, "end"), ("C", C, 1.4, 3.4, "start")])
    mark(Fg, A, B, C)
    return Fg.svg()


# ---------- ページ ----------
def page1():
    pt = point("<b>定義</b>：2つの辺が等しい三角形を<b>二等辺三角形</b>という。<br>"
               "<b>性質（定理）</b>　① 二等辺三角形の<b>底角は等しい</b>。　② 二等辺三角形の<b>頂角の二等分線は、底辺を垂直に2等分する</b>。<br>"
               "等しい辺の印（｜）がついているところを見て、どこが頂角・底角かをまず確かめる。")

    def ex_mark(Fg, A, B, C):
        Fg.angle(A, B, C, "50°", 5, 4, 50)
        Fg.angle(B, C, A, "x", 5, 3.4, 65, True)
    ex = example(f"右の図で、AB＝AC です。{T('\\angle x')} の大きさを求めなさい。",
                 f"AB＝AC だから、△ABCは二等辺三角形で、底角 ∠B＝∠C。<br>"
                 f"{T('\\angle x=(180^\\circ-50^\\circ)\\div2=65^\\circ')}",
                 fig_basic(50, ex_mark))

    def m2(Fg, A, B, C):
        Fg.angle(A, B, C, "40°", 5, 4, 40)
        Fg.angle(B, C, A, "x", 5, 3.4, 70, True)

    def m3(Fg, A, B, C):
        Fg.angle(B, C, A, "65°", 5, 4.2, 65)
        Fg.angle(A, B, C, "x", 5, 3.4, 50, True)

    def fig4():
        Fg = Fig(64, 40)
        A, B, C = iso(40, W=50)
        D = (C[0] + 13, C[1])
        Fg.poly([A, B, C]); Fg.line(C, D)
        ticks(Fg, A, B); ticks(Fg, A, C)
        labels(Fg, [("A", A, 0, -1.6, "middle"), ("B", B, -1.4, 3.4, "end"), ("C", C, 0, 4.4, "middle"), ("D", D, 1.2, 3.4, "start")])
        Fg.angle(C, D, A, "110°", 4.5, 4.6, 110)
        Fg.angle(A, B, C, "x", 5, 3.4, 40, True)
        return Fg.svg()

    cells = [
        ("AB＝AC", fig_basic(40, m2), "70", f"{T('(180-40)\\div2=70')}"),
        ("AB＝AC", fig_basic(50, m3), "50", f"底角は2つとも65°。{T('180-65\\times2=50')}"),
        ("AB＝AC、点Dは辺BCをのばした線上", fig4(), "40", f"{T('\\angle ACB=180-110=70')}°。底角は等しいから {T('\\angle B=70')}°。{T('x=180-70\\times2=40')}"),
    ]
    grid = "".join(
        f"<div class=cell><div class=ct><span class=no>({i})</span>{cap}</div><div class=cfig>{svg}</div>"
        f"{red(work)}<div class=ans>答　{T('\\angle x')}＝{b(14, val)}°</div></div>"
        for i, (cap, svg, val, work) in enumerate(cells, 2))
    q1 = (f"<div class=sqi style='flex:none'><div class=qt><span class=no>(1)</span><div>"
          f"二等辺三角形で、長さの等しい2つの辺の間の角を {b(22, '頂角')}、頂角に対する辺を {b(22, '底辺')}、"
          f"底辺の両端の角を {b(22, '底角')} という。</div></div></div>")
    return (f"<div class=page>{head(1, '定義と性質・角度')}{pt}{ex}"
            f"{big('練習', '次の問いに答えなさい。(2)〜(4)は ' + T('\\angle x') + ' の大きさを求めなさい。')}"
            f"<div class=qs>{q1}<div class=fg3>{grid}</div></div></div>")


def page2():
    pt = point("二等辺三角形が<b>2つ以上</b>あるときは、等しい辺の印を見て、<b>それぞれの三角形で底角が等しい</b>ことを使う。<br>"
               "わかった角は、どんどん図に書きこんでいく。三角形の内角の和180°、外角＝となり合わない2つの内角の和 も使う。")

    def ex_fig():
        Fg = Fig(58, 42)
        A, B, C = iso(40, W=58, hmax=31)
        D = inter(B, 40, A, math.degrees(math.atan2(C[1] - A[1], C[0] - A[0])))
        Fg.poly([A, B, C]); Fg.line(B, D)
        ticks(Fg, A, B, 2); ticks(Fg, A, C, 2); ticks(Fg, B, D); ticks(Fg, B, C)
        labels(Fg, [("A", A, 0, -1.6, "middle"), ("B", B, -1.4, 3.4, "end"), ("C", C, 1.4, 3.4, "start"), ("D", D, 1.6, 0, "start")])
        Fg.angle(A, B, C, "40°", 6, 4, 40)
        Fg.angle(B, A, D, "x", 7, 3.2, 30, True)
        return Fg.svg()

    ex = example(f"右の図で、AB＝AC、BD＝BC、∠A＝40°です。{T('\\angle x')}（∠ABD）の大きさを求めなさい。",
                 f"△ABCで、底角 {T('\\angle ABC=\\angle C=(180-40)\\div2=70^\\circ')}。<br>"
                 f"△BCDは BD＝BC の二等辺三角形だから、{T('\\angle BDC=\\angle C=70^\\circ')}、{T('\\angle DBC=180-70\\times2=40^\\circ')}。<br>"
                 f"{T('\\angle x=70-40=30^\\circ')}",
                 ex_fig())

    def f1():
        Fg = Fig(58, 42)
        A, B, C = iso(40, W=58, hmax=31)
        D = inter(B, 35, A, math.degrees(math.atan2(C[1] - A[1], C[0] - A[0])))
        Fg.poly([A, B, C]); Fg.line(B, D)
        ticks(Fg, A, B); ticks(Fg, A, C)
        labels(Fg, [("A", A, 0, -1.6, "middle"), ("B", B, -1.4, 3.4, "end"), ("C", C, 1.4, 3.4, "start"), ("D", D, 1.6, 0, "start")])
        Fg.angle(A, B, C, "40°", 6, 4, 40)
        Fg.angle(D, B, C, "x", 4, 3.2, 75, True)
        return Fg.svg()

    def f2():
        Fg = Fig(58, 42)
        A, B, C = iso(36, W=58, hmax=31)
        D = inter(B, 36, A, math.degrees(math.atan2(C[1] - A[1], C[0] - A[0])))
        Fg.poly([A, B, C]); Fg.line(B, D)
        ticks(Fg, A, D); ticks(Fg, B, D); ticks(Fg, B, C)
        labels(Fg, [("A", A, 0, -1.6, "middle"), ("B", B, -1.4, 3.4, "end"), ("C", C, 1.4, 3.4, "start"), ("D", D, 1.6, 0, "start")])
        Fg.angle(A, B, C, "x", 6, 3.2, 36, True)
        return Fg.svg()

    def f3():
        Fg = Fig(64, 42)
        A, B, C = iso(40, W=30, hmax=24)
        ca = math.dist(C, A)
        D = (C[0] + ca, C[1])
        Fg.poly([A, B, C]); Fg.line(C, D); Fg.line(A, D)
        ticks(Fg, A, B); ticks(Fg, A, C); ticks(Fg, C, D)
        labels(Fg, [("A", A, 0, -1.6, "middle"), ("B", B, -1.4, 3.4, "end"), ("C", C, 0, 4.4, "middle"), ("D", D, 1.2, 3.4, "start")])
        Fg.angle(A, B, C, "40°", 4, 2.6, 40)
        Fg.angle(A, B, D, "x", 7, 9, 75, True)
        return Fg.svg()

    cells = [
        ("AB＝AC、BDは∠Bの二等分線、∠A＝40°。" + T("\\angle x") + "（∠BDC）は？", f1(), "75",
         f"{T('\\angle ABC=70')}°、{T('\\angle DBC=70\\div2=35')}°、{T('\\angle C=70')}°。{T('x=180-(35+70)=75')}"),
        ("AB＝AC、AD＝BD＝BC。" + T("\\angle x") + "（∠A）は？", f2(), "36",
         f"{T('\\angle ABD=x')}、{T('\\angle BDC=2x')}（外角）、{T('\\angle C=2x')}（BD＝BC）、{T('\\angle ABC=2x')}（AB＝AC）。"
         f"{T('x+2x+2x=180')}　{T('x=36')}"),
        ("AB＝AC＝CD、∠A（∠BAC）＝40°。" + T("\\angle x") + "（∠BAD）は？", f3(), "75",
         f"{T('\\angle ACB=70')}°、{T('\\angle ACD=110')}°。CA＝CD より {T('\\angle CAD=(180-110)\\div2=35')}°。{T('x=40+35=75')}"),
    ]
    grid = "".join(
        f"<div class=cell><div class=ct><span class=no>({i})</span><div>{cap}</div></div><div class=cfig>{svg}</div>"
        f"{red(work)}<div class=ans>答　{T('\\angle x')}＝{b(14, val)}°</div></div>"
        for i, (cap, svg, val, work) in enumerate(cells, 1))
    return (f"<div class=page>{head(2, '角度の応用')}{pt}{ex}"
            f"{big('練習', '次の図で、' + T('\\angle x') + ' の大きさを求めなさい。')}"
            f"<div class=qs><div class='fg3 tall'>{grid}</div></div></div>")


def proof_fig(right=False):
    Fg = Fig(48, 42)
    A, B, C = iso(44, W=48, hmax=31)
    D = ((B[0] + C[0]) / 2, B[1])
    Fg.poly([A, B, C]); Fg.line(A, D)
    ticks(Fg, A, B); ticks(Fg, A, C)
    Fg.angle(A, B, D, "", 7, 0); Fg.angle(A, D, C, "", 8, 0)
    labels(Fg, [("A", A, 0, -1.6, "middle"), ("B", B, -1.4, 3.4, "end"), ("C", C, 1.4, 3.4, "start"), ("D", D, 0, 4.6, "middle")])
    return Fg.svg()


def page3():
    pt = point("二等辺三角形の性質は、<b>頂角の二等分線をひいて、2つの三角形の合同</b>を使うと証明できる。<br>"
               "合同が言えたら「<b>合同な図形の対応する角（辺）は等しい</b>」を使って、角や辺が等しいことを示す。")
    p1 = ("（証明）△ABDと△ACDにおいて<br>"
          f"仮定から　AB＝{b(14, 'AC')}　…①<br>"
          f"ADは∠Aの二等分線だから　∠BAD＝∠{b(14, 'CAD')}　…②<br>"
          f"{b(14, 'AD')} は共通　…③<br>"
          f"①、②、③より、{b(58, '2組の辺とその間の角')} がそれぞれ等しいから<br>"
          f"△ABD≡△ACD<br>"
          f"合同な図形の対応する {b(12, '角')} は等しいから　∠B＝∠C")
    p2 = (f"(1)より △ABD≡△ACD だから　BD＝{b(14, 'CD')}　…④<br>"
          f"また　∠ADB＝∠{b(14, 'ADC')}　…⑤<br>"
          f"∠ADB＋∠ADC＝{b(14, '180')}° だから、⑤より　∠ADB＝{b(14, '90')}°<br>"
          f"よって、ADは底辺BCを {b(30, '垂直に2等分')} する。")
    return (f"<div class=page>{head(3, '性質の証明（穴うめ）')}{pt}"
            f"{big('1', 'AB＝ACの二等辺三角形ABCで、∠Aの二等分線と辺BCとの交点をDとします。')}"
            f"<div class=row><div class=lft>"
            f"<div class=pt>(1)　∠B＝∠C（底角が等しい）ことを、次のように証明した。空らんに当てはまることばや記号を書きなさい。</div>"
            f"<div class=proof>{p1}</div>"
            f"<div class=pt style='margin-top:3mm'>(2)　続けて、ADが底辺BCを垂直に2等分することを示す。空らんをうめなさい。</div>"
            f"<div class=proof>{p2}</div></div>"
            f"<div class=rgt>{proof_fig()}</div></div></div>")


def page4():
    pt = point("「○○ならば△△」の仮定と結論を入れかえたものを、もとのことがらの<b>逆</b>という。"
               "<b>あることがらが正しくても、逆が正しいとはかぎらない</b>（正しくない例を<b>反例</b>という）。<br>"
               "<b>二等辺三角形になるための条件</b>：2つの角が等しい三角形は、その2つの角を底角とする二等辺三角形である。")
    rows = [
        ("△ABCで、AB＝AC ならば ∠B＝∠C である。", "△ABCで、∠B＝∠C ならば AB＝AC である。", "正しい", ""),
        ("2つの三角形が合同ならば、面積は等しい。", "2つの三角形の面積が等しいならば、合同である。", "正しくない",
         "反例：底辺4cm・高さ6cmの三角形と、底辺6cm・高さ4cmの三角形（面積は同じ12cm²だが合同ではない）"),
        (f"{T('a=3')}、{T('b=5')} ならば {T('a+b=8')} である。", f"{T('a+b=8')} ならば {T('a=3')}、{T('b=5')} である。", "正しくない",
         f"反例：{T('a=1')}、{T('b=7')}"),
    ]
    qa = "".join(
        f"<div class=sqi style='flex:1 1 0'><div class=qt><span class=no>({i})</span><div>{s}</div></div>"
        f"<div class=gyaku>逆{b(110, g)}</div><div class=gyaku>正しいか{b(26, ok)}"
        f"<span class=hanrei>{('（' + h + '）') if (ANS and h) else ''}</span></div></div>"
        for i, (s, g, ok, h) in enumerate(rows, 1))

    def fig():
        Fg = Fig(52, 42)
        A, B, C = iso(40, W=52, hmax=31)
        P = inter(B, 35, C, 145)
        Fg.poly([A, B, C]); Fg.line(B, P); Fg.line(C, P)
        ticks(Fg, A, B); ticks(Fg, A, C)
        Fg.angle(B, C, P, "", 7, 0); Fg.angle(B, P, A, "", 8, 0)
        Fg.angle(C, B, P, "", 7, 0); Fg.angle(C, P, A, "", 8, 0)
        labels(Fg, [("A", A, 0, -1.6, "middle"), ("B", B, -1.4, 3.4, "end"), ("C", C, 1.4, 3.4, "start"), ("P", P, 0, -2, "middle")])
        return Fg.svg()

    ans = ("（証明）△ABCは AB＝AC の二等辺三角形だから、底角は等しく　∠ABC＝∠ACB　…①<br>"
           "BP、CPはそれぞれ∠B、∠Cの二等分線だから<br>"
           "∠PBC＝½∠ABC、∠PCB＝½∠ACB　…②<br>"
           "①、②より　∠PBC＝∠PCB<br>"
           "2つの角が等しいから、△PBCは二等辺三角形である。")
    return (f"<div class=page>{head(4, '逆・二等辺三角形になるための条件')}{pt}"
            f"{big('1', '次のことがらの逆を書きなさい。また、逆が正しいかどうかを答え、正しくないときは反例を書きなさい。')}"
            f"<div class=qs style='flex:1.1 1 0'>{qa}</div>"
            f"{big('2', 'AB＝ACの二等辺三角形ABCで、∠B、∠Cの二等分線の交点をPとします。')}"
            f"<div class=row style='flex:1.2 1 0'><div class=lft><div class=pt>このとき、△PBCが二等辺三角形であることを証明しなさい。</div>"
            f"<div class=frm>{ans if ANS else ''}</div></div><div class=rgt>{fig()}</div></div></div>")


CSS = BASE_CSS + """
.fg3 { flex: 1; display: grid; grid-template-columns: repeat(3, 1fr); gap: 0 4mm; margin-top: 1mm; }
.cell { display: flex; flex-direction: column; border-top: .4pt solid #bbb; padding-top: 1.2mm; }
.ct { display: flex; font-size: 9.5pt; line-height: 1.5; min-height: 10mm; }
.ct .no { flex: none; width: 7mm; font-size: 9pt; }
.cfig { display: flex; justify-content: center; margin: 1mm 0; }
.cell .work { flex: 1; margin-left: 0; font-size: 8.8pt; line-height: 1.5; }
.cell .ans { align-self: flex-end; white-space: nowrap; }
.ex { align-items: center; }
.row { flex: 1; min-height: 0; display: flex; gap: 4mm; margin-top: 1.5mm; }
.lft { flex: 1; min-width: 0; display: flex; flex-direction: column; }
.rgt { flex: none; }
.pt { line-height: 1.7; }
.proof { margin-top: 1.5mm; line-height: 2.3; border: .8pt solid #444; border-radius: 2mm; padding: 1.5mm 3mm; }
.frm { flex: 1; margin-top: 1.5mm; border: .9pt solid #444; border-radius: 2.5mm; padding: 2mm 3mm; line-height: 2.1; color: #c0141e; }
.gyaku { margin: 1.5mm 0 0 7.5mm; white-space: nowrap; }
.hanrei { color: #c0141e; font-size: 9pt; margin-left: 2mm; white-space: normal; }
"""


def build(ans):
    global ANS
    ANS = ans
    return page1() + page2() + page3() + page4()


if __name__ == "__main__":
    build(False)
    print("確認OK：図の角度と問題の数字")
    write_pdfs([
        (doc(CSS, build(False)), f"{FILE}.pdf"),
        (doc(CSS, build(True)), f"{FILE}_ans.pdf"),
    ])
