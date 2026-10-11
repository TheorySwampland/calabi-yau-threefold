-- Exact certificate for the C_6 # C_7 Huneke--Ulrich smoothing.
-- Run: M2 --script research/calabi-yau-threefold-deformation-finiteness/work/section-ring-hu.m2
-- The general smooth HU format is a cited geometric input; no random
-- smoothness test or large saturation is needed for this calculation.

S = QQ[a,b,c,d,u,v,p,q,r];
Y = matrix{{0,q,p,r,0,0},{-q,0,0,0,p,r},{-p,0,0,d,0,0},
           {-r,0,-d,0,0,0},{0,-p,0,0,0,a},{0,-r,0,0,-a,0}};
X = transpose matrix{{u,v,b,0,0,c}};
I = ideal(Y*X) + pfaffians(6,Y);

-- Greatest-weight terms for w(u)=w(v)=w(q)=1, all other weights zero.
-- The two cyclic orders are (a,b,c,d,u,v) and (a,b,c,d,r,q,p).
G = ideal(q*v+p*b,-q*u+r*c,-p*u,-r*u-b*d,-p*v+a*c,-r*v,a*d*q,
          a*c*u,b*d*v,b*d*p,a*c*r,b*p*r,c*p*r,a*b*c*d,
          a*c*q+b*p^2,b*d*q+c*r^2);
K = ideal(q*v,q*u,p*u,r*u,p*v,r*v,a*d*q,
          a*c*u,b*d*v,b*d*p,a*c*r,b*p*r,c*p*r,a*b*c*d,
          a*c*q,b*d*q);
assert(G == I);
H1 = hilbertSeries(S/I,Reduce=>true);
H0 = hilbertSeries(S/K,Reduce=>true);
assert(numerator H1 == numerator H0);
assert(denominator H1 == denominator H0);
assert(dim(S/I) == 4);
assert(degree(S/I) == 21);
print("dimension",dim(S/I),"degree",degree(S/I));
print H1;
print "verified exact initial ideal by containment and full Hilbert equality";

-- Raw homogeneous HU family. Saturation certificates have exponent <= 3,
-- so a t^4 perturbation of all linear matrix/vector data preserves K.
T = QQ[t,a,b,c,d,u,v,p,q,r,Degrees=>{0,1,1,1,1,1,1,1,1,1}];
Yt = matrix{{0,t*q,t*p,t*r,0,0},{-t*q,0,0,0,t*p,t*r},
            {-t*p,0,0,d,0,0},{-t*r,0,-d,0,0,0},
            {0,-t*p,0,0,0,a},{0,-t*r,0,0,-a,0}};
Xt = transpose matrix{{u,v,t^2*b,0,0,t^2*c}};
huEntries = flatten entries(Yt*Xt);
assert(huEntries == {t*q*v+t^3*b*p,-t*q*u+t^3*c*r,-t*p*u,
              -t*r*u-t^2*b*d,-t*p*v+t^2*a*c,-t*r*v});
assert(pfaffians(6,Yt) == ideal(t*a*d*q));
h1=huEntries#0; h2=huEntries#1; h3=huEntries#2;
h4=huEntries#3; h5=huEntries#4; h6=huEntries#5;
A=a*c; B=b*d;
assert(u*h5-v*h3 == t^2*A*u);
assert(u*h6-v*h4 == t^2*B*v);
assert(r*h3-p*h4 == t^2*B*p);
assert(r*h5-p*h6 == t^2*A*r);
assert(p*h1+q*h5 == t^2*(A*q+t*b*p^2));
assert(r*h2-q*h4 == t^2*(B*q+t*c*r^2));
assert(r*h1+q*h6 == t^3*b*p*r);
assert(p*h2-q*h3 == t^3*c*p*r);
assert(-t*A*h4-r*(u*h5-v*h3) == t^3*A*B);
print "verified all sixteen finite saturation certificates, maximum exponent 3";
