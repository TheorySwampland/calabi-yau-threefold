-- Exact finite-field algebra for the compatible HU / degree-five center.
-- Run: M2 --script research/calabi-yau-threefold-deformation-finiteness/work/section-ring-continuation.m2
-- Generic characteristic-zero smoothness and the exact SR special fiber
-- are proved geometrically in section-ring-continuation.md, not sampled here.
setRandomSeed 1729;
k = ZZ/32003;
S = k[a,b,c,d,u,v,p,q,r,z];
rnd = () -> random(1,S);
rndE = () -> random(k)*p+random(k)*q+random(k)*r;
ww = apply(6,i -> rnd());
W = matrix{{0,ww#0,ww#1,ww#2},{-ww#0,0,ww#3,ww#4},{-ww#1,-ww#3,0,ww#5},{-ww#2,-ww#4,-ww#5,0}};
f = transpose matrix{apply(4,i -> rnd())};
u0 = rnd(); v0 = rnd();
alpha = rndE(); B1 = apply(4,i -> rndE()); B2 = apply(4,i -> rndE());
Y = matrix{{0,alpha,B1#0,B1#1,B1#2,B1#3},{-alpha,0,B2#0,B2#1,B2#2,B2#3},{-B1#0,-B2#0,0,ww#0,ww#1,ww#2},{-B1#1,-B2#1,-ww#0,0,ww#3,ww#4},{-B1#2,-B2#2,-ww#1,-ww#3,0,ww#5},{-B1#3,-B2#3,-ww#2,-ww#4,-ww#5,0}};
X = matrix{{u0},{v0}} || f;
I = ideal(Y*X)+pfaffians(6,Y);
J = ideal(p,q,r)+ideal(W*f)+pfaffians(4,W);
assert isSubset(I,J);
print("base dimension, degree",dim(S/I),degree(S/I));
print hilbertSeries(S/I,Reduce=>true);
print("center dimension, degree",dim(S/J),degree(S/J));
print hilbertSeries(S/J,Reduce=>true);
R = S/I;
JJ = sub(J,R);
print("starting colon",cpuTime());
pp = sub(S_6,R);
C = ideal(pp):JJ;
print("colon finished",cpuTime());
print degrees mingens C;
print mingens C;
h = (mingens C)_(0,1);
js = flatten entries gens JJ;
phis = apply(js,j -> (matrix{{h*j}} // matrix{{pp}})_(0,0));
assert all(toList(0..#js-1),i -> h*(js#i)==pp*(phis#i));
U = k[a,b,c,d,u,v,p,q,r,z,T];
IU = sub(I,U)+ideal apply(toList(0..#js-1),i -> T*sub(lift(js#i,S),U)-sub(lift(phis#i,S),U));
print("unprojection dimension, degree",dim(U/IU),degree(U/IU));
print hilbertSeries(U/IU,Reduce=>true);
print("unprojection generator degrees",degrees mingens IU);
print("unprojection ready",cpuTime());
