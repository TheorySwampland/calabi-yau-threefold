setRandomSeed 21016;
kk=ZZ/101;
S=kk[x_0..x_6];
psi=random(S^{2:0},S^{13:-1});
qmons=flatten entries basis(2,S);
skewPairs=subsets(toList(0..12),2);
cols=flatten apply(skewPairs,p->apply(toList(0..6),k->(
    vals=flatten apply(toList(0..1),a->apply(toList(0..12),b->if b==p#1 then psi_(a,p#0)*S_k else if b==p#0 then -psi_(a,p#1)*S_k else 0_S));
    flatten apply(vals,f->apply(qmons,q->sub(coefficient(q,f),kk)))
)));
B=transpose matrix cols;
<< "matrix " << numRows B << " " << numColumns B << endl;
K=gens kernel B;
<< "sections " << numColumns K << endl;
v=K*random(kk^(numColumns K),kk^1);
phi=matrix table(13,13,(a,b)->0_S);
scan(toList(0..#skewPairs-1),i->(
 p:=skewPairs#i;
 ff:=sum(toList(0..6),k->sub(v_(7*i+k,0),S)*S_k);
 phi=phi+matrix table(13,13,(a,b)->if a==p#0 and b==p#1 then ff else if a==p#1 and b==p#0 then -ff else 0_S);
));
assert(psi*phi==0);
<< "pfaffians" << endl;
I=saturate pfaffians(10,phi);
<< "codim/degree " << codim I << " " << degree I << endl;
<< betti gens I << endl;
"research/calabi-yau-threefold-hodge-bounds/work/tonoli-degree-sixteen/ideal.m2" << toExternalString I << close;
