-- New T1 and conormal calculation for flag-coupled-local-deformation.md.
-- This does not rerun the earlier global family or chart certificates.
S = QQ[z,W,E,v,X];
f = z*W;
g = E*(W+v*X);
D = matrix {{W,z,0,0,0},{0,E,W+v*X,E*X,E*v}};
fullTangentPresentation = D | f*id_(S^2) | g*id_(S^2);
reducedPresentation = matrix {
    {W,z,0,0,0,0,E*v*X},
    {0,E,W+v*X,E*X,E*v,z*v*X,0}
};
assert(image fullTangentPresentation == image reducedPresentation);

B = QQ[zz,EE,vv,XX];
P = matrix {
    {zz,0,0,0,EE*vv*XX},
    {EE,EE*XX,EE*vv,zz*vv*XX,0}
};
M = coker P;
aMap = map(M,B^1,matrix {{1_B},{0_B}});
bMap = map(M,B^1,matrix {{0_B},{1_B}});
assert(annihilator image aMap == ideal(zz*vv,zz*XX,EE*vv*XX));
assert(annihilator image bMap == ideal(EE*XX,EE*vv,zz*vv*XX));
assert(all(1..8,n -> hilbertFunction(n,M) == 7*n));
assert(hilbertFunction(0,M) == 2);
quotientByA = coker(P | matrix {{1_B},{0_B}});
assert(annihilator quotientByA == ideal(EE,zz*vv*XX));
print "The full T1 module, its two annihilators, and its graded dimensions are certified.";

-- Exact conormal identities in the original b=1 ambient coordinates.
K = frac(QQ[t]);
G = K[p,c,vo,x,y,A,u,T,Ep];
h = 1/(1+t); r = t/(1+t);
k = p*c+t; delta = k+1-vo;
deltaGlobal = u+1-h*vo;
Gcp = p*c-u+t-r*vo;
Gyc = c*y-deltaGlobal*T;
GAc = c*A-t*c*x+r*deltaGlobal*T;
Ggamma = (vo-t)*x-h*p*T+A;
Wglobal = A-t*x+r*y;
assert(c*Wglobal == GAc+r*Gyc);
assert(Ep*(delta*Wglobal+delta*vo*x+r*vo*y) ==
    k*y*Ep+delta*Ep*Ggamma+h*p*Ep*(T*Gcp-Gyc));
print "The exact conormal map includes the eliminated gamma and rolling equations.";

-- Two new coupled linear openings, with both parameters nonzero.
F = frac(QQ[aa,bb]);
H = F[z2,W2,E2,v2,X2];
openingEX = ideal(z2*W2-aa*E2,E2*(W2+v2*X2)-bb*X2);
openingXz = ideal(z2*W2-aa*X2,E2*(W2+v2*X2)-bb*z2);
assert(openingEX+minors(2,jacobian gens openingEX) == ideal(1_H));
assert(openingXz+minors(2,jacobian gens openingXz) == ideal(1_H));
print "The two distinct coupled linear families have smooth generic affine fibers.";
