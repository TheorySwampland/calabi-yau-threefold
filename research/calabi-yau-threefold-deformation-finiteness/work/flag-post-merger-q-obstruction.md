# The quadric tangent obstruction after the further merger

## Result

Let \(X\) be a fiber of [flag-ac-continuation.md](flag-ac-continuation.md), with
\[
\delta\sigma\tau\ne0,\qquad 1+\rho\delta\ne0.
\tag{1}
\]
Every global first-order projective deformation of \(X\) has zero generic smoothing coefficient along the persistent quadric
\[
Q=\operatorname{Proj} A,
\qquad A=\mathbf k[b,d,v,T]/(bd+\delta\sigma v^2).
\tag{2}
\]
This is a new full-ideal calculation at \(\tau\ne0\). Arbitrary simultaneous changes to \(uv\), \(uw\), and all other exterior equations are allowed.

More precisely, for every module homomorphism \(\phi:I_X\to R_X\), put
\[
M=\phi(ac+\rho\tau u^2)|_Q.
\]
Then
\[
M\in T^2(b,d,v)A.
\tag{3}
\]
Its degree is therefore at least three unless it vanishes. In particular every homogeneous tangent map of degree at most zero has zero restriction in (3), which includes all projective first-order deformations.

There is an exceptional coefficient locus. When \(1+\rho\delta=0\), the same unrestricted syzygies leave the necessary degree-zero candidate
\[
M=\eta T^2,
\qquad [T^2]\phi(uv)|_Q=-\eta/(\sigma\tau).
\tag{4}
\]
Here \([T^2]\) denotes the coefficient of \(T^2\), equivalently restriction to the \(T\)-axis of the affine cone. At the normalized resonant fiber \(\delta=\sigma=\tau=1\), \(\rho=-1\), [flag-resonant-continuation.md](flag-resonant-continuation.md) realizes \(M=-T^2\), \(\phi(uv)|_Q=T^2\) in an exact global flat family. Thus the projective tangent image on \(Q\) is exactly one-dimensional there, and its nonzero direction integrates to a merger along the generic point of \(Q\).

The generic vanishing result is first order. It is not an all-order restriction on the full deformation space. The cited resonant family is an actual all-order continuation at the exceptional fiber.

## Fiber and exterior surface

Retain
\[
u=a_0,\quad v=b_0,\quad a=a_1,\quad b=b_1,\quad
c=a_7,\quad d=b_{22},\quad x=b_2,\quad y=a_2,
\]
the preparation vertices \(p,q\), and the recurrence vertex \(T\). Set \(k=\delta\sigma\). The central equations are
\[
\begin{array}{lll}
ac=-\rho\tau u^2,&pc=-\rho\tau ub,&ab=(u-kv)p,\\
aq=\tau ud,&pq=0,&pd=va,\\
cd=-(\rho u+\sigma v)q,&bq=\delta vc,&bd=-kv^2.
\end{array}
\tag{5}
\]
Also \(Tx=up\), \(Ty=va\), and \(uv=0\); every other old nonedge remains zero.

Both \(Q\) in (2) and the exterior surface
\[
B=\operatorname{Proj}\mathbf k[b,d,v,w]/(bd+kv^2),
\qquad w=a_4,
\tag{6}
\]
are actual closed subschemes of this full fiber. Setting all unlisted coordinates to zero in (5) and the exterior equations leaves exactly the displayed quadric. Their intersection is
\[
C=\operatorname{Proj}\mathbf k[b,d,v]/(bd+kv^2),
\tag{7}
\]
given by \(T=0\) in \(Q\) and \(w=0\) in \(B\). Each of these homogeneous coordinate rings is a domain because \(k\ne0\).

The equations \(uw,pw,cy,cw\) are unchanged nonedges. On the dense open set \(vT\ne0\), the exact full-ring chart remains
\[
R_X[(vT)^{-1}]
\cong\mathbf k[v^{\pm1},b^{\pm1},T^{\pm1},a,c]/(ac).
\tag{8}
\]
Indeed \(uv=0\) gives \(u=0\), so the three new \(\tau\)-terms vanish there, and the eliminations from the preceding quadric calculation apply. Thus \(M\) is the ordinary-double-crossing smoothing coefficient on this open set. This chart identity alone does not imply that its image under global tangent maps is unchanged: their values on \(uw\) and \(uv\) enter the new global syzygies below.

## Changed local geometry

For \(\rho\tau\ne0\), the two ruling charts of \(Q\) have become ordinary triple crossings. Direct elimination from the full generator set gives
\[
\begin{aligned}
R_X[(bT)^{-1}]
&\cong\mathbf k[b^{\pm1},T^{\pm1},u,v,p,c]/(uv,pc+\rho\tau ub)\\
&\cong\mathbf k[b^{\pm1},T^{\pm1},v,p,c]/(pcv),\\
R_X[(dT)^{-1}]
&\cong\mathbf k[d^{\pm1},T^{\pm1},u,v,a,q]/(uv,aq-\tau ud)\\
&\cong\mathbf k[d^{\pm1},T^{\pm1},v,a,q]/(aqv).
\end{aligned}
\tag{8a}
\]
For the first chart, eliminate
\[
d=-kv^2/b,\quad a=(u-kv)p/b,\quad q=\delta vc/b,
\quad x=up/T,\quad y=va/T,
\]
then \(u=-pc/(\rho\tau b)\). For the second chart, eliminate
\[
p=va/d,\quad b=-kv^2/d,\quad c=-(\rho u+\sigma v)q/d,
\quad x=0,\quad y=va/T,
\]
then \(u=aq/(\tau d)\). The recurrence vertex kills the other exterior coordinates, and substitution reduces every remaining relation to the displayed ideals. The plane branches meeting along \(Q\) are \(p=0,c=0\) in the first chart and \(a=0,q=0\) in the second; the third branch is \(v=0\).

There is a different boundary at \(T=0\). On \(v\ne0\), the full ring is exactly
\[
R_X[v^{-1}]
\cong\mathbf k[v^{\pm1},b^{\pm1}]\otimes\mathbf k[C_7],
\tag{8b}
\]
where the seven cycle coordinates, in cyclic order, are
\[
T,\quad y=a_2,\quad a_3,\quad a_4,\quad a_5,\quad a_6,\quad q.
\]
Indeed \(u=x=0\), all other \(B\)-cycle coordinates vanish, and
\[
d=-kv^2/b,\qquad a=Ty/v,\qquad
p=-bTy/(kv^2),\qquad c=bq/(\delta v).
\]
The surviving unchanged nonedges are exactly the nonedges of this seven-cycle. In particular \(cy=0\) becomes \(yq=0\), rather than merely \(Tyq=0\). This chart explains why the boundary cannot be treated as a triple crossing throughout \(T=0\). It supplies no all-order restriction on deformations of the cycle cone induced by the global threefold.

## Exact syzygy

Use the polynomial generators
\[
\begin{aligned}
F_{ac}&=ac+\rho\tau u^2,&F_{pc}&=pc+\rho\tau ub,\\
F_{aq}&=aq-\tau ud,&G&=ab-up+kvp,\\
F&=cd+\rho uq+\sigma vq,&E&=uv,&L&=Ty-va.
\end{aligned}
\]
The relevant identities are
\[
\begin{aligned}
bF_{ac}-cG-(u-kv)F_{pc}-\rho\tau k bE&=0,\\
dF_{ac}-aF+(\rho u+\sigma v)F_{aq}+\sigma\tau dE&=0,\\
wF_{pc}-c(pw)-\rho\tau b(uw)&=0,\\
wE-v(uw)&=0,\\
cL-T(cy)+vF_{ac}-\rho\tau uE&=0,\\
w(cy)-y(cw)&=0.
\end{aligned}
\tag{9}
\]
These are exact polynomial syzygies, not identities obtained by setting deformation corrections to zero. In particular the third line is the replacement for the old \(\tau=0\) exterior relation. Its additional \(uw\) term cannot be omitted.

Let \(\phi:I_X\to R_X\) be arbitrary, and denote its restrictions to \(Q\) by
\[
M=\phi(F_{ac})|_Q,\quad D=\phi(E)|_Q,\quad
P=\phi(F_{pc})|_Q,\quad N=\phi(F_{aq})|_Q.
\]
The first two identities in (9) give
\[
bM+kvP-\rho\tau kbD=0,
\qquad dM+\sigma vN+\sigma\tau dD=0.
\tag{10}
\]

## Two boundary vanishings

Write \(U_B=\phi(uw)|_B\), and use a subscript \(B\) for other restrictions to \(B\). The third and fourth identities in (9) give
\[
wP_B-\rho\tau bU_B=0,
\qquad wD_B-vU_B=0.
\]
Multiply the first equation by \(v\) and eliminate \(U_B\) with the second. Cancellation of \(w\) in the domain coordinate ring of \(B\) yields
\[
vP_B=\rho\tau bD_B.
\tag{11}
\]
Unlike the \(\tau=0\) argument, this does not force \(P_B=0\).

Restrict (11) to \(C\), then use the first equation of (10). The two terms involving \(D\) cancel, leaving \(bM|_C=0\). The conic coordinate ring is a domain, so \(M|_C=0\), and hence
\[
M=TH
\tag{12}
\]
for some \(H\in A\).

The fifth identity of (9), restricted to \(Q\), gives
\[
T\phi(cy)|_Q=vM.
\]
Cancel \(T\) after substituting (12), to obtain \(\phi(cy)|_Q=vH\). The sixth identity, restricted to \(B\), gives \(\phi(cy)|_B=0\), because \(y=0\) and \(w\) is a nonzerodivisor. Restriction to \(C\) therefore yields \(vH|_C=0\). Consequently \(H|_C=0\), and
\[
M=T^2H_2.
\tag{13}
\]
This divisibility holds without the assumption \(1+\rho\delta\ne0\).

## Compatibility at the vertex

Reduce (10) modulo \(v\), obtaining identities in
\[
A/(v)=\mathbf k[b,d,T]/(bd).
\]
On the branch \(d=0\), cancel \(b\); on the branch \(b=0\), cancel \(d\). The resulting equations are
\[
M=\rho\tau kD\quad(d=v=0),
\qquad M=-\sigma\tau D\quad(b=v=0).
\tag{14}
\]
Their restrictions to the common \(T\)-axis must agree. Since \(k=\delta\sigma\), they imply
\[
\sigma\tau(1+\rho\delta)D|_{b=d=v=0}=0.
\tag{15}
\]
Under (1), both \(D\) and \(M\) vanish on this axis. Equation (13), followed by cancellation of \(T^2\) in \(\mathbf k[T]\), gives
\[
H_2|_{b=d=v=0}=0.
\]
Thus \(H_2\in(b,d,v)A\), proving (3).

If \(\phi\) has homogeneous degree \(e\), then \(H_2\) has degree \(e\). It vanishes for \(e<0\) by the grading, and for \(e=0\) by its membership in \((b,d,v)\). The required generic projective tangent vanishing follows.

When \(1+\rho\delta=0\), the two relations in (14) instead agree. A degree-zero map can only have \(M=\eta T^2\) by (13), and (14) fixes its required \(T^2\) coefficient in \(D\), exactly as in (4).

## Achieved resonant image

At \(\delta=\sigma=\tau=1\), \(\rho=-1\), the exact family of [flag-resonant-continuation.md](flag-resonant-continuation.md) has
\[
uv=sT^2,\qquad ac=u^2-sT^2,
\]
together with the compatible central and exterior corrections given there. Its first-order ideal homomorphism has \(D=T^2\) and \(M=-T^2\). This attains the full upper bound (4), so the restricted tangent image at this normalized fiber is exactly \(\mathbf kT^2\).

The same reference proves exact flatness and the full localized family chart
\[
\mathbf k[s,b^{\pm1},v^{\pm1},T^{\pm1},p,c]
/(pc-sbT^2/v).
\tag{16}
\]
At \(s=0\) it has two branches, while at \(s\ne0\) it is smooth and integral: \(p,c\) become units, and one can eliminate either. Thus the resonant tangent direction smooths the generic point of \(Q\) to all orders. This verifies the jump in the actual deformation image, rather than only a jump in necessary syzygy conditions.

## Scope

The homogeneous ring is Cohen–Macaulay of dimension four, as proved for the flat continuation. The same line-bundle extension and section-lifting argument in [flag-generic-ac-obstruction.md](flag-generic-ac-obstruction.md#projective-scope) therefore shows that abstract first-order projective deformations are represented by degree-zero ideal homomorphisms. Thus the result concerns the full projective tangent space, including all outside companions, rather than a selected coefficient family.

The generic vanishing proof uses six exact syzygies and the two quadric subschemes; no tangent enumeration or computer-algebra run is used for that proof. It does not prove formal preservation of \(Q\) at a nonresonant fiber. Lower-order deformations can change the relations used in subsequent lifting steps, so the vanishing of this first-order image must not be substituted for an all-order assertion. Exact flatness of the exceptional resonant family is proved separately in the linked continuation note and its calculation.
