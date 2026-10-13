-- New local calculation on b=1; no old full-family certificate is rerun.
S=QQ[p,c,v,T,x,z];
u=p*c; a=p^2*c-v*p; b=1_S; d=T^2-v^2; q=v*c; y=p*T-z;
H=ideal(a*c-u^2+T^2,p*c-u*b,a*b-(u-v)*p,a*q-u*d,p*q-T^2,p*d-v*a,
        c*d-(u-v)*q,b*q-v*c,b*d+v^2-T^2,T*x-u*p,T*y-v*a,
        u*v-T^2,u*y-T*a,v*x-T*p,x*q-T*u,x*d-T*a,y*q-T*d,y*c-T*(u-v),
        x*y-a*p);
B=ideal(T^2-p*c*v,T*x-p^2*c,v*x-T*p,c*z-T*v,T*z-p*v^2,x*z-p^2*v);
assert(H==B);
assert(saturate(B,ideal(p*c*v*T*x*z))==B);
print("EXACT_TORIC_CHART=true");
print("CHART_DIMENSION="|toString dim(S/B));

-- Rows of N are primitive rays, columns of M are p,v,T,c,x,z exponents.
N=matrix{{0,1,2},{0,1,1},{2,0,1},{1,3,2},{1,0,1}};
M=matrix{{1,0,0,-1,1,1},{0,1,0,-1,-1,2},{0,0,1,2,1,-1}};
print("VALUATION_MATRIX="|toString(N*M));
assert(rank(N)==3);
assert(rank(N | matrix{{1},{1},{1},{1},{1}})==4);
print("CANONICAL_Q_CARTIER=false");

n1={0,1,2}; n2={0,1,1}; n3={2,0,1}; n4={1,3,2}; n5={1,0,1};
rr={1,1,1}; ss={1,1,2};
coneList={{rr,n1,n2},{rr,n2,n4},{rr,n3,n5},{ss,rr,n5},{ss,n5,n1},{ss,n1,rr}};
detList=apply(coneList,C->det matrix C);
assert(all(detList,t->abs(t)==1));
print("RESOLUTION_CONE_DETERMINANT="|toString detList);
print("RESOLUTION_T_MULTIPLICITY="|toString apply(coneList,C->apply(C,w->w#2)));

-- Local lattice-index checks after T=s^2. In an original smooth cone,
-- the new lattice is {a: sum_i(m_i*a_i) is even}, of index two.
-- Listed columns are rays of a regular subdivision in that lattice.
-- Face insertion order 12,23,13; every other order permutes coordinates.
case111={{{2,0,0},{1,1,0},{1,0,1}},
         {{1,0,1},{1,1,0},{0,0,2}},
         {{1,1,0},{0,2,0},{0,1,1}},
         {{1,1,0},{0,1,1},{0,0,2}}};
case112={{{2,0,0},{1,1,0},{0,0,1}},
         {{0,2,0},{1,1,0},{0,0,1}}};
case122={{{2,0,0},{0,1,0},{0,0,1}}};
scan({case111,case112,case122},Cs->assert(all(Cs,C->abs(det matrix C)==2)));
print("QUADRATIC_BASE_CHANGE_LOCAL_FAN_INDEX=true");
