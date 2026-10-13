setRandomSeed 21016;
kk=ZZ/101;
S=kk[x_0..x_6];
psi=random(S^{2:0},S^{13:-1});
qmons=basis(2,S);
cubemons=basis(3,S);
skewPairs=subsets(toList(0..12),2);
baseB=matrix table(26,78,(r,c)->(
 a:=r//13; b:=r%13; p:=skewPairs#c;
 if b==p#1 then psi_(a,p#0) else if b==p#0 then -psi_(a,p#1) else 0_S
));
polyB=baseB ** vars S;
B=fold((a,b)->a||b,apply(entries polyB,row->sub(last coefficients(matrix{row},Monomials=>qmons),kk)));
<< "B size/rank " << (numRows B,numColumns B,rank B) << endl;
baseD=matrix table(3,26,(r,c)->(
 a:=c//13; j:=c%13;
 if r==0 then (if a==0 then psi_(0,j) else 0_S)
 else if r==1 then (if a==0 then psi_(1,j) else psi_(0,j))
 else (if a==1 then psi_(1,j) else 0_S)
));
polyD=baseD ** qmons;
D=fold((a,b)->a||b,apply(entries polyD,row->sub(last coefficients(matrix{row},Monomials=>cubemons),kk)));
assert(D*B==0);
<< "D size/rank " << (numRows D,numColumns D,rank D) << endl;
minorCoeff=sub(last coefficients(gens minors(2,psi),Monomials=>qmons),kk);
<< "quadratic minors span " << rank minorCoeff << endl;
"research/calabi-yau-threefold-hodge-bounds/work/tonoli-degree-sixteen/psi.m2" << toExternalString psi << close;
