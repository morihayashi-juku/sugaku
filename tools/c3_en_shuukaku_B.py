"""中3 円周角の定理（角度を求める）パターン B（4ページ）＋こたえ（問題に赤で書き込んだ形）

  cd tools && python3 c3_en_shuukaku_B.py

- A（c3_en_shuukaku.py）と同じ形・同じ並びで、点の位置（＝数）と図を変えたもの。部品は A から借りる。
  その1＝中心角と円周角・同じ弧／その2＝直径・三角形と組み合わせる／その3＝弧と円周角／その4＝練習（☆あり）
- 図に書いた角度と答えは、図を作るときに座標で確かめる（CF.mark(val=…)）。
- 出力：pdf/c3_en_shuukaku_B.pdf と c3_en_shuukaku_B_ans.pdf
"""
import c3_en_shuukaku as base
from c3_en_shuukaku import ANG, CF, CSS, O, S, T, X_, central, ln, st
from texlib import doc, write_pdfs

FILE = "c3_en_shuukaku_B"
FRAC = {"1/6": r"\dfrac{1}{6}"}


def cells(qs, cols, ans):
    """A の cells と同じ（分数の答えを増やしただけ）"""
    out = ""
    for i, (f, cond, asks, why) in enumerate(qs):
        lines = ""
        for name, val in asks:
            body = T(FRAC[val]) if val in FRAC else f"{val}°"
            label = f"{T(name)}＝" if name else ""
            lines += ln(body, 24, label)
        out += (f"<div class=cell><div class=tx><span class=no>({i + 1})</span><div>{cond}</div></div>"
                f"<div class=fg>{f.svg()}</div><div class=wk>{st(*why)}</div><div class=lns>{lines}</div></div>")
    return f"<div class='grid c{cols}'>{out}</div>"


base.cells = cells          # A の page() からもこの cells を使う


def p1():
    q = []
    f = central(205, 335, 100).mark("O", "A", "B", "130°", val=130).mark("P", "A", "B", "x", r=5, val=65)
    q.append((f, "", [("x", 65)], ["円周角は中心角の半分", "130°÷2"]))
    f = central(210, 278, 50).mark("P", "A", "B", "34°", r=5, val=34).mark("O", "A", "B", "x", val=68)
    q.append((f, "", [("x", 68)], ["中心角は円周角の2倍", "34°×2"]))
    f = central(15, 155, 260).mark("O", "A", "B", "140°", val=140).mark("P", "A", "B", "x", r=5, val=70)
    q.append((f, "", [("x", 70)], ["弧 AB に対する円周角", "140°÷2"]))
    f = CF({"A": 215, "B": 325, "P": 60, "Q": 130}).seg("PA", "PB", "QA", "QB")
    f.mark("P", "A", "B", "55°", r=5, val=55).mark("Q", "A", "B", "x", r=5, val=55)
    q.append((f, "", [("x", 55)], ["同じ弧 AB に対する円周角は等しい"]))
    f = CF({"O": O, "A": 200, "B": 340, "C": 50, "D": 120}).seg("OA", "OB", "CA", "CB", "DA", "DB")
    f.mark("C", "A", "B", "70°", r=5, val=70).mark("O", "A", "B", "x", val=140).mark("D", "A", "B", "y", r=5, val=70)
    q.append((f, "", [("x", 140), ("y", 70)], ["x：中心角は円周角の2倍 → 70°×2", "y：同じ弧 AB に対する円周角"]))
    f = central(205, 335, 270).mark("O", "A", "B", "130°", r=3.5, d=6.2, val=130).mark("P", "A", "B", "x", r=3, d=5.6, val=115)
    q.append((f, "☆ 点 P は短いほうの弧の上", [("x", 115)], ["P が見ているのは長いほうの弧", "その中心角は 360°－130°＝230°", "230°÷2"]))
    return q


def p2():
    q = []
    f = CF({"O": O, "A": 180, "B": 0, "C": 130}).seg("AB", "AC", "BC")
    f.mark("B", "A", "C", "25°", r=7, val=25).mark("A", "B", "C", "x", r=6, val=65)
    q.append((f, f"{S('AB')} は直径", [("x", 65)], [f"直径に対する円周角だから {ANG('ACB')}＝90°", "x＝180°－90°－25°"]))
    f = CF({"O": O, "A": 180, "B": 0, "C": 260, "D": 80}).seg("AB", "AC", "BC", "AD", "DC")
    f.mark("D", "A", "C", "40°", r=6, val=40).mark("A", "C", "B", "x", r=6, val=50)
    q.append((f, f"{S('AB')} は直径", [("x", 50)],
              [f"弧 AC に対する円周角だから {ANG('ABC')}＝{ANG('ADC')}＝40°", f"{ANG('ACB')}＝90°（直径）", "x＝180°－90°－40°"]))
    f = CF({"O": O, "A": 215, "B": 325, "C": 90}).seg("OA", "OB", "AB", "CA", "CB")
    f.mark("A", "O", "B", "35°", r=7, val=35).mark("C", "A", "B", "x", r=5, val=55)
    q.append((f, "O は円の中心", [("x", 55)], [f"OA＝OB だから {ANG('OBA')}＝35°", f"{ANG('AOB')}＝180°－35°×2＝110°", "x＝110°÷2"]))
    f = CF({"A": 150, "B": 225, "C": 305, "D": 80}).seg("AC", "BD", "AB", "CD").inter("E", "A", "C", "B", "D")
    f.mark("D", "B", "C", "40°", r=6, val=40).mark("C", "A", "D", "35°", r=6, val=35).mark("E", "A", "B", "x", r=3.5, d=6.5, val=105)
    q.append((f, f"{S('E')} は {S('AC')} と {S('BD')} の交点", [("x", 105)],
              [f"弧 BC → {ANG('BAC')}＝{ANG('BDC')}＝40°", f"弧 AD → {ANG('ABD')}＝{ANG('ACD')}＝35°", "△ABE で x＝180°－40°－35°"]))
    return q


def p3():
    q = []
    f = CF({"A": 130, "B": 192, "C": 254, "D": 20}).seg("DA", "DB", "DC")
    f.mark("D", "A", "C", "62°", r=12, d=16, val=62).mark("D", "B", "C", "x", r=5, val=31)
    q.append((f, "弧 AB＝弧 BC", [("x", 31)], [f"等しい弧に対する円周角は等しい → {ANG('ADB')}＝x", "x＋x＝62°　x＝62°÷2"]))
    pts = {chr(65 + k): 90 - 36 * k for k in range(10)}
    f = CF(pts).seg("AC", "AG", "GC")
    f.mark("A", "C", "G", "x", r=5, val=72).mark("G", "A", "C", "y", r=7, val=36)
    q.append((f, "円周を10等分した点", [("x", 72), ("y", 36)],
              ["弧1つ分の中心角は 360°÷10＝36° → 円周角は 18°", "x：弧 CG は4つ分 → 18°×4", "y：弧 AC は2つ分 → 18°×2"]))
    f = CF({"A": 140, "B": 212, "C": 260, "D": 30}).seg("DA", "DB", "DC")
    f.mark("D", "B", "C", "24°", r=6, val=24).mark("D", "A", "B", "x", r=11, d=15, val=36)
    q.append((f, "弧 AB：弧 BC＝3：2", [("x", 36)], ["円周角は弧の長さに比例する", T("x:24=3:2") + "　" + T("2x=72")]))
    f = CF({"O": O, "A": 250, "B": 310, "C": 100}).seg("CA", "CB", "OA", "OB")
    f.mark("C", "A", "B", "30°", r=7, val=30)
    q.append((f, f"{ANG('ACB')}＝30° のとき，弧 AB の長さは円周の何分のいくつ？", [("", "1/6")],
              [f"中心角 {ANG('AOB')}＝30°×2＝60°", T(r"\dfrac{60}{360}=\dfrac{1}{6}")]))
    return q


def p4():
    q = []
    f = central(190, 350, 90).mark("O", "A", "B", "160°", val=160).mark("P", "A", "B", "x", r=5, val=80)
    q.append((f, "", [("x", 80)], ["160°÷2"]))
    f = CF({"O": O, "A": 180, "B": 0, "C": 70, "D": 260}).seg("AB", "AC", "BC", "AD", "DC")
    f.mark("A", "B", "C", "35°", r=8, val=35).mark("D", "A", "C", "x", r=5, val=55)
    q.append((f, f"{S('AB')} は直径", [("x", 55)], [f"{ANG('ACB')}＝90° → {ANG('ABC')}＝55°", f"弧 AC → x＝{ANG('ABC')}"]))
    f = CF({"O": O, "A": 215, "B": 325, "C": 90}).seg("OA", "OB", "AB", "CA", "CB")
    f.mark("C", "A", "B", "55°", r=5, val=55).mark("A", "O", "B", "x", r=7, val=35)
    q.append((f, "O は円の中心", [("x", 35)], [f"{ANG('AOB')}＝55°×2＝110°", "OA＝OB → x＝(180°－110°)÷2"]))
    f = CF({"A": 145, "B": 225, "C": 305, "D": 75}).seg("AC", "BD", "AB", "CD").inter("E", "A", "C", "B", "D")
    f.mark("A", "B", "C", "40°", r=6, val=40).mark("C", "A", "D", "35°", r=6, val=35).mark("E", "B", "C", "x", r=3.5, d=6.5, val=75)
    q.append((f, f"{S('E')} は {S('AC')} と {S('BD')} の交点", [("x", 75)],
              [f"弧 BC → {ANG('BDC')}＝40°", f"△ECD で {ANG('DEC')}＝180°－40°－35°＝105°", "x＝180°－105°"]))
    f = central(220, 320, 270).mark("P", "A", "B", "130°", r=3, d=6.2, val=130).mark("O", "A", "B", "x", r=3.5, d=6, val=100)
    q.append((f, "☆ 点 P は短いほうの弧の上", [("x", 100)], ["長いほうの弧の中心角は 130°×2＝260°", "x＝360°－260°"]))
    pts = {chr(65 + k): 90 - 60 * k for k in range(6)}
    f = CF(pts).seg("AB", "BC", "CD", "DE", "EF", "FA", "AC", "AE")
    f.mark("A", "C", "E", "x", r=6, val=60)
    q.append((f, "円周を6等分した点", [("x", 60)], ["弧 CE は円周の ⅓ → 中心角 120°", "x＝120°÷2"]))
    return q


def pages(ans):
    base.p1, base.p2, base.p3, base.p4 = p1, p2, p3, p4
    return base.pages(ans)


if __name__ == "__main__":
    for f in (p1, p2, p3, p4):
        f()
    print("確認OK：図の角度と答え（座標で確認）")
    write_pdfs([(doc(CSS, pages(False)), f"{FILE}.pdf"), (doc(CSS, pages(True)), f"{FILE}_ans.pdf")])
