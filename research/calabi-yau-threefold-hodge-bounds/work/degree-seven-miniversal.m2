-- Exact characteristic-zero certificate for the singular degree-seven type-II germ.
-- Run with -q and --read-only-files; redirect stdout to the adjacent certificate.
-- This script performs no filesystem writes.

loadPackage "VersalDeformations";
print ("Macaulay2",version#"VERSION");
print ("VersalDeformations",(options VersalDeformations)#Version);

-- Verify the partially symmetric determinantal presentation of the ambient cone.
P = QQ[c1,c2,c3,d11,d12,d13,d22,d23,d33];
Q = QQ[x0,x1,x2,x3];
ambientMap = map(Q,P,{x0*x1,x0*x2,x0*x3,x1^2,x1*x2,x1*x3,x2^2,x2*x3,x3^2});
ambientIdeal = trim minors(2,matrix {{d11,d12,d13,c1},{d12,d22,d23,c2},{d13,d23,d33,c3}});
assert(ambientIdeal == ker ambientMap);
print "AMBIENT TORIC KERNEL VERIFIED";

-- Eliminate a1 using a1+b22+b33^2=0.
S = QQ[a2,a3,b11,b12,b13,b22,b23,b33,Degrees=>{4,3,4,4,3,4,3,2}];
a1 = -b22-b33^2;
symmetricMatrix = matrix {{b11,b12,b13,a1},{b12,b22,b23,a2},{b13,b23,b33,a3}};
I = trim minors(2,symmetricMatrix);
F0 = gens I;
assert(dim(S/I)==3);
assert(numColumns F0==14);

-- These calls compute the whole finite-dimensional cotangent cohomology spaces.
T1 = cotangentCohomology1 F0;
T2 = cotangentCohomology2 F0;
assert(numColumns T1==3);
assert(numColumns T2==4);
assert(degrees source T1=={{-4},{-3},{-2}});
assert(degrees source T2=={{-7},{-7},{-6},{-6}});
print ("T1 dimension and weights",numColumns T1,degrees source T1);
print ("T2 dimension and weights",numColumns T2,degrees source T2);

-- PolynomialCheck certifies exact termination, rather than a truncated solution.
(F,R,G,C) = versalDeformation(F0,T1,T2,HighestOrder=>8,Verbose=>2,
    PolynomialCheck=>true,SanityCheck=>true);
T = ring first G;
u = T_0;
v = T_1;
w = T_2;
Ftotal = sum F;
Rtotal = sum R;
Gtotal = sum G;
Ctotal = sum C;
assert(ideal Gtotal==ideal(u*v,v^2));
assert(transpose flatten(Ftotal*Rtotal)+Ctotal*Gtotal==0);
assert(#F<9);
print ("Lifting list lengths",#F,#R,#G,#C);
print "EXACT POLYNOMIAL DEFORMATION IDENTITY VERIFIED";
print "BASE IDEAL: (u*v,v^2), with u=t_1, v=t_2, w=t_3";

-- The lifted relations specialize to the entire central relation module.
zeroParameters = map(S,T,{0_S,0_S,0_S});
centralRelations = gens ker F0;
centralLift = map(target centralRelations,source centralRelations,
    apply(entries Rtotal,row->apply(row,e->zeroParameters(e))));
assert(image centralLift==ker F0);
assert(zeroParameters(Ftotal)==F0);
print "CENTRAL EQUATION AND FULL SYZYGY SPECIALIZATION VERIFIED";

-- Certify that the displayed quadratic obstructions use an actual T2 basis.
-- Two cocycles differ by a coboundary precisely when their difference lies in
-- image(transpose CENTRAL_SYZYGY) + I*S^35.
constantC = map(target T2,source T2,entries zeroParameters(C#0));
coboundaryMatrix = (transpose centralRelations) | (id_(S^(numColumns centralRelations)) ** F0);
coefficientLift = constantC // (T2 | coboundaryMatrix);
basisChange = coefficientLift^{0..3};
assert((constantC-T2*basisChange)%coboundaryMatrix==0);
assert(det basisChange!=0);
assert(degree det basisChange=={0});
assert(G#0==Gtotal);
assert(transpose flatten((F#0)*(R#2)+(F#1)*(R#1)+(F#2)*(R#0))+(C#0)*(G#0)==0);
print "QUADRATIC OBSTRUCTION CLASS AND BASIS VERIFIED";

-- Identify the reduced family with an embedded hypersurface deformation.
B33 = sub(b33,T)-w;
B22 = sub(b22,T)-u+w^2;
A1 = -sub(b22,T)-(sub(b33,T))^2;
embeddedMatrix = matrix {
    {sub(b11,T),sub(b12,T),sub(b13,T),A1},
    {sub(b12,T),B22,sub(b23,T),sub(a2,T)},
    {sub(b13,T),sub(b23,T),B33,sub(a3,T)}
};
reducedFamily = ideal Ftotal+ideal v;
embeddedFamily = minors(2,embeddedMatrix)+ideal v;
assert(reducedFamily==embeddedFamily);
assert(A1+B22+B33^2+2*w*B33+u==0);
print "REDUCED FAMILY EMBEDDED-COORDINATE IDENTITY VERIFIED";

-- Preserve every exact matrix entry, including all lifted syzygies.
dumpMatrix = (label,A) -> (
    print label;
    print ("shape",numRows A,numColumns A);
    print toExternalString entries A;
);
dumpMatrix("F0",F0);
dumpMatrix("CENTRAL_SYZYGY",centralRelations);
dumpMatrix("T1_BASIS",T1);
dumpMatrix("T2_BASIS",T2);
dumpMatrix("OBSTRUCTION_BASIS_CHANGE",basisChange);
dumpMatrix("QUADRATIC_CLASS_IDENTITY",transpose flatten((F#0)*(R#2)+(F#1)*(R#1)+(F#2)*(R#0))+(C#0)*(G#0));
dumpMatrix("F_TOTAL",Ftotal);
dumpMatrix("R_TOTAL",Rtotal);
dumpMatrix("G_TOTAL",Gtotal);
dumpMatrix("C_TOTAL",Ctotal);
print "ALL ASSERTIONS PASSED";
exit 0;
