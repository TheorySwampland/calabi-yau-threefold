-- Explicit determinantal smoothing of C_6 # C_6.
-- Run: M2 --script section-ring-compatibility.m2

R = QQ[x_0..x_7];
A = x_0*x_2;
B = x_1*x_3;
M0 = matrix{{0,x_4,x_5},{x_6,B,0},{x_7,0,A}};
I0 = minors(2,M0);
expected = ideal(x_4*x_6,x_4*x_7,x_5*x_6,x_5*x_7,
                 A*x_4,A*x_6,B*x_5,B*x_7,A*B);
assert(I0 == expected);

V = matrix table(4,8,(r,i)->(i+1)^r);
D = apply(4,r->sum(8,i->(i+1)^r*x_i^2));
J = ideal D;
assert(dim(R/I0) == 4);
assert(dim(R/J) == 4);
assert(degree(R/I0) == 16);
assert(degree(R/J) == 16);
H0 = hilbertSeries(R/I0,Reduce=>true);
H1 = hilbertSeries(R/J,Reduce=>true);
assert(numerator H0 == numerator H1);
assert(denominator H0 == denominator H1);
assert(all(subsets(toList(0..7),4),s->det(V_s) != 0));

Q11 = D#0+x_4*x_6-B;
Q12 = D#1+x_5*x_6;
Q21 = D#2+x_4*x_7;
Q22 = D#3+x_5*x_7-A;
M1 = matrix{{1,x_4,x_5},{x_6,B+Q11,Q12},{x_7,Q21,A+Q22}};
assert(minors(2,M1) == J);

print "Central ideal equals the Stanley--Reisner ideal of C_6#C_6.";
print "Central and t=1 Hilbert series agree:";
print hilbertSeries(R/I0,Reduce=>true);
print "Every four Vandermonde columns are independent; the diagonal complete intersection is smooth.";
print "At t=1 the determinantal ideal equals the four explicit diagonal quadrics.";

-- These displayed checks support the direct proofs in section-ring-compatibility.md.
-- Flatness near zero follows from equality of graded fiber dimensions over
-- QQ[t]_(t); the script does not replace this argument by a finite check.
