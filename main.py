import json,os,urllib.request as u
E=os.environ["MAKEFUN_ENV_URL"]
M=1e5
S=[-1]*128;J=[-1]*128
for q in range(32):
 r=q>>2;f=(q&3)*2+(r&1)
 for d,(a,b) in enumerate(((-1,1),(1,1),(-1,-1),(1,-1))):
  x,y=r+b,f+a
  if 0<=x<8 and 0<=y<8:S[q*4+d]=x*4+y//2
  x,y=r+2*b,f+2*a
  if 0<=x<8 and 0<=y<8:J[q*4+d]=x*4+y//2
P=(-1,8,4,8,0,0,0,-1,1,5,5,2,4,7,7,3,6,10,10,7,11,14,14,10,15,16,16,16,0,0,0,-1)
Q=(-6,0,3,-3,0,6,3,-3,0,6,9,3,6,12,9,3,3,9,12,6,3,9,6,0,-3,3,6,0,-3,3,0,-6)
def C(s,k,a,b,o,t,f,c,z,R):
 n=0
 for d in range(a,b+1):
  l=J[s*4+d];m=S[s*4+d]
  if l<0 or (o>>l)&1 or not (t>>m)&1:continue
  n=1;w=c|1<<m
  if not k and (R>>l)&1:z.append((f,l,w,1))
  else:C(l,k,a,b,o&~(1<<m),t&~(1<<m),f,w,z,R)
 if not n and c:z.append((f,s,c,0))
def G(b,w,k,s):
 u,v=(b,w)if s==0 else(w,b);o=b|w;R=15<<28 if s==0 else 15;z=[];m=u
 while m:
  x=m&-m;q=x.bit_length()-1;m^=x;g=(k>>q)&1
  C(q,g,0 if g or s==0 else 2,3 if g or s else 1,o^x,v,q,0,z,R)
 if z:return z
 m=u
 while m:
  x=m&-m;q=x.bit_length()-1;m^=x;g=(k>>q)&1
  for d in range(0 if g or s==0 else 2,4 if g or s else 2):
   t=S[q*4+d]
   if t>=0 and not (o>>t)&1:z.append((q,t,0,1 if not g and (R>>t)&1 else 0))
 return z
def V(b,w,k):
 a=p=0
 for m,g in ((b,1),(w,-1)):
  while m:
   x=m&-m;q=x.bit_length()-1;m^=x;y=q if g>0 else 31-q
   if (k>>q)&1:a+=g*140;p+=g*Q[y]
   else:a+=g*100;p+=g*P[y]
 return a+p+a*(24-(b|w).bit_count())//96
def D(b,w,k,s,v):
 f,t,y,r=v;g=1<<f;h=1<<t;z=(k>>f)&1;k&=~y
 if z:k=k^g|h
 elif r:k|=h
 if s==0:b^=g|h;w&=~y
 else:w^=g|h;b&=~y
 return b,w,k
N=0;L=0;X=0;T={};HT=[0]*2048
def F(b,w,k,s,d,al,be,y,q,c):
 global N,X
 N+=1
 if L and N>L:X=1;return 0
 if q>=40:return 0
 e=(b,w,k,s,q)
 v=T.get(e);t=None
 if v:
  if v[0]>=d:
   o=v[1];o=o-y if o>M-200 else o+y if o<-M+200 else o
   if v[2]<2 or v[2]==2 and o>=be or v[2]==3 and o<=al:return o
  t=v[3]
 z=G(b,w,k,s)
 if not z:return -M+y
 if y>=c:return 0
 if d<=0 and not z[0][2]:return V(b,w,k)if s==0 else-V(b,w,k)
 o=[]
 for mv in z:
  f2,t2,c2,r2=mv
  if mv==t:sc=1<<30
  elif c2:sc=(1<<29)+(c2.bit_count()*4+(c2&k).bit_count())*8+(4 if r2 else 0)
  elif r2:sc=1<<28
  else:sc=HT[s*1024+f2|(t2<<5)]
  o.append((-sc,mv))
 o.sort()
 al0=al;be2=-M-1;bm=z[0]
 for i,(_,mv) in enumerate(o):
  nb,nw,nk=D(b,w,k,s,mv)
  nq=0 if mv[2] else q+1
  if i==0:sc=-F(nb,nw,nk,s^1,d-1,-be,-al,y+1,nq,c)
  else:
   r=d-1
   if d>=3 and not mv[2] and i>=3:r=d-3 if d>=5 and i>=6 else d-2
   sc=-F(nb,nw,nk,s^1,r,-al-1,-al,y+1,nq,c)
   if sc>al:
    if r!=d-1:
     sc=-F(nb,nw,nk,s^1,d-1,-al-1,-al,y+1,nq,c)
    if sc>al and sc<be:sc=-F(nb,nw,nk,s^1,d-1,-be,-al,y+1,nq,c)
  if X:return 0
  if sc>be2:be2=sc;bm=mv
  if sc>al:al=sc
  if al>=be:
   if not mv[2] and not mv[3]:HT[s*1024+mv[0]+(mv[1]<<5)]+=d*d+1
   break
 T[e]=(d,be2+y if be2>M-200 else be2-y if be2<-M+200 else be2,3 if be2<=al0 else 2 if be2>=be else 1,bm)
 return be2
def R(b,w,k,s,q,c,B):
 global N,X,L
 N=0;X=0
 if len(T)>2e6:T.clear()
 z=G(b,w,k,s)
 if len(z)==1:return z[0]
 o=z[:];sc=[0]*len(o);be=o[0]
 for d in range(1,65):
  L=0 if d==1 else B
  al=-M-1
  for i,mv in enumerate(o):
   nb,nw,nk=D(b,w,k,s,mv)
   sc[i]=-F(nb,nw,nk,s^1,d-1,-M-1,-al,1,0 if mv[2] else q+1,c)
   if X:break
   if sc[i]>al:al=sc[i]
  if X:break
  pr=sorted(zip(sc,o),key=lambda x:-x[0])
  o=[m for _,m in pr];be=o[0]
  if pr[0][0]>=M-200:break
 return be
def O(n):return (int(n[1])-1)<<2|((ord(n[0])-97)>>1)
def B(t):
 s,sd,q=t.split();b=w=k=0
 for i,ch in enumerate(s):
  v=1<<i
  if ch in "bB":b|=v
  elif ch in "wW":w|=v
  if ch in "BW":k|=v
 return b,w,k,sd!="b",int(q)
def post(p,b):
 return json.load(u.urlopen(E+p,json.dumps(b).encode()))
def CH(g):
 b,w,k,s,q=B(g["position"]);lg=g["legal_moves"]
 if len(lg)==1:return lg[0]
 c=g["max_plies"]-g["plies"]
 mv=R(b,w,k,s,q,c,14000+max(0,16-(b|w).bit_count())*500)
 for t in lg:
  if O(t[:2])==mv[0] and O(t[-2:])==mv[1] and (len(t)//2-1)*(int(t[3])-int(t[1])in(2,-2))==mv[2].bit_count():return t
 return lg[0]
while 1:
 g=post("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  g=post("/move",{"game":g["game"],"move":CH(g)})
