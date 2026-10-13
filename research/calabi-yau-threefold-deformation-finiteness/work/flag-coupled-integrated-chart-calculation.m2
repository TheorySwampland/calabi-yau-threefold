-- Exact local geometry for flag-coupled-integrated-chart.md.
-- The global equations in the middle block are its b=1 substitution.
K = frac(QQ[t]);
S = K[p,c,v,X,Y,E,di,li];
r = t/(1+t);
delta = p*c-v+1+t;
ell = 1-v;
k = p*c+t;
W = k*Y-v*X;

M = matrix {
    {0,0,p,Y,0},
    {0,0,c*Y,v,E},
    {-p,-c*Y,0,0,c*X},
    {-Y,-v,0,0,k},
    {0,-E,-c*X,-k,0}
};
J = ideal(p*v-c*Y^2,c*X*Y-p*k,c*W,p*E,Y*E);
assert(J == pfaffians(4,M));

u = p*c+t-r*v;
a = p*(p*c+t-v);
y = delta*Y;
T = c*Y;
q = c*v;
d = c^2*Y^2-v^2+t*v;
x = X-r*Y;
A = W+t*x-r*y;
C = W*E*li;
B = W^2*E*li^2;
b = 1_S;

globalEquations = matrix {{
    u*y-((1)*a*T + (1)*p*T + (t)*y*b + (-t/(t + 1))*y*v),
    u*A-((-t/(t^2 + 2*t + 1))*p*T + (t/(t + 1))*A*b + (-t/(t + 1))*A*v + (-t/(t + 1))*a*T + (t)*u*x + (-t^2/(t + 1))*b*x),
    u*B-((t)*B*b + (-t/(t + 1))*B*v),
    u*C-((t)*C*b + (-t/(t + 1))*C*v),
    u*E-((t)*E*b + (-t/(t + 1))*E*v),
    u*v-((1)*T*T + (t)*v*b + (-t/(t + 1))*v*v),
    a*A-((t)*a*x + (-t/(t + 1))*a*y),
    a*B-(0),
    a*C-(0),
    a*E-(0),
    a*c-((1)*u*u + ((t - 1)/(t + 1))*T*T + (-t)*u*b + (t^2/(t + 1))*v*b + (-t^2/(t^2 + 2*t + 1))*v*v),
    a*b-((1)*u*p + (-1/(t + 1))*v*p),
    a*q-((1)*u*d + (-t)*T*T + (t/(t + 1))*v*d + (t)*v*v + (-t^2)*v*b),
    y*B-(0),
    y*C-(0),
    y*E-(0),
    y*c-((1)*u*T + (-1/(t + 1))*v*T + (1)*b*T),
    y*q-((1)*d*T + (1)*v*T),
    y*T-((1)*a*v + (1)*v*p),
    A*C-((1)*B*b + (-1)*B*v + (t)*C*x),
    A*E-((1)*C*b + (-1)*C*v + (t)*E*x),
    A*c-((-t/(t + 1))*b*T + (t/(t^2 + 2*t + 1))*v*T + (t)*c*x + (-t/(t + 1))*u*T),
    A*p-((t)*x*p + (-t/(t + 1))*y*p),
    A*q-((-t/(t + 1))*d*T + (-t/(t + 1))*v*T + (t)*u*T),
    A*T-((-t/(t + 1))*v*p + (-t/(t + 1))*a*v + (t)*u*p),
    B*E-((1)*C*C),
    B*c-(0),
    B*p-(0),
    B*q-(0),
    B*T-(0),
    C*c-(0),
    C*p-(0),
    C*q-(0),
    C*T-(0),
    E*p-(0),
    E*T-(0),
    c*d-((1)*u*q + (-1/(t + 1))*v*q),
    c*p-((1)*u*b + (-t)*b*b + (t/(t + 1))*v*b),
    v*x-((1/(t + 1))*p*T + (-1)*A*b + (t)*b*x),
    b*d-((-1)*v*v + (1)*T*T + (t)*v*b),
    b*q-((1)*c*v),
    x*d-((1)*a*T + (1)*A*v),
    x*q-((1)*u*T),
    x*T-((1)*u*p),
    d*p-((1)*a*v),
    p*q-((1)*T*T)
}};
localizers = ideal(di*delta-1,li*ell-1);
assert(ideal globalEquations+localizers == J+localizers);
print "The complete b=1 equations equal the five Pfaffians after delta and 1-v localization.";

-- The following model records an exact isomorphism after inverting k.
N = QQ[z,W0,E0,v0,X0];
I = ideal(z*W0,E0*(W0+v0*X0));
branchIdeals = {
    ideal(z,E0), ideal(z,W0+v0*X0), ideal(W0,E0),
    ideal(W0,v0), ideal(W0,X0)
};
assert(I == intersect branchIdeals);
assert(all(branchIdeals, P -> codim P == 2));

singularSupport = ideal(z,E0,W0+v0*X0);
coordinateSurfaces = {
    ideal(W0,z,v0), ideal(W0,z,X0), ideal(W0,z,E0),
    ideal(W0,v0,X0), ideal(W0,v0,E0), ideal(W0,X0,E0)
};
singularSupport = intersect prepend(singularSupport,coordinateSurfaces);
assert(radical(I+minors(2,jacobian gens I)) == singularSupport);
print "The generic k-unit chart has five reduced smooth components and seven singular surfaces.";

-- A simultaneous polynomial presentation certifies both directions of
-- z=c/k, W0=kY-vX and the inverse formulas after clearing unit L.
Q = K[p1,c1,v1,X1,Y1,E1,z1,W1,k1,ki,invDelta,invEll];
J1 = ideal(p1*v1-c1*Y1^2,
    c1*X1*Y1-p1*(p1*c1+t),
    c1*((p1*c1+t)*Y1-v1*X1),p1*E1,Y1*E1);
graph = J1+ideal(k1-p1*c1-t,ki*k1-1,
    z1-c1*ki,W1-k1*Y1+v1*X1,
    invDelta*(k1+1-v1)-1,invEll*(1-v1)-1);
L1 = t+z1^2*v1*X1^2;
normalGraph = ideal(z1*W1,E1*(W1+v1*X1),k1-L1,
    ki*k1-1,c1-z1*L1,p1-z1*v1*X1^2*ki,
    Y1-(W1+v1*X1)*ki,
    invDelta*(k1+1-v1)-1,invEll*(1-v1)-1);
assert(graph == normalGraph);
print "The rational coordinate maps are inverse on the indicated localized chart.";
