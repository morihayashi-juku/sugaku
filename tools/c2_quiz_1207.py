"""中2 月曜の復習小テスト 12/7（前の木曜 12/3 実力テスト対策② 一次関数の利用（グラフと図形）の類題）1ページ＋こたえ

  cd tools && python3 c2_quiz_1207.py

- 授業のはじめ10分。上に解き方のポイント（月曜だけ来る子は、先生がポイントを説明してから解く）。
- 6問：(1) 2点を通る直線 (2) 2直線の交点 (3)〜(6) 図の大問（交点・三角形の面積・四角形の面積・面積を2等分する直線）。
- 図はマス目なし。座標や式は問題文に書く。答えは Fraction で確かめる。
- 出力：pdf/c2_quiz_1207.pdf と c2_quiz_1207_ans.pdf
"""
from fractions import Fraction as F

from texlib import doc, tex as T, write_pdfs
from c2_kakuritsu_nyumon import CSS as BASE_CSS, point
from c2_teiki_ichiji_riyou_mon import coord_svg
from c2_jitsu_ichiji1 import line2, meet, area

FILE = "c2_quiz_1207"
ANS = False
RED, BLUE = "#b4232c", "#1f5fbf"
X, Y = T("x"), T("y")

# ---------- 確かめ ----------
ELL, EM = (F(-1), F(10)), (F(1, 2), F(4))
A_, B_, D_ = (10, 0), (0, 10), (0, 4)
C_ = meet(ELL, EM)
M_ = (5, 0)                                    # OA の中点
assert line2((-2, 1), (2, 9)) == (2, 5)
assert meet((3, -4), (-1, 8)) == (3, 5)
assert C_ == (4, 6)
assert area(B_, D_, C_) == 12
assert area((0, 0), A_, B_) - area(B_, D_, C_) == 38 == area((0, 0), D_, C_, A_)
assert line2(C_, M_) == (-6, 30)
assert area(C_, (0, 0), M_) == area(C_, M_, A_) == area((0, 0), A_, C_) / 2


def b(w, v=""):
    if ANS:
        return f"<span class='ul fill' style='width:{w}mm'>{v}</span>"
    return f"<span class=ul style='width:{w}mm'></span>"


def q(no, text, ans, work, grow=1):
    return (f"<div class=sqi style='flex:{grow} 1 0'><div class=qt><span class=no>({no})</span><div>{text}</div></div>"
            f"<div class=work>{work if ANS else ''}</div><div class=ans>答　{ans}</div></div>")


def pt_(x, y):
    return T(f"({x},\\ {y})")


def page():
    right = ("<span class=kotae>こたえ</span>" if ANS else
             "<span class=cl>（　）組（　）番　名前 <span class=u style='width:34mm'></span>　<span class=u style='width:10mm'></span>／6</span>")
    pt = point(f"<b>2点を通る直線</b>：傾き＝{T('\\dfrac{y\\text{の増加量}}{x\\text{の増加量}}')} → 1点を代入して切片。　"
               "<b>交点</b>：2つの式を連立方程式として解く。<br>"
               f"<b>面積</b>：座標軸の上の辺を底辺にする（{Y} 軸上が底辺なら、高さは頂点の {X} 座標）。"
               "四角形は「大きい三角形 − 小さい三角形」か、2つに分ける。<br>"
               "<b>頂点を通って三角形の面積を2等分する直線</b>は、向かい合う辺の<b>中点</b>を通る。")
    fig = coord_svg((-1.2, 11.2), (-1.2, 11.2), 3.3,
                    [(ELL[0], ELL[1], "ℓ", RED, (8.8, 1.2, 0, "start")), (EM[0], EM[1], "m", BLUE, (10.4, -1, -2, "end"))],
                    [("A", A_, 0, 5, "middle"), ("B", B_, 1.6, -.4, "start"), ("C", C_, 0, -2.4, "middle"),
                     ("D", D_, -1.4, 1.6, "end")], o_pos=(-1.2, 4.6, "end"))
    story = (f"右の図のように、直線 {T('\\ell')}：{T('y=-x+10')} と {X} 軸、{Y} 軸との交点をそれぞれA、Bとします。"
             f"直線 {T('m')}：{T('y=\\dfrac12x+4')} と {Y} 軸との交点をD、{T('\\ell')} と {T('m')} の交点をCとします。"
             f"Oは原点で、座標の1目もりを1cmとします。")
    qs1 = [
        q(1, f"2点 {pt_(-2, 1)}、{pt_(2, 9)} を通る直線の式を求めなさい。", b(38, T("y=2x+5")),
          f"傾き {T('\\dfrac{9-1}{2-(-2)}=\\dfrac84=2')}。{T('y=2x+b')} に {pt_(2, 9)} を代入 {T('9=4+b')}　{T('b=5')}"),
        q(2, f"2直線 {T('y=3x-4')} と {T('y=-x+8')} の交点の座標を求めなさい。", b(28, pt_(3, 5)),
          f"{T('3x-4=-x+8')}　{T('4x=12')}　{T('x=3')}　{T('y=3\\times3-4=5')}"),
    ]
    qs2 = [
        q(3, "点Cの座標を求めなさい。", f"C{b(26, pt_(4, 6))}",
          f"{T('-x+10=\\dfrac12x+4')}　2倍して {T('-2x+20=x+8')}　{T('x=4')}　{T('y=6')}"),
        q(4, "△BDCの面積を求めなさい。", f"{b(16, '12')}cm²",
          f"B{pt_(0, 10)}、D{pt_(0, 4)}。BD＝6、高さはCの {X} 座標4。{T('\\dfrac12\\times6\\times4=12')}"),
        q(5, "四角形ODCAの面積を求めなさい。", f"{b(16, '38')}cm²",
          f"△OAB＝{T('\\dfrac12\\times10\\times10=50')}。{T('50-12=38')}"),
        q(6, "点Cを通り、△OACの面積を2等分する直線の式を求めなさい。", b(38, T("y=-6x+30")),
          f"OAの中点 {pt_(5, 0)} を通る。傾き {T('\\dfrac{0-6}{5-4}=-6')}。{T('0=-30+b')}　{T('b=30')}", 1.2),
    ]
    return (f"<div class=page><div class=head><b>中2数学 月曜の復習小テスト</b>"
            f"<span class=sub>12/7　（12/3 一次関数の利用：グラフと図形）</span>{right}</div>{pt}"
            f"<div class=big><span class=box>小テスト</span>次の問いに答えなさい。式と計算も書くこと。（10分）</div>"
            f"<div class=qs style='flex:.75 1 0'>{''.join(qs1)}</div>"
            f"<div class=row><div class=story>{story}</div><div class=rgt>{fig}</div></div>"
            f"<div class=qs>{''.join(qs2)}</div></div>")


CSS = BASE_CSS + """
.work { font-size: 9pt; line-height: 1.6; }
.ans { align-self: flex-end; white-space: nowrap; }
.row { display: flex; gap: 4mm; margin-top: 1.5mm; border-top: .4pt solid #bbb; padding-top: 1.5mm; }
.story { flex: 1; line-height: 1.75; }
.rgt { flex: none; }
"""


if __name__ == "__main__":
    print("確認OK：6問の答え")
    out = []
    for a in (False, True):
        ANS = a
        out.append(page())
    write_pdfs([(doc(CSS, out[0]), f"{FILE}.pdf"), (doc(CSS, out[1]), f"{FILE}_ans.pdf")])
