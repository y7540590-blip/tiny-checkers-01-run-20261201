import json,os,sys,time,urllib.request as u
E=os.environ.get
U=E("MAKEFUN_ENV_URL")or sys.exit("no env")
F="abcdefgh"
N=["%s%d"%(F[(i%4)*2+i//4%2],i//4+1)for i in range(32)]
T=[]
for i in range(32):
 r,f=i//4,(i%4)*2+i//4%2;q=[]
 for a,b in((r+1,f-1),(r+1,f+1),(r-1,f-1),(r-1,f+1)):q.append(a*4+(b-a%2)//2 if 0<=a<8 and 0<=b<8 and b%2==a%2 else -1)
 T.append(tuple(q))
PS=[4*(i//4)+(6 if i<4 else 0)for i in range(32)]
KC=[3 if 8<=i<24 else 0 for i in range(32)]
TT={}
NN=0
LIM=15000
class X(Exception):pass
def bt(x):
 while x:
  y=x&-x;yield y.bit_length()-1;x^=y
def gn(om,ok,em,ek,up):
 oc=om|ok|em|ek;out=[];qt=[]
 def jp(s,man,a,b,c,d,pa,cp):
  ds=(0,1)if man and up else(2,3)if man else(0,1,2,3)
  f=0
  for r in ds:
   m=T[s][r]
   if m<0:continue
   l=T[m][r]
   if l>=0 and((c|d)>>m)&1 and not((a|b|c|d)>>l)&1:
    f=1
    if man and((up and l>=28)or(not up and l<4)):out.append((pa+(l,),cp|(1<<m)));continue
    na,nb=(a&~(1<<s)|(1<<l),b)if man else(a&~(1<<s),b&~(1<<s)|(1<<l))
    jp(l,man,na,nb,c&~(1<<m),d&~(1<<m),pa+(l,),cp|(1<<m))
  if not f and cp:out.append((pa,cp))
 for s in bt(om|ok):
  jp(s,bool((om>>s)&1),om,ok,em,ek,(s,),0)
  man=bool((om>>s)&1);ds=(0,1)if man and up else(2,3)if man else(0,1,2,3)
  for r in ds:
   l=T[s][r]
   if l>=0 and not(oc>>l)&1:qt.append(((s,l),0))
 return out or qt
def ap(om,ok,em,ek,up,mv):
 pa,cp=mv;s,e=pa[0],pa[-1];man=bool((om>>s)&1)
 om&=~(1<<s);ok&=~(1<<s);em&=~cp;ek&=~cp
 if man and not((up and e>=28)or(not up and e<4)):om|=1<<e
 else:ok|=1<<e
 return em,ek,om,ok
def ev(b,B,w,W):
 s=100*(b.bit_count()-w.bit_count())+175*(B.bit_count()-W.bit_count())
 for i in bt(b):s+=PS[i]
 for i in bt(w):s-=PS[31-i]
 for i in bt(B):s+=KC[i]
 for i in bt(W):s-=KC[i]
 p=(b|B|w|W).bit_count()
 if p<=8:s+=s//3
 return s
def sr(om,ok,em,ek,up,d,a,be,pl,q):
 global NN;NN+=1
 if NN>LIM:raise X
 if q>=40:return 0
 k=(om,ok,em,ek,up);t=TT.get(k)
 if t and t[0]>=d:
  if t[2]==0:return t[1]
  if t[2]==1 and t[1]>=be:return t[1]
  if t[2]==2 and t[1]<=a:return t[1]
 mv=gn(om,ok,em,ek,up)
 if not mv:return-9999+pl
 if d<=0 and not mv[0][1]:return ev(om,ok,em,ek)if up else-ev(em,ek,om,ok)
 def rk(m):
  p,c=m;e=p[-1];s=c.bit_count()*10
  if(om>>p[0])&1:s+=5*((up and e>=28)or(not up and e<4))+(e//4 if up else 7-e//4)
  return s
 mv.sort(key=rk,reverse=True)
 if t and t[3] in mv:mv.remove(t[3]);mv.insert(0,t[3])
 a0=a;bs=-10000;bm=mv[0]
 for m in mv:
  nm=ap(om,ok,em,ek,up,m)
  v=-sr(nm[0],nm[1],nm[2],nm[3],not up,d-1,-be,-a,pl+1,0 if m[1] else q+1)
  if v>bs:bs=v;bm=m
  if bs>a:a=bs
  if a>=be:break
 fl=1 if bs>=be else 2 if bs<=a0 else 0
 if len(TT)<150000:TT[k]=(d,bs,fl,bm)
 return bs
def ch(p,lg):
 global NN
 b=B=w=W=0
 for i,c in enumerate(p.split()[0]):
  if c=="b":b|=1<<i
  elif c=="B":B|=1<<i
  elif c=="w":w|=1<<i
  elif c=="W":W|=1<<i
 f=p.split();up=f[1]=="b";q0=int(f[2])
 om,ok,em,ek=(b,B,w,W)if up else(w,W,b,B)
 mv=gn(om,ok,em,ek,up)
 if not mv:return lg[0]
 if len(mv)==1:return"".join(N[i]for i in mv[0][0])
 if len(TT)>120000:TT.clear()
 bs=mv[0];NN=0
 for d in range(1,40):
  try:
   sc=-10000;cb=mv[0]
   mv.remove(bs);mv.insert(0,bs)
   for m in mv:
    nm=ap(om,ok,em,ek,up,m)
    v=-sr(nm[0],nm[1],nm[2],nm[3],not up,d-1,-10000,10000,1,0 if m[1] else q0+1)
    if v>sc:sc=v;cb=m
   bs=cb
  except X:break
 return"".join(N[i]for i in bs[0])
def po(pa,bd):
 for _ in range(5):
  try:
   r=u.Request(U+pa,data=json.dumps(bd).encode(),headers={"content-type":"application/json"})
   with u.urlopen(r)as x:return json.load(x)
  except u.HTTPError:return{"http":1}
  except Exception:time.sleep(.5)
 sys.exit("env down")
if __name__=="__main__":
 while 1:
  g=po("/game",{})
  if g.get("status")=="done":break
  while g.get("status")=="your_move":
   mv=ch(g["position"],g["legal_moves"])
   h=po("/move",{"game":g["game"],"move":mv})
   if"http"in h:h=po("/move",{"game":g["game"],"move":g["legal_moves"][0]})
   g=h
   if"http"in g:break
  print("game",g.get("game"),g.get("outcome"),g.get("reason"),file=sys.stderr)
 print("done",g.get("wins"),g.get("draws"),g.get("losses"),file=sys.stderr)
