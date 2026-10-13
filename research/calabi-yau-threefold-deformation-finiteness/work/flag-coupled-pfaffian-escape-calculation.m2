-- Five-slot affine certificate for flag-coupled-pfaffian-escape.md.
-- Parameter weights are zero; all displayed leading coefficients are units.
S = QQ[p,c,v,x,Y,E,rho,kappa,sigma,alpha,beta,
    MonomialOrder => {Weights => {2,1,2,4,1,5,0,0,0,0,0}, Lex}];

M = matrix {
    {0,rho,p,Y,-beta},
    {-rho,0,c*Y+kappa,v,E},
    {-p,-c*Y-kappa,0,alpha,c*x+sigma},
    {-Y,-v,-alpha,0,c*p},
    {beta,-E,-c*x-sigma,-c*p,0}
};

F = matrix {{
    p*v-c*Y^2-kappa*Y-rho*alpha,
    c*x*Y-c*p^2+sigma*Y+alpha*beta,
    c*v*x-c^2*p*Y-kappa*c*p+sigma*v-alpha*E,
    p*E+beta*(c*Y+kappa)-rho*(c*x+sigma),
    Y*E+beta*v-rho*c*p
}};

assert(ideal F == pfaffians(4,M));
G = gens gb ideal F;
expectedInitial = ideal(p*v,c*x*Y,c*v*x,p*E,Y*E);
assert(numColumns G == 5);
assert(ideal leadTerm G == expectedInitial);
assert(ideal leadTerm F == expectedInitial);
assert(all(flatten entries F, f -> leadCoefficient f == 1));
assert(codim ideal F == 3);
print "All five equations form a monic Groebner basis over Z[rho,kappa,sigma,alpha,beta].";
print "The parameter-free initial ideal proves flatness of the universal affine family.";
print leadTerm G;

-- Inverting rho eliminates two redundant Pfaffians by exact identities.
f1 = F_(0,0); f2 = F_(0,1); f3 = F_(0,2);
f4 = F_(0,3); f5 = F_(0,4);
assert(p*f5-Y*f4-beta*f1 == rho*f2);
assert((c*Y+kappa)*f5-v*f4+E*f1 == rho*f3);
print "The rho-unit fiber is exactly the three-equation Schur chart.";
