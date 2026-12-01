import json,os,urllib.request
U=os.environ["MAKEFUN_ENV_URL"]
ADV=(0,3,6,10,15,21,28,0);CTR=(0,1,3,5,5,3,1,0)
INF=10**9;NODES=[0];USED=[0];CAP=[0];TT={};KIL={};HIS={}
class Stop(Exception):pass
def parse(pos):
 b=[0]*64;f=pos.split()
 for i,c in enumerate(f[0]):
  y=i//4;b[y*8+(i%4)*2+(y&1)]=".bBwW".index(c)
 return b,0 if f[1]=="b" else 1,int(f[2])
def dirs(p):
 if p==1:return ((1,1),(-1,1))
 if p==3:return ((1,-1),(-1,-1))
 return ((1,1),(-1,1),(1,-1),(-1,-1))
def jumps(b,s,x,y,p,path,out):
 moved=False
 for dx,dy in dirs(p):
  mx,my=x+dx,y+dy;lx,ly=x+2*dx,y+2*dy
  if 0<=lx<8 and 0<=ly<8:
   mid=b[my*8+mx]
   if mid and (mid>2)==(s==0) and b[ly*8+lx]==0:
    moved=True;nb=b[:];nb[y*8+x]=0;nb[my*8+mx]=0
    np_=2 if p==1 and ly==7 else 4 if p==3 and ly==0 else p
    nb[ly*8+lx]=np_
    if np_!=p:out.append((path+(ly*8+lx,),nb,1))
    else:jumps(nb,s,lx,ly,p,path+(ly*8+lx,),out)
 if not moved and len(path)>1:out.append((path,b,1))
def gen(b,s):
 caps=[];steps=[];mine=(1,2) if s==0 else (3,4)
 for i in range(64):
  p=b[i]
  if p in mine:jumps(b,s,i&7,i>>3,p,(i,),caps)
 if caps:return caps
 for i in range(64):
  p=b[i]
  if p not in mine:continue
  x,y=i&7,i>>3
  for dx,dy in dirs(p):
   nx,ny=x+dx,y+dy
   if 0<=nx<8 and 0<=ny<8 and b[ny*8+nx]==0:
    nb=b[:];nb[i]=0
    nb[ny*8+nx]=2 if p==1 and ny==7 else 4 if p==3 and ny==0 else p
    steps.append(((i,ny*8+nx),nb,0))
 return steps
def ev(b):
 sc=0;tot=0;kb=0;kw=0
 for i in range(64):
  p=b[i]
  if not p:continue
  tot+=1;x,y=i&7,i>>3
  if p==1:v=100+ADV[y]+CTR[x]
  elif p==3:v=100+ADV[7-y]+CTR[x]
  else:
   v=300+2*(min(x,7-x)+min(y,7-y))
   if p==2:kb+=1
   else:kw+=1
  for dx,dy in dirs(p):
   nx,ny=x+dx,y+dy
   if 0<=nx<8 and 0<=ny<8 and b[ny*8+nx]==0:v+=2
  sc+=v if p<3 else -v
 if tot<=8:sc+=50*(kb-kw)
 return sc*(48-tot)//24
def search(b,s,d,a,be,nc,ply):
 NODES[0]+=1
 if NODES[0]>CAP[0]:raise Stop
 if nc>=40:return 0
 key=(bytes(b),s);ent=TT.get(key) if nc<30 else None;ttm=None
 if ent:
  ttm=ent[3]
  if ent[0]>=d:
   if ent[2]==0:return ent[1]
   if ent[2]==1:a=max(a,ent[1])
   else:be=min(be,ent[1])
   if a>=be:return ent[1]
 mv=gen(b,s)
 if not mv:return ply-100000
 if d<=0 and not mv[0][2]:return ev(b) if s==0 else -ev(b)
 kil=KIL.get(ply,())
 mv.sort(key=lambda m:(m[0]!=ttm,-len(m[0]),m[0] not in kil,-HIS.get((m[0][0],m[0][-1]),0)))
 a0=a;best=-INF;bm=mv[0][0];n=0
 for path,nb,cap in mv:
  n+=1;nnc=0 if cap else nc+1
  if d>=3 and n>2 and not cap:
   v=-search(nb,1-s,d-2,-a-1,-a,nnc,ply+1)
   if v>a:v=-search(nb,1-s,d-1,-be,-a,nnc,ply+1)
  else:v=-search(nb,1-s,d-1,-be,-a,nnc,ply+1)
  if v>best:best,bm=v,path
  if v>a:a=v
  if a>=be:
   if not cap:
    k=KIL.get(ply,())
    if path not in k:KIL[ply]=(path,)+k[:1]
    HIS[(path[0],path[-1])]=HIS.get((path[0],path[-1]),0)+d*d
   break
 TT[key]=(d,best,2 if best<=a0 else 1 if best>=be else 0,bm)
 return best
def choose(b,s,nc):
 mv=gen(b,s)
 if len(mv)==1:return mv[0][0],0
 CAP[0]=20000 if USED[0]<3e6 else 14000 if USED[0]<6e6 else 9000 if USED[0]<85e5 else 5000 if USED[0]<1e7 else 3000
 NODES[0]=0;best=mv[0][0];score=0
 for d in range(1,19):
  try:
   a=-INF;bm=None;bs=-INF
   for path,nb,cap in sorted(mv,key=lambda m:m[0]!=best):
    v=-search(nb,1-s,d-1,-INF,-a,0 if cap else nc+1,1)
    if v>bs:bs,bm=v,path
    if v>a:a=v
   best,score=bm,bs
  except Stop:break
 USED[0]+=NODES[0]
 return best,score
def mstr(path):return "".join(chr(97+(i&7))+str((i>>3)+1) for i in path)
def post(path,body):
 req=urllib.request.Request(U+path,data=json.dumps(body).encode(),headers={"content-type":"application/json"})
 with urllib.request.urlopen(req,timeout=30) as r:return json.load(r)
while True:
 g=post("/game",{})
 if g["status"]=="done":break
 TT.clear();KIL.clear();HIS.clear()
 while g["status"]=="your_move":
  b,s,nc=parse(g["position"]);path,score=choose(b,s,nc)
  if score<=-1500:g=post("/resign",{"game":g["game"]});break
  m=mstr(path)
  if m not in g["legal_moves"]:m=g["legal_moves"][0]
  try:g=post("/move",{"game":g["game"],"move":m})
  except Exception:g=post("/move",{"game":g["game"],"move":g["legal_moves"][0]})
