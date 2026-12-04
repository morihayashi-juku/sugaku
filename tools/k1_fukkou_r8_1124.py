"""福高過去問：令和8年度 2学期期末考査【前段】11/24（数学Ⅰ 図形と計量）。A3 2ページ。
学校の問題の写真から打ち直したもの（生徒の名前・書きこみは入れない）。こたえ（_ans）は赤で書きこみ。
  cd tools && python3 k1_fukkou_r8_1124.py
後段が来たら同じ形で k1_fukkou_r8_{月日}.py を作り、ステップ k1-fukkou-teiki に足す。"""
import math, re
from playwright.sync_api import sync_playwright
from sympy import sqrt, Rational as R, sin, cos, tan, pi, simplify
from texlib import tex
from k1_keiryou_teiki_34 import CSS, doc, OUT

ANS = False
d = lambda x: x*pi/180
# 検算
assert simplify(1-R(1,5)**2-(2*sqrt(6)/5)**2) == 0
assert simplify(36+100-120*cos(d(60))) == 76 and R(25+9-49, 30) == R(-1, 2)
assert simplify(6/sin(d(30))*sin(d(45))-6*sqrt(2)) == 0
assert simplify(R(1,2)*3*sqrt(2)*5*sin(d(135))) == R(15,2) and 4*9*sin(d(30)) == 18
assert round(500*math.sin(math.radians(11))) == 95 and round(500*math.cos(math.radians(11))) == 491
assert min(range(16,26), key=lambda t: abs(math.tan(math.radians(t))-7/20)) == 19

EXTRA = r"""
.col{position:relative}
table.t{border-collapse:collapse;margin:1mm auto 2mm;font-size:11.5pt}table.t td,table.t th{border:.9pt solid #000;text-align:center;padding:.3mm 3.5mm;font-weight:400}
table.v td{border-top:0;border-bottom:0;line-height:1.35}table.v tr:first-child td{border:.9pt solid #000}table.v tr:last-child td{border-bottom:.9pt solid #000}
table.w{width:100%;table-layout:fixed}table.w td{height:10.5mm;padding:0}
table.ans td{height:12.5mm}
.fl{display:flex;justify-content:space-around;align-items:flex-end}
.free{flex:1 1 0;min-height:0;position:relative;margin-left:2mm}
.work{padding:2mm 3mm;font-size:13.5pt;line-height:1.7}
.circ{position:absolute;right:0;top:0}
p{margin:1mm 0 1mm 8mm}
"""
def red(x): return f'<span class="red">{x}</span>' if ANS else ''
def big(n, txt, pt):
    return f'<div class="big"><span class="no">{n}</span><span>{txt}</span><span class="pt">≪{pt}≫</span></div>'
def T(x, y, s, sz=15): return f'<text x="{x}" y="{y}" font-size="{sz}" text-anchor="middle" font-family="Noto Sans CJK JP">{s}</text>'
def L(*p, w=1.1): return f'<polyline points="{" ".join(f"{x},{y}" for x,y in p)}" fill="none" stroke="#000" stroke-width="{w}"/>'
def svg(w, h, body, cls=""): return f'<svg class="{cls}" width="{w}" height="{h}">{body}</svg>'
def root(x, y, n): return T(x, y, "√"+f'<tspan text-decoration="overline">{n}</tspan>')
def fig1():
    return svg(180, 175, L((25,150),(145,15),(145,150),(25,150)) + L((133,150),(133,138),(145,138)) + '<path d="M45,150 A20,20 0 0 0 38,135" fill="none" stroke="#000"/>'
               + T(14,164,"A") + T(152,12,"B") + T(156,164,"C") + root(60,78,13) + T(157,88,"3") + T(88,168,"2"))
def fig2():
    return svg(240, 150, L((25,25),(210,25),(210,115),(25,25)) + L((198,25),(198,37),(210,37)) + '<path d="M47,25 A22,22 0 0 1 45,35" fill="none" stroke="#000"/>'
               + T(13,30,"A") + T(224,30,"C") + T(220,130,"B") + root(118,18,15) + T(222,75,"1") + T(108,87,"4"))
def fig3():
    return svg(270, 88, L((25,65),(225,65),(225,8),(25,65)) + L((214,65),(214,54),(225,54)) + '<path d="M55,65 A30,30 0 0 0 53,57" fill="none" stroke="#000"/>'
               + T(13,72,"A") + T(237,12,"B") + T(237,72,"C") + T(238,43,"7") + T(125,83,"20"))
def fig4():
    return svg(330, 95, L((35,72),(290,72),(290,22),(35,72)) + L((279,72),(279,61),(290,61)) + '<path d="M35,72 Q160,-20 290,22" fill="none" stroke="#000"/>'
               + '<rect x="130" y="12" width="56" height="17" fill="#fff"/>' + T(158,26,"500m") + T(23,80,"A") + T(302,24,"B") + T(302,80,"C") + T(90,86,"11°",13)
               + '<path d="M75,72 A40,40 0 0 0 74,64" fill="none" stroke="#000"/>')
def circle(angs=()):
    cx, cy, r = 105, 115, 80
    b = (f'<path d="M{cx-r},{cy} A{r},{r} 0 0 1 {cx+r},{cy}" fill="none" stroke="#000"/>' + L((8,cy),(205,cy)) + L((cx,145),(cx,12))
         + L((200,cy-4),(205,cy),(200,cy+4)) + L((cx-4,17),(cx,12),(cx+4,17))
         + T(cx-10,cy+17,"O") + T(cx-r-9,cy-5,"−1",13) + T(cx+r+6,cy-5,"1",13) + T(cx+8,cy-r-4,"1",13) + T(cx-12,18,"y") + T(205,cy+16,"x"))
    if ANS:
        for a in angs:
            x, y = cx+r*math.cos(math.radians(a)), cy-r*math.sin(math.radians(a))
            b += f'<line x1="{cx}" y1="{cy}" x2="{x}" y2="{y}" stroke="#d40000" stroke-width="1.6"/><text x="{x+(16 if a<90 else -16)}" y="{y-5}" font-size="14" fill="#d40000" text-anchor="middle">{a}°</text>'
    return f'<svg class="circ" width="161" height="111" viewBox="0 0 215 148">{b}</svg>'
def free(lines, extra="", grow=1):
    body = '<div class="work red">' + "".join(f"<div>{l}</div>" for l in lines) + '</div>' if ANS else ''
    return f'<div class="free" style="flex-grow:{grow}">{extra}{body}</div>'
def q(txt, lines, extra="", grow=1): return f'<div class="sub">{txt}</div>' + free(lines, extra, grow)
def anstable():
    c = lambda v, s=1: f'<td colspan="{s}">{red("$"+v.replace(chr(92)+"frac",chr(92)+"dfrac")+"$")}</td>'
    h = lambda s: f'<td>{s}</td>'
    t1 = '<table class="ans"><colgroup><col style="width:11mm">' + '<col style="width:12mm"><col>'*3 + '</colgroup>'
    for i, (n, vs) in enumerate([("ⅰ", [r"\frac{3}{\sqrt{13}}", r"\frac{2}{\sqrt{13}}", r"\frac{3}{2}"]), ("ⅱ", [r"\frac{1}{4}", r"\frac{\sqrt{15}}{4}", r"\frac{1}{\sqrt{15}}"])]):
        t1 += '<tr>' + ('<td rowspan="2">(1)</td>' if i == 0 else '') + "".join(h(f"{n}){'①②③'[j]}") + c(v) for j, v in enumerate(vs)) + '</tr>'
    t1 += '</table>'
    t2 = '<table class="ans" style="margin-top:-1pt"><colgroup><col style="width:11mm"><col style="width:12mm"><col><col style="width:12mm"><col></colgroup>'
    t2 += '<tr><td rowspan="2">(2)</td>' + h("ⅰ)") + c("0.2924") + h("ⅱ)") + c("0.9063") + '</tr><tr>' + h("ⅲ)") + c("0.3839") + h("ⅳ)") + c(r"A\fallingdotseq 19^\circ") + '</tr></table>'
    t3 = '<table class="ans" style="margin-top:-1pt"><colgroup><col style="width:11mm">' + '<col style="width:8mm"><col>'*4 + '</colgroup>'
    v = [r"\frac{1}{\sqrt{3}}", r"\frac{1}{\sqrt{2}}", "1", r"-\frac{\sqrt{3}}{2}"]
    t3 += '<tr><td rowspan="2">(3)</td>' + "".join(h("①②③④"[i]) + c(x) for i, x in enumerate(v)) + '</tr><tr>' + h("⑤") + c("-1") + '<td colspan="6" style="border:0"></td></tr></table>'
    return t1 + t2 + t3
def table25():
    rows = "".join(f'<tr><td>{t}°</td><td>{math.sin(math.radians(t)):.4f}</td><td>{math.cos(math.radians(t)):.4f}</td><td>{math.tan(math.radians(t)):.4f}</td></tr>' for t in range(16, 26))
    return '<table class="t v"><tr><td>角</td><td>正弦（sin）</td><td>余弦（cos）</td><td>正接（tan）</td></tr>' + rows + '</table>'
def table3():
    angs = [0,30,45,60,90,120,135,150,180]
    head = '<tr><td style="width:17mm">$\\theta$</td>' + "".join(f'<td>{a}°</td>' for a in angs) + '</tr>'
    def row(n, m): return f'<tr><td>$\\{n}\\theta$</td>' + "".join(f'<td>{m.get(a,"")}</td>' for a in angs) + '</tr>'
    return ('<table class="t w">' + head + row("sin", {30:r"$\frac{1}{2}$", 45:"②", 90:"③"})
            + row("cos", {135:r"$-\frac{1}{\sqrt{2}}$", 150:"④", 180:"⑤"}) + row("tan", {0:"0", 30:"①", 45:"1", 90:"なし"}) + '</table>')
def page():
    L1 = (big(1, '以下の問いに答えよ。答のみを＜解答欄＞に記述せよ。必要があれば＜計算欄＞を用いてもよい。', "知・技")
        + '<div class="sub">(1)&ensp;次のⅰ），ⅱ）の図で，それぞれ① $\\sin A$，② $\\cos A$，③ $\\tan A$ の値を求めよ。</div>'
        + '<div class="fl"><div>ⅰ）' + fig1() + '</div><div>ⅱ）' + fig2() + '</div></div>'
        + '<div class="sub">(2)&ensp;以下の表は，三角比の表の一部である。これを用いて，次の値を求めよ。</div>' + table25()
        + '<div class="fl"><span>ⅰ）$\\sin 17^\\circ$</span><span>ⅱ）$\\cos 25^\\circ$</span><span>ⅲ）$\\tan 21^\\circ$</span></div>'
        + '<p>ⅳ）下図のような直角三角形 ABC の $A$ の大きさ</p><div style="text-align:center">' + fig3() + '</div>'
        + '<div class="sub">(3)&ensp;以下の表は，$0^\\circ\\leqq\\theta\\leqq 180^\\circ$ の範囲でいろいろな角の三角比をまとめたものである。①〜⑤に当てはまる値を答えよ。</div>' + table3()
        + '<div class="sub">＜計算欄＞</div>' + free([r"(2)ⅳ）$\tan A=\dfrac{7}{20}=0.35$　表で最も近いのは $\tan 19^\circ=0.3443$"]))
    R1 = ('<div>＜<b>1</b> 解答欄＞</div>' + anstable()
        + big(2, '$0^\\circ\\leqq\\theta\\leqq 180^\\circ$ のとき，右図の単位円を用いて次の等式を満たす角 $\\theta$ を求めよ。', "知・技")
        + q(r"(1)&ensp;$\sin\theta=\dfrac{1}{\sqrt{2}}$", [r"$\theta=45^\circ,\ 135^\circ$"], circle((45,135)))
        + q(r"(2)&ensp;$\cos\theta=-\dfrac{1}{2}$", [r"$\theta=120^\circ$"], circle((120,)))
        + q(r"(3)&ensp;$\tan\theta=\sqrt{3}$", [r"$\theta=60^\circ$"], circle((60,)))
        + big(3, 'ある F 高校は，修学旅行にスキーに行くことになった。麓（ふもと）の A 地点から傾斜角 $11^\\circ$ の斜面を，滑り出し地点 B まで直線で登るリフトがある。2地点 A，B 間の距離は500mである。下の図は，斜面 AB を B からの垂直方向と A からの水平方向の交点 C も加えて略図としたものである。', "知・技")
        + '<div style="text-align:center">【略図】' + fig4() + '</div>'
        + '<p>$\\sin 11^\\circ=0.1908,\\ \\cos 11^\\circ=0.9816,\\ \\tan 11^\\circ=0.1763$ のいずれかを用いて，次の距離を求めよ。ただし，小数第1位を四捨五入し整数値で答えよ。</p>'
        + q("(1)&ensp;標高 BC", [r"$BC=500\sin 11^\circ=500\times 0.1908=95.4$　　約 95m"], grow=.7)
        + q("(2)&ensp;水平距離 AC", [r"$AC=500\cos 11^\circ=500\times 0.9816=490.8$　　約 491m"], grow=.7))
    L2 = (big(4, "次の各問いに答えよ。", "思・判・表")
        + q(r"(1)&ensp;$A$ を鋭角とする。$\cos A=\dfrac{1}{5}$ であるとき，$\sin A,\ \tan A$ の値を求めよ。",
            [r"$\sin^2A=1-\left(\dfrac{1}{5}\right)^2=\dfrac{24}{25}$", r"$\sin A>0$ より $\sin A=\dfrac{2\sqrt{6}}{5}$", r"$\tan A=\dfrac{\sin A}{\cos A}=2\sqrt{6}$"])
        + q(r"(2)&ensp;$\tan\theta=-3$ のとき，$\cos\theta,\ \sin\theta$ の値を求めよ。ただし，$90^\circ\leqq\theta\leqq 180^\circ$ とする。",
            [r"$\dfrac{1}{\cos^2\theta}=1+(-3)^2=10$", r"$\cos\theta<0$ より $\cos\theta=-\dfrac{1}{\sqrt{10}}$", r"$\sin\theta=\tan\theta\cos\theta=\dfrac{3}{\sqrt{10}}$"])
        + big(5, r"$\triangle$ABC において，$b=6,\ B=30^\circ,\ C=45^\circ$ のとき，以下のものを求めよ。", "思・判・表")
        + q("(1)&ensp;$c$", [r"$\dfrac{6}{\sin 30^\circ}=\dfrac{c}{\sin 45^\circ}$", r"$c=12\times\dfrac{1}{\sqrt{2}}=6\sqrt{2}$"])
        + q(r"(2)&ensp;$\triangle$ABC の外接円の半径 $R$", [r"$2R=\dfrac{6}{\sin 30^\circ}=12$　　$R=6$"]))
    R2 = (big(6, "次の面積を求めよ。", "思・判・表")
        + q(r"(1)&ensp;$a=4,\ b=5,\ C=60^\circ$ である $\triangle$ABC の面積 $S$", [r"$S=\dfrac{1}{2}\cdot 4\cdot 5\cdot\sin 60^\circ=5\sqrt{3}$"])
        + q(r"(2)&ensp;$c=3\sqrt{2},\ a=5,\ B=135^\circ$ である $\triangle$ABC の面積 $S$", [r"$S=\dfrac{1}{2}\cdot 3\sqrt{2}\cdot 5\cdot\sin 135^\circ=\dfrac{15}{2}$"])
        + q(r"(3)&ensp;$AB=4,\ BC=9,\ \angle ABC=30^\circ$ である平行四辺形 ABCD の面積 $S$", [r"$S=2\triangle ABC=2\times\dfrac{1}{2}\cdot 4\cdot 9\cdot\sin 30^\circ=18$"])
        + big(7, r"$\triangle$ABC において，以下の問いに答えよ。", "思・判・表")
        + q(r"(1)&ensp;$b=6,\ c=10,\ A=60^\circ$ のとき，$a$ を求めよ。", [r"$a^2=6^2+10^2-2\cdot 6\cdot 10\cos 60^\circ=76$", r"$a>0$ より $a=2\sqrt{19}$"], grow=1.4)
        + q(r"(2)&ensp;$a=7,\ b=5,\ c=3$ のとき，$A$ を求めよ。", [r"$\cos A=\dfrac{5^2+3^2-7^2}{2\cdot 5\cdot 3}=-\dfrac{1}{2}$", r"$A=120^\circ$"], grow=1.4))
    def pg(n, l, r):
        t = f"福高過去問　令和8年度　2学期期末考査【前段】　11/24（火）　No.{n}" + ('　<span class="red">【解答】</span>' if ANS else '')
        return f'<div class="page"><div class="hd"><div class="t">{t}</div><div class="n">(　　)組(　　)番 名前(　　　　　　)</div></div><div class="cols"><div class="col l">{l}</div><div class="col r">{r}</div></div></div>'
    return pg(1, L1, R1) + pg(2, L2, R2)

with sync_playwright() as p:
    br = p.chromium.launch(); pg = br.new_page()
    for ANS, name in [(False, "k1_fukkou_r8_1124"), (True, "k1_fukkou_r8_1124_ans")]:
        html = doc(page()).replace("</style>", EXTRA + "</style>", 1) if False else doc(page()).replace("</head>", f"<style>{EXTRA}</style></head>")
        pg.set_content(html); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(500)
        over = pg.evaluate("()=>[...document.querySelectorAll('.col,.free')].map((e,i)=>[i,e.scrollHeight-e.clientHeight]).filter(a=>a[1]>1)")
        if over: print("!! はみ出し", name, over)
        pg.pdf(path=str(OUT / f"{name}.pdf"), prefer_css_page_size=True, print_background=True)
