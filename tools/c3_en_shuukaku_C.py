"""中3 円周角の定理（角度を求める）パターン C（4ページ）＋こたえ（問題に赤で書き込んだ形）

  cd tools && python3 c3_en_shuukaku_C.py

- 12/9 先生の希望「円周角の練習をもう1回」（木 12/10 用）。A・B と同じ形・同じ並びで、点の位置（＝数）と図を変えたもの。
  部品は A（c3_en_shuukaku.py）・B（c3_en_shuukaku_B.py。分数の答えの cells）から借りる。
  その1＝中心角と円周角・同じ弧／その2＝直径・三角形と組み合わせる／その3＝弧と円周角／その4＝練習（☆あり）
- 図に書いた角度と答えは、図を作るときに座標で確かめる（CF.mark(val=…)）。
- 出力：pdf/c3_en_shuukaku_C.pdf と c3_en_shuukaku_C_ans.pdf
"""
import c3_en_shuukaku as base
import c3_en_shuukaku_B as pb
from c3_en_shuukaku import ANG, CF, CSS, O, S, T, central
from texlib import doc, write_pdfs

FILE = "c3_en_shuukaku_C"
pb.FRAC["1/4"] = r"\dfrac{1}{4}"


def p1():
    q = []
    f = central(210, 330, 90).mark("O", "A", "B", "120°", val=120).mark("P", "A", "B", "x", r=5, val=60)
    q.append((f, "", [("x", 60)], ["円周角は中心角の半分", "120°÷2"]))
    f = central(215, 295, 60).mark("P", "A", "B", "40°", r=5, val=40).mark("O", "A", "B", "x", val=80)
    q.append((f, "", [("x", 80)], ["中心角は円周角の2倍", "40°×2"]))
    f = central(40, 140, 270).mark("O", "A", "B", "100°", val=100).mark("P", "A", "B", "x", r=5, val=50)
    q.append((f, "", [("x", 50)], ["弧 AB に対する円周角", "100°÷2"]))
    f = CF({"A": 205, "B": 335, "P": 65, "Q": 120}).seg("PA", "PB", "QA", "QB")
    f.mark("P", "A", "B", "65°", r=5, val=65).mark("Q", "A", "B", "x", r=5, val=65)
    q.append((f, "", [("x", 65)], ["同じ弧 AB に対する円周角は等しい"]))
    f = CF({"O": O, "A": 200, "B": 350, "C": 55, "D": 125}).seg("OA", "OB", "CA", "CB", "DA", "DB")
    f.mark("C", "A", "B", "75°", r=5, val=75).mark("O", "A", "B", "x", val=150).mark("D", "A", "B", "y", r=5, val=75)
    q.append((f, "", [("x", 150), ("y", 75)], ["x：中心角は円周角の2倍 → 75°×2", "y：同じ弧 AB に対する円周角"]))
    f = central(210, 330, 270).mark("O", "A", "B", "120°", r=3.5, d=6.2, val=120).mark("P", "A", "B", "x", r=3, d=5.6, val=120)
    q.append((f, "☆ 点 P は短いほうの弧の上", [("x", 120)], ["P が見ているのは長いほうの弧", "その中心角は 360°－120°＝240°", "240°÷2"]))
    return q


def p2():
    q = []
    f = CF({"O": O, "A": 180, "B": 0, "C": 60}).seg("AB", "AC", "BC")
    f.mark("A", "B", "C", "30°", r=8, val=30).mark("B", "A", "C", "x", r=6, val=60)
    q.append((f, f"{S('AB')} は直径", [("x", 60)], [f"直径に対する円周角だから {ANG('ACB')}＝90°", "x＝180°－90°－30°"]))
    f = CF({"O": O, "A": 180, "B": 0, "C": 250, "D": 100}).seg("AB", "AC", "BC", "AD", "DC")
    f.mark("D", "A", "C", "35°", r=6, val=35).mark("A", "C", "B", "x", r=6, val=55)
    q.append((f, f"{S('AB')} は直径", [("x", 55)],
              [f"弧 AC に対する円周角だから {ANG('ABC')}＝{ANG('ADC')}＝35°", f"{ANG('ACB')}＝90°（直径）", "x＝180°－90°－35°"]))
    f = CF({"O": O, "A": 220, "B": 320, "C": 90}).seg("OA", "OB", "AB", "CA", "CB")
    f.mark("A", "O", "B", "40°", r=7, val=40).mark("C", "A", "B", "x", r=5, val=50)
    q.append((f, "O は円の中心", [("x", 50)], [f"OA＝OB だから {ANG('OBA')}＝40°", f"{ANG('AOB')}＝180°－40°×2＝100°", "x＝100°÷2"]))
    f = CF({"A": 160, "B": 230, "C": 310, "D": 70}).seg("AC", "BD", "AB", "CD").inter("E", "A", "C", "B", "D")
    f.mark("D", "B", "C", "40°", r=6, val=40).mark("C", "A", "D", "45°", r=6, val=45).mark("E", "A", "B", "x", r=3.5, d=6.5, val=95)
    q.append((f, f"{S('E')} は {S('AC')} と {S('BD')} の交点", [("x", 95)],
              [f"弧 BC → {ANG('BAC')}＝{ANG('BDC')}＝40°", f"弧 AD → {ANG('ABD')}＝{ANG('ACD')}＝45°", "△ABE で x＝180°－40°－45°"]))
    return q


def p3():
    q = []
    f = CF({"A": 120, "B": 190, "C": 260, "D": 30}).seg("DA", "DB", "DC")
    f.mark("D", "A", "C", "70°", r=12, d=16, val=70).mark("D", "B", "C", "x", r=5, val=35)
    q.append((f, "弧 AB＝弧 BC", [("x", 35)], [f"等しい弧に対する円周角は等しい → {ANG('ADB')}＝x", "x＋x＝70°　x＝70°÷2"]))
    pts = {chr(65 + k): 90 - 30 * k for k in range(12)}
    f = CF(pts).seg("AC", "AH", "HC")
    f.mark("A", "C", "H", "x", r=5, val=75).mark("H", "A", "C", "y", r=7, val=30)
    q.append((f, "円周を12等分した点", [("x", 75), ("y", 30)],
              ["弧1つ分の中心角は 360°÷12＝30° → 円周角は 15°", "x：弧 CH は5つ分 → 15°×5", "y：弧 AC は2つ分 → 15°×2"]))
    f = CF({"A": 140, "B": 180, "C": 240, "D": 30}).seg("DA", "DB", "DC")
    f.mark("D", "A", "B", "20°", r=12, d=16, val=20).mark("D", "B", "C", "x", r=6, val=30)
    q.append((f, "弧 AB：弧 BC＝2：3", [("x", 30)], ["円周角は弧の長さに比例する", T("20:x=2:3") + "　" + T("2x=60")]))
    f = CF({"O": O, "A": 225, "B": 315, "C": 100}).seg("CA", "CB", "OA", "OB")
    f.mark("C", "A", "B", "45°", r=7, val=45)
    q.append((f, f"{ANG('ACB')}＝45° のとき，弧 AB の長さは円周の何分のいくつ？", [("", "1/4")],
              [f"中心角 {ANG('AOB')}＝45°×2＝90°", T(r"\dfrac{90}{360}=\dfrac{1}{4}")]))
    return q


def p4():
    q = []
    f = central(195, 345, 90).mark("O", "A", "B", "150°", val=150).mark("P", "A", "B", "x", r=5, val=75)
    q.append((f, "", [("x", 75)], ["150°÷2"]))
    f = CF({"O": O, "A": 180, "B": 0, "C": 50, "D": 250}).seg("AB", "AC", "BC", "AD", "DC")
    f.mark("A", "B", "C", "25°", r=8, val=25).mark("D", "A", "C", "x", r=5, val=65)
    q.append((f, f"{S('AB')} は直径", [("x", 65)], [f"{ANG('ACB')}＝90° → {ANG('ABC')}＝65°", f"弧 AC → x＝{ANG('ABC')}"]))
    f = CF({"O": O, "A": 220, "B": 320, "C": 90}).seg("OA", "OB", "AB", "CA", "CB")
    f.mark("C", "A", "B", "50°", r=5, val=50).mark("A", "O", "B", "x", r=7, val=40)
    q.append((f, "O は円の中心", [("x", 40)], [f"{ANG('AOB')}＝50°×2＝100°", "OA＝OB → x＝(180°－100°)÷2"]))
    f = CF({"A": 160, "B": 230, "C": 320, "D": 60}).seg("AC", "BD", "AB", "CD").inter("E", "A", "C", "B", "D")
    f.mark("C", "A", "D", "50°", r=6, val=50).mark("D", "B", "C", "45°", r=6, val=45).mark("E", "B", "C", "x", r=3.5, d=6.5, val=95)
    q.append((f, f"{S('E')} は {S('AC')} と {S('BD')} の交点", [("x", 95)],
              [f"△ECD の外角 → x＝{ANG('ECD')}＋{ANG('EDC')}", "x＝50°＋45°"]))
    f = central(215, 325, 270).mark("P", "A", "B", "125°", r=3, d=6.2, val=125).mark("O", "A", "B", "x", r=3.5, d=6, val=110)
    q.append((f, "☆ 点 P は短いほうの弧の上", [("x", 110)], ["長いほうの弧の中心角は 125°×2＝250°", "x＝360°－250°"]))
    pts = {chr(65 + k): 90 - 72 * k for k in range(5)}
    f = CF(pts).seg("AB", "BC", "CD", "DE", "EA", "AC", "AD")
    f.mark("A", "C", "D", "x", r=7, val=36)
    q.append((f, "円周を5等分した点", [("x", 36)], ["弧1つ分の中心角は 360°÷5＝72°", "弧 CD に対する円周角 → 72°÷2"]))
    return q


def pages(ans):
    base.p1, base.p2, base.p3, base.p4 = p1, p2, p3, p4
    return base.pages(ans)


if __name__ == "__main__":
    for f in (p1, p2, p3, p4):
        f()
    print("確認OK：図の角度と答え（座標で確認）")
    write_pdfs([(doc(CSS, pages(False)), f"{FILE}.pdf"), (doc(CSS, pages(True)), f"{FILE}_ans.pdf")])
