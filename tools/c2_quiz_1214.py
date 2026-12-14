"""中2 月曜の復習小テスト 12/14（前の木曜 12/10 実力テスト対策③ 計算・基本問題＋連立方程式 の類題）1ページ＋こたえ

  cd tools && python3 c2_quiz_1214.py

- 授業のはじめ10分。上に解き方のポイント（月曜だけ来る子は、先生がポイントを説明してから解く）。
- 6問：(1)(2) 計算　(3)(4) 連立方程式（加減法・分数）　(5) おうぎ形　(6) 平行線と角（くの字）。
- c2_jitsu_kihon1 の ①〜④ から数・図を変えた。答えは SymPy で、角は図から測って確かめる。
- 出力：pdf/c2_quiz_1214.pdf と c2_quiz_1214_ans.pdf
"""
import math

import sympy as sp

from texlib import doc, tex as T, write_pdfs
from c2_kakuritsu_nyumon import CSS as BASE_CSS, point
from c2_teiki_2kimatsu import Fig, u, add, inter

FILE = "c2_quiz_1214"
ANS = False
x, y, a, b_ = sp.symbols("x y a b")
X = T("x")

# ---------- 確かめ ----------
assert -3 ** 2 + sp.Rational(-12, -4) * 1 == -6 and -3 ** 2 + (-12) / (-4) == -6
assert sp.expand(2 * (4 * x - y) - 3 * (x - 2 * y)) == 5 * x + 4 * y
_s = sp.solve([3 * x + 2 * y - 8, 5 * x - 3 * y - 7], [x, y], dict=True)[0]
assert (_s[x], _s[y]) == (2, 1)
_s = sp.solve([x / 3 + y / 4 - 3, x - y - 2], [x, y], dict=True)[0]
assert (_s[x], _s[y]) == (6, 4)
assert sp.expand(12 * (x / 3 + y / 4)) == 4 * x + 3 * y
assert (2 * sp.pi * 8 * sp.Rational(135, 360), sp.pi * 64 * sp.Rational(135, 360)) == (6 * sp.pi, 24 * sp.pi)
ANG1, ANG2 = 32, 41          # くの字の上の角・下の角
assert ANG1 + ANG2 == 73


def b(w, v=""):
    if ANS:
        return f"<span class='ul fill' style='width:{w}mm'>{v}</span>"
    return f"<span class=ul style='width:{w}mm'></span>"


def q(no, text, ans, work, grow=1):
    return (f"<div class=sqi style='flex:{grow} 1 0'><div class=qt><span class=no>({no})</span><div>{text}</div></div>"
            f"<div class=work>{work if ANS else ''}</div><div class=ans>答　{ans}</div></div>")


def kunoji():
    """ℓ∥m の間のくの字（上 32°・下 41°、折れた点の角 x＝73°）"""
    Fg = Fig(58, 38)
    A = (8, 32)
    P = add(A, u(-ANG1), 13 / math.sin(math.radians(ANG1)))
    B = inter(P, 180 + ANG2, (0, 6), 0)
    Fg.line((3, 32), (52, 32)); Fg.line((3, 6), (52, 6)); Fg.line(A, P); Fg.line(P, B)
    Fg.par((45, 32)); Fg.par((45, 6))
    Fg.text((53, 32), "ℓ", 1, 1.4, "start", 4.4, True); Fg.text((53, 6), "m", 1, 1.4, "start", 4.4, True)
    Fg.angle(A, add(A, u(0)), P, f"{ANG1}°", 8, 4.2, ANG1)
    Fg.angle(B, add(B, u(0)), P, f"{ANG2}°", 6, 4.2, ANG2)
    Fg.angle(P, A, B, "x", 4, 3.2, ANG1 + ANG2, True)
    return Fg.svg()


def page():
    right = ("<span class=kotae>こたえ</span>" if ANS else
             "<span class=cl>（　）組（　）番　名前 <span class=u style='width:34mm'></span>　<span class=u style='width:10mm'></span>／6</span>")
    pt = point("<b>計算の順序</b>：累乗 → ×・÷ → ＋・−。"
               f"{T('-3^2=-9')}（2乗するのは3だけ）、{T('(-3)^2=9')}。　かっこの前の数は<b>全部の項</b>にかける（ひく式は符号が全部かわる）。<br>"
               "<b>連立方程式</b>：係数の絶対値をそろえて、たすかひく（加減法）。分数は分母の最小公倍数を両辺にかけて整数にしてから。<br>"
               f"<b>おうぎ形</b>：弧＝{T('2\\pi r\\times\\dfrac{a}{360}')}、面積＝{T('\\pi r^2\\times\\dfrac{a}{360}')}（先に {T('\\dfrac{a}{360}')} を約分）。<br>"
               "<b>くの字</b>：折れた点を通る平行線をひくと錯角が2つできる → 折れた点の角＝上の角＋下の角。")
    qs = [
        q(1, f"{T('-3^2+(-12)\\div(-4)')} を計算しなさい。", b(30, T("-6")),
          f"{T('-9+3=-6')}（{T('-3^2=-9')}、{T('(-12)\\div(-4)=3')}）"),
        q(2, f"{T('2(4x-y)-3(x-2y)')} を計算しなさい。", b(30, T("5x+4y")),
          T("8x-2y-3x+6y=5x+4y")),
        q(3, f"連立方程式 {T('\\begin{cases} 3x+2y=8 \\\\ 5x-3y=7 \\end{cases}')} を解きなさい。",
          f"{X}＝{b(14, T('2'))}、{T('y')}＝{b(14, T('1'))}",
          f"上×3　{T('9x+6y=24')}　下×2　{T('10x-6y=14')}　たして {T('19x=38')}　{T('x=2')}。上に代入 {T('6+2y=8')}　{T('y=1')}", 1.2),
        q(4, f"連立方程式 {T('\\begin{cases} \\dfrac{x}{3}+\\dfrac{y}{4}=3 \\\\ x-y=2 \\end{cases}')} を解きなさい。",
          f"{X}＝{b(14, T('6'))}、{T('y')}＝{b(14, T('4'))}",
          f"上×12　{T('4x+3y=36')}　下×3　{T('3x-3y=6')}　たして {T('7x=42')}　{T('x=6')}。下に代入 {T('6-y=2')}　{T('y=4')}", 1.2),
        q(5, f"半径8cm、中心角135°のおうぎ形の、弧の長さと面積を求めなさい。円周率は {T('\\pi')} とします。",
          f"弧{b(20, T('6\\pi'))}cm　面積{b(20, T('24\\pi'))}cm²",
          f"{T('\\dfrac{135}{360}=\\dfrac38')}。弧 {T('2\\pi\\times8\\times\\dfrac38=6\\pi')}、面積 {T('\\pi\\times64\\times\\dfrac38=24\\pi')}"),
    ]
    q6 = (f"<div class='sqi last'><div class=row6><div class=l6><div class=qt><span class=no>(6)</span>"
          f"<div>右の図で、{T('\\ell\\parallel m')} のとき、{T('\\angle x')} の大きさを求めなさい。</div></div>"
          f"<div class=work>{('折れた点を通り ' + T('\\ell') + ' に平行な線をひく。錯角で上は ' + str(ANG1) + '°、下は ' + str(ANG2) + '°。<br>' + T(f'x={ANG1}+{ANG2}={ANG1 + ANG2}')) if ANS else ''}</div>"
          f"<div class=ans>答　{T('\\angle x')}＝{b(14, str(ANG1 + ANG2))}°</div></div>"
          f"<div class=r6>{kunoji()}</div></div></div>")
    return (f"<div class=page><div class=head><b>中2数学 月曜の復習小テスト</b>"
            f"<span class=sub>12/14　（12/10 計算・基本問題＋連立方程式）</span>{right}</div>{pt}"
            f"<div class=big><span class=box>小テスト</span>次の問いに答えなさい。途中の式も書くこと。（10分）</div>"
            f"<div class=qs>{''.join(qs)}{q6}</div></div>")


CSS = BASE_CSS + """
.work { font-size: 9pt; line-height: 1.6; }
.ans { align-self: flex-end; white-space: nowrap; }
.sqi.last { flex: 1.5 1 0; }
.row6 { flex: 1; display: flex; gap: 4mm; }
.l6 { flex: 1; display: flex; flex-direction: column; }
.r6 { flex: none; align-self: center; }
"""


if __name__ == "__main__":
    print("確認OK：6問の答え")
    out = []
    for flag in (False, True):
        ANS = flag
        out.append(page())
    write_pdfs([(doc(CSS, out[0]), f"{FILE}.pdf"), (doc(CSS, out[1]), f"{FILE}_ans.pdf")])
