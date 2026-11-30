"""中2 月曜の復習小テスト 11/30（前の木曜 11/26 実力テスト対策① 連立方程式の利用 の類題）1ページ＋こたえ

  cd tools && python3 c2_quiz_1130.py

- 授業のはじめ10分。上に「解き方の手順」のポイントを入れる（月曜だけ来る子は、先生がポイントを説明してから解く）。
- 5問：代金・個数／入館料／速さ／割合（割引）／過不足。答えは SymPy で確かめる。
- 出力：pdf/c2_quiz_1130.pdf と c2_quiz_1130_ans.pdf
"""
import sympy as sp

from texlib import doc, tex as T, write_pdfs
from c2_kakuritsu_nyumon import CSS as BASE_CSS, point

FILE = "c2_quiz_1130"
ANS = False
x, y = sp.symbols("x y")


def solve(e1, e2):
    s = sp.solve([e1, e2], [x, y], dict=True)[0]
    return int(s[x]), int(s[y])


SOL = [
    solve(sp.Eq(x + y, 9), sp.Eq(60 * x + 90 * y, 660)),
    solve(sp.Eq(x + 2 * y, 1600), sp.Eq(2 * x + y, 2000)),
    solve(sp.Eq(x + y, 2000), sp.Eq(x / 50 + y / 150, 20)),
    solve(sp.Eq(x + y, 2000), sp.Eq(sp.Rational(7, 10) * x + sp.Rational(8, 10) * y, 1520)),
    solve(sp.Eq(y, 4 * x + 5), sp.Eq(y, 5 * x - 3)),
]
assert SOL == [(5, 4), (800, 400), (500, 1500), (800, 1200), (8, 37)], SOL


def b(w, v=""):
    if ANS:
        return f"<span class='ul fill' style='width:{w}mm'>{v}</span>"
    return f"<span class=ul style='width:{w}mm'></span>"


def q(no, text, ans, work, grow=1):
    return (f"<div class=sqi style='flex:{grow} 1 0'><div class=qt><span class=no>({no})</span><div>{text}</div></div>"
            f"<div class=work>{work if ANS else ''}</div><div class=ans>{ans}</div></div>")


def cs(e1, e2):
    return T(f"\\begin{{cases}} {e1} \\\\ {e2} \\end{{cases}}")


def page():
    right = ("<span class=kotae>こたえ</span>" if ANS else
             "<span class=cl>（　）組（　）番　名前 <span class=u style='width:34mm'></span>　<span class=u style='width:10mm'></span>／5</span>")
    pt = point("<b>解き方の手順</b>　① 求めるものを " + T("x") + "、" + T("y") + " にする　"
               "② 等しい関係を2つ見つけて、連立方程式をつくる（先に「ことばの式」を書くとよい）　③ 解く　④ 確かめて、単位をつけて答える<br>"
               "代金＝「個数の式」と「代金の式」　速さ＝「道のりの式」と「時間の式」（時間＝道のり÷速さ）　"
               f"{T('a')}割引＝定価の {T('\\dfrac{10-a}{10}')}")
    qs = [
        q(1, "1個60円のガムと1個90円のチョコレートを合わせて9個買ったら、代金は660円でした。それぞれ何個買いましたか。",
          f"答　ガム{b(14, '5')}個、チョコレート{b(14, '4')}個",
          f"ガム {T('x')} 個、チョコ {T('y')} 個とすると {cs('x+y=9', '60x+90y=660')}　{T('x=5')}、{T('y=4')}"),
        q(2, "ある動物園の入園料は、大人1人と子ども2人で1600円、大人2人と子ども1人で2000円です。大人1人、子ども1人の入園料はそれぞれ何円ですか。",
          f"答　大人{b(16, '800')}円、子ども{b(16, '400')}円",
          f"大人 {T('x')} 円、子ども {T('y')} 円とすると {cs('x+2y=1600', '2x+y=2000')}　{T('x=800')}、{T('y=400')}"),
        q(3, "家から2000m離れた駅まで、はじめは分速50mで歩き、途中から分速150mで走ったら、全部で20分かかりました。歩いた道のりと走った道のりを求めなさい。",
          f"答　歩いた道のり{b(16, '500')}m、走った道のり{b(16, '1500')}m",
          f"歩いた {T('x')} m、走った {T('y')} m とすると {cs('x+y=2000', '\\dfrac{x}{50}+\\dfrac{y}{150}=20')}　"
          f"下の式を150倍 {T('3x+y=3000')}　{T('x=500')}、{T('y=1500')}"),
        q(4, "商品Aと商品Bの定価の合計は2000円です。Aを定価の3割引、Bを定価の2割引で買ったら、代金は1520円でした。AとBの定価をそれぞれ求めなさい。",
          f"答　A{b(16, '800')}円、B{b(16, '1200')}円",
          f"Aの定価 {T('x')} 円、Bの定価 {T('y')} 円とすると {cs('x+y=2000', '\\dfrac{7}{10}x+\\dfrac{8}{10}y=1520')}　"
          f"10倍 {T('7x+8y=15200')}　{T('x=800')}、{T('y=1200')}"),
        q(5, "何人かの子どもにあめを配ります。1人に4個ずつ配ると5個余り、1人に5個ずつ配ると3個たりません。子どもの人数とあめの個数を求めなさい。",
          f"答　子ども{b(14, '8')}人、あめ{b(14, '37')}個",
          f"子ども {T('x')} 人、あめ {T('y')} 個とすると {cs('y=4x+5', 'y=5x-3')}　{T('4x+5=5x-3')}　{T('x=8')}、{T('y=37')}"),
    ]
    return (f"<div class=page><div class=head><b>中2数学 月曜の復習小テスト</b>"
            f"<span class=sub>11/30　（11/26 連立方程式の利用）</span>{right}</div>{pt}"
            f"<div class=big><span class=box>小テスト</span>連立方程式をつくって解きなさい。式と計算も書くこと。（10分）</div>"
            f"<div class=qs>{''.join(qs)}</div></div>")


CSS = BASE_CSS + ".work { font-size: 9pt; line-height: 1.6; }\n.ans { align-self: flex-end; white-space: nowrap; }\n"


if __name__ == "__main__":
    print("確認OK：5問の答え（SymPy）")
    out = []
    for a in (False, True):
        ANS = a
        out.append(page())
    write_pdfs([(doc(CSS, out[0]), f"{FILE}.pdf"), (doc(CSS, out[1]), f"{FILE}_ans.pdf")])
