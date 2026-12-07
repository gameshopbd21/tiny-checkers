import os,json,urllib.request as R
SQ=[];ST=[[],[]];JU=[[],[]];SK=[];JK=[]
def q(x,y):return y*4+(x-y%2)//2 if 0<=x<8 and 0<=y<8 else-1
for i in range(32):
 r,f=i//4,(i%4)*2+i//4%2;SQ+=["abcdefgh"[f]+str(r+1)]
 s=[[],[]];u=[[],[]];sk=[];jk=[]
 for dx in -1,1:
  for dy in -1,1:
   j=q(f+dx,r+dy)
   if j>=0:
    sk+=[j];s[dy>0]+=[j];l=q(f+2*dx,r+2*dy)
    if l>=0:jk+=[(j,l)];u[dy>0]+=[(j,l)]
 ST[0]+=[s[1]];ST[1]+=[s[0]];JU[0]+=[u[1]];JU[1]+=[u[0]];SK+=[sk];JK+=[jk]
ST=[[ST[0],SK],[ST[1],SK]];JU=[[JU[0],JK],[JU[1],JK]]
def val(i,g,h):
 r,f=i//4,(i%4)*2+i//4%2;rr=7-r if h else r;c=8*(2<=f<=5 and 2<=r<=5)
 v=260+c if g else 100+[5,5,6,9,14,22,34,0][rr]+c
 return-v if h else v
V=[[[val(i,g,t)for i in range(32)]for g in(0,1)]for t in(0,1)]
TT={};KIL=[[None,None]for _ in range(99)];nodes=BUD=SPENT=0
def gen(b,w,k,t,s):
 ow,foe=(b,w)if t==0 else(w,b);emp=(1<<32)-1^b^w;C=[];Q=[]
 def add(pa,fo,cm,cv,g,cr,cp):
  e=pa[-1];o2=ow^(1<<pa[0])|(1<<e);k2=k&~cm
  if g:k2=k2^(1<<pa[0])|(1<<e)
  elif cr:k2|=1<<e
  s2=s-V[t][g][pa[0]]+V[t][g or cr][e]-cv
  o=abs(cv)+60*cr if cp else(s2-s)*(1-2*t)
  (C if cp else Q).append((o,pa,o2 if t==0 else fo,fo if t==0 else o2,k2,s2,cp))
 m=ow
 while m:
  l=m&-m;i=l.bit_length()-1;m^=l;g=k>>i&1;st=[(i,foe,emp,(i,),0,0)]
  while st:
   pos,fo,em,pa,cm,cv=st.pop();fd=0
   for mid,land in JU[t][g][pos]:
    if fo>>mid&1 and em>>land&1:
     fd=1;cr=not g and(land>=28 if t==0 else land<4)
     nfo=fo^(1<<mid);ncm=cm|(1<<mid);ncv=cv+V[1-t][k>>mid&1][mid]
     if cr:add(pa+(land,),nfo,ncm,ncv,g,1,1)
     else:st+=[(land,nfo,(em|(1<<mid)|(1<<pos))&~(1<<land),pa+(land,),ncm,ncv)]
   if not fd and cm:add(pa,fo,cm,cv,g,0,1)
  for j in(ST[t][g][i]if not C else()):
   if emp>>j&1:add((i,j),foe,0,0,g,not g and(j>=28 if t==0 else j<4),0)
 return C or Q
def search(b,w,k,t,s,d,a,be,nc,ply):
 global nodes;nodes+=1
 if nodes>BUD:raise Exception
 if nc>=40:return 0
 ms=gen(b,w,k,t,s)
 if not ms:return ply-100000
 if d<=0 and not ms[0][6]:
  v=s*(184-(b|w).bit_count())//160;v-=v*nc//80;return v if t==0 else-v
 key=(b,w,k,t,nc);ttm=None
 if d>0:
  e=TT.get(key)
  if e:
   ttm=e[3]
   if e[0]>=d:
    if e[2]==0:return e[1]
    if e[2]==1:a=max(a,e[1])
    else:be=min(be,e[1])
    if a>=be:return e[1]
 kil=KIL[ply]
 if ttm or kil[0]:
  ms=[(m[0]+9000*(m[1]==ttm)+5000*(m[1]in kil),)+m[1:]for m in ms]
 ms.sort(reverse=1);bs=-999999;bp=None;a0=a;nd=d-1 if d>0 else 0
 for idx,m in enumerate(ms):
  _,pa,b2,w2,k2,s2,cp=m;nn=0 if cp else nc+1
  if idx==0:v=-search(b2,w2,k2,1-t,s2,nd,-be,-a,nn,ply+1)
  else:
   r=idx>2 and d>2 and not cp
   v=-search(b2,w2,k2,1-t,s2,nd-r,-a-1,-a,nn,ply+1)
   if a<v:v=-search(b2,w2,k2,1-t,s2,nd,-be,-a,nn,ply+1)
  if v>bs:bs,bp=v,pa
  if v>a:a=v
  if a>=be:
   if not cp and pa!=kil[0]:KIL[ply]=[pa,kil[0]]
   break
 if d>0:TT[key]=(d,bs,2 if bs<=a0 else 1 if bs>=be else 0,bp)
 return bs
def choose(pos,legal,rating,game):
 global BUD,nodes,SPENT
 f=pos.split();b=w=k=s=0
 for i,ch in enumerate(f[0]):
  if ch in"bB":b|=1<<i;s+=V[0][ch=="B"][i];k|=(ch=="B")<<i
  elif ch in"wW":w|=1<<i;s+=V[1][ch=="W"][i];k|=(ch=="W")<<i
 t=f[1]=="w";nc=int(f[2]);ms=gen(b,w,k,t,s)
 if len(ms)<2:return"".join(SQ[i]for i in ms[0][1])
 if len(TT)>9e4:TT.clear()
 BUD=min(30000,5000+rating*12,(16000000-SPENT)//((25-game)*45))
 nodes=0;ms.sort(reverse=1);best=ms[0]
 for d in range(40):
  a=-999999;sc=[]
  try:
   for m in ms:
    _,pa,b2,w2,k2,s2,cp=m
    v=-search(b2,w2,k2,1-t,s2,d,-999999,-a,0 if cp else nc+1,1)
    sc+=[(v,m)];a=max(a,v)
  except Exception:break
  sc.sort(reverse=1);ms=[m for v,m in sc];best=ms[0]
  if a>90000 or nodes*3>BUD:break
 SPENT+=nodes;mv="".join(SQ[i]for i in best[1]);return mv if mv in legal else legal[0]
def post(p,body):
 return json.load(R.urlopen(R.Request(os.environ["MAKEFUN_ENV_URL"]+p,data=json.dumps(body).encode(),headers={"content-type":"application/json"})))
if __name__=="__main__":
 while True:
  g=post("/game",{})
  if g["status"]=="done":break
  while g["status"]=="your_move":g=post("/move",{"game":g["game"],"move":choose(g["position"],g["legal_moves"],g["opponent_rating"],g["game"])})
