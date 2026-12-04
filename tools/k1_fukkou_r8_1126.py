"""福高過去問：令和8年度 2学期期末考査【後段】11/26（図形の性質・図形と計量）。A3 2ページ。
学校の問題の写真から打ち直したもの（生徒の名前・書きこみは入れない）。こたえ（_ans）は赤で書きこみ。
図の座標は写真上の位置をそのまま使う。  cd tools && python3 k1_fukkou_r8_1126.py"""
import math
from fractions import Fraction as F
from playwright.sync_api import sync_playwright
from k1_keiryou_teiki_34 import CSS, doc, OUT
ANS = False
# 検算
assert (F(5,15)*18, F(5,10)*8) == (6, 4) and (F(6,15)*20, F(4*15,6)) == (8, 10)
assert F(8,14)*7 == 4 and F(6*3, 8-3) == F(18,5) and F(2,3)*8 == F(16,3)
assert F(16+9-5, 24) == F(5,6)
th = (90-30-47, 32+19, 90-54, 180-2*(20+10)); inc = (180-32-29, (180-60-70)//2, 90-10-37, (180-62-62)//2)
assert th == (13,51,36,120) and inc == (119,25,43,28)

EXTRA = r"""
.free{flex:1 1 0;min-height:0;position:relative;margin-left:2mm}
.work{padding:1mm 3mm;font-size:13pt;line-height:1.7}
table.ans{margin-top:1mm}table.ans td{height:12mm}
.fl{display:flex;justify-content:space-around;align-items:flex-start}
.row{display:flex;justify-content:space-between;align-items:flex-start;gap:2mm}
p{margin:1mm 0 1mm 8mm}.choice{border:1pt solid #000;display:flex;justify-content:space-around;margin:1mm 10mm 3mm;padding:2mm}
svg{display:block;flex:none}
"""
def red(x): return f'<span class="red">{x}</span>' if ANS else ''
def big(n, txt, pt=""):
    return f'<div class="big"><span class="no">{n}</span><span>{txt}</span>' + (f'<span class="pt">≪{pt}≫</span>' if pt else '') + '</div>'
def fig(box, body, k=.66):
    x0, y0, x1, y1 = box
    return f'<svg width="{(x1-x0)*k:.0f}" height="{(y1-y0)*k:.0f}" viewBox="{x0} {y0} {x1-x0} {y1-y0}">{body}</svg>'
def T(x, y, s, sz=23, c="#000"): return f'<text x="{x}" y="{y}" font-size="{sz}" fill="{c}" text-anchor="middle" font-family="Noto Sans CJK JP">{s}</text>'
def P(d): return f'<path d="{d}" fill="none" stroke="#000" stroke-width="1.7"/>'
def L(*p): return P("M" + " L".join(f"{x},{y}" for x, y in p))
def dot(x, y, r=6): return f'<circle cx="{x}" cy="{y}" r="{r}"/>'
def lab(x, y, s): return f'<rect x="{x-8-6*len(s)}" y="{y-20}" width="{16+12*len(s)}" height="25" fill="#fff"/>' + T(x, y, s)
def arc(a, c, b, s): return P(f"M{a[0]},{a[1]} Q{c[0]},{c[1]} {b[0]},{b[1]}") + (lab(s[0], s[1], s[2]) if s else "")
def ang(v, p, q, r=34):
    """頂点 v の、p 方向と q 方向の間の角の弧"""
    u = lambda t: ((t[0]-v[0])/math.dist(t, v), (t[1]-v[1])/math.dist(t, v))
    a, b = u(p), u(q); sw = 1 if a[0]*b[1]-a[1]*b[0] > 0 else 0
    return P(f"M{v[0]+r*a[0]:.1f},{v[1]+r*a[1]:.1f} A{r},{r} 0 0 {sw} {v[0]+r*b[0]:.1f},{v[1]+r*b[1]:.1f}")

def para1():
    A,B,C,D,E=(445,357),(255,481),(520,491),(382,398),(468,402)
    return fig((235,325,545,530), L(A,B,C,A)+L(D,E)+arc(D,(395,360),A,(402,371,"5"))+arc(B,(290,390),D,(312,425,"10"))+arc(D,(425,425),E,(421,416,"6"))
        +arc(E,(515,420),C,(509,438,"8"))+arc(B,(385,535),C,(380,513,"y"))+lab(468,378,"x")+T(448,355,"A")+T(374,398,"D")+T(477,401,"E")+T(242,498,"B")+T(526,507,"C"))
def para2():
    E,D,A,B,C=(676,361),(772,364),(724,405),(610,494),(851,505)
    return fig((595,332,870,545), L(E,D,B,C,E)+arc(E,(722,345),D,(731,354,"x"))+arc(E,(685,400),A,(687,390,"6"))+arc(A,(765,400),D,(759,391,"4"))
        +arc(B,(620,420),A,(650,436,"y"))+arc(A,(840,425),C,(815,442,"15"))+arc(B,(725,545),C,(729,530,"20"))+T(668,360,"E")+T(781,368,"D")+T(724,396,"A")+T(609,512,"B")+T(855,521,"C"))
def grav():
    A,B,C,D=(766,808),(586,1020),(801,1027),(697,1023); G,Pp,Q=(721,946),(650,944),(788,949)
    return fig((565,788,825,1052), L(A,B,C,A)+L(A,G,D)+L(Pp,Q)+dot(*G)+arc(B,(640,1050),D,(648,1043,"4"))+arc(G,(727,985),D,(720,992,"3"))
        +T(776,808,"A")+T(578,1033,"B")+T(809,1043,"C")+T(699,1043,"D")+T(712,937,"G")+T(638,945,"P")+T(800,952,"Q"))
def bis1():
    A,B,C,D=(1546,347),(1362,468),(1530,478),(1469,474)
    return fig((1342,315,1580,515), L(A,B,C,A)+L(A,D)+dot(1533,362,4)+dot(1541,367,4)+arc(B,(1400,340),A,(1430,383,"8"))+arc(A,(1585,420),C,(1559,420,"6"))+arc(B,(1445,525),C,(1450,505,"7"))
        +T(1553,343,"A")+T(1357,488,"B")+T(1538,492,"C")+T(1470,495,"D"))
def bis2():
    A,B,C,Q=(1455,927),(1338,985),(1419,985),(1504,988)
    return fig((1318,865,1560,1025), L(B,(1550,880))+L(B,(1546,990))+L(C,A,Q)+dot(1457,937,4)+dot(1468,931,4)+arc(B,(1370,925),A,(1388,949,"8"))+arc(A,(1455,960),C,(1449,968,"3"))+arc(B,(1378,1005),C,(1376,1005,"6"))
        +T(1453,920,"A")+T(1334,1005,"B")+T(1421,1005,"C")+T(1505,1010,"Q"))
def numline(mark=None):
    s = L((10,30),(440,30))
    for i in range(21): s += L((20+i*20.5,24),(20+i*20.5,36))
    X = lambda i: 20+i*20.5
    s += f'<path d="M{X(7)},30 H{X(12)}" stroke="#000" stroke-width="4"/>' + T(X(7),54,"A",17) + T(X(12),54,"B",17)
    if ANS and mark: i, n = mark; s += f'<circle cx="{X(i)}" cy="30" r="5" fill="#d40000"/>' + T(X(i),18,n,18,"#d40000")
    return f'<svg width="400" height="43" viewBox="0 0 450 60" style="margin:auto">{s}</svg>'
def O(box, body): return fig(box, body, .78)
def c1():
    A,B,C,o=(322,309),(163,471),(357,471),(265,415)
    return O((140,290,380,495), L(A,B,C,A)+L(A,o,B)+L(o,C)+dot(*o,4)+ang(B,C,o)+ang(C,o,A)+ang(A,B,o,42)+L((283,340),(299,340))+T(274,345,"θ")+T(224,466,"30°",18)+T(325,446,"47°",18)+T(324,308,"A",18)+T(157,488,"B",18)+T(366,486,"C",18)+T(267,437,"O",18))
def c2():
    A,B,C,o=(205,627),(170,776),(410,777),(282,719)
    return O((145,605,435,800), L(A,B,C,A)+L(B,o,C)+dot(*o,4)+ang(A,B,C,26)+ang(B,A,o)+ang(C,o,A,40)+L((378,758),(383,729))+T(216,667,"θ")+T(204,751,"32°",18)+T(386,724,"19°",18)+T(204,622,"A",18)+T(160,795,"B",18)+T(418,796,"C",18)+T(284,740,"O",18))
def c3():
    A,B,C,o=(321,942),(176,1048),(408,1048),(290,1048)
    return O((155,915,430,1075), L(A,B,C,A)+L(A,o)+dot(*o,4)+ang(A,o,C,26)+ang(B,C,A)+T(220,1043,"θ")+T(334,986,"54°",18)+T(321,933,"A",18)+T(173,1068,"B",18)+T(418,1065,"C",18)+T(290,1070,"O",18))
def c4():
    A,B,C,o=(384,1239),(157,1310),(410,1307),(285,1328)
    return O((135,1215,430,1360), L(A,B,C,A)+L(A,o,B)+L(o,C)+dot(*o,4)+ang(B,C,A,42)+L((197,1297),(193,1280))+ang(C,B,o,50)+L((362,1311),(365,1333))+ang(o,B,A,13)+L((276,1320),(261,1335))+T(202,1274,"20°",18)+T(364,1350,"10°",18)+T(255,1346,"θ")+T(386,1232,"A",18)+T(152,1325,"B",18)+T(421,1314,"C",18)+T(290,1350,"O",18))
def i1():
    A,B,C,I=(219,1586),(172,1760),(316,1760),(233,1714)
    return O((150,1562,340,1785), L(A,B,C,A)+L(B,I,C)+dot(*I,4)+ang(B,A,I)+ang(C,I,A,28)+ang(I,B,C,18)+T(206,1737,"32°",17)+T(276,1734,"29°",17)+T(236,1748,"θ")+T(233,1704,"I",18)+T(219,1581,"A",18)+T(167,1779,"B",18)+T(326,1776,"C",18))
def i2():
    A,B,C,I=(288,1871),(185,2021),(304,2021),(259,1980)
    return O((160,1850,325,2045), L(A,B,C,A)+L(A,I,B)+L(I,C)+dot(*I,4)+ang(B,C,I)+ang(C,I,A,24)+ang(A,B,I,40)+L((254,1890),(272,1902))+T(245,1892,"θ")+T(229,2015,"30°",17)+T(289,2000,"35°",17)+T(250,1976,"I",18)+T(290,1866,"A",18)+T(180,2039,"B",18)+T(311,2036,"C",18))
def i3():
    A,B,C,I=(1061,270),(881,373),(1087,377),(1026,335)
    return O((860,248,1110,402), L(A,B,C,A)+L(A,I,B)+L(I,C)+dot(*I,4)+ang(B,I,A,42)+L((914,350),(912,331))+ang(C,B,I,24)+ang(A,I,C,26)+T(912,326,"10°",17)+T(1060,312,"37°",17)+T(1053,370,"θ",19)+T(1020,328,"I",18)+T(1062,263,"A",18)+T(876,391,"B",18)+T(1095,391,"C",18))
def i4():
    A,B,C,I=(934,620),(889,722),(1077,722),(956,682)
    return O((865,592,1100,742), L(A,B,C,A)+L(B,I,C)+dot(*I,4)+ang(A,B,C,24)+ang(B,A,I,24)+ang(C,I,A,32)+L((1052,708),(1047,682))+T(940,659,"62°",17)+T(924,711,"31°",17)+T(1046,675,"θ",19)+T(956,701,"I",18)+T(933,613,"A",18)+T(884,738,"B",18)+T(1086,737,"C",18))

def free(lines, grow=1):
    body = '<div class="work red">' + "".join(f"<div>{l}</div>" for l in lines) + '</div>' if ANS else ''
    return f'<div class="free" style="flex-grow:{grow}">{body}</div>'
def angq(n, f, lines):
    sol = '<div class="work red" style="flex:1">' + "".join(f"<div>{l}</div>" for l in lines) + '</div>' if ANS else ''
    return f'<div class="free" style="display:flex;align-items:flex-start;gap:2mm"><span>({n})</span>{f}{sol}</div>'
def anstable():
    c = lambda v, s=1: f'<td colspan="{s}">{red(v)}</td>'
    h = lambda s: f'<td>{s}</td>'
    cg = '<colgroup><col style="width:11mm"><col style="width:13mm"><col><col style="width:13mm"><col></colgroup>'
    t = '<table class="ans">' + cg
    t += '<tr><td rowspan="2">(1)</td>' + h("ⅰ) $x$") + c("$x=4$") + h("ⅰ) $y$") + c("$y=18$") + '</tr><tr>' + h("ⅱ) $x$") + c("$x=8$") + h("ⅱ) $y$") + c("$y=10$") + '</tr>'
    for i, (n, m) in enumerate([("ⅰ)", (10,"P")), ("ⅱ)", (16,"Q")), ("ⅲ)", (2,"R"))]):
        t += '<tr>' + ('<td rowspan="3">(2)</td>' if i == 0 else '') + h(n) + f'<td colspan="3">{numline(m)}</td></tr>'
    t += '</table><table class="ans" style="margin-top:-1pt"><colgroup><col style="width:11mm">' + '<col style="width:10mm"><col>'*3 + '</colgroup>'
    t += '<tr><td>(3)</td>' + h("ⅰ)") + c("$4$") + h("ⅱ)") + c("$6$") + h("ⅲ)") + c(r"$\dfrac{16}{3}$") + '</tr></table>'
    return t
def page():
    L1 = (big(1, '以下の問いに答えよ。答のみを下の＜解答欄＞に記述せよ。必要があれば＜計算欄＞を用いてもよい。', "知・技")
        + '<div class="sub">(1)&ensp;下の図で $DE\\parallel BC$ とするとき，$x,\\ y$ を求めよ。</div><div class="fl"><span>ⅰ）</span>' + para1() + '<span>ⅱ）</span>' + para2() + '</div>'
        + '<div class="sub">(2)&ensp;次のような点を，解答欄の線分図にそれぞれ図示せよ。</div><p>ⅰ）線分 AB を 3：2 に内分する点 P<br>ⅱ）線分 AB を 9：4 に外分する点 Q<br>ⅲ）線分 AB を 1：2 に外分する点 R</p>'
        + '<div class="row"><div class="sub" style="line-height:1.8">(3)&ensp;右の図で，点 G は △ABC の重心で，<br>線分 PQ は G を通って辺 BC に平行である。<br>$BD=4,\\ GD=3$ のとき，<br>次の線分の長さを求めよ。<br>　ⅰ）CD　　ⅱ）AG　　ⅲ）PQ</div>' + grav() + '</div>'
        + '<div class="sub">＜計算欄＞</div>'
        + free([r"(1)ⅰ） $5:10=x:8$，$5:15=6:y$　　ⅱ） $6:15=x:20=4:y$", r"(2) ⅱ） $AQ:QB=9:4$　　ⅲ） $AR:RB=1:2$", r"(3) $CD=BD=4$，$AG=2GD=6$，$PQ=\dfrac{2}{3}BC=\dfrac{16}{3}$"])
        + '<div>＜<b>1</b> 解答欄＞</div>' + anstable())
    R1 = ('<p style="margin-left:2mm">以下の各問いは，すべて途中式を書くこと。</p>' + big(2, "以下の問いに答えよ。", "知・技")
        + '<div class="row"><div class="sub" style="line-height:1.8">(1)&ensp;△ABC において，辺 AB，BC，CA の長さをそれぞれ 8，7，6 とする。$\\angle A$ の二等分線と辺 BC の交点を D とするとき，次の線分の長さをそれぞれ求めよ。</div>' + bis1() + '</div>'
        + '<div class="sub">ⅰ）BD</div>' + free([r"$BD:DC=AB:AC=8:6=4:3$", r"$BD=7\times\dfrac{4}{7}=4$"])
        + '<div class="sub">ⅱ）DC</div>' + free([r"$DC=7-4=3$"], .6)
        + '<div class="row"><div class="sub" style="line-height:1.8">(2)&ensp;△ABC において，辺 AB，BC，CA の長さをそれぞれ 8，6，3 とする。頂点 A における外角の二等分線と辺 BC の延長線との交点を Q とするとき，CQ の長さを求めよ。</div>' + bis2() + '</div>'
        + free([r"$BQ:QC=AB:AC=8:3$", r"$CQ=x$ とすると $(6+x):x=8:3$", r"$8x=18+3x$　　$CQ=x=\dfrac{18}{5}$"], 1.5)
        + big(3, "以下の(1)〜(3)の文章は，三角形の重心・外心・内心のいずれかについて説明したものである。それぞれどの点について説明したものかを【選択肢】から番号で選び，解答欄に答えよ。", "知・技")
        + '<p>(1) 三角形の3辺それぞれの垂直二等分線はすべて同じ1点で交わる。そしてこの交点を中心とし，三角形の3つの頂点をすべて通る円をただ1つ描くことができる。</p>'
        + '<p>(2) 三角形の各頂点から向かい合う辺の中点へ線分を引くことができる。これらは3本引くことができ，すべて同じ1点で交わる。</p>'
        + '<p>(3) 三角形の3つの内角の二等分線はすべて同じ1点で交わる。そしてこの交点を中心とし，三角形の3辺すべてに接する円をただ1つ描くことができる。</p>'
        + '<p>【選択肢】</p><div class="choice"><span>① 重心</span><span>② 外心</span><span>③ 内心</span></div><div>＜<b>3</b> 解答欄＞</div>'
        + '<table class="ans"><tr><td>(1)</td><td>' + red("② 外心") + '</td><td>(2)</td><td>' + red("① 重心") + '</td><td>(3)</td><td>' + red("③ 内心") + '</td></tr></table>')
    L2 = (big(4, "下の図において，点 O は △ABC の外心とする。角度 $\\theta$ を求めよ。", "思・判・表")
        + angq(1, c1(), [r"$\theta+30^\circ+47^\circ=90^\circ$", r"$\theta=13^\circ$"])
        + angq(2, c2(), [r"$\theta=32^\circ+19^\circ$", r"$\ \ =51^\circ$"])
        + angq(3, c3(), [r"O は BC の中点で", r"$\angle A=90^\circ$", r"$\theta=90^\circ-54^\circ=36^\circ$"])
        + angq(4, c4(), [r"$\angle OBC=10^\circ$", r"$\angle OBA=30^\circ$", r"$\theta=180^\circ-60^\circ$", r"$\ \ =120^\circ$"])
        + big(5, "下の図において，点 I は △ABC の内心とする。角度 $\\theta$ を求めよ。", "思・判・表")
        + angq(1, i1(), [r"$\theta=180^\circ-(32^\circ+29^\circ)$", r"$\ \ =119^\circ$"])
        + angq(2, i2(), [r"$\angle A=180^\circ-(60^\circ+70^\circ)$", r"$\ \ =50^\circ$", r"$\theta=25^\circ$"]))
    R2 = (angq(3, i3(), [r"$\theta+10^\circ+37^\circ=90^\circ$", r"$\theta=43^\circ$"])
        + angq(4, i4(), [r"$\angle B=62^\circ$", r"$\angle C=56^\circ$", r"$\theta=28^\circ$"])
        + big(6, r"△ABC において，$a=4,\ b=3,\ c=\sqrt{5}$ のとき，次の値を求めよ。", "思・判・表")
        + '<div class="sub">(1)&ensp;$\\cos C$ の値</div>' + free([r"$\cos C=\dfrac{4^2+3^2-(\sqrt{5})^2}{2\cdot 4\cdot 3}=\dfrac{20}{24}=\dfrac{5}{6}$"], 1.3)
        + '<div class="sub">(2)&ensp;$\\sin C$ の値</div>' + free([r"$\sin^2C=1-\left(\dfrac{5}{6}\right)^2=\dfrac{11}{36}$", r"$\sin C>0$ より $\sin C=\dfrac{\sqrt{11}}{6}$"], 1.3)
        + '<div class="sub">(3)&ensp;△ABC の面積 $S$</div>' + free([r"$S=\dfrac{1}{2}\cdot 4\cdot 3\cdot\dfrac{\sqrt{11}}{6}=\sqrt{11}$"], 1.3))
    def pg(n, l, r):
        t = f"福高過去問　令和8年度　2学期期末考査【後段】　11/26（木）　No.{n}" + ('　<span class="red">【解答】</span>' if ANS else '')
        return f'<div class="page"><div class="hd"><div class="t">{t}</div><div class="n">(　　)組(　　)番 名前(　　　　　　)</div></div><div class="cols"><div class="col l">{l}</div><div class="col r">{r}</div></div><div class="foot">-{n}-</div></div>'
    return pg(1, L1, R1) + pg(2, L2, R2)

with sync_playwright() as p:
    br = p.chromium.launch(); pg = br.new_page()
    for ANS, name in [(False, "k1_fukkou_r8_1126"), (True, "k1_fukkou_r8_1126_ans")]:
        pg.set_content(doc(page()).replace("</head>", f"<style>{EXTRA}</style></head>")); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(500)
        over = pg.evaluate("()=>[...document.querySelectorAll('.col,.free')].map((e,i)=>[i,e.scrollHeight-e.clientHeight]).filter(a=>a[1]>1)")
        if over: print("!! はみ出し", name, over)
        pg.pdf(path=str(OUT / f"{name}.pdf"), prefer_css_page_size=True, print_background=True)
