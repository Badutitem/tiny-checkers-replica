import base64,struct,zlib,json,os,urllib.request as u
X="c-m!BQI^CY2n+6)y+fV*A97^_L|bS3-b@5SKo9_ozaRcvo-dd=PaBQMFA-R%c=|yUPy7}4^kZ7&LHQ^@YfbluA39kF(t+X|r3ae_noX=Y?1Gz5oILe6L!W0#ny~dmvn!I>L)sQ`B+AAm>})ggyL9?nZ{<Duf#T;^akq*Sd-6?rUzohOQ0!&<-DY8Qa>Y>m$s2JAh7vhP**;MBA69!4BK^b<@t1=;_@&b(N4V`1Q)j;QmW?l5bx(ijG}Sr!dDXX9oO!j^p}p>St9LlGw>#&~dGPhb{O{VY4X?f2ysP}lqwR6^fo(6I?DQjb!k!avp7IcNTk*wnggthhe{pXfeahz6n;pE^f9boK^s~=K=E(O^82mp0LjAS"
Z=struct.unpack("<h8h960b",zlib.decompress(base64.b85decode(X)))
L=int('0001'*8,16)
P=lambda o:sum(Z[o+k]<<(16*k)for k in range(8))
B1=L*32768+P(1)
W=[P(9+f*8)for f in range(120)]
def E(a,b):
 def s(x):
  r=(x&(L*32767))&(((x>>15)&L)*M);o=(((r+L*32640)>>15)&L)*M;c=(r&~o)|(o&(L*127))
  a=(((c&(2**64-1))*L)>>112)&M;return 2*a-(((c*L)>>112)&M)
 return s(a)-s(b)+Z[0]
WB=[[0]*32 for _ in range(7)];WW=[r[:]for r in WB]
for p,a,b in((1,0,24),(5,24,0),(2,56,88),(6,88,56)):
 for s in range(32):WB[p][s]=W[s+a];WW[p][s]=W[31-s+b]
R_=(1,1,-1,-1);Q_=(-1,1,-1,1);R32=range(32)
NM=['']*32
ST=[[-1]*4 for _ in R32];JM=[x[:]for x in ST]
for s in R32:
 r=s>>2;f=(s&3)*2+(r&1);NM[s]=chr(97+f)+str(r+1)
 for d in range(4):
  a,b=r+R_[d],f+Q_[d]
  if 0<=a<8 and 0<=b<8:ST[s][d]=a*4+(b>>1)
  a+=R_[d];b+=Q_[d]
  if 0<=a<8 and 0<=b<8:JM[s][d]=a*4+(b>>1)
TT={};N=[0];BD=25000;K=10**6;M=65535
class T(Exception):pass
DG=(0,range(2),range(4),0,0,range(2,4),range(4))
K2=lambda p,l:p==1 and l>=28 or p==5 and l<4
def J(s,p,pa,ca,ou,bd,sd):
 f=False
 for d in DG[p]:
  l=JM[s][d]
  if l<0 or bd[l]:continue
  m=ST[s][d];q=bd[m]
  if not q or q>>2==sd:continue
  f=True;bd[m]=0
  np=pa+(l,);nc=ca+((q,m),)
  if K2(p,l):ou.append((np,nc,True,p))
  else:J(l,p,np,nc,ou,bd,sd)
  bd[m]=q
 if not f and ca:ou.append((pa,ca,False,p))
def G(bd,sd):
 ou=[]
 for s in R32:
  p=bd[s]
  if p and p>>2==sd:bd[s]=0;J(s,p,(s,),(),ou,bd,sd);bd[s]=p
 if ou:return ou
 for s in R32:
  p=bd[s]
  if p and p>>2==sd:
   for d in DG[p]:
    t=ST[s][d]
    if t>=0 and not bd[t]:ou.append(((s,t),(),K2(p,t),p))
 return ou
def mk(bd,m,ab,aw):
 pa,ca,cr,pc=m;fr=pa[0];to=pa[-1]
 for q,sq in((pc,fr),)+ca:bd[sq]=0;ab-=WB[q][sq];aw-=WW[q][sq]
 pl=pc+cr
 bd[to]=pl;ab+=WB[pl][to];aw+=WW[pl][to]
 return ab,aw
def um(bd,m):
 pa,ca,cr,pc=m;fr=pa[0];to=pa[-1]
 for q,sq in((0,to),(pc,fr))+ca:bd[sq]=q
def A(bd,sd,ab,aw,qu,dp,al,be,pl):
 N[0]+=1
 if N[0]>BD:raise T
 if qu>=40:return 0
 if dp<=0:
  st=E(*((ab,aw),(aw,ab))[sd])
  if st>=be:return be
  if st>al:al=st
  ms=G(bd,sd)
  if not ms:return -K+pl
  if not ms[0][1]:return al
  for m in ms:
   a2,b2=mk(bd,m,ab,aw)
   sc=-A(bd,sd^1,a2,b2,0,0,-be,-al,pl+1)
   um(bd,m)
   if sc>=be:return be
   al=max(al,sc)
  return al
 a0=al;k=(ab,aw,sd);e=TT.get(k)
 if e and e[0]>=dp:
  _,fl,sc,_=e
  if fl==0:return sc
  if fl==1:al=max(al,sc)
  else:be=min(be,sc)
  if al>=be:return sc
 ms=G(bd,sd)
 if not ms:return -K+pl
 bs=-K;bm=0
 for m in ms:
  a2,b2=mk(bd,m,ab,aw)
  sc=-A(bd,sd^1,a2,b2,qu+(not m[1]),dp-1,-be,-al,pl+1)
  um(bd,m)
  if sc>bs:bs=sc;bm=m;al=max(al,sc)
  if al>=be:break
 fl=2 if bs<=a0 else 1 if bs>=be else 0
 if len(TT)<1e5:TT[k]=(dp,fl,bs,bm)
 return bs
def Rt(bd,sd,ab,aw,qu,ms):
 bm=ms[0]
 try:
  for d in range(12):
   bs=al=-K;be=K
   for m in ms:
    a2,b2=mk(bd,m,ab,aw)
    sc=-A(bd,sd^1,a2,b2,qu+(not m[1]),d,-be,-al,1)
    um(bd,m)
    if sc>bs:bs=sc;bm=m;al=max(al,sc)
   ms.remove(bm);ms.insert(0,bm)
 except T:pass
 return bm
def choose(pos,legal):
 p=pos.split();bd=[".bB..wW".index(c)for c in p[0]];sd=p[1]!='b';qu=int(p[2])
 ms=G(bd,sd)
 if len(ms)==1:return ''.join(NM[s]for s in ms[0][0])
 ab=B1;aw=B1
 for s,pc in enumerate(bd):
  if pc:ab+=WB[pc][s];aw+=WW[pc][s]
 N[0]=0
 t=''.join(NM[s]for s in Rt(bd,sd,ab,aw,qu,ms)[0])
 return t if t in legal else legal[0]
def post(p,b):
 return json.load(u.urlopen(u.Request(os.environ["MAKEFUN_ENV_URL"]+p,data=json.dumps(b).encode())))
while 1:
 g=post("/game",{})
 if g["status"]=="done":break
 if g["status"]=="your_move":post("/move",{"game":g["game"],"move":choose(g["position"],g["legal_moves"])})
