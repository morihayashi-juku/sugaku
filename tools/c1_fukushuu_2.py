"""中1の復習（方程式まで・文字式まで）：4ページ・各8問 ＋ こたえは別紙2ページ（12/24）

  cd tools && python3 c1_fukushuu_2.py

出力：pdf/c1_fukushuu_houteishiki(.pdf・_ans.pdf)、pdf/c1_fukushuu_mojishiki(.pdf・_ans.pdf)
途中式と答えは、出力の前に数を入れて全部確かめる（合わなければ止まる）。別パターンは SETS の数を変える。
日本語の字は Noto Sans CJK JP。入っていない環境では npm install @fontsource/noto-sans-jp katex。
"""
import base64
import re
from fractions import Fraction
from pathlib import Path

from texlib import doc, tex, write_pdfs


def font_css():
    r = ""
    for w in (400, 700):
        f = Path.cwd() / f"node_modules/@fontsource/noto-sans-jp/files/noto-sans-jp-japanese-{w}-normal.woff2"
        if f.exists():
            r += ("@font-face{font-family:'Noto Sans JP';font-weight:%d;src:url(data:font/woff2;base64,%s)}"
                  % (w, base64.b64encode(f.read_bytes()).decode()))
    return r


# (kind, text, tex, steps, ans, unit) kind: e=式の計算 q=方程式 v=式の値 w=文章
def e(t,s,a):return dict(k='e',t=t,s=s,a=a)
def q(t,s,a,txt=None,ans=None):return dict(k='q',t=t,s=s,a=a,txt=txt,ans=ans)
def v(x,t,s,a):return dict(k='v',t=t,s=s,a=a,x=x,txt=f'$x={x}$ のとき、$'+t+'$ の値')
def w(txt,a,u=''):return dict(k='w',txt=txt,a=a,s=[],u=u)
F=r'\frac{%s}{%s}'
f=lambda a,b:F%(a,b)
X=r'\times ';D=r'\div '
SETS={
'houteishiki':('中1の復習（方程式まで）',[
 ('正負の数','( ) をはずしてから計算する。かけ算・わり算は、$-$ が1つなら答えは $-$、2つなら $+$。$\\times\\div$ は $+-$ より先。',[
  e('(-6)+(+2)',['-6+2'],'-4'),
  e('(-5)-(-8)',['-5+8'],'3'),
  e('-8+5-3',['5-8-3','5-11'],'-6'),
  e('-'+f(1,2)+'+'+f(1,3),['-'+f(3,6)+'+'+f(2,6)],'-'+f(1,6)),
  e('(-7)'+X+'(-3)',['+(7'+X+'3)'],'21'),
  e('(+36)'+D+'(-9)',['-(36'+D+'9)'],'-4'),
  e('(-4)^2',['(-4)'+X+'(-4)'],'16'),
  e('10+(-4)'+X+'3',['10-12'],'-2')]),
 ('文字式','同じ文字の項どうし、数どうしをまとめる。$-(\\ \\ )$ をはずすときは、中の符号が全部変わる。例 $-(3x-4)=-3x+4$',[
  e('a'+X+'(-4)',[],'-4a')|{'pre':'$\\times$ を使わずに表しなさい。'},
  v('-3','2x+5',['2'+X+'(-3)+5','-6+5'],'-1'),
  e('7x-2x',['(7-2)x'],'5x'),
  e('-3a+8-2a-5',['-3a-2a+8-5'],'-5a+3'),
  e('4(2x-3)',['4'+X+'2x-4'+X+'3'],'8x-12'),
  e('(5x+2)-(3x-4)',['5x+2-3x+4','5x-3x+2+4'],'2x+6'),
  e('(12x-8)'+D+'4',[f('12x',4)+'-'+f(8,4)],'3x-2'),
  e('3(x+2)+2(x-5)',['3x+6+2x-10','3x+2x+6-10'],'5x-4')]),
 ('方程式の基本','文字の項を左、数を右に移項する（移項すると符号が変わる）→ 最後に $x$ の前の数でわる。例 $2x+1=7\\ \\to\\ 2x=7-1\\ \\to\\ 2x=6\\ \\to\\ x=3$',[
  q('x-5=3',['x=3+5'],'8'),
  q('x+9=4',['x=4-9'],'-5'),
  q('-3x=18',['x=18'+D+'(-3)'],'-6'),
  q(f('x',4)+'=3',['x=3'+X+'4'],'12'),
  q('3x+2=17',['3x=17-2','3x=15'],'5'),
  q('7x=4x-9',['7x-4x=-9','3x=-9'],'-3'),
  q('5x-4=2x+8',['5x-2x=8+4','3x=12'],'4'),
  q('6-2x=14',['-2x=14-6','-2x=8'],'-4')]),
 ('いろいろな方程式','( ) は先にはずす。分数があるときは、両辺に分母の公倍数をかけて分数をなくす。$x$ の前の数でわりきれないときは、答えを分数にする。',[
  q('7x=4',['x=4'+D+'7'],f(4,7)),
  q('4x+1=7',['4x=7-1','4x=6','x='+f(6,4)],f(3,2)),
  q('3(x-2)=9',['3x-6=9','3x=9+6','3x=15'],'5'),
  q('2(x+4)=5x-1',['2x+8=5x-1','2x-5x=-1-8','-3x=-9'],'3'),
  q(f('x',2)+'+1=4',['x+2=8','x=8-2'],'6')|{'note':'両辺に2をかける'},
  q(f('x',2)+'='+f('x',3)+'+2',['3x=2x+12','3x-2x=12'],'12')|{'note':'両辺に6をかける'},
  q('4x-7=17',['4x=17+7','4x=24'],'6','ある数 $x$ を4倍して7をひくと、17になります。方程式をつくって、$x$ の値を求めなさい。'),
  q('120x+80=680',['120x=680-80','120x=600','x=5'],'5','1個120円のりんごを何個かと、80円の袋を1枚買うと、代金は680円でした。りんごは何個買いましたか。',ans='5 個')|{'note':'りんごを $x$ 個とする'}])]),
'mojishiki':('中1の復習（文字式まで）',[
 ('四則と分数の計算','$\\times\\div$ が先、( ) があれば ( ) の中が先。分母がちがう分数のたし算・ひき算は通分する。分数のわり算は、わる数を逆数にしてかける。',[
  e('18-6'+X+'2',['18-12'],'6'),
  e('(15-7)'+X+'3',['8'+X+'3'],'24'),
  e('20'+D+'5+3'+X+'4',['4+12'],'16'),
  e(f(3,5)+'+'+f(1,5),[],f(4,5)),
  e(f(1,2)+'+'+f(1,5),[f(5,10)+'+'+f(2,10)],f(7,10)),
  e(f(5,6)+'-'+f(1,2),[f(5,6)+'-'+f(3,6),f(2,6)],f(1,3)),
  e(f(3,8)+X+'4',[f(3,8)+X+f(4,1),f(12,8)],f(3,2)),
  e(f(4,5)+D+'2',[f(4,5)+X+f(1,2),f(4,10)],f(2,5))]),
 ('正負の数','たし算・ひき算は ( ) をはずしてから計算する。かけ算・わり算は、$-$ が1つなら答えは $-$、2つなら $+$。例 $(-2)-(-5)=-2+5=3$',[
  e('(+7)+(-3)',['7-3'],'4'),
  e('(-2)+(-6)',['-2-6'],'-8'),
  e('(-9)-(-4)',['-9+4'],'-5'),
  e('3-8+2',['3+2-8','5-8'],'-3'),
  e('(-5)'+X+'(+6)',['-(5'+X+'6)'],'-30'),
  e('(-28)'+D+'(-7)',['+(28'+D+'7)'],'4'),
  e('(-3)^2',['(-3)'+X+'(-3)'],'9'),
  e('7+(-2)'+X+'5',['7-10'],'-3')]),
 ('文字式の表し方と式の値','$\\times$ は書かない。数は文字の前に書く。わり算は分数の形にする。式の値は、文字のところに数を入れて計算する（負の数は ( ) をつける）。',[
  e('x'+X+'6',[],'6x')|{'pre':'$\\times$ を使わずに表しなさい。'},
  e('a'+X+'(-1)',[],'-a')|{'pre':'$\\times$ を使わずに表しなさい。'},
  e('y'+X+'y'+X+'3',[],'3y^2')|{'pre':'$\\times$ を使わずに表しなさい。'},
  e('x'+D+'5',[],f('x',5))|{'pre':'$\\div$ を使わずに表しなさい。'},
  w('1本90円の鉛筆を $a$ 本買ったときの代金を、文字式で表しなさい。','90a',' 円'),
  w('1000円出して、$x$ 円の本を1冊買ったときのおつりを、文字式で表しなさい。','1000-x',' 円'),
  v('4','3x-5',['3'+X+'4-5','12-5'],'7'),
  v('-2','5x+1',['5'+X+'(-2)+1','-10+1'],'-9')]),
 ('文字式の計算','同じ文字の項どうし、数どうしをまとめる。( ) の前の数は、中の全部にかける。$-(\\ \\ )$ をはずすときは、中の符号が全部変わる。',[
  e('4x+2x',['(4+2)x'],'6x'),
  e('3a-8a',['(3-8)a'],'-5a'),
  e('6x+5-2x-1',['6x-2x+5-1'],'4x+4'),
  e('5x'+X+'(-3)',['5'+X+'(-3)'+X+'x'],'-15x'),
  e('12x'+D+'4',[f('12x',4)],'3x'),
  e('5(x-2)',['5'+X+'x-5'+X+'2'],'5x-10'),
  e('(3x+4)+(2x-7)',['3x+4+2x-7','3x+2x+4-7'],'5x-3'),
  e('(6x+5)-(2x+3)',['6x+5-2x-3','6x-2x+5-3'],'4x+2')])])}


def py(t):
    while r'\frac' in t: t=re.sub(r'\\frac\{([^{}]*)\}\{([^{}]*)\}',r'((\1)/(\2))',t)
    t=t.replace(r'\times','*').replace(r'\div','/').replace('^','**').replace(' ','')
    t=re.sub(r'(?<=[\dxay)])(?=[xay(])',r'*',t)
    return re.sub(r'(?<!\*\*)\b(\d+)\b|(?<=\*)(?<!\*\*)(\d+)',lambda m:f'Q({m.group(0)})',t)
def ev(t,n):return eval(py(t),{'Q':Fraction,'x':n,'a':n,'y':n})
n=0
for key,(title,pages) in SETS.items():
  for _,_,ps in pages:
    assert len(ps)==8
    for p in ps:
      n+=1
      if p['k']=='e':
        for z in map(Fraction,(2,7,-5)):
          assert all(ev(s,z)==ev(p['t'],z) for s in p['s']+[p['a']]),p
      if p['k']=='v':
        z=Fraction(p['x']);assert all(ev(s,z)==ev(p['t'],z) for s in p['s']+[p['a']]),p
      if p['k']=='q':
        z=ev(p['a'],0) if 'frac' in p['a'] else Fraction(p['a'])
        for s in [p['t']]+p['s']:
          l,r=s.split('=');g=lambda u:ev(l,u)-ev(r,u)
          assert g(z)==0 and g(z+1)!=0,(p,s)
print('checked',n)
C=[chr(0x2460+i) for i in range(20)]+[chr(0x3251+i) for i in range(12)]
css='''
@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;font-family:'Noto Sans JP','Noto Sans CJK JP';color:#111}
.pg{width:210mm;height:296.8mm;padding:14mm 15mm 12mm;page-break-after:always;display:flex;flex-direction:column;overflow:hidden}
.pg:last-child{page-break-after:auto}
h1{font-size:15pt;margin:0;line-height:1.3}.sub{display:flex;justify-content:space-between;font-size:10.5pt;border-bottom:1.5px solid #111;padding-bottom:2.5mm;align-items:flex-end}
.nm span{display:inline-block;border-bottom:1px solid #111;width:42mm;margin:0 4mm 0 2mm}.nm span+span{width:20mm;text-align:right;margin:0}
.tip{background:#f0f0f0;border-radius:5px;padding:2.5mm 4mm;margin:3mm 0;font-size:9.5pt;line-height:1.75}
.g{flex:1;display:grid;grid-template-columns:1fr 1fr;grid-template-rows:repeat(4,1fr);grid-auto-flow:column;min-height:0}
.c{border-bottom:1px solid #bbb;margin-right:7mm;padding-top:3.5mm;position:relative}.c:nth-child(n+5){margin:0 0 0 7mm}
.c:nth-child(4n){border-bottom:0}.g{background:linear-gradient(#999,#999) center/1px 100% no-repeat}
.p{display:flex;gap:2.5mm;font-size:10.5pt;line-height:1.7}.p .katex{font-size:1.1em}.p .big .katex{font-size:14.5pt}.no{font-family:IPAGothic,'Noto Sans CJK JP';font-size:13pt;line-height:1.35}
.an{position:absolute;right:0;bottom:3.5mm;font-size:10.5pt}.an i{display:inline-block;width:32mm;border-bottom:1px solid #111;margin-left:2mm;text-align:right;font-style:normal}
.a h2{font-size:12pt;border-left:3px solid #111;padding-left:2.5mm;margin:5mm 0 2mm;line-height:1.3}
.ag{display:grid;grid-template-columns:1fr 1fr;grid-template-rows:repeat(4,auto);grid-auto-flow:column;column-gap:8mm}
.ac{border-bottom:1px solid #ccc;padding:2.2mm 0;font-size:9.5pt;line-height:1.6;display:flex;gap:2mm}.ac .no{font-size:11pt}
.st{display:inline-block;margin-left:1.5mm}.tip .katex{display:inline-block}.ac{line-height:2.5!important;padding:1.2mm 0!important}.ac .no{line-height:2.1!important}.nt{color:#555;font-size:8.5pt;margin-right:2mm}.r{color:#c8001e;font-weight:700}.katex{font-size:1.12em}
'''
out={}
for key,(title,pages) in SETS.items():
  h='';ans='';N=0
  for i,(sub,tip,ps) in enumerate(pages):
    cells='';ac=''
    for p in ps:
      c=C[N];N+=1
      T=lambda s:f'${s}$'
      if p['k']=='e':
        q=(p['pre']+'<br>' if p.get('pre') else '')+f'<span class=big>{T(p["t"])}</span>'
        a=T(p['t'])+''.join(f'<span class=st>{T("="+s)}</span>' for s in p['s'])
        fin=T('='+p['a'])
      elif p['k']=='q':
        q=p['txt'] or f'<span class=big>{T(p["t"])}</span>'
        a=('<span class=nt>（'+p['note']+'）</span>' if p.get('note') else '')+T(p['t'])+''.join(f'<span class=st>→ {T(s)}</span>' for s in p['s'])
        fin='→ '+(p['ans'] or T('x='+p['a']))
      elif p['k']=='v':
        q=p['txt']+'を求めなさい。';a=p['txt']+''.join(f'<span class=st>{T("="+s) if j else "→ "+T(s)}</span>' for j,s in enumerate(p['s']));fin=T('='+p['a'])
      else: q=p['txt'];a='';fin=T(p['a'])+p['u']
      unit='円' if p.get('u') else '個' if p.get('ans') else ''
      cells+=f'<div class=c><div class=p><span class=no>{c}</span><div>{q}</div></div><div class=an>答え<i>{unit}&nbsp;</i></div></div>'
      ac+=f'<div class=ac><span class=no>{c}</span><div>{a}<span class="{"st " if a else ""}r">{fin}</span></div></div>'
    h+=f'<div class="page pg"><h1>{title} その{i+1}</h1><div class=sub><span>{sub}</span><span class=nm>名前<span></span><span>/ 8</span></span></div><div class=tip>{tip}</div><div class=g>{cells}</div></div>'
    if i%2==0: ans+=f'<div class="page pg a"><h1>{title} <span class=r>こたえ</span></h1><div class=sub>（{i//2+1}/2）</div>'
    ans+=f'<h2>その{i+1}　{sub}</h2><div class=ag>{ac}</div>'
    if i%2: ans+='</div>'
  out[f'c1_fukushuu_{key}']=h;out[f'c1_fukushuu_{key}_ans']=ans

def body(h):
    """本文の $…$ を KaTeX の式にする"""
    return re.sub(r"\$([^$]+)\$", lambda m: tex(m.group(1).replace(r"\frac", r"\dfrac")), h)


if __name__ == "__main__":
    write_pdfs([(doc(css + font_css(), body(h)), name + ".pdf") for name, h in out.items()])
