-- Exact certificates for the two nonnormal degree-seven contraction models.
-- Execute with -q --read-only-files. The script itself writes no files.
loadPackage "VersalDeformations";
print("Macaulay2",version#"VERSION");
print("VersalDeformations",(options VersalDeformations)#Version);

dumpMatrix = (label,A) -> (
    print label;
    print("shape",numRows A,numColumns A);
    print toExternalString entries A;
);

f3Ideal = (S,lambda) -> (
    variables := if #gens S==8 then gens S else apply(gens coefficientRing S,v->sub(v,S));
    (a0,a1,b0,b1,b2,c0,c1,c2) := toSequence variables;
    trim(minors(2,matrix{{a0,b0,b1,c0,c1},{a1,b1,b2,c1,c2}})+
        ideal(b0^2+c0*c1+lambda*a0^3,
            b0*b1+c0*c2+lambda*a0^2*a1,
            b0*b2+c1*c2+lambda*a0*a1^2,
            b1*b2+c2^2+lambda*a1^3))
);

f5Ideal = (S,lambda) -> (
    variables := if #gens S==8 then gens S else apply(gens coefficientRing S,v->sub(v,S));
    (a,b,c,d,e,f,g,h) := toSequence variables;
    ideal(g^2-f*h+lambda*(-b^2*e+a^2*g),
        f*g-e*h+lambda*(-b^2*d-a*b*e+a^2*f),
        e*g-d*h+lambda*(-b^2*c-a*b*d),
        d*g-c*h+lambda*(-b^3+a^2*d),
        f^2-d*h+lambda*(-b^2*c-2*a*b*d),
        e*f-c*h+lambda*(-b^3-a*b*c),
        d*f-c*g-lambda*a*b^2,
        c*f-b*g+a*h+lambda*a^2*b,
        e^2-c*g+lambda*(-a*b^2-a^2*c),
        d*e-b*g+a*h,c*e-b*f+a*g+lambda*a^3,
        d^2-b*f+a*g,c*d-b*e+a*f,c^2-b*d+a*e)
);

-- The full T1 module of the NONISOLATED cone, with two gradings.
certifyConeModule = (label,S,I,annihilator,expectedDegrees) -> (
    F0 := gens I;
    assert(dim(S/I)==3);
    assert(numColumns F0==14);
    coneResolution := res coker F0;
    assert(length coneResolution==5);
    assert(rank coneResolution_5==1);
    R0 := gens ker F0;
    A := S/I;
    K := ker sub(transpose R0,A);
    J := image sub(transpose jacobian F0,A);
    M := K/J;
    minimalTangent := mingens M;
    tangentDegrees := degrees source minimalTangent;
    assert(sort tangentDegrees==sort expectedDegrees);
    negativeIndices := select(toList(0..numColumns minimalTangent-1),i->(tangentDegrees#i)#0==-1);
    assert(#negativeIndices==3);
    assert((sub(annihilator,A)*(minimalTangent_negativeIndices))%(gens J)==0);
    print("CONE MODULE",label);
    print("FULL T1 MODULE GENERATOR DEGREES",tangentDegrees);
    print("GENERIC CONDUCTOR ANNIHILATOR",annihilator);
    dumpMatrix("CONE_F0",F0);
    dumpMatrix("CONE_CENTRAL_SYZYGY",R0);
    dumpMatrix("FULL_CONE_T1_MINIMAL_GENERATOR",minimalTangent);
    dumpMatrix("FULL_CONE_T1_PRESENTATION",presentation prune M);
    print("CONE MODULE ASSERTIONS PASSED",label);
);

-- Exact flatness of the one-parameter cubic deformation, without truncation.
certifyCubicFamily = (label,S,coneIdeal,modelIdeal) -> (
    T := S[lambda,Degrees=>{-1}];
    -- Fixed equations in each family: their specializations must generate
    -- the full central ideal, and their relation module must specialize fully.
    familyIdeal := if label=="F3" then f3Ideal(T,lambda) else f5Ideal(T,lambda);
    F := gens familyIdeal;
    R := gens ker F;
    zeroParameter := map(S,T,{0_S});
    oneParameter := map(S,T,{1_S});
    F0 := zeroParameter F;
    assert(ideal F0==coneIdeal);
    assert(ideal(oneParameter F)==modelIdeal);
    centralRelations := gens ker F0;
    centralLift := map(target centralRelations,S^(numColumns R),
        apply(entries R,row->apply(row,e->zeroParameter(e))));
    assert(image centralLift==ker F0);
    assert(F*R==0);
    print("EXACT CUBIC FAMILY",label);
    dumpMatrix("CUBIC_FAMILY_EQUATION",F);
    dumpMatrix("CUBIC_FAMILY_SYZYGY",R);
    print("CUBIC FAMILY ASSERTIONS PASSED",label);
);

certifyModel = (label,S,I) -> (
    print("FULL MINIVERSAL MODEL",label);
    F0 := gens I;
    assert(dim(S/I)==3);
    assert(numColumns F0==14);
    modelResolution := res coker F0;
    assert(length modelResolution==5);
    assert(rank modelResolution_5==1);
    T1 := cotangentCohomology1 F0;
    T2 := cotangentCohomology2 F0;
    n := if label=="F3" then 5 else 6;
    assert(numColumns T1==n);
    assert(numColumns T2==5);
    assert(all(degrees source T1,d->d#0<0));
    print("FULL T1 DIMENSION AND WEIGHT",n,degrees source T1);
    print("FULL T2 DIMENSION AND WEIGHT",5,degrees source T2);
    (F,R,G,C) := versalDeformation(F0,T1,T2,HighestOrder=>16,
        Verbose=>2,PolynomialCheck=>true,SanityCheck=>true);
    T := ring first G;
    Ft := sum F; Rt := sum R; Gt := sum G; Ct := sum C;
    assert(#F<17);
    assert(transpose flatten(Ft*Rt)+Ct*Gt==0);
    zeroParameters := map(S,T,apply(n,i->0_S));
    centralRelations := gens ker F0;
    centralLift := map(target centralRelations,source centralRelations,
        apply(entries Rt,row->apply(row,e->zeroParameters(e))));
    assert(image centralLift==ker F0);
    assert(zeroParameters Ft==F0);
    constantC := map(target T2,source T2,entries zeroParameters(C#0));
    coboundaryMatrix := (transpose centralRelations) |
        (id_(S^(numColumns centralRelations)) ** F0);
    obstructionDegrees := degrees source T2;
    constantCoordinates := apply(5,j->(
        sameWeight := select(toList(0..4),i->obstructionDegrees#i==obstructionDegrees#j);
        coefficientLift := constantC_{j} // (T2_sameWeight | coboundaryMatrix);
        apply(5,i->if member(i,sameWeight) then
            coefficientLift_(position(sameWeight,k->k==i),0) else 0_S)
    ));
    basisChange := transpose matrix constantCoordinates;
    assert((constantC-T2*basisChange)%coboundaryMatrix==0);
    assert(basisChange==id_(S^5));
    quadraticIdentity := transpose flatten((F#0)*(R#2)+(F#1)*(R#1)+(F#2)*(R#0))+(C#0)*(G#0);
    assert(quadraticIdentity==0);
    baseIdeal := ideal Gt;
    if label=="F3" then (
        (p,q,r,s,v) := toSequence gens T;
        assert(baseIdeal==ideal(p^2,p*q-r*s,r^2,p*v,r*v));
        assert(baseIdeal==ideal(G#0));
        assert((gens baseIdeal)%ideal(p,r)==0);
        assert(p^2%baseIdeal==0 and r^2%baseIdeal==0);
    ) else (
        (p,q,r,s,v,w) := toSequence gens T;
        assert(baseIdeal==ideal(p^2-v^2*w^2/4,p*r,
            q*r+p*s+s*v*w/2,-r^2+p*v+v^2*w/2,-r*v));
        assert(ideal(G#0)==ideal(p^2,p*r,q*r+p*s,-r^2+p*v,-r*v));
        u := p+v*w/2;
        assert(baseIdeal==ideal(u^2-w*r^2,u*r,q*r+s*u,r^2-v*u,r*v));
        assert((gens baseIdeal)%ideal(u,r)==0);
        assert(u^3%baseIdeal==0 and r^3%baseIdeal==0);
    );
    print("LIFTING LIST LENGTHS",#F,#R,#G,#C);
    dumpMatrix("F0",F0);
    dumpMatrix("CENTRAL_SYZYGY",centralRelations);
    dumpMatrix("FULL_T1_BASIS",T1);
    dumpMatrix("FULL_T2_BASIS",T2);
    dumpMatrix("OBSTRUCTION_BASIS_CHANGE",basisChange);
    dumpMatrix("QUADRATIC_CLASS_IDENTITY",quadraticIdentity);
    dumpMatrix("F_TOTAL",Ft);
    dumpMatrix("R_TOTAL",Rt);
    dumpMatrix("G_PRIMARY",G#0);
    dumpMatrix("G_TOTAL",Gt);
    dumpMatrix("C_TOTAL",Ct);
    print("FULL MODEL ASSERTIONS PASSED",label);
);

-- Standard cone rings and their direct parameterizations.
P3=QQ[a0,a1,b0,b1,b2,c0,c1,c2];
cone3=f3Ideal(P3,0_P3);
Q3=QQ[s,t,A,B,C]/ideal(s*B^2+t*C^2);
coneMap3=map(Q3,P3,{s*A,t*A,s^2*B,s*t*B,t^2*B,s^2*C,s*t*C,t^2*C});
assert(cone3==ker coneMap3);
assert(degree(P3/cone3)==7);
model3standard=f3Ideal(P3,1_P3);
certifyCubicFamily("F3",P3,cone3,model3standard);

P5=QQ[a,b,c,d,e,f,g,h];
cone5=f5Ideal(P5,0_P5);
Q5=QQ[s,t,u,v];
coneMap5=map(Q5,P5,{s*u,t*u+s^6*v,s^5*t*v,s^4*t^2*v,s^3*t^3*v,
    s^2*t^4*v,s*t^5*v,t^6*v});
assert(cone5==ker coneMap5);
assert(degree(P5/cone5)==7);
model5standard=f5Ideal(P5,1_P5);
certifyCubicFamily("F5",P5,cone5,model5standard);

B3=QQ[a0,a1,b0,b1,b2,c0,c1,c2,
    Degrees=>{{1,2},{1,2},{1,3},{1,3},{1,3},{1,3},{1,3},{1,3}}];
certifyConeModule("F3",B3,f3Ideal(B3,0_B3),a0*a1,
    {{-1,-3},{-1,-2},{-1,-3},{1,0}});
B5=QQ[a,b,c,d,e,f,g,h,
    Degrees=>{{1,6},{1,7},{1,8},{1,9},{1,10},{1,11},{1,12},{1,13}}];
certifyConeModule("F5",B5,f5Ideal(B5,0_B5),b^3,
    {{-1,-8},{-1,-9},{-1,-10},{1,0}});

S3=QQ[a0,a1,b0,b1,b2,c0,c1,c2,Degrees=>{2,2,3,3,3,3,3,3}];
I3=f3Ideal(S3,1_S3);
certifyModel("F3",S3,I3);
S5=QQ[a,b,c,d,e,f,g,h,Degrees=>{6,7,8,9,10,11,12,13}];
I5=f5Ideal(S5,1_S5);
certifyModel("F5",S5,I5);

-- Ordinary blowup charts. All conductor points are covered by two charts.
U=QQ[z,A0,A1,B0,B1,B2,C0,C1,C2];
chartIdeal = (S,I,pivot,U) -> (
    z := U_0;
    images := apply(8,i->if i==pivot then z else z*U_(i+1));
    chartMap := map(U,S,images);
    divided := apply(flatten entries gens I,h->(chartMap(h)//z^2));
    saturate(ideal divided+ideal(U_(pivot+1)-1),ideal z)
);
J3a=chartIdeal(S3,I3,0,U);
assert(J3a==ideal(A0-1,B1-A1*B0,B2-A1^2*B0,
    C1-A1*C0,C2-A1^2*C0,B0^2+A1*C0^2+z));
J3b=chartIdeal(S3,I3,1,U);
assert(J3b==ideal(A1-1,B1-A0*B2,B0-A0^2*B2,
    C1-A0*C2,C0-A0^2*C2,A0*B2^2+C2^2+z));
print "F3 ORDINARY BLOWUP CHART ASSERTIONS PASSED";

U=QQ[z,A,B,C,D,E,F,G,H];
J5a=chartIdeal(S5,I5,0,U);
assert(J5a==ideal(A-1,E-B*D+C^2,F-B*E+C*D,
    G-B*F+D^2,H-B*G+D*E,C*E-D^2+z));
J5b=chartIdeal(S5,I5,1,U);
atLastConductorPoint=map(QQ,U,{0,0,1,0,0,0,0,0,0});
assert(atLastConductorPoint(gens J5b)==0);
assert(rank atLastConductorPoint(jacobian gens J5b)==6);
dumpMatrix("F5_B_CHART_EQUATION",gens J5b);
dumpMatrix("F5_B_CHART_JACOBIAN_AT_CONDUCTOR",atLastConductorPoint(jacobian gens J5b));
print "F5 ORDINARY BLOWUP CHART ASSERTIONS PASSED";

print "ALL NONNORMAL MODEL, TANGENT MODULE, AND MINIVERSAL ASSERTIONS PASSED";
exit 0;
