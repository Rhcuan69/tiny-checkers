import json,os,urllib.request as u
U=os.environ["MAKEFUN_ENV_URL"]
def P(p,b):
 r=u.Request(U+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 with u.urlopen(r)as x:return json.load(x)
def _t(s):
 r=s>>2;f=(s&3)*2+(r&1);o=[]
 for dr,df in((1,-1),(1,1),(-1,-1),(-1,1)):
  a=r+dr;b=f+df
  if 0<=a<8 and 0<=b<8:
   c=a+dr;d=b+df;o.append((a*4+b//2,c*4+d//2 if 0<=c<8 and 0<=d<8 else -1))
  else:o.append((-1,-1))
 return tuple(o)
T=[_t(s)for s in range(32)]
def B(p):
 a=p.split();X=Y=K=0
 for i,c in enumerate(a[0]):
  b=1<<i
  X|=b if c in'bB'else 0;Y|=b if c in'wW'else 0;K|=b if c.isupper()else 0
 return X,Y,K,a[1]=='b',int(a[2])
def J(X,Y,K,blk,s,f,p,mvs):
 bit=1<<s;k=K&bit;any=0;foe=Y if blk else X;occ=X|Y
 for d in((0,1,2,3)if k else((0,1)if blk else(2,3))):
  a,l=T[s][d]
  if a>=0 and l>=0 and foe>>a&1 and not occ>>l&1:
   any=1;nb=1<<a;lb=1<<l;r=(not k)and((blk and l>=28)or(not blk and l<4))
   K2=K&~nb
   if blk:X2=X^bit^lb;Y2=Y&~nb
   else:Y2=Y^bit^lb;X2=X&~nb
   if k:K2^=bit^lb
   elif r:K2|=lb
   if r:mvs.append((f,l,p|nb,1))
   else:J(X2,Y2,K2,blk,l,f,p|nb,mvs)
 if not any and p:mvs.append((f,s,p,0))
def G(X,Y,K,blk):
 m=[];o=X if blk else Y;v=o;occ=X|Y;foe=Y if blk else X;z=[]
 while v:
  b=v&-v;v-=b;s=b.bit_length()-1;k=K&b;ds=(0,1,2,3)if k else((0,1)if blk else(2,3));z.append((s,k,ds))
  for d in ds:
   a,l=T[s][d]
   if a>=0 and l>=0 and foe>>a&1 and not occ>>l&1:J(X,Y,K,blk,s,s,0,m);break
 if m:return m,1
 for s,k,ds in z:
  for d in ds:
   a=T[s][d][0]
   if a>=0 and not occ>>a&1:m.append((s,a,0,1 if(not k)and((blk and a>=28)or(not blk and a<4))else 0))
 return m,0
CT=(0,1,3,4,4,3,1,0);RT=(0,1,2,3,3,2,1,0)
def E(X,Y,K):
 s=0;t=0;n=0
 for P,g in((X,1),(Y,-1)):
  v=P
  while v:
   b=v&-v;v-=b;q=b.bit_length()-1;r=q>>2;f=(q&3)*2+(r&1);n+=1
   if K&b:s+=g*2*(100+CT[f]+RT[r]);t+=g*200
   else:s+=g*(100+5*(r if g>0 else 7-r)+CT[f]);t+=g*100
 s+=int(t*(24-n)/96)
 return s
M=100000;TT={};N=[0];L=[0];A=[0]
def AY(X,Y,K,blk,f,t,p,r,qc):
 bit=1<<f;lb=1<<t;K2=K&~p
 if blk:X2=X^bit^lb;Y2=Y&~p
 else:Y2=Y^bit^lb;X2=X&~p
 if K&bit:K2^=bit^lb
 elif r:K2|=lb
 return X2,Y2,K2,0 if p else qc+1
def S(X,Y,K,blk,d,a,be,ply,qc,gp):
 N[0]+=1
 if N[0]>=L[0]:A[0]=1;return 0
 if qc>=40 or gp+ply>=400:return 0
 mvs,cap=G(X,Y,K,blk)
 if not mvs:return-M+ply
 if d<=0 and not cap:
  e=E(X,Y,K);return e if blk else-e
 key=(X,Y,K,blk,qc)if gp+ply<336 else None
 tm=None
 if key:
  e=TT.get(key)
  if e:
   dd,v,fl,bm=e
   if dd>=d and(fl==0 or fl==1 and v>=be or fl==2 and v<=a):return v
   tm=bm
 ko=[]
 for mv in mvs:
  f,t,p,r=mv;k=0
  if mv==tm:k=1<<30
  elif p:k=(1<<28)+16*p.bit_count()+4*(p&K!=0)+r
  elif r:k=1<<26
  ko.append((-k,mv))
 ko.sort()
 best=-M-1;bestm=mvs[0];a0=a
 for _,mv in ko:
  f,t,p,r=mv
  X2,Y2,K2,qc2=AY(X,Y,K,blk,f,t,p,r,qc)
  v=-S(X2,Y2,K2,not blk,d-1,-be,-a,ply+1,qc2,gp)
  if A[0]:return 0
  if v>best:best=v;bestm=mv
  if v>a:a=v
  if a>=be:break
 if key:
  TT[key]=(d,best,0 if a0<best<be else(1 if best>=be else 2),bestm)
  if len(TT)>300000:TT.clear()
 return best
def C(X,Y,K,blk,qc,gp,legal):
 effs=[]
 for s in legal:
  path=[(ord(s[i+1])-49)*4+(ord(s[i])-97)//2 for i in range(0,len(s),2)];f=path[0];t=path[-1];p=0
  for x,y in zip(path,path[1:]):
   if abs((y>>2)-(x>>2))==2:p|=1<<((x+y)//2+((x>>2)&1))
  r=1 if((blk and t>=28)or(not blk and t<4))and not(K&(1<<f))else 0
  effs.append([(f,t,p,r),s,0])
 if len(effs)==1:return effs[0][1]
 n=(X|Y).bit_count();bud=8000 if n>10 else 14000 if n>6 else 30000
 bud//=4 if N[0]>8000000 else 2 if N[0]>5000000 else 1
 best=effs[0][1]
 for d in range(1,64):
  L[0]=N[0]+bud;A[0]=0;a=-M-1
  for e in effs:
   f,t,p,r=e[0]
   X2,Y2,K2,qc2=AY(X,Y,K,blk,f,t,p,r,qc)
   e[2]=-S(X2,Y2,K2,not blk,d-1,-M-1,-a,1,qc2,gp)
   if A[0]:break
   if e[2]>a:a=e[2]
  if A[0]:break
  effs.sort(key=lambda e:-e[2]);best=effs[0][1]
  if effs[0][2]>=M-500:break
 return best
while True:
 g=P("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  X,Y,K,blk,qc=B(g["position"])
  g=P("/move",{"game":g["game"],"move":C(X,Y,K,blk,qc,g["plies"],g["legal_moves"])})
