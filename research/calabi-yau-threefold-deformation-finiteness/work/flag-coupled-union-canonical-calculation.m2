-- Small core and boundary calculation; no resolution over the full R.
S=QQ[z0,z1,z2,z3,z7,z8,z9,z10,z30,z31,z32,z33];
I=ideal(z0*z2-(1)*z1*z33-(1)*z31*z33-(1)*z2*z9-(-1/2)*z2*z8,
z0*z3-(-1/4)*z31*z33-(1/2)*z3*z9-(-1/2)*z3*z8-(-1/2)*z1*z33-(1)*z0*z10-(-1/2)*z9*z10,
z0*z8-(1)*z33*z33-(1)*z8*z9-(-1/2)*z8*z8,
z1*z3-(1)*z1*z10-(-1/2)*z1*z2,
z1*z7-(1)*z0*z0-(-1)*z0*z9-(1/2)*z8*z9-(-1/4)*z8*z8,
z1*z9-(1)*z0*z31-(-1/2)*z8*z31,
z1*z32-(1)*z0*z30-(-1)*z33*z33-(1/2)*z8*z30-(1)*z8*z8-(-1)*z8*z9,
z2*z7-(1)*z0*z33-(-1/2)*z8*z33-(1)*z9*z33,
z2*z32-(1)*z30*z33-(1)*z8*z33,
z2*z33-(1)*z1*z8-(1)*z8*z31,
z3*z7-(-1/2)*z9*z33-(1/4)*z8*z33-(1)*z7*z10-(-1/2)*z0*z33,
z3*z31-(1)*z10*z31-(-1/2)*z2*z31,
z3*z32-(-1/2)*z30*z33-(-1/2)*z8*z33-(1)*z0*z33,
z3*z33-(-1/2)*z8*z31-(-1/2)*z1*z8-(1)*z0*z31,
z7*z30-(1)*z0*z32-(-1/2)*z8*z32,
z7*z31-(1)*z0*z9-(-1)*z9*z9-(1/2)*z8*z9,
z8*z10-(1/2)*z31*z33-(-1)*z3*z9-(1)*z9*z10,
z9*z30-(-1)*z8*z8-(1)*z33*z33-(1)*z8*z9,
z9*z32-(1)*z7*z8,
z10*z30-(1)*z1*z33-(1)*z3*z8,
z10*z32-(1)*z0*z33,
z10*z33-(1)*z0*z31,
z30*z31-(1)*z1*z8,
z31*z32-(1)*z33*z33);
N=S/I;
F=res coker gens I;
assert(dim N==4 and degree N==23 and length F==8);
assert(sort flatten degrees F_8 == {10,10,11,11});
assert(apply(0..3,d->hilbertFunction(d,N))=={1,12,54,150});
print("UNION_BETTI"); print betti F;
C=ideal(z31,z33,z9*z2,z8*z2);
BI=trim(I+C); BN=S/BI;
G=res coker gens BI;
assert(dim BN==3 and degree BN==16 and length G==9);
assert(degrees G_9=={{12}});
assert(apply(0..3,d->hilbertFunction(d,BN))=={1,10,34,74});
assert(BI==radical BI);
print("BOUNDARY_BETTI"); print betti G;
print "The union is CM of degree23/type4; its boundary is reduced AG of degree16.";
exit 0;
