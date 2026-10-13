-- Exact new-family certificate for flag-coupled-local-smoothing.md.
-- h is a coefficient for the weighted order; the lexicographic refinement
-- is specified to settle the three central ties.
S = QQ[v,p,c,x,Y,A,B,C,E,h,
    MonomialOrder => {Weights => {4,8,4,12,4,4,9,6,4,0}, Lex}];

F = matrix {{
    p*v-c*Y^2,
    v*x-c*p*Y+h^4*A,
    c*p^2-c*x*Y-h^12,
    p*A-h^8*Y,
    p*E+c*h^4*Y,
    c*A+h^4*E,
    Y*E+h^4*v,
    p*B+h^9*A*v,
    p*C+h^10*v,
    c*B+h^3*C*E,
    c*C+h^2*E^2,
    Y*B+h*A^2*v,
    Y*C+h^2*A*v,
    A*C-h*B,
    A*E-h^2*C,
    B*E-h*C^2
}};

G = gens gb ideal F;
expectedInitial = ideal(
    p*v, v*x, c*p^2, p*A, p*E, c*A, Y*E,
    p*B, p*C, c*B, c*C, Y*B, Y*C, A*C, A*E, B*E);

assert(numColumns G == 16);
assert(ideal leadTerm G == expectedInitial);
assert(ideal leadTerm F == expectedInitial);
assert(all(flatten entries F, f -> leadCoefficient f == 1));

-- Since every input is monic with integral coefficients, polynomial
-- division uses no nonintegral coefficient. The same basis works over Z[h].
print "The sixteen displayed equations form a monic Groebner basis.";
print "The initial ideal contains no h, so the family is free over QQ[h].";
print leadTerm G;

-- Independent slots used by the coordinate-dependent variant.
U = QQ[p,c,v,x,Y,A,E,alpha,beta,gamma,
    MonomialOrder => {Weights => {2,1,2,4,1,2,2,0,0,0}, Lex}];
Fslot = matrix {{
    p*v-c*Y^2,
    v*x-c*p*Y+gamma*A,
    c*x*Y-c*p^2+alpha*beta*gamma,
    p*A-alpha*beta*Y,
    p*E+c*beta*Y,
    c*A+alpha*E,
    Y*E+beta*v
}};
Gslot = gens gb ideal Fslot;
assert(numColumns Gslot == 7);
assert(ideal leadTerm Gslot == ideal leadTerm Fslot);
assert(ideal leadTerm Gslot == ideal(p*v,v*x,c*x*Y,p*A,p*E,c*A,Y*E));
assert(all(flatten entries Fslot, f -> leadCoefficient f == 1));
print "The independent-slot family is free over QQ[alpha,beta,gamma].";
