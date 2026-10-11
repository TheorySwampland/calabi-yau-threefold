-- Exact certificates for the two C4 x C2 actions in quotient-action-locus.md.
-- Run: M2 --script c4c2-action.m2
-- The integer coefficients define characteristic-zero models.  The prime
-- (101, i-10) supplies smooth/free reductions and hence proves existence.

print "linear model";
R=ZZ/101[a0,a1,b0,b1,c0,c1,d0,d1];
quadPlus={a0^2,a1^2,c0^2,c1^2,b0*d0,b1*d1};
quadMinus={b0^2,b1^2,d0^2,d1^2,a0*c0,a1*c1};
cs={{1,2,3,5,7,11},{13,17,19,23,29,31},{37,41,43,47,53,59},{61,67,71,73,79,83}};
qs=apply(4,j->sum(6,k->cs#j#k*(if j<2 then quadPlus#k else quadMinus#k)));
I=ideal qs;
assert(dim(R/I)==4);
assert(degree(R/I)==16);
print("dimension="|toString dim(R/I)|", degree="|toString degree(R/I));
S=I+minors(4,jacobian I);
assert(dim(R/S)==0);
print("singular cone dimension="|toString dim(R/S));
A=diagonalMatrix {1_R,1_R,10_R,10_R,-1_R,-1_R,-10_R,-10_R};
B=diagonalMatrix {1_R,-1_R,1_R,-1_R,1_R,-1_R,1_R,-1_R};
v=transpose vars R;
scan(4,a->scan(2,b->if a+b>0 then (
    C=A^a*B^b;
    J=I+minors(2,v|C*v);
    assert(dim(R/J)==0);
    print("fixed "|toString(a,b)|" cone dimension="|toString dim(R/J));
)));

print "projective model";
R=ZZ/101[x0,x1,y0,y1,z0,z1,w0,w1];
quadPlus={x0^2+y0^2,x0*x1+y0*y1,x1^2+y1^2,z0*w0,z0*w1+z1*w0,z1*w1};
quadMinus={x0*y0,x0*y1+x1*y0,x1*y1,z0^2+w0^2,z0*z1+w0*w1,z1^2+w1^2};
qs=apply(4,j->sum(6,k->cs#j#k*(if j<2 then quadPlus#k else quadMinus#k)));
I=ideal qs;
assert(dim(R/I)==4);
assert(degree(R/I)==16);
print("dimension="|toString dim(R/I)|", degree="|toString degree(R/I));
S=I+minors(4,jacobian I);
assert(dim(R/S)==0);
print("singular cone dimension="|toString dim(R/S));
A=diagonalMatrix {1_R,1_R,-1_R,-1_R,10_R,10_R,-10_R,-10_R};
B=matrix {{0,0,1,0,0,0,0,0},{0,0,0,1,0,0,0,0},{1,0,0,0,0,0,0,0},{0,1,0,0,0,0,0,0},{0,0,0,0,0,0,1,0},{0,0,0,0,0,0,0,1},{0,0,0,0,1,0,0,0},{0,0,0,0,0,1,0,0}};
v=transpose vars R;
scan(4,a->scan(2,b->if a+b>0 then (
    C=A^a*B^b;
    J=I+minors(2,v|C*v);
    assert(dim(R/J)==0);
    print("fixed "|toString(a,b)|" cone dimension="|toString dim(R/J));
)));
