import json,os,sys,urllib.request as ur
E=os.environ.get("MAKEFUN_ENV_URL")or sys.exit(0)
def P(p,d):
 try:
  with ur.urlopen(ur.Request(E+p,data=json.dumps(d).encode(),headers={"content-type":"application/json"}))as r:return json.load(r)
 except:sys.exit(0)
def sn(sq):return chr(97+(sq%4)*2+(sq//4&1))+str(sq//4+1)
S,U,N,J={},{},{},{}
for r in range(8):
 for f in range(8):
  if(f+r)%2==0:sq=r*4+(f//2);S[(f,r)],U[sq]=sq,(f,r)
for sq in range(32):
 f,r=U[sq];N[sq],J[sq]={},{}
 for df,dr in[(-1,1),(1,1),(-1,-1),(1,-1)]:
  nf,nr=f+df,r+dr
  if 0<=nf<8 and 0<=nr<8:
   N[sq][(df,dr)]=S[(nf,nr)]
   jf,jr=f+2*df,r+2*dr
   if 0<=jf<8 and 0<=jr<8:J[sq][(df,dr)]=(S[(nf,nr)],S[(jf,jr)])
def ps(pos):
 p=pos.split();b,sq=[0]*32,0
 for r in range(8):
  for f in range(8):
   if(f+r)%2==0:c=p[0][sq];b[sq]=1 if c=='b' else(2 if c=='B' else(-1 if c=='w' else(-2 if c=='W' else 0)));sq+=1
 return b,p[1]
def gm(b,sd):
 ib=sd=='b';fwd=[(-1,1),(1,1)] if ib else[(-1,-1),(1,-1)];ad=[(-1,1),(1,1),(-1,-1),(1,-1)];cr=7 if ib else 0;j,st=[],[]
 def fj(sq,p,path,caps,cb):
  ik=abs(p)==2;dirs=ad if ik else fwd;jp=False
  for d,(ns,js)in J[sq].items():
   if d not in dirs:continue
   mp=cb[ns]
   if mp!=0 and((mp>0)!=ib)and ns not in caps and cb[js]==0:
    jp=True;cd=not ik and(js//4)==cr;nc,np=caps+[ns],path+[js]
    if cd:j.append(("".join(sn(x) for x in np),nc,sq,js))
    else:
     nb=list(cb);nb[sq],nb[ns],nb[js]=0,0,p;fj(js,p,np,nc,nb)
  if not jp and len(path)>1:j.append(("".join(sn(x) for x in path),caps,path[0],path[-1]))
 for sq,p in enumerate(b):
  if p!=0 and((p>0)==ib):fj(sq,p,[sq],[],b)
 if not j:
  for sq,p in enumerate(b):
   if p!=0 and((p>0)==ib):
    for d,ns in N[sq].items():
     if d in(ad if abs(p)==2 else fwd)and b[ns]==0:st.append((sn(sq)+sn(ns),[],sq,ns))
 return j if j else st
def ev(b,sd):
 sc=bm=wm=bk=wk=0
 for sq,p in enumerate(b):
  if p==0:continue
  r,f=sq//4,(sq%4)*2+(sq//4&1);ik=abs(p)==2;val=300 if ik else 100;cent=14-abs(3.5-f)*2-abs(3.5-r)*2
  if p>0:
   if not ik:bm+=1;adv=r*15;back=20 if r==0 else 0
   else:bk+=1;adv=back=0
   sc+=val+adv+cent*3+back
  else:
   if not ik:wm+=1;adv=(7-r)*15;back=20 if r==7 else 0
   else:wk+=1;adv=back=0
   sc-=(val+adv+cent*3+back)
 if bm==0 and bk>0:sc+=bk*30
 if wm==0 and wk>0:sc-=wk*30
 return sc if sd=='b' else -sc
TT,ND={},0
def q(b,sd,alpha,beta,qd):
 global ND;ND+=1;val=ev(b,sd)
 if val>=beta or qd>=4:return val
 if alpha<val:alpha=val
 moves=gm(b,sd)
 if not moves or not moves[0][1]:return alpha
 for m,caps,s,e in moves:
  if not caps:continue
  nb=list(b);p=nb[s];nb[s]=0
  for c in caps:nb[c]=0
  nb[e]=(2 if p>0 else-2)if abs(p)==1 and(e//4)==(7 if sd=='b' else 0)else p
  sc=-q(nb,'w' if sd=='b' else'b',-beta,-alpha,qd+1)
  if sc>=beta:return beta
  if sc>alpha:alpha=sc
 return alpha
def F(b,sd,depth,alpha,beta):
 global ND;ND+=1;k=(tuple(b),sd,depth)
 if k in TT:return TT[k]
 if depth<=0:return q(b,sd,alpha,beta,0)
 moves=gm(b,sd)
 if not moves:return -99999
 moves.sort(key=lambda x:len(x[1]),reverse=True)
 best=-99999
 for m,caps,s,e in moves:
  nb=list(b);p=nb[s];nb[s]=0
  for c in caps:nb[c]=0
  nb[e]=(2 if p>0 else-2)if abs(p)==1 and(e//4)==(7 if sd=='b' else 0)else p
  sc=-F(nb,'w' if sd=='b' else'b',depth-1,-beta,-alpha)
  if sc>best:best=sc
  if sc>alpha:alpha=sc
  if alpha>=beta:break
 TT[k]=best
 return best
def C(x,L):
 global ND,TT;b,sd=ps(x);best=L[0];TT.clear();ND=0
 for d in range(1,8):
  if ND>40000:break
  alpha=-99999;moves=gm(b,sd)
  if not moves:break
  moves.sort(key=lambda x:len(x[1]),reverse=True)
  cb=moves[0][0];cs=-99999
  for m,caps,s,e in moves:
   if ND>40000:break
   nb=list(b);p=nb[s];nb[s]=0
   for c in caps:nb[c]=0
   nb[e]=(2 if p>0 else-2)if abs(p)==1 and(e//4)==(7 if sd=='b' else 0)else p
   sc=-F(nb,'w' if sd=='b' else'b',d-1,-99999,-alpha)
   if sc>cs:cs,cb=sc,m
   if sc>alpha:alpha=sc
  if cb in L:best=cb
  if ND>40000:break
 return best
if __name__=="__main__":
 while 1:
  g=P("/game",{})
  if g["status"]=="done":break
  while g["status"]=="your_move":
   g=P("/move",{"game":g["game"],"move":C(g["position"],g["legal_moves"])})
