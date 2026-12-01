S='status'
Q=print
M='game'
L=len
K=list
I='w'
F=range
C='b'
B='.'
import json as N,os,sys as G,urllib.error,urllib.request
T=os.environ.get('MAKEFUN_ENV_URL')or G.exit('MAKEFUN_ENV_URL is not set')
U='abcdefgh'
def O(path,body):
	B=urllib.request.Request(T+path,data=N.dumps(body).encode(),headers={'content-type':'application/json'})
	try:
		with urllib.request.urlopen(B)as C:return N.load(C)
	except urllib.error.HTTPError as A:G.exit(f"{path}: HTTP {A.code} {A.read().decode(errors="replace")}")
def V(move):return[move[A:A+2]for A in F(0,L(move),2)]
def E(f,r):return r*4+(f-r%2)//2
def D(i):A=i//4;return i%4*2+A%2,A
def P(b,side):
	H=side;M=[];S=[]
	for A in F(32):
		G=b[A]
		if G==B or G.lower()!=H:continue
		T,U=D(A);d=[(1,1),(-1,1),(1,-1),(-1,-1)]if G.isupper()else[(1,1),(-1,1)]if H==C else[(1,-1),(-1,-1)]
		for(V,W)in d:
			X,Y=T+V,U+W
			if not(0<=X<8 and 0<=Y<8):continue
			N=E(X,Y)
			if b[N]==B:S.append([A,N])
			else:
				if b[N].lower()==H:continue
				Z,a=T+2*V,U+2*W
				if 0<=Z<8 and 0<=a<8:
					J=E(Z,a)
					if b[J]==B:M.append([A,J])
	if M:
		O=[]
		for P in M:
			A,J=P;G=b[A];L=K(b);L[A]=B;e,f=D(A);g,Q=D(J);L[E((e+g)//2,(f+Q)//2)]=B;c=G.isupper()or H==C and Q==7 or H==I and Q==0;L[J]=G.upper()if c else G
			if c:O.append(P)
			else:O.extend(R(L,P,H))
		return O
	return S
def R(cur,m,side):
	A=cur;F=m[-1];J,L=D(F);G=[]
	for(M,N)in[(1,1),(-1,1),(1,-1),(-1,-1)]:
		O,P=J+M,L+N
		if not(0<=O<8 and 0<=P<8):continue
		H=E(O,P)
		if A[H]==B or A[H].lower()==side:continue
		Q,S=J+2*M,L+2*N
		if not(0<=Q<8 and 0<=S<8):continue
		I=E(Q,S)
		if A[I]!=B:continue
		T=A[F];C=K(A);C[H]=B;C[F]=B;C[I]=T;G.extend(R(C,m+[I],side))
	if not G:return[m]
	return G
def J(b,m,side):
	b=K(b);A=b[m[0]];b[m[0]]=B
	for G in F(L(m)-1):M,N=D(m[G]);O,P=D(m[G+1]);b[E((M+O)//2,(N+P)//2)]=B
	H=m[-1];J=D(H)[1]
	if side==C and J==7:A='B'
	elif side==I and J==0:A='W'
	b[H]=A;return b
def H(b,side):
	H=0;I=0;K=0;L=0
	for E in F(32):
		G=b[E]
		if G==B:continue
		M,J=D(E)
		if G.lower()==C:
			A=280 if G.isupper()else 100
			if not G.isupper():
				A+=5*J
				if 2<=M<=5:A+=4
				if J==0:A+=6
				K+=1
			H+=A
		else:
			A=280 if G.isupper()else 100
			if not G.isupper():
				A+=5*(7-J)
				if 2<=M<=5:A+=4
				if J==7:A+=6
				L+=1
			I+=A
	if K==0 or L==0:
		if H>I:
			for E in F(32):
				if b[E]=='B':H+=10
		elif I>H:
			for E in F(32):
				if b[E]=='W':I+=10
	N=H-I;return N if side==C else-N
class W:
	def __init__(A):A.nodes=0
	def q(F,b,side,ply,alpha,beta):
		E=alpha;A=side;F.nodes+=1
		if F.nodes>=15000:return H(b,A)
		G=P(b,A)
		if not G:return H(b,A)
		K=[A for A in G if abs(D(A[0])[1]-D(A[-1])[1])>=2]
		if not K:return H(b,A)
		B=-10**9
		for M in K:
			L=-F.q(J(b,M,A),I if A==C else C,ply+1,-beta,-E)
			if L>B:B=L
			if B>E:E=B
			if E>=beta:break
		return B
	def neg(E,b,side,depth,ply,alpha,beta):
		G=depth;F=beta;B=alpha;A=side;E.nodes+=1
		if E.nodes>=15000:return H(b,A)
		K=P(b,A)
		if not K:return-100000+ply
		if G<=0:return E.q(b,A,0,B,F)
		D=-10**9
		for M in K:
			L=-E.neg(J(b,M,A),I if A==C else C,G-1,ply+1,-F,-B)
			if L>D:D=L
			if D>B:B=D
			if B>=F:break
		return D
def X(position,legal):
	G=position;A=legal;S=K(G.split()[0]);H=G.split()[1]
	if L(A)==1:return A[0]
	M=[]
	for B in A:T=V(B);M.append([E(U.index(A[0]),int(A[1])-1)for A in T])
	D=W();N=A[0]
	for X in F(2,13):
		O=-10**9;P=A[0];Q=True
		for(B,Y)in zip(A,M):
			R=-D.neg(J(S,Y,H),I if H==C else C,X-1,1,-10**9,10**9)
			if D.nodes>=15000:Q=False;break
			if R>O:O=R;P=B
		if not Q:break
		N=P
		if D.nodes>=15000:break
	return N
while True:
	A=O('/game',{})
	if A[S]=='done':break
	while A[S]=='your_move':A=O('/move',{M:A[M],'move':X(A['position'],A['legal_moves'])})
	Q(f"game {A[M]}: {A["outcome"]} by {A["reason"]}",file=G.stderr)
Q(f"done: {A.get("wins")} won, {A.get("draws")} drawn, {A.get("losses")} lost",file=G.stderr)