-- New chart calculation for the accepted r0 extension.
-- Run: M2 --script <path-to-this-file>
-- Only the new eight-prime ideal and its B-invertible local form are checked.
-- No earlier family certificate, old nine-prime computation, or pair scan runs.

K=frac(QQ[r,s,t,rho]);
R=K[u,a,c,x,w,y,B,C,E];
h=r*s;
f=x*(w-1);
L=f+y/2;
I=ideal(u*y,u*f,u*B,u*C,u*E,a*L,a*B,a*C,a*E,
    a*c-u*(u+2*h*w),y*B-rho*L,y*C,y*E,c*y,f*C,f*E,c*f,
    B*E-C^2,c*B,c*C);
P={
    ideal(y,x,B,C,E,a*c-u*(u+2*h*w)),
    ideal(y,w-1,B,C,E,a*c-u*(u+2*h)),
    ideal(u,c,B,C,E,y+2*x*(w-1)),
    ideal(u,a,y,x,B,C),
    ideal(u,a,y,w-1,B,C),
    ideal(u,a,c,y,x,B*E-C^2),
    ideal(u,a,c,y,w-1,B*E-C^2),
    ideal(u,a,c,C,E,y*(B-rho/2)-rho*x*(w-1))
    };
print("NEW_CHART_DIMENSION "|toString dim(R/I));
print("NEW_PRIME_DIMENSIONS "|toString apply(P,J->dim(R/J)));
print("NEW_EIGHT_PRIME_INTERSECTION_EQUALS_I "|toString(I==intersect P));

-- Localize at B by adjoining its inverse j. The surviving coordinates
-- satisfy E=C^2/B, u=a=c=0, and two equations in x,w,y,B,C.
RB=K[uB,aB,cB,xB,wB,yB,bB,crossB,eB,j];
localizeB=map(RB,R,{uB,aB,cB,xB,wB,yB,bB,crossB,eB});
IB=localizeB I+ideal(j*bB-1);
JB=ideal(uB,aB,cB,j*bB-1,eB-j*crossB^2,
    yB*(bB-rho/2)-rho*xB*(wB-1),yB*crossB);
print("B_INVERTIBLE_PRESENTATION_EQUALS_I "|toString(IB==JB));

-- After D=B-rho/2 and W=w-1, the local presentation has three components.
S=K[X,W,Y,D,Z,inverseB];
qNew=Y*D-rho*X*W;
unitB=inverseB*(D+rho/2)-1;
J=ideal(qNew,Y*Z,unitB);
localPrimes={ideal(Z,qNew,unitB),ideal(Y,X,unitB),ideal(Y,W,unitB)};
print("B_INVERTIBLE_COMPONENT_DIMENSIONS "|toString apply(localPrimes,Q->dim(S/Q)));
print("B_INVERTIBLE_THREE_PRIME_INTERSECTION "|toString(J==intersect localPrimes));

-- The new quadric component has a unique ordinary double point. Its four
-- transverse derivatives generate the maximal ideal, and qNew itself is
-- the nondegenerate determinant Y*D-rho*X*W (rho is a unit in K).
nodeDerivatives=ideal apply({X,W,Y,D},v->diff(v,qNew));
print("NEW_COMPONENT_NODE_JACOBIAN "|toString(nodeDerivatives==ideal(X,W,Y,D)));
print("NEW_COMPONENT_NODE_COORDINATES x=y=0,w=1,B=rho/2");
exit 0;
