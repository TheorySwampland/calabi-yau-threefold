-- Exact characteristic-zero certificates for all singular normal degree-six types.
-- Run only with -q and --read-only-files. The script itself writes no files.
loadPackage "VersalDeformations";
print("Macaulay2",version#"VERSION");
print("VersalDeformations",(options VersalDeformations)#Version);

dumpMatrix = (label,A) -> (
    print label;
    print("shape",numRows A,numColumns A);
    print toExternalString entries A;
);

-- A positive-weight construction is only used to construct a flat local model.
-- It is not claimed to be the full deformation of the nonisolated tangent cone.
positiveModel = (label,P,coneIdeal,parameterValues) -> (
    print("POSITIVE CONE CONSTRUCTION",label);
    F0 := gens trim coneIdeal;
    T1 := cotangentCohomology1(1,F0);
    T2 := cotangentCohomology2 F0;
    assert(numColumns T1==#parameterValues);
    (F,R,G,C) := versalDeformation(F0,T1,T2,HighestOrder=>8,
        Verbose=>2,PolynomialCheck=>true,SanityCheck=>true);
    T := ring first G;
    Ft := sum F; Rt := sum R; Gt := sum G; Ct := sum C;
    assert(Gt==0);
    assert(transpose flatten(Ft*Rt)+Ct*Gt==0);
    zeroParameters := map(P,T,apply(#parameterValues,i->0_P));
    centralRelations := gens ker F0;
    centralLift := map(target centralRelations,source centralRelations,
        apply(entries Rt,row->apply(row,e->zeroParameters(e))));
    assert(image centralLift==ker F0);
    assert(zeroParameters(Ft)==F0);
    specialize := map(P,T,apply(parameterValues,x->sub(x,P)));
    modelIdeal := ideal specialize Ft;
    dumpMatrix("CONE_F0",F0);
    dumpMatrix("CONE_CENTRAL_SYZYGY",centralRelations);
    dumpMatrix("POSITIVE_T1_BASIS",T1);
    dumpMatrix("POSITIVE_F_TOTAL",Ft);
    dumpMatrix("POSITIVE_R_TOTAL",Rt);
    dumpMatrix("SPECIALIZED_MODEL",gens modelIdeal);
    print("POSITIVE CONSTRUCTION ASSERTIONS PASSED",label);
    modelIdeal
);

-- Complete miniversality follows from these exact identities, full T1/T2 bases,
-- lifted central syzygies, and the independent primary obstruction calculation.
certifyModel = (label,S,modelIdeal,n,indices) -> (
    print("FULL MINIVERSAL MODEL",label);
    F0 := gens modelIdeal;
    assert(dim(S/modelIdeal)==3);
    assert(numColumns F0==9);
    residueResolution := res coker F0;
    assert(length residueResolution==4);
    assert(rank residueResolution_4==1);
    print "COHEN-MACAULAY GORENSTEIN RESOLUTION VERIFIED";
    T1 := cotangentCohomology1 F0;
    T2 := cotangentCohomology2 F0;
    assert(numColumns T1==n+3);
    assert(numColumns T2==2);
    print("T1 dimension and weights",numColumns T1,degrees source T1);
    print("T2 dimension and weights",numColumns T2,degrees source T2);
    (F,R,G,C) := versalDeformation(F0,T1,T2,HighestOrder=>12,
        Verbose=>2,PolynomialCheck=>true,SanityCheck=>true);
    T := ring first G;
    Ft := sum F; Rt := sum R; Gt := sum G; Ct := sum C;
    x := T_(indices#0); y := T_(indices#1); z := T_(indices#2);
    baseIdeal := ideal(x*y,x*z);
    assert(ideal Gt==baseIdeal);
    assert(baseIdeal==intersect(ideal x,ideal(y,z)));
    assert(transpose flatten(Ft*Rt)+Ct*Gt==0);
    assert(#F<13);
    zeroParameters := map(S,T,apply(n+3,i->0_S));
    centralRelations := gens ker F0;
    centralLift := map(target centralRelations,source centralRelations,
        apply(entries Rt,row->apply(row,e->zeroParameters(e))));
    assert(image centralLift==ker F0);
    assert(zeroParameters(Ft)==F0);
    constantC := map(target T2,source T2,entries zeroParameters(C#0));
    coboundaryMatrix := (transpose centralRelations) |
        (id_(S^(numColumns centralRelations)) ** F0);
    coefficientLift := constantC // (T2 | coboundaryMatrix);
    basisChange := coefficientLift^{0..1};
    assert((constantC-T2*basisChange)%coboundaryMatrix==0);
    assert(det basisChange!=0);
    assert(degree det basisChange=={0});
    assert(G#0==Gt);
    quadraticIdentity := transpose flatten((F#0)*(R#2)+(F#1)*(R#1)+(F#2)*(R#0))+(C#0)*(G#0);
    assert(quadraticIdentity==0);
    print("Lifting list lengths",#F,#R,#G,#C);
    print("BASE VARIABLES x,y,z",indices);
    dumpMatrix("F0",F0);
    dumpMatrix("CENTRAL_SYZYGY",centralRelations);
    dumpMatrix("T1_BASIS",T1);
    dumpMatrix("T2_BASIS",T2);
    dumpMatrix("OBSTRUCTION_BASIS_CHANGE",basisChange);
    dumpMatrix("QUADRATIC_CLASS_IDENTITY",quadraticIdentity);
    dumpMatrix("F_TOTAL",Ft);
    dumpMatrix("R_TOTAL",Rt);
    dumpMatrix("G_TOTAL",Gt);
    dumpMatrix("C_TOTAL",Ct);
    print("FULL MODEL ASSERTIONS PASSED",label);
);

-- The two smooth ambient Fano threefold constructions.
P=QQ[c000,c001,c010,c011,c100,c101,c110,c111];
Q=QQ[x0,x1,y0,y1,z0,z1];
segreMap=map(Q,P,{x0*y0*z0,x0*y0*z1,x0*y1*z0,x0*y1*z1,
    x1*y0*z0,x1*y0*z1,x1*y1*z0,x1*y1*z1});
segreIdeal=trim ker segreMap;
assert(numColumns gens segreIdeal==9);
S3=QQ[t000,t001,t010,t011,t101,t110,t111,Degrees=>{5,4,4,3,3,3,2}];
segreSection=map(S3,P,{t000,t001,t010,t011,-t001-t010-t111^2,t101,t110,t111});
I3=trim segreSection segreIdeal;
certifyModel("A1 with three lines",S3,I3,1,{0,1,2});

SA2=QQ[a,b,c,d,e,f,g,Degrees=>{5,6,7,4,5,3,4}];
flagMatrix=matrix{{a,b,c},{d,e,-b-f^2},{f,g,-a-e}};
IA2=trim minors(2,flagMatrix);
certifyModel("A2",SA2,IA2,2,{3,0,1});

-- Anticanonical polygon of the A1 surface with four lines.
P4=QQ[a,b,c,d,e,f,g];
Q4=QQ[x,y,z];
coneMap4=map(Q4,P4,{y^2*z,y^3*z,x*z,x*y*z,x*y^2*z,x^2*z,x^2*y*z});
model4=positiveModel("A1 with four lines",P4,ker coneMap4,{1});
S4=QQ[a,b,c,d,e,f,g,Degrees=>{3,4,2,3,4,3,4}];
transfer4=map(S4,P4,gens S4);
I4=transfer4 model4;
certifyModel("A1 with four lines",S4,I4,1,{1,0,2});

-- Anticanonical polygon of the surface with two A1 points.
P11=QQ[a,b,c,d,e,f,g];
Q11=QQ[x,y,z];
coneMap11=map(Q11,P11,{y^2*z,x*z,x*y*z,x*y^2*z,x^2*z,x^2*y*z,x^3*z});
model11=positiveModel("2A1",P11,ker coneMap11,{1,1});
S11=QQ[a,b,c,d,e,f,g,Degrees=>{2,2,3,4,4,5,6}];
transfer11=map(S11,P11,gens S11);
I11=transfer11 model11;
certifyModel("2A1",S11,I11,2,{1,0,2});

-- P(1,2,3), whose two singularities are A2 and A1.
P21=QQ[a,b,c,d,e,f,g];
Q21=QQ[x,y,z];
coneMap21=map(Q21,P21,{x^6,x^4*y,x^2*y^2,y^3,x^3*z,x*y*z,z^2});
model21=positiveModel("A2+A1",P21,ker coneMap21,{1,1,0});
S21=QQ[a,b,c,d,e,f,g,Degrees=>{29,22,15,8,19,12,9}];
transfer21=map(S21,P21,gens S21);
I21=transfer21 model21;
certifyModel("A2+A1",S21,I21,3,{1,0,2});

-- Verify the ordinary blowup charts at every singular point of the toric E.
-- Capital letters are the chart coordinates; the unused pivot is set to 1.
U=QQ[s,A,B,C,D,E,F,G];
chartIdeal = (S,I,pivot) -> (
    images := apply(7,i->s*U_(i+1));
    images = apply(7,i->if i==pivot then s else images#i);
    chartMap := map(U,S,images);
    divided := apply(flatten entries gens I,h->(chartMap(h)//s^2));
    total := ideal divided + ideal(U_(pivot+1)-1);
    saturate(total,ideal s)
);

J4=chartIdeal(S4,I4,2);
expected4=ideal(C-1,E-D^2,B-A*D,G-D*F,D^2-A*F+s);
assert(J4==expected4);
print "A1 FOUR-LINE C-CHART VERIFIED: D^2-A*F+s=0";

J11a=chartIdeal(S11,I11,0);
expected11a=ideal(A-1,E-B*D-s,F-C*D,G-D*E,C^2-B*D+s*(B^3-1));
assert(J11a==expected11a);
print "2A1 A-CHART VERIFIED: C^2-B*D+s*(B^3-1)=0";

J11b=chartIdeal(S11,I11,1);
expected11b=ideal(B-1,D-A*E+s*A^3,F-C*(E-s*A^2),G-E*(E-s*A^2),C^2-A*E+s);
assert(J11b==expected11b);
print "2A1 B-CHART VERIFIED: C^2-A*E+s=0";

J21d=chartIdeal(S21,I21,3);
expected21d=ideal(D-1,F^2-C*G+s,E-C*F-s*G^3,B-C^2-s*F*G^2,
    A-B*C-s^2*F*G-s*E*G^2);
assert(J21d==expected21d);
print "A2+A1 D-CHART VERIFIED: F^2-C*G+s=0";

J21g=chartIdeal(S21,I21,6);
expected21g=ideal(G-1,C-F^2-s*D^3,B-E*F-s*C*D^2,A-E^2-s*B*D^2,D*E-C*F-s);
assert(J21g==expected21g);
print "A2+A1 G-CHART VERIFIED: D*E-F^3-s*(D^3*F+1)=0";

print "ALL FIVE MODEL AND BLOWUP CHART ASSERTIONS PASSED";
exit 0;
