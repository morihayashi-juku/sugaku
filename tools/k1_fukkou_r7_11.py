"""福高過去問：令和7年度 2学期期末考査（11/25 前段・11/27 後半）。 cd tools && python3 k1_fukkou_r7_11.py
図の座標は原本の見た目に合わせた画素の値。"""
import math
from k1_fukkou_lib import build
s3,s2=math.sqrt(3),math.sqrt(2)
d=math.radians
assert round(math.sin(d(70)),4)==.9397 and round(-math.cos(d(33)),4)==-.8387 and round(-math.tan(d(14)),4)==-.2493
assert abs(9+2-2*3*s2*math.cos(d(45))-5)<1e-9 and abs(9+25-30*math.cos(d(120))-49)<1e-9
assert abs((81+49-25)/126-5/6)<1e-9 and abs(.5*7*9*math.sqrt(11)/6-21*math.sqrt(11)/4)<1e-9
assert abs(.5*3*1*math.sin(d(120))+.5*4*1*math.sin(d(60))-7*s3/4)<1e-9

class F:
    def __init__(f,x,y,w,h,k=.95): f.vb=(x,y,w,h); f.k=k; f.b=''
    def line(f,*p,w=2.2,c="#000",d=""): f.b+=f'<polyline points="{" ".join(f"{a},{b}" for a,b in p)}" fill="none" stroke="{c}" stroke-width="{w}" stroke-dasharray="{d}" stroke-linejoin="round"/>'; return f
    def thin(f,*p): return f.line(*p,w=1)
    def t(f,x,y,s,c="#000",sz=17,i=False): f.b+=f'<text x="{x}" y="{y}" font-size="{sz}" fill="{c}" text-anchor="middle" font-family="{"KaTeX_Math" if i else "Noto Sans CJK JP"}" {"font-style=\"italic\"" if i else ""}>{s}</text>'; return f
    def x(f,x,y): return f.t(x,y,"x",sz=20,i=True)
    def dot(f,x,y,r=4): f.b+=f'<circle cx="{x}" cy="{y}" r="{r}" fill="#000"/>'; return f
    def ang(f,v,p,q,r=20):
        u=lambda a:((a[0]-v[0])/math.dist(a,v),(a[1]-v[1])/math.dist(a,v))
        (a,b),(c,e)=u(p),u(q); sw=1 if a*e-b*c>0 else 0
        f.b+=f'<path d="M{v[0]+r*a:.1f},{v[1]+r*b:.1f} A{r},{r} 0 0 {sw} {v[0]+r*c:.1f},{v[1]+r*e:.1f}" fill="none" stroke="#000" stroke-width="1"/>'; return f
    def arc(f,p,q,c,label,var=False):
        """長さの弧。c は弧のふくらむ点（まんなか）"""
        k=(2*c[0]-(p[0]+q[0])/2, 2*c[1]-(p[1]+q[1])/2)
        f.b+=f'<path d="M{p[0]},{p[1]} Q{k[0]},{k[1]} {q[0]},{q[1]}" fill="none" stroke="#000" stroke-width=".9"/>'
        f.b+=f'<rect x="{c[0]-len(label)*6-3}" y="{c[1]-10}" width="{len(label)*12+6}" height="20" fill="#fff"/>'
        return f.x(c[0],c[1]+5) if label=="x" else f.t(c[0],c[1]+6,label,sz=19)
    def svg(f):
        x,y,w,h=f.vb; return f'<svg width="{w*f.k:.0f}" height="{h*f.k:.0f}" viewBox="{x} {y} {w} {h}" style="flex:none">{f.b}</svg>'

def zen(s):
    q,sub,big,fr,tb=s.q,s.sub,s.big,s.free,s.table
    def grid(items,n=3): return f'<div style="display:grid;grid-template-columns:repeat({n},1fr);margin-left:9mm;row-gap:1mm">'+''.join(f'<span>{c}</span>' for c in items)+'</div>'
    nums="①②③④⑤⑥⑦⑧⑨"
    g=lambda es,n=3:grid([f"{nums[i]}&ensp;{e}" for i,e in enumerate(es)],n)
    def row(h,vals,start=0): return (h,[(nums[start+i],v) for i,v in enumerate(vals)])
    L1=('<p style="margin-left:0">「答えのみ」以外の問題は必ず途中式を書くこと。答案は必ず枠内に記入せよ。計算スペースが足りない場合は，答案用紙の裏面を使用しても良い。ただし，裏面および枠外は採点対象としないので注意すること。</p>'
      +big(1,'次の各問いに答え，解答欄に<u>答えのみ</u>記入せよ。','知・技 各2点×23問=46点')
      +sub('(1)&ensp;次の三角比の値を求めよ。')+g([r"$\sin 30^\circ$",r"$\cos 60^\circ$",r"$\tan 45^\circ$",r"$\sin 135^\circ$",r"$\cos 150^\circ$",r"$\tan 120^\circ$",r"$\sin 90^\circ$",r"$\cos 180^\circ$",r"$\tan 0^\circ$"])
      +sub(r'(2)&ensp;$0^\circ\leqq\theta\leqq 180^\circ$ のとき，次の等式や条件を満たす $\theta$ を求めよ。')+g([r"$\sin\theta=\dfrac{\sqrt{3}}{2}$",r"$\cos\theta=\dfrac{1}{\sqrt{2}}$",r"$\tan\theta=\dfrac{1}{\sqrt{3}}$",r"$\sin\theta=0$",r"$\cos\theta=0$",r"$\tan\theta$ の値が定義されない"])
      +sub(r'(3)&ensp;次の三角比を $45^\circ$ 以下の角の三角比で表せ。')+g([r"$\sin 53^\circ$",r"$\cos 80^\circ$",r"$\tan 75^\circ$"])
      +sub('(4)&ensp;次の値を，三角比の表を用いて求めよ。')+g([r"$\sin 110^\circ$",r"$\cos 147^\circ$",r"$\tan 166^\circ$"])
      +r'<table class="trig" style="margin:2mm auto"><tr><td>$\theta$</td><td>$\sin\theta$</td><td>$\cos\theta$</td><td>$\tan\theta$</td></tr><tr><td>14°</td><td>0.2419</td><td>0.9703</td><td>0.2493</td></tr><tr><td>33°</td><td>0.5446</td><td>0.8387</td><td>0.6494</td></tr><tr><td>70°</td><td>0.9397</td><td>0.3420</td><td>2.7475</td></tr></table>'
      +sub(r'(5)&ensp;次のような $\triangle\mathrm{ABC}$ の面積 $S$ を求めよ。')+g([r"$a=6,\ b=5,\ C=30^\circ$",r"1辺の長さが6の正三角形ABC"],2)+'<div style="flex:1"></div>'
      +tb([row("(1)",[r"$\frac{1}{2}$",r"$\frac{1}{2}$","$1$"]),row("(1)",[r"$\frac{1}{\sqrt{2}}$",r"$-\frac{\sqrt{3}}{2}$",r"$-\sqrt{3}$"],3),row("(1)",["$1$","$-1$","$0$"],6),
           row("(2)",[r"$60^\circ,\ 120^\circ$",r"$45^\circ$",r"$30^\circ$"]),row("(2)",[r"$0^\circ,\ 180^\circ$",r"$90^\circ$",r"$90^\circ$"],3),
           row("(3)",[r"$\cos 37^\circ$",r"$\sin 10^\circ$",r"$\dfrac{1}{\tan 15^\circ}$"]),row("(4)",["$0.9397$","$-0.8387$","$-0.2493$"]),row("(5)",[r"$\dfrac{15}{2}$",r"$9\sqrt{3}$"])]))
    R1=(big(2,r'$90^\circ\lt\theta\lt 180^\circ$ とする。$\sin\theta,\ \cos\theta,\ \tan\theta$ のうちの1つが次の値のとき，残り2つの値を求めよ。','思・判・表 各6点')
      +q(r'(1)&ensp;$\cos\theta=-\dfrac{3}{\sqrt{10}}$ のとき，$\sin\theta,\ \tan\theta$ の値を求めよ。',[r'$\sin^2\theta=1-\dfrac{9}{10}=\dfrac{1}{10}$，$\sin\theta\gt 0$ より $\sin\theta=\dfrac{1}{\sqrt{10}}$',r'$\tan\theta=\dfrac{\sin\theta}{\cos\theta}=-\dfrac{1}{3}$'],1.3,True)
      +q(r'(2)&ensp;$\tan\theta=-2\sqrt{2}$ のとき，$\cos\theta,\ \sin\theta$ の値を求めよ。',[r'$\dfrac{1}{\cos^2\theta}=1+\tan^2\theta=9$',r'$\cos\theta\lt 0$ より $\cos\theta=-\dfrac{1}{3}$',r'$\sin\theta=\tan\theta\cos\theta=\dfrac{2\sqrt{2}}{3}$'],1.4,True)
      +big(3,r'$\triangle\mathrm{ABC}$ において，次のものを求めよ。','思・判・表 各5点')
      +q(r'(1)&ensp;$b=\sqrt{2},\ B=45^\circ$ の外接円の半径 $R$',[r'$2R=\dfrac{b}{\sin B}=\dfrac{\sqrt{2}}{\sin 45^\circ}=2$　　$R=1$'],1,True)
      +q(r'(2)&ensp;$b=4\sqrt{3}$，外接円の半径 $R=4$ のとき $B$',[r'$\sin B=\dfrac{b}{2R}=\dfrac{4\sqrt{3}}{8}=\dfrac{\sqrt{3}}{2}$',r'$B=60^\circ,\ 120^\circ$'],1,True))
    L2=(big(4,r'$\triangle\mathrm{ABC}$ において，次のものを求めよ。','思・判・表 6点')
      +q(r'(1)&ensp;$b=3\sqrt{2},\ A=45^\circ,\ B=30^\circ$ であるとき，辺BCの長さ $a$',[r'$\dfrac{a}{\sin 45^\circ}=\dfrac{3\sqrt{2}}{\sin 30^\circ}$　　$a=6$'],1,True)
      +big(5,r'$\triangle\mathrm{ABC}$ において，次のものを求めよ。','思・判・表 各6点')
      +q(r'(1)&ensp;$a=3,\ c=\sqrt{2},\ B=45^\circ$ であるとき，辺CAの長さ $b$',[r'$b^2=9+2-2\cdot 3\cdot\sqrt{2}\cos 45^\circ=5$',r'$b\gt 0$ より $b=\sqrt{5}$'],1,True)
      +q(r'(2)&ensp;$b=3,\ c=5,\ A=120^\circ$ であるとき，辺BCの長さ $a$',[r'$a^2=9+25-2\cdot 3\cdot 5\cos 120^\circ=49$',r'$a\gt 0$ より $a=7$'],1.15,True))
    tri=F(1230,770,120,140,1).line((1318,790),(1243,892),(1323,891),(1318,790)).t(1318,785,"A").t(1244,908,"B").t(1328,907,"C").t(1269,842,"9").t(1334,851,"7").t(1288,905,"5").ang((1318,790),(1243,892),(1323,891),18).t(1309,826,"A",i=True)
    R2=(q(r'(3)&ensp;$a=3,\ b=2,\ c=\sqrt{19}$ であるとき，$\cos C$ の値と $C$',[r'$\cos C=\dfrac{9+4-19}{2\cdot 3\cdot 2}=-\dfrac{1}{2}$',r'$C=120^\circ$'],1.2,True)
      +big(6,r'$\triangle\mathrm{ABC}$ において，3辺の長さが $a=5,\ b=7,\ c=9$ であるとき，次のものを求めよ。','')
      +'<div style="align-self:flex-end;margin-right:6mm">'+tri.svg()+'</div>'
      +q(r'(1)&ensp;$\cos A$ の値　&lt;思・判・表 3点&gt;',[r'$\cos A=\dfrac{49+81-25}{2\cdot 7\cdot 9}=\dfrac{5}{6}$'],1,True)
      +q(r'(2)&ensp;$\sin A$ の値　&lt;思・判・表 3点&gt;',[r'$\sin A=\sqrt{1-\dfrac{25}{36}}=\dfrac{\sqrt{11}}{6}$'],1,True)
      +q(r'(3)&ensp;面積 $S$　&lt;思・判・表 2点&gt;',[r'$S=\dfrac{1}{2}\cdot 7\cdot 9\cdot\dfrac{\sqrt{11}}{6}=\dfrac{21\sqrt{11}}{4}$'],.8,True))
    return [(L1,R1),(L2,R2)]

def numline(s,mark=None,k=.84):
    f=F(0,0,540,52,k).line((8,22),(532,22),w=1.5)
    X=lambda i:20+i*21.7
    for i in range(24): f.line((X(i),15),(X(i),29),w=1.2)
    f.line((X(8),22),(X(12),22),w=2.6).dot(X(8),22).dot(X(12),22).t(X(8),46,"A",sz=14).t(X(12),46,"B",sz=14)
    if s.ans:
        for i,n in mark or []: f.b+=f'<circle cx="{X(i)}" cy="22" r="5" fill="#d40000"/>'; f.t(X(i),12,n,"#d40000",15)
    return f.svg()

def kou(s):
    q,sub,big,fr,tb=s.q,s.sub,s.big,s.free,s.table
    def figs(*items): return '<div style="display:flex;justify-content:space-around;align-items:flex-end;margin:0 0 1mm">'+''.join(f'<div style="display:flex;align-items:flex-start"><span>{n}</span>{f.svg()}</div>' for n,f in items)+'</div>'
    A,B,C,O=(363,492),(220,639),(405,636),(318,587)
    o1=F(195,470,235,185,.9).line(A,B,C,A).thin(A,O,B).thin(O,C).dot(*O).t(363,486,"A").t(210,648,"B").t(415,644,"C").t(329,592,"O").ang(A,O,C,20).t(361,527,"42°").ang(B,A,O,24).line((229,615),(240,622),w=1.5).t(218,614,"14°").ang(C,B,O,20).x(372,632)
    A,B,C,O=(648,512),(501,607),(673,605),(587,606)
    o2=F(480,490,215,135,.9).line(A,B,C,A).thin(A,O).dot(*O).t(652,507,"A").t(492,615,"B").t(681,610,"C").t(586,623,"O").ang(O,A,C,17).t(612,599,"48°").ang(C,O,A,16).x(652,600)
    A,B,C,O=(312,690),(236,748),(417,748),(325,787)
    o3=F(205,665,235,138,.9).line(A,B,C,A).thin(B,O,C).dot(*O).t(314,682,"A").t(227,756,"B").t(426,753,"C").t(320,804,"O").ang(B,A,C,19).t(267,746,"38°").ang(C,A,B,19).x(376,742).ang(C,B,O,25).t(373,764,"36°")
    A,B,C,I=(281,944),(227,1102),(428,1102),(303,1047)
    i1=F(205,920,240,195,.85).line(A,B,C,A).thin(B,I,C).dot(*I).t(278,936,"A").t(217,1108,"B").t(437,1107,"C").t(308,1042,"I").ang(A,B,C,20).x(288,975).ang(B,I,C,20).t(262,1099,"33°").ang(C,B,I,24).t(383,1097,"15°")
    A,B,C,I=(567,950),(500,1072),(702,1070),(578,1025)
    i2=F(485,925,235,160,.85).line(A,B,C,A).thin(B,I,C).dot(*I).t(562,943,"A").t(492,1078,"B").t(711,1075,"C").t(579,1018,"I").ang(A,B,C,15).t(573,977,"70°").ang(B,A,I,22).t(533,1050,"35°").ang(C,B,I,24).x(652,1068)
    A,B,C,I=(393,1167),(231,1293),(420,1293),(367,1245)
    i3=F(210,1145,230,165,.85).line(A,B,C,A).thin(A,I,C).dot(*I).t(396,1163,"A").t(223,1303,"B").t(424,1303,"C").t(358,1253,"I").ang(B,A,C,19).t(266,1292,"40°").ang(I,A,C,11).x(386,1245)
    tri3=lambda: ''
    L1=(big(1,'次の問いに答えよ。途中式は書かなくてよい。','知・技')
      +sub('(1)&ensp;次の線分ABまたは延長線上に対して存在する各点を解答欄の図に正しい位置でそれぞれしるせ。<br>　ⅰ）線分ABを3:1に内分する点P<br>　ⅱ）線分ABを1:2に外分する点Q')
      +'<div style="align-self:center">'+numline(type(s)())+'</div>'
      +sub(r'(2)&ensp;次の図において，点Oは $\triangle\mathrm{ABC}$ の外心である。角度 $x$ をそれぞれ求めよ。')+figs(("ⅰ）",o1),("ⅱ）",o2))+figs(("ⅲ）",o3))
      +sub(r'(3)&ensp;次の図において，点Iは $\triangle\mathrm{ABC}$ の内心である。角度 $x$ をそれぞれ求めよ。')+figs(("ⅰ）",i1),("ⅱ）",i2))+figs(("ⅲ）",i3))
      +sub(r'(4)&ensp;$\mathrm{AB}=3,\ \mathrm{BC}=2,\ \mathrm{CA}=2\sqrt{2}$ の $\triangle\mathrm{ABC}$ がある。内角 $\angle\mathrm{A},\ \angle\mathrm{B},\ \angle\mathrm{C}$ のうち，二番目に大きい角を答えよ。')
      +'<div style="flex:1"></div><div>＜解答欄＞</div>'
      +''.join(f'<table class="ans" style="margin-top:-1pt;table-layout:fixed"><tr><td style="width:20mm">(1) {n}</td><td>{numline(s,m,.66)}</td></tr></table>' for n,m in [("ⅰ）",[(11,"P")]),("ⅱ）",[(4,"Q")])])
      +tb([("(2)",[("ⅰ)",r"$34^\circ$"),("ⅱ)",r"$66^\circ$"),("ⅲ)",r"$16^\circ$")]),("(3)",[("ⅰ)",r"$84^\circ$"),("ⅱ)",r"$20^\circ$"),("ⅲ)",r"$110^\circ$")]),("(4)",[("",r"$\angle\mathrm{B}$")])]))
    A,B,C,P,Q=(868,292),(809,406),(1017,400),(848,330),(917,329)
    h1=F(785,265,250,155).line(A,B,C,A).line(P,Q,w=1.8).t(860,291,"A").t(803,414,"B").t(1025,402,"C").t(840,330,"P").t(924,329,"Q").arc(A,B,(805,348),"x").arc(A,P,(852,311),"3").arc(A,Q,(899,307),"4").arc(A,C,(958,325),"12")
    Q,P,A,B,C=(1099,299),(1210,296),(1175,344),(1135,406),(1290,403)
    h2=F(1075,260,235,185).line(Q,P,B,C,Q).t(1090,297,"Q").t(1216,291,"P").t(1176,336,"A").t(1126,415,"B").t(1297,411,"C").arc(Q,P,(1148,278),"4").arc(Q,A,(1122,337),"3").arc(A,C,(1239,354),"6").arc(B,C,(1216,434),"x")
    A,B,C,D=(988,749),(836,854),(1024,852),(951,853)
    k1=F(815,730,225,165).line(A,B,C,A).line(A,D).t(995,747,"A").t(829,859,"B").t(1029,852,"C").t(950,870,"D").dot(976,764,3).dot(987,765,3).arc(A,B,(891,785),"6").arc(A,C,(1023,792),"4").arc(B,D,(893,881),"4").arc(D,C,(987,884),"x")
    A,B,C,D=(1122,724),(1169,853),(1280,851),(1212,796)
    k2=F(1095,705,205,185).line(A,B,C,A).line(B,D).t(1116,722,"A").t(1163,858,"B").t(1288,853,"C").t(1214,792,"D").dot(1173,837,3).dot(1185,845,3).arc(A,B,(1120,796),"5").arc(A,D,(1180,762),"x").arc(A,C,(1233,775),"16").arc(B,C,(1221,872),"3")
    A,B,C,D=(1221,1214),(1107,1319),(1181,1319),(1306,1318)
    e=F(1085,1155,240,198,.7).line(A,B,D,A).line(A,C).thin(A,(1277,1163)).t(1217,1209,"A").t(1099,1324,"B").t(1180,1333,"C").t(1311,1323,"D").dot(1234,1213,3).dot(1224,1228,3).arc(A,B,(1148,1247),"12").arc(A,C,(1226,1276),"x").arc(B,C,(1139,1334),"6").arc(C,D,(1242,1339),"10")
    A,B,C,D,G=(1266,1515),(1182,1636),(1306,1636),(1245,1636),(1251,1598)
    jg=F(1160,1495,165,172,.7).line(A,B,C,A).line(A,D).dot(*G,3.5).t(1270,1510,"A").t(1175,1646,"B").t(1312,1646,"C").t(1245,1652,"D").t(1240,1604,"G").arc(A,D,(1268,1580),"6").arc(B,C,(1258,1656),"3")
    def one(f): return '<div style="align-self:center">'+f.svg()+'</div>'
    def two(a,b): return figs(("(1)",a),("(2)",b))
    R1=('<p style="margin-left:0">2以降の問題は，途中式・途中過程も記述せよ。採点対象に入る。</p>'
      +big(2,r'長さが次の図のように与えられていて，$\mathrm{PQ}\,/\!/\,\mathrm{BC}$ とする。長さ $x$ をそれぞれ求めよ。','知・技')+two(h1,h2)
      +fr([r'(1) $3:x=4:12$ より $x=9$',r'(2) $4:x=3:6$ より $x=8$'],.8)
      +big(3,r'次の図において，点Dは角の二等分線と $\triangle\mathrm{ABC}$ の辺との交点である。それぞれの図において長さ $x$ を求めよ。','知・技')+two(k1,k2)
      +fr([r'(1) $4:x=6:4$ より $x=\dfrac{8}{3}$',r'(2) $x:(16-x)=5:3$ より $x=10$'],.9)
      +big(4,r'次の図において，線分ADは $\triangle\mathrm{ABC}$ の外角の二等分線である。このとき，長さ $x$ を求めよ。','知・技')+one(e)
      +fr([r'$12:x=\mathrm{BD}:\mathrm{DC}=16:10$ より $x=\dfrac{15}{2}$'],.6)
      +big(5,r'次の図において，点Gは $\triangle\mathrm{ABC}$ の重心であり，点Dは中線AGの延長線と辺BCの交点である。このとき，BD，AGの長さをそれぞれ求めよ。','知・技')+one(jg)
      +fr([r'AG:GD $=2:1$'],.4)+'<div style="text-align:right;margin-right:8mm;margin-bottom:2mm">答　BD＝'+s.blank(r"$\frac{3}{2}$",24)+'　，AG＝'+s.blank("$4$",24)+'</div>')
    def eq(vals):
        fs=[f'<span style="display:inline-flex;flex-direction:column;gap:1.5pt;vertical-align:middle">{s.blank(a,14)}<span style="border-top:1pt solid #000;padding-top:1.5pt;display:flex">{s.blank(b,14)}</span></span>' for a,b in vals]
        return '<div style="margin:1mm 0 1mm 8mm;white-space:nowrap">'+' ・ '.join(fs)+' ＝1</div>'
    def side(t,f,vals,lines,grow=1):
        return (sub(t)+'<div style="display:flex;justify-content:space-between;align-items:flex-start"><div>'+'<div style="margin-left:8mm">'+vals[0]+'</div>'+eq(vals[1])+'<div style="margin-left:8mm">続き→</div></div>'+(f.svg() if f else '')+'</div>'+fr(lines,grow))
    A,B,C,P,Q,R,O=(601,436),(494,591),(655,586),(593,588),(624,495),(570,481),(597,514)
    c1=F(475,415,200,195).line(A,B,C,A).line(A,P).line(B,Q).line(C,R).t(601,429,"A").t(495,607,"B").t(664,592,"C").t(592,603,"P").t(633,493,"Q").t(561,479,"R").t(587,519,"O")
    A,B,C,P,Q,R,O=(584,880),(531,1010),(687,1002),(583,1007),(604,903),(564,927),(583,938)
    c2=F(515,860,185,170).line(A,B,C,A).line(A,P).line(B,Q).line(C,R).t(585,875,"A").t(530,1026,"B").t(694,1015,"C").t(582,1023,"P").t(611,899,"Q").t(555,928,"R").t(592,940,"O")
    A,B,C,P,Q,R=(634,1363),(527,1493),(613,1489),(660,1486),(623,1434),(598,1408)
    m=F(505,1340,230,170,.8).line(A,B).line(B,(720,1483)).line(A,C).line((565,1370),(675,1501)).t(641,1357,"A").t(519,1499,"B").t(613,1507,"C").t(668,1479,"P").t(632,1434,"Q").t(588,1413,"R")
    def ap(x,y): return x,y
    L2=('<p style="margin-left:0">※ 6以降も，途中式・途中過程も書くこと。採点対象に入る。</p>'
      +big(6,'次の問いに，解）の流れに従って □ を埋めながら答えよ。','思・判・表')
      +side(r'(1)&ensp;右の図において，$\mathrm{AR}:\mathrm{RB}=1:2,\ \mathrm{BP}:\mathrm{PC}=4:3$ のとき，比 $\mathrm{CQ}:\mathrm{QA}$ を最も簡単な整数の比で表せ。',c1,(r'解）$\triangle\mathrm{ABC}$ でチェバの定理により，',[("AR","RB"),("BP","PC"),("CQ","QA")]),[r'$\dfrac{1}{2}\cdot\dfrac{4}{3}\cdot\dfrac{\mathrm{CQ}}{\mathrm{QA}}=1$ より $\dfrac{\mathrm{CQ}}{\mathrm{QA}}=\dfrac{3}{2}$',r'$\mathrm{CQ}:\mathrm{QA}=3:2$'])
      +side(r'(2)&ensp;右の図において，$\mathrm{AR}:\mathrm{RB}=5:8,\ \mathrm{CQ}:\mathrm{QA}=4:1$ のとき，比 $\mathrm{BP}:\mathrm{PC}$ を最も簡単な整数の比で表せ。',c2,(r'解）$\triangle\mathrm{ABC}$ でチェバの定理により，',[("AR","RB"),("BP","PC"),("CQ","QA")]),[r'$\dfrac{5}{8}\cdot\dfrac{\mathrm{BP}}{\mathrm{PC}}\cdot\dfrac{4}{1}=1$ より $\dfrac{\mathrm{BP}}{\mathrm{PC}}=\dfrac{2}{5}$',r'$\mathrm{BP}:\mathrm{PC}=2:5$'])
      +big(7,r'右の図において，$\mathrm{AR}:\mathrm{RB}=2:3,\ \mathrm{BC}:\mathrm{CP}=4:3$ のとき，解）の流れに従って □ を埋めながら，次の比をそれぞれ最も簡単な整数の比で表せ。','思・判・表')
      +side(r'(1)&ensp;比 $\mathrm{CQ}:\mathrm{QA}$',m,(r'解）$\triangle\mathrm{ABC}$ でメネラウスの定理により，',[("AR","RB"),("BP","PC"),("CQ","QA")]),[r'$\dfrac{2}{3}\cdot\dfrac{7}{3}\cdot\dfrac{\mathrm{CQ}}{\mathrm{QA}}=1$ より $\mathrm{CQ}:\mathrm{QA}=9:14$']))
    A,B,C,D=(1137,1070),(1173,1173),(1236,1172),(1278,1114)
    quad=F(1115,1050,185,145).line(A,B,C,D,A).line(A,C).t(1133,1065,"A").t(1162,1183,"B").t(1244,1182,"C").t(1284,1114,"D").t(1214,1083,"4").t(1150,1136,"3").t(1208,1191,"1").t(1264,1153,"1").ang(D,A,C,16).t(1251,1126,"60°",sz=15)
    R2=(side(r'(2)&ensp;比 $\mathrm{RQ}:\mathrm{QP}$',None,(r'解）$\triangle\mathrm{BPR}$ でメネラウスの定理により，',[("BC","CP"),("PQ","QR"),("RA","AB")]),[r'$\dfrac{4}{3}\cdot\dfrac{\mathrm{PQ}}{\mathrm{QR}}\cdot\dfrac{2}{5}=1$ より $\dfrac{\mathrm{PQ}}{\mathrm{QR}}=\dfrac{15}{8}$',r'$\mathrm{RQ}:\mathrm{QP}=8:15$'],.8)
      +big(8,'福島太郎さんは，次の(ア)〜(ウ)のような長さのまっすぐの棒3本の端どうしを合わせて三角形を作ろうとした。ところが，一組だけ三角形が作ることができない組み合わせができてしまった。その組み合わせを，次の(ア)〜(ウ)から一つだけ選び，その根拠も述べよ。各単位はcmとする。','思・判・表')
      +'<div style="border:1.2pt solid #000;border-radius:6pt;padding:1mm 4mm">＜選択肢＞<br>　(ア) 3，4，5　　　(イ) 2，3，4　　　(ウ) 1，2，3</div>'
      +'<div style="margin:2mm 0 1mm">答　三角形が作ることできない組み合わせ '+s.blank("(ウ)")+'</div><div>＜根拠＞</div>'
      +fr(['最も長い辺の長さは，他の2辺の長さの和より小さくなければならないが，',r'(ウ)は $3=1+2$ となり，これを満たさない。'],.6,True)
      +big(9,'右の図のような四角形ABCDにおいて，次のものを求めよ。','思・判・表')+'<div style="align-self:flex-end">'+quad.svg()+'</div>'
      +q('(1)&ensp;対角線ACの長さ',[r'$\mathrm{AC}^2=4^2+1^2-2\cdot 4\cdot 1\cos 60^\circ=13$　　$\mathrm{AC}=\sqrt{13}$'])
      +q(r'(2)&ensp;$\angle\mathrm{ABC}$ の大きさ',[r'$\cos\angle\mathrm{ABC}=\dfrac{9+1-13}{2\cdot 3\cdot 1}=-\dfrac{1}{2}$　　$\angle\mathrm{ABC}=120^\circ$'])
      +q('(3)&ensp;四角形ABCDの面積 $S$',[r'$S=\dfrac{1}{2}\cdot 3\cdot 1\cdot\sin 120^\circ+\dfrac{1}{2}\cdot 4\cdot 1\cdot\sin 60^\circ=\dfrac{7\sqrt{3}}{4}$']))
    return [(L1,R1),(L2,R2)]

if __name__ == "__main__":
  build("k1_fukkou_r7_1125", "令和7年度　2学期期末考査【前段】　11/25（火）", zen)
  build("k1_fukkou_r7_1127", "令和7年度　2学期期末考査【後半】　11/27（木）", kou)
