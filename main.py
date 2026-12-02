import json,os,sys,urllib.request as R
E=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("no env")
V={".":0,"b":1,"B":2,"w":3,"W":4}
BUD=15000
def post(p,b):
 q=R.Request(E+p,data=json.dumps(b).encode(),headers={"Content-Type":"application/json"})
 try:
  with R.urlopen(q) as r:return json.load(r)
 except Exception as e:sys.exit("post "+p+": "+str(e))
N=[[] for _ in range(32)];J=[[] for _ in range(32)]
for i in range(32):
 r,f=i//4,(i%4)*2+i//4%2
 for a,c in((1,1),(1,-1),(-1,1),(-1,-1)):
  x,y=r+a,f+c
  if 0<=x<8 and 0<=y<8 and(x+y)%2==0:
   j=x*4+y//2;N[i].append(j);x+=a;y+=c
   if 0<=x<8 and 0<=y<8:J[i].append((j,x*4+y//2))
M={}
for i in range(32):
 for m,l in J[i]:M[i*32+l]=m
def sq(n):return(int(n[1])-1)*4+(ord(n[0])-97)//2
def nm(i):return chr(97+(i%4)*2+i//4%2)+str(i//4+1)
def jumps(b,i,p,s,c):
 def r(u,t):
  f=0
  for m,l in J[u]:
   q=b[m]
   if q and(q-1)//2!=s and not b[l] and(p%2==0 or(s==0 and l//4>u//4)or(s==1 and l//4<u//4)):
    if(p==1 and l//4==7)or(p==3 and l//4==0):
     c.append(t+(l,));f=1;continue
    f=1;b[u]=0;b[m]=0;b[l]=p;r(l,t+(l,));b[u]=p;b[m]=q;b[l]=0
  if not f and len(t)>1:c.append(t)
 r(i,(i,))
def gen(b,s):
 c=[]
 for i,p in enumerate(b):
  if p and(p-1)//2==s:jumps(b,i,p,s,c)
 if c:return c
 o=[]
 for i,p in enumerate(b):
  if p and(p-1)//2==s:
   for j in N[i]:
    if not b[j] and(p%2==0 or(s==0 and j//4>i//4)or(s==1 and j//4<i//4)):o.append((i,j))
 return o
def ap(b,m):
 o=b[m[0]];b[m[0]]=0;c=[]
 for a,z in zip(m,m[1:]):
  if abs(z-a)>5:
   k=M[a*32+z];c.append((k,b[k]));b[k]=0
 p=2 if o==1 and m[-1]//4==7 else 4 if o==3 and m[-1]//4==0 else o
 b[m[-1]]=p;return o,c
def un(b,m,o,c):
 b[m[-1]]=0;b[m[0]]=o
 for k,q in c:b[k]=q
def ev(b):
 s=0;n=0
 for i,p in enumerate(b):
  r=i//4;f=(i%4)*2+r%2;c=14-abs(2*f-7)-abs(2*r-7)
  if p==1:s+=100+r*7+c;n+=1
  elif p==2:s+=200+2*c;n+=1
  elif p==3:s-=100+(7-r)*7+c;n+=1
  elif p==4:s-=200+2*c;n+=1
 return s*(88-n)//64
T={};H={};ND=[0]
class A(Exception):pass
def qs(b,s,al,be):
 v=ev(b)
 if s:v=-v
 if v>=be:return v
 if v>al:al=v
 ms=gen(b,s)
 if not ms or abs(ms[0][1]-ms[0][0])<=5:return al
 for m in ms:
  ND[0]+=1
  if ND[0]>BUD:raise A
  o,c=ap(b,m);x=-qs(b,1-s,-be,-al);un(b,m,o,c)
  if x>al:al=x
  if al>=be:return al
 return al
def sr(b,s,d,al,be,pl):
 ND[0]+=1
 if ND[0]>BUD:raise A
 if d<=0:return qs(b,s,al,be)
 k=(bytes(b),s);e=T.get(k);tt=None
 if e and e[0]>=d:
  if e[2]==0:return e[1]
  if e[2]==1 and e[1]>=be:return e[1]
  if e[2]==2 and e[1]<=al:return e[1]
  tt=e[3]
 ms=gen(b,s)
 if not ms:return-99999+pl
 def key(m):
  v=H.get(m,0)
  if m==tt:v+=999999
  for a,z in zip(m,m[1:]):
   if abs(z-a)>5:v+=90 if b[M[a*32+z]]%2 else 160
  return-v
 ms.sort(key=key)
 bv=-10**9;bm=ms[0];fl=2
 for m in ms:
  o,c=ap(b,m);x=-sr(b,1-s,d-1,-be,-al,pl+1);un(b,m,o,c)
  if x>bv:bv=x;bm=m
  if bv>al:al=bv;fl=0
  if al>=be:
   fl=1
   if len(m)==2:H[m]=H.get(m,0)+d*d
   break
 T[k]=(d,bv,fl,bm)
 return bv
def root(b,s,ms):
 if len(ms)==1:return ms[0]
 bm=ms[0];sv=list(b)
 for d in range(1,40):
  try:
   al=-10**9;v=-10**9
   ms.sort(key=lambda m:0 if m==bm else 1)
   for m in ms:
    o,c=ap(b,m);x=-sr(b,1-s,d-1,-10**9,-al,1);un(b,m,o,c)
    if x>v:v=x;bm=m
    if v>al:al=v
  except A:
   b[:]=sv;break
 return bm
while 1:
 g=post("/game",{})
 if g.get("status")=="done":break
 while g.get("status")=="your_move":
  ps=g["position"];b=[V[c] for c in ps[:32]];s=0 if ps.split()[1]=="b" else 1
  ms=[tuple(sq(g["legal_moves"][i][j:j+2]) for j in range(0,len(g["legal_moves"][i]),2)) for i in range(len(g["legal_moves"]))]
  ND[0]=0;T.clear();H.clear()
  mv=root(b,s,ms)
  g=post("/move",{"game":g["game"],"move":"".join(nm(i) for i in mv)})
 print("game",g.get("game"),g.get("outcome"),g.get("reason"),file=sys.stderr)
print("done",g.get("wins"),g.get("draws"),g.get("losses"),file=sys.stderr)
