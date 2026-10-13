-- The four-ray central chart and the split-p continuation of its full exterior.
-- This does not repeat the global scroll/coupling certificate.
needsPackage "PrimaryDecomposition";
R=QQ[p,c,v,x,Y];
H=x*Y-p^2;
J=ideal(H,p*v-c*Y^2,v*x-c*p*Y);
assert(dim(R/J)==3);
assert(saturate(J,ideal(p*c*Y))==J);
-- Inverting p,c,Y identifies this quotient with a Laurent polynomial ring.
F=res coker gens J;
assert(length F==2);
assert(rank F_2==2);

D=J+ideal(c*Y,c*p);
D1=ideal(c,v,H);
D2=ideal(c,p,x);
D3=ideal(p,Y,x);
D4=ideal(p,Y,v);
assert(D==intersect{D1,D2,D3,D4});
print "CENTRAL_DOMAIN_CM_TYPE_TWO_AND_REDUCED_BOUNDARY=true";

-- Columns are the primitive dual rays in the character basis (p,Y,c).
N=matrix{{0,1,2,1},{0,0,1,2},{1,1,0,0}};
assert(3*N_{1}+N_{3}==3*N_{0}+2*N_{2});
assert(det N_{0,1,2}==1);
print "FOUR_RAY_NON_Q_GORENSTEIN_RELATION=true";

S=QQ[p,c,v,x,Y,A,B,C,E,e,
    MonomialOrder=>{Weights=>{2,1,2,4,1,1,1,1,1,0},GRevLex}];
K=ideal(
    (p+e)*v-c*Y^2,
    v*x-c*p*Y,
    c*(x*Y-p*(p+e)),
    (p+e)*A,(p+e)*B,(p+e)*C,(p+e)*E,
    c*A,c*B,c*C,Y*B,Y*C,Y*E,A*C,A*E,B*E);
G=gens gb K;
L=ideal(p*v,v*x,c*x*Y,p*A,p*B,p*C,p*E,
        c*A,c*B,c*C,Y*B,Y*C,Y*E,A*C,A*E,B*E);
assert(numColumns G==16);
assert(ideal leadTerm G==L);
assert(saturate(K,ideal e)==K);
-- The original sixteen generators have these distinct leading monomials.
-- Their leading coefficients are one and no leading monomial involves e.
-- Hence they give a monic Groebner basis over QQ[e], proving flatness.
print "FULL_SPLIT_P_MONIC_FLAT_FAMILY=true";
