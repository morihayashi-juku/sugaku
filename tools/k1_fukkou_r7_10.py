"""福高過去問：令和7年度 2学期中間考査（10/1 前段・10/2 後半）。 cd tools && python3 k1_fukkou_r7_10.py"""
import math
from sympy import symbols, expand, solve, sqrt, Rational as R
from k1_fukkou_lib import build
x=symbols('x')
for l,r in [((x-3)**2-2,x*x-6*x+7),(4*(x+1)**2+5,4*x*x+8*x+9),(-(x+5)**2+30,-x*x-10*x+5),(-2*(x-R(5,2))**2+R(11,2),-2*x*x+10*x-7),(-2*(x+2)**2+2,-2*x*x-8*x-6)]: assert expand(l-r)==0
assert set(solve(5*x*x+3*x-2))=={R(2,5),-1} and set(solve(2*x*x+x-3))=={1,R(-3,2)}
assert [2*t*t-5*t+3 for t in (0,1,2)]==[3,0,1]
assert round(500*math.sin(math.radians(27)))==227 and round(20*math.tan(math.radians(32))+1.7,1)==14.2

def T(px,py,t,sz=13,c="#000"): return f'<text x="{px:.1f}" y="{py:.1f}" font-size="{sz}" fill="{c}" text-anchor="middle" font-family="Noto Sans CJK JP">{t}</text>'
def L(*p,c="#000",w=1,d=""): return f'<polyline points="{" ".join(f"{a:.1f},{b:.1f}" for a,b in p)}" fill="none" stroke="{c}" stroke-width="{w}" stroke-dasharray="{d}"/>'
def graph(s,f,vx,vy,pts=(),w=170,h=140,dom=None):
    """頂点 (vx,vy) のまわりをかく。軸は問題にあり、グラフと数は こたえだけ（赤）"""
    xs=[vx-2.2,vx+2.2,0]+[p[0] for p in pts]; ys=[vy,0]+[p[1] for p in pts]
    x0,x1=min(xs)-.4,max(xs)+.4
    up=f(vx+1)>vy
    lo,hi=min(ys),max(ys); span=max(hi-lo,4)
    y0,y1=(lo-1.2, max(hi,vy+4)+.8) if up else (min(lo,vy-5)-.8, hi+1.4)
    X=lambda t:10+(t-x0)/(x1-x0)*(w-20); Y=lambda t:10+(y1-t)/(y1-y0)*(h-20)
    b=L((4,Y(0)),(w-4,Y(0)))+L((X(0),h-4),(X(0),4))+L((w-9,Y(0)-3),(w-4,Y(0)),(w-9,Y(0)+3))+L((X(0)-3,9),(X(0),4),(X(0)+3,9))+T(w-6,Y(0)+14,"x")+T(X(0)-9,12,"y")+T(X(0)-8,Y(0)+13,"O")
    if s.ans:
        a,z=dom or (x0,x1)
        cur=lambda a,z:[(X(t),Y(f(t))) for t in [a+(z-a)*i/80 for i in range(81)] if y0<=f(t)<=y1]
        if dom: b+=L(*cur(x0,x1),c="#d40000",d="3 3")
        b+=L(*cur(a,z),c="#d40000",w=1.6)
        for px,py in [(vx,vy),*pts]:
            b+=L((X(px),Y(0)),(X(px),Y(py)),(X(0),Y(py)),c="#d40000",d="2 3")+f'<circle cx="{X(px):.1f}" cy="{Y(py):.1f}" r="2.5" fill="#d40000"/>'
            if px: b+=T(X(px),Y(0)+(13 if py>=0 else -4),f"{px:g}",12,"#d40000")
            if py: b+=T(X(0)+(-10 if px>0 else 10),Y(py)+4,f"{py:g}".replace("-","−"),12,"#d40000")
    return f'<svg width="{w}" height="{h}" style="flex:none">{b}</svg>'
def gq(s,n,eq,f,v,ax,pts):
    t=lambda h,val:f'<tr><td style="width:14mm">{h}</td><td style="width:34mm">{s.red(val)}</td></tr>'
    return (s.sub(f'({n})&ensp;${eq}$')+'<div class="free" style="display:flex;justify-content:space-between;align-items:center">'
        +f'<table class="ans" style="width:auto">{t("頂点",f"点 $({v[0]},\\ {v[1]})$")}{t("軸",f"$x={ax}$")}</table>'+graph(s,f,v[0],v[1],pts)+'</div>')
NOTE='<p style="margin-left:0">「答えのみ」以外の問題は必ず途中式を書くこと。答案は必ず枠内に記入せよ。計算スペースが足りない場合は，答案用紙の裏面を使用しても良い。ただし，裏面および枠外は採点対象としないので注意すること。</p>'

def zen(s):
    q,sub,big,fr,tb=s.q,s.sub,s.big,s.free,s.table
    L1=(NOTE+big(1,'次の各問いに答え，解答欄に<u>答えのみ</u>記入せよ。','知・技 各3点×9問=27点')
      +sub('(1)&ensp;横が縦より2cm長い長方形について，縦の長さを $x$ cm，面積を $y$ cm² とするとき<br>　① $x$ と $y$ の関係式を求めよ。　② $x$ の定義域を求めよ。')
      +sub('(2)&ensp;2次関数 $f(x)=x^2-2x+1$ において，次の値を求めよ。<br>　① $f(3)$　　② $f(-2)$　　③ $f(a+1)$')
      +sub('(3)&ensp;次の2次式を平方完成せよ。<br>　① $x^2-6x+7$　　② $4x^2+8x+9$<br>　③ $-x^2-10x+5$　　④ $-2x^2+10x-7$')+'<div style="flex:1"></div>'
      +tb([("(1)",[("①","$y=x(x+2)$"),("②",r"$x\gt 0$")]),("(2)",[("①","$4$"),("②","$9$"),("③","$a^2$")]),("(3)",[("①","$(x-3)^2-2$")]),("(3)",[("②","$4(x+1)^2+5$")]),("(3)",[("③","$-(x+5)^2+30$")]),("(3)",[("④",r"$-2\left(x-\dfrac{5}{2}\right)^2+\dfrac{11}{2}$")])]))
    h='次の2次関数の頂点と軸を求め，グラフをかけ。'
    R1=(big(2,h,'知・技 各6点')+gq(s,1,"y=2x^2-1",lambda t:2*t*t-1,(0,-1),0,[(1,1)])+gq(s,2,"y=-x^2-2",lambda t:-t*t-2,(0,-2),0,[(1,-3)])
      +big(3,h,'知・技 各6点')+gq(s,1,"y=2(x-1)^2",lambda t:2*(t-1)**2,(1,0),1,[(0,2)])+gq(s,2,"y=-2(x+2)^2",lambda t:-2*(t+2)**2,(-2,0),-2,[(0,-8)])
      +big(4,h,'知・技 各6点')+gq(s,1,"y=2(x-2)^2-1",lambda t:2*(t-2)**2-1,(2,-1),2,[(0,7)])+gq(s,2,"y=-2x^2-8x-6",lambda t:-2*t*t-8*t-6,(-2,2),-2,[(0,-6)]))
    def mm(t,lines,g,grow=1):
        body='<div class="work red">'+"".join(f"<div>{l}</div>" for l in lines)+'</div>' if s.ans else '<div></div>'
        return sub(t)+f'<div class="free bx" style="flex-grow:{grow};display:flex;flex-direction:column">{body}<div style="align-self:flex-end">{g if s.ans else ""}</div></div>'
    h5='次の2次関数に最大値，最小値があれば，それを求めよ。'
    L2=(big(5,h5,'思・判・表 各4点')+mm('(1)&ensp;$y=2(x-3)^2+4$',['$x=3$ で最小値 $4$','最大値はない'],graph(s,lambda t:2*(t-3)**2+4,3,4))
      +mm('(2)&ensp;$y=-(x+1)^2-3$',['$x=-1$ で最大値 $-3$','最小値はない'],graph(s,lambda t:-(t+1)**2-3,-1,-3,[(0,-4)]))
      +big(6,h5,'思・判・表 4点')+mm('$y=x^2-4x+3$',['$y=(x-2)^2-1$','$x=2$ で最小値 $-1$，最大値はない'],graph(s,lambda t:(t-2)**2-1,2,-1,[(0,3)]),1.3)
      +big(7,'次の関数の最大値，最小値を求めよ。','思・判・表 各6点')+mm(r'(1)&ensp;$y=x^2-6x+10\quad(1\leqq x\leqq 4)$',['$y=(x-3)^2+1$','$x=1$ で最大値 $5$，$x=3$ で最小値 $1$'],graph(s,lambda t:(t-3)**2+1,3,1,[(1,5),(4,2)],dom=(1,4)),1.4))
    R2=(mm(r'(2)&ensp;$y=-2x^2+12x-10\quad(1\leqq x\leqq 2)$',['$y=-2(x-3)^2+8$','$x=2$ で最大値 $6$，$x=1$ で最小値 $0$'],graph(s,lambda t:-2*(t-3)**2+8,3,8,[(1,0),(2,6)],dom=(1,2)),1.2)
      +big(8,'次の条件を満たす放物線をグラフにもつ2次関数を求めよ。','')
      +q('(1)&ensp;頂点が点 $(1,\\ -2)$ で，点 $(2,\\ -3)$ を通る。　&lt;思・判・表 6点&gt;',['$y=a(x-1)^2-2$ とおく','$-3=a-2$ より $a=-1$','$y=-(x-1)^2-2$'],1.3,True)
      +q('(2)&ensp;次の3点 $(0,3),\\ (1,0),\\ (2,1)$ を通る　&lt;思・判・表 7点&gt;',['$y=ax^2+bx+c$ とおく','$c=3,\\ a+b+c=0,\\ 4a+2b+c=1$','$a=2,\\ b=-5$','$y=2x^2-5x+3$'],1.7,True))
    return [(L1,R1),(L2,R2)]

def trig(a,b):
    r="".join(f'<tr><td>{t}°</td><td>{math.sin(math.radians(t)):.4f}</td><td>{math.cos(math.radians(t)):.4f}</td><td>{math.tan(math.radians(t)):.4f}</td></tr>' for t in range(a,b+1))
    return f'<table class="trig" style="font-size:10.5pt;line-height:1.15"><tr><td>角</td><td>sin</td><td>cos</td><td>tan</td></tr>{r}</table>'
def svg(w,h,b): return f'<svg width="{w}" height="{h}" style="flex:none">{b}</svg>'
def kou(s):
    q,sub,big,fr,tb=s.q,s.sub,s.big,s.free,s.table
    par=[(40+i*2,20+0) for i in range(0)]
    cur=lambda a,z:[(30+(t+2)*34, 110-(t*t-3*t-5)*10.5) for t in [a+(z-a)*i/60 for i in range(61)]]
    r1,r2=(3-math.sqrt(29))/2,(3+math.sqrt(29))/2
    g=L((15,110),(300,110))+L((294,107),(300,110),(294,113))+T(306,114,"x")+L(*cur(-2.0,5.0),d="3 3")+T(255,16,"y = x² − 3x − 5",12)
    if s.ans: g+=L(*cur(-2.0,r1),c="#d40000",w=2.4)+L(*cur(r2,5.0),c="#d40000",w=2.4)+T(160,72,"実線（x軸より上の部分）",12,"#d40000")
    L1=(big(1,'次の問いに答えよ。途中式は書かなくてよい。','知・技')
      +sub(r'(1)&ensp;次の2次方程式を解け。<br>　ⅰ）$x^2-9x+18=0$　　ⅱ）$x^2-3x=0$<br>　ⅲ）$2x^2+x-3=0$　　ⅳ）$x^2-2x-4=0$')
      +sub(r'(2)&ensp;次の2次方程式の実数解の個数を調べよ。<br>　ⅰ）$9x^2-6x+1=0$　　ⅱ）$x^2+3x+6=0$')
      +sub(r'(3)&ensp;次の2次関数のグラフと $x$ 軸の共有点の $x$ 座標をそれぞれ求めよ。<br>　ⅰ）$y=5x^2+3x-2$　ⅱ）$y=-x^2+8x-16$　ⅲ）$y=2x^2-6$')
      +sub(r'(4)&ensp;次の2次関数のグラフと $x$ 軸の共有点の個数はそれぞれ何個か。<br>　ⅰ）$y=2x^2-8x+8$　　ⅱ）$y=-2x^2-7x-3$')
      +sub(r'(5)&ensp;2次不等式 $x^2-3x-5\gt 0$ …① の解は，2次関数 $y=x^2-3x-5$ のグラフと $x$ 軸を境界線とする範囲（領域）を調べることによって求めることができる。今，このグラフが $x$ 軸と異なる2点で交わることが分かっているとき，①の解となる範囲は下図のグラフのどの部分か。この問題のみ，下図に示せ。（共有点の $x$ 座標は必要ない。）')
      +'<div style="border:1pt solid #000;align-self:center">'+svg(320,185,g)+'</div><div style="flex:1"></div><div>＜解答欄＞</div>'
      +tb([("(1)",[("ⅰ)","$x=3,\\ 6$"),("ⅱ)","$x=0,\\ 3$")]),("(1)",[("ⅲ)",r"$x=1,\ -\dfrac{3}{2}$"),("ⅳ)",r"$x=1\pm\sqrt{5}$")]),("(2)",[("ⅰ)","1個"),("ⅱ)","0個")]),("(3)",[("ⅰ)",r"$x=-1,\ \dfrac{2}{5}$"),("ⅱ)","$x=4$"),("ⅲ)",r"$x=\pm\sqrt{3}$")]),("(4)",[("ⅰ)","1個"),("ⅱ)","2個")])])
      +big(2,'下の表の空欄(1)〜(4)に適する数値を分数値で全て埋めよ。','知・技')
      +r'<table class="trig" style="margin:1mm 0"><tr><td>$A$</td><td>$30^\circ$</td><td>$45^\circ$</td><td>$60^\circ$</td></tr><tr><td>$\sin A$</td><td>(1)</td><td>$\frac{1}{\sqrt{2}}$</td><td>(2)</td></tr><tr><td>$\cos A$</td><td>$\frac{\sqrt{3}}{2}$</td><td>(3)</td><td>$\frac{1}{2}$</td></tr><tr><td>$\tan A$</td><td>(4)</td><td>$1$</td><td>$\sqrt{3}$</td></tr></table>'
      +tb([("",[("(1)",r"$\frac{1}{2}$"),("(2)",r"$\frac{\sqrt{3}}{2}$"),("(3)",r"$\frac{1}{\sqrt{2}}$"),("(4)",r"$\frac{1}{\sqrt{3}}$")])]))
    t1=L((20,120),(130,120),(130,15),(20,120))+L((120,120),(120,110),(130,110))+T(12,124,"A")+T(139,14,"B")+T(139,128,"C")+T(60,62,"√13")+T(140,70,"3")+T(75,136,"2")
    t2=L((20,15),(20,95),(215,95),(20,15))+L((20,85),(30,85),(30,95))+T(11,13,"B")+T(11,108,"C")+T(226,99,"A")+T(10,60,"5")+T(125,48,"13")+T(115,112,"12")
    R1=(big(3,'次の問いに答えよ。途中式は書かなくてよい。','知・技')+sub(r'(1)&ensp;以下の図において，$\sin A,\ \cos A,\ \tan A$ の値をそれぞれ求めよ。')
      +'<div class="row3" style="margin:0"><span>ⅰ）</span>'+svg(150,140,t1)+'<span>ⅱ）</span>'+svg(235,120,t2)+'</div>'
      +sub('(2)&ensp;下の表は，三角比の表の一部である。(2)は下表を用いて答えよ。')+trig(0,14)
      +sub(r'ⅰ）$\sin 11^\circ,\ \tan 7^\circ$ の値をそれぞれ答えよ。<br>ⅱ）$\cos A=0.9903$ を満たす角 $A$ の大きさを求めよ。')+'<div>＜解答欄＞</div>'
      +tb([("(1)ⅰ",[("sin",r"$\frac{3}{\sqrt{13}}$"),("cos",r"$\frac{2}{\sqrt{13}}$"),("tan",r"$\frac{3}{2}$")]),("(1)ⅱ",[("sin",r"$\frac{5}{13}$"),("cos",r"$\frac{12}{13}$"),("tan",r"$\frac{5}{12}$")]),("(2)ⅰ",[("sin",r"$0.1908$"),("tan","$0.1228$")]),("(2)ⅱ",[("A",r"$8^\circ$")])])
      +'<p style="margin-left:0">↓本紙の残りの欄は，1〜3の途中計算スペースに用いてよい。採点には加えない。</p>'+fr(grow=1))
    L2=('<p style="margin-left:0">※ 4以降は途中式・途中過程も書くこと。採点対象に入る。</p>'
      +big(4,'2次方程式 $x^2-4mx+1=0$ について，異なる2つの実数解をもつとき，定数 $m$ の値の範囲を求めよ。','思・判・表')
      +fr([r'$D=16m^2-4\gt 0$',r'$m\lt -\dfrac{1}{2},\ \ \dfrac{1}{2}\lt m$'])
      +big(5,'2次関数 $y=x^2+3x+2m$ のグラフが $x$ 軸と接するとき，定数 $m$ の値を求めよ。','思・判・表')+fr([r'$D=9-8m=0$',r'$m=\dfrac{9}{8}$'])
      +big(6,'次の2次不等式を解け。','思・判・表')
      +q(r'(1)&ensp;$(x+1)(x-3)\lt 0$',[r'$-1\lt x\lt 3$'])+q(r'(2)&ensp;$-3x^2+2x+5\geqq 0$',[r'$(3x-5)(x+1)\leqq 0$',r'$-1\leqq x\leqq\dfrac{5}{3}$'])
      +q(r'(3)&ensp;$x^2-4x+2\geqq 0$',[r'$x\leqq 2-\sqrt{2},\ \ 2+\sqrt{2}\leqq x$'])+q(r'(4)&ensp;$x^2-8x+16\leqq 0$',[r'$(x-4)^2\leqq 0$　　$x=4$']))
    slope=L((20,100),(270,100),(270,15),(20,100))+L((260,100),(260,90),(270,90))+f'<path d="M20,100 Q120,5 270,15" fill="none" stroke="#000" stroke-dasharray="4 3"/>'+T(135,32,"500m")+T(10,106,"A")+T(280,14,"B")+T(280,106,"C")+T(80,95,"27°")
    tree=L((10,115),(250,115))+L((30,115),(30,85),(215,85))+L((30,85),(215,15),(215,115))+f'<ellipse cx="215" cy="48" rx="20" ry="33" fill="#ccc" stroke="#000"/>'+T(75,81,"32°",12)+T(52,104,"1.7m",12)+T(26,130,"Q")+T(220,130,"P")+T(226,14,"B")+T(120,130,"20m",12)
    R2=(q(r'(5)&ensp;$x^2-5x+9\gt 0$',[r'$\left(x-\dfrac{5}{2}\right)^2+\dfrac{11}{4}\gt 0$',r'すべての実数'],1)
      +big(7,'下の表は，三角比の表の一部である。本問は下表を用いて答えよ。','思・判・表')+trig(25,35)
      +sub(r'(1)&ensp;右図のように，傾斜角が $27^\circ$ の坂道を500m進むとき，標高は何m高くなるか。ただし，小数第1位を四捨五入して求めよ。')+'<div style="align-self:flex-end">'+svg(290,110,slope)+'</div>'
      +fr([r'$500\sin 27^\circ=500\times 0.4540=227$　　227m'])
      +sub(r'(2)&ensp;木の根もと P から水平に20m離れた地点 Q に立って木の先端 B を見上げると，見上げる角度が $32^\circ$ であった。目の高さを1.7mとすると，木の高さは何mか。小数第2位を四捨五入して求めよ。')+'<div style="align-self:flex-end">'+svg(265,135,tree)+'</div>'
      +fr([r'$20\tan 32^\circ+1.7=20\times 0.6249+1.7=14.198$　　約14.2m'],1.2))
    return [(L1,R1),(L2,R2)]

if __name__ == "__main__":
  build("k1_fukkou_r7_1001", "令和7年度　2学期中間考査【前段】　10/1（水）", zen)
  build("k1_fukkou_r7_1002", "令和7年度　2学期中間考査【後半】　10/2（木）", kou)
