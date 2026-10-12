-- Targeted geometry of the eleven-coordinate component at s=1.
-- This does not run the full-family 549-pair flatness certificate.
needsPackage "PrimaryDecomposition";
R=QQ[u,v,a,b,c,d,p,q,T,x,y];
I=ideal(a*c-u^2+T^2,p*c-u*b,a*b-(u-v)*p,a*q-u*d,p*q-T^2,p*d-v*a,
        c*d-(u-v)*q,b*q-v*c,b*d+v^2-T^2,T*x-u*p,T*y-v*a,
        u*v-T^2,u*y-T*a,v*x-T*p,x*q-T*u,x*d-T*a,y*q-T*d,y*c-T*(u-v));
J=saturate(I,ideal T);
assert(J==I+ideal(x*y-a*p));
print("CENTRAL_DIM_DEG="|toString(dim(R/I),degree(R/I)));
print("Z_DIM_DEG="|toString(dim(R/J),degree(R/J)));
print("Z_HILB="|toString hilbertSeries(R/J,Reduce=>true));
print("Z_PROJECTIVE_DIMENSION="|toString length res coker gens J);

boundaryIdeal=J+ideal T;
boundaryList=minimalPrimes boundaryIdeal;
print("BOUNDARY_HILB="|toString hilbertSeries(R/boundaryIdeal,Reduce=>true));
scan(boundaryList,P->(
  otherPrimes=intersect select(boundaryList,Q->Q!=P);
  primaryPart=saturate(boundaryIdeal,otherPrimes);
  print("BOUNDARY_MULTIPLICITY="|toString(degree(R/primaryPart)//degree(R/P),degree(R/P),gens trim P));
));

centralExterior=saturate(I,ideal(x*y-a*p));
print("CENTRAL_EXTERIOR="|toString apply(minimalPrimes centralExterior,P->gens trim P));

D=J+ideal(T,u*b,v*p);
assert(D==intersect boundaryList);
print("D_HILB="|toString hilbertSeries(R/D,Reduce=>true));
print("D_BETTI="|toString betti res coker gens D);
assert(isSubset(ideal(T,u*b,v*p)*ideal(x*y-a*p),I));
print("CONDUCTOR_GENERATORS_ANNIHILATE_XY_MINUS_AP=true");
