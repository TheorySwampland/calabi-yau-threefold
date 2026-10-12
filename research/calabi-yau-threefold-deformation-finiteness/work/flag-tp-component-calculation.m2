-- Exact characteristic-zero calculation of the nine-variable Tp component.
-- Run: M2 --script <this-file>
R=QQ[a,p,u,v,T,b,d,x,y];
I=ideal(a*b-u*p,p*d-v*a,T*x-u*p,T*y-v*a,
        u*v-T*p,u*y-a*p,v*x-p^2,b*d-T*p,d*x-a*p);
J=saturate(I,a*p*u*v*T*b*d*x*y);
print("nine-variable ring",dim(R/I),degree(R/I),hilbertSeries(R/I,Reduce=>true));
print("torus closure",dim(R/J),degree(R/J),hilbertSeries(R/J,Reduce=>true));
print gens J;
print apply(minimalPrimes I,Q -> (degree(R/Q),gens Q));
