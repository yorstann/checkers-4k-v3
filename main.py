import json,os,sys,urllib.request as q
U=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("e")
F="abcdefgh"
def post(p,b):
 r=q.Request(U+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 try:
  with q.urlopen(r) as x:return json.load(x)
 except Exception as e:sys.exit(str(e))
N=[];J=[];PM=[];PK=[];MI=[]
for i in range(32):
 r=i//4;f=(i%4)*2+r%2;n=[];j=[]
 for a in(1,-1):
  for d in(1,-1):
   r2=r+a;f2=f+d
   if 0<=r2<8 and 0<=f2<8:n.append(r2*4+f2//2)
   r3=r+2*a;f3=f+2*d
   if 0<=r3<8 and 0<=f3<8:j.append((r2*4+f2//2,r3*4+f3//2))
 N.append(n);J.append(j)
 PM.append(100+7*r+(3 if f in(3,4) else 0)+(4 if r==0 else 0))
 PK.append(180+4-int(abs(f-3.5)+abs(r-3.5)))
 MI.append((7-r)*4+i%4)
def nm(i):return F[(i%4)*2+(i//4)%2]+str(i//4+1)
def jp(b,i,p,s,pa):
 o=[]
 for m,l in J[i]:
  if b[m]*s<0 and not b[l] and (p*p==4 or (l//4-i//4)*s>0):
   v=b[m];b[m]=0;b[i]=0
   c=p*p==1 and (l//4==7 if s>0 else l//4==0)
   b[l]=2*s if c else p
   if c:o.append(pa+(l,))
   else:
    r=jp(b,l,b[l],s,pa+(l,))
    o+=r if r else [pa+(l,)]
   b[l]=0;b[m]=v;b[i]=p
 return o
def gen(b,s):
 c=[]
 for i,p in enumerate(b):
  if p*s>0:c+=jp(b,i,p,s,(i,))
 if c:return c
 m=[]
 for i,p in enumerate(b):
  if p*s>0:
   for t in N[i]:
    if not b[t] and (p*p==4 or (t//4-i//4)*s>0):m.append((i,t))
 return m
def ap(c,mv,s):
 p=c[mv[0]];c[mv[0]]=0
 for k in range(1,len(mv)):
  a=mv[k-1];z=mv[k]
  if abs(z//4-a//4)==2:
   r1=a//4;f1=(a%4)*2+r1%2;r2=z//4;f2=(z%4)*2+r2%2
   c[((r1+r2)//2)*4+((f1+f2)//2)//2]=0
 c[mv[-1]]=2*s if abs(p)==1 and (mv[-1]//4==7 if s>0 else mv[-1]//4==0) else p
def ev(b):
 s=0;n=0
 for i,p in enumerate(b):
  if p:
   n+=1
   if p>0:s+=PM[i] if p==1 else PK[i]
   else:s-=PM[MI[i]] if p==-1 else PK[i]
 if n<11:s+=s//8
 return s
M=100000
TT={};KL={};H={}
NN=0;NL=25000
class AB(Exception):pass
def qs(b,s,a,be,pl):
 global NN
 NN+=1
 if NN>NL:raise AB
 v=s*ev(b)
 if v>=be:return be
 if v>a:a=v
 if pl>10:return a
 ms=gen(b,s)
 if not ms:return -M+pl
 if abs(ms[0][1]//4-ms[0][0]//4)!=2:return a
 for mv in ms:
  c=b[:];ap(c,mv,s)
  v=-qs(c,-s,-be,-a,pl+1)
  if v>a:a=v
  if a>=be:return be
 return a
def sc(mv,pl,bm):
 v=H.get(mv[:2],0)
 if mv==bm:v+=9999
 if abs(mv[1]//4-mv[0]//4)==2:v+=(len(mv)-1)*100
 if mv[:2] in KL.get(pl,()):v+=300
 return v
def sr(b,s,d,a,be,pl):
 global NN
 NN+=1
 if NN>NL:raise AB
 ms=gen(b,s)
 if not ms:return -M+pl
 if d<=0:return qs(b,s,a,be,0)
 k=(tuple(b),s);e=TT.get(k);bm=None
 if e and e[0]>=d:
  if e[1]==0:return e[2]
  if e[1]==1 and e[2]>a:a=e[2]
  elif e[1]==2 and e[2]<be:be=e[2]
  if a>=be:return e[2]
  bm=e[3]
 ms.sort(key=lambda mv:sc(mv,pl,bm),reverse=True)
 fl=2;bv=-M;bb=ms[0]
 for mv in ms:
  c=b[:];ap(c,mv,s)
  v=-sr(c,-s,d-1,-be,-a,pl+1)
  if v>bv:bv=v;bb=mv
  if v>a:
   a=v;fl=0
   if a>=be:
    fl=1
    if mv[:2] not in KL.setdefault(pl,[]):KL[pl].append(mv[:2])
    H[mv[:2]]=H.get(mv[:2],0)+d*d
    break
 TT[k]=(d,fl,a if fl<2 else bv,bb)
 return a if fl<2 else bv
def think(b,s):
 global NN
 ms=gen(b,s)
 if len(ms)==1:return ms[0]
 best=ms[0];NN=0
 for d in range(2,11):
  try:
   a=-M;be=M;ib=best
   for mv in sorted(ms,key=lambda mv:sc(mv,0,None),reverse=True):
    c=b[:];ap(c,mv,s)
    v=-sr(c,-s,d-1,-be,-a,1)
    if v>a:a=v;ib=mv
   best=ib
  except AB:break
 return best
def parse(pos):
 b=[0]*32
 for i,ch in enumerate(pos.split()[0]):
  b[i]={"b":1,"B":2,"w":-1,"W":-2}.get(ch,0)
 return b
while True:
 g=post("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  s=1 if g["position"].split()[1]=="b" else -1
  b=parse(g["position"])
  mv=think(b,s)
  g=post("/move",{"game":g["game"],"move":"".join(nm(x) for x in mv)})
 print(f"game {g['game']}: {g['outcome']} by {g['reason']}",file=sys.stderr)
print(f"done: {g.get('wins')} won, {g.get('draws')} drawn, {g.get('losses')} lost",file=sys.stderr)
