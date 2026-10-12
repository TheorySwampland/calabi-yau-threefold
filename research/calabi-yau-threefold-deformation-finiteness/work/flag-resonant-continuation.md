# An actual continuation at the resonant parameter

## Result

At the special parameter \(\delta=\sigma=\tau=1,\ \rho=-1\) of [flag-ac-continuation.md](flag-ac-continuation.md), the full flag threefold has an exact flat one-parameter continuation
\[
uv=sT^2,\qquad pq=sT^2.
\tag{1}
\]
All required central, rolling, and exterior companions can be integrated over \(\mathbf Z[s]\). The complete monic Gröbner certificate has 549 relevant shared-factor S-pairs, all with zero remainder.

For every nonzero \(s\), the entire open set \(T\ne0\) is smooth and integral. Thus the continuation merges all components meeting this open set, and smooths the general point of the previously persistent quadric \(Q\). The full projective fiber remains reducible because exterior zero products persist. This is an actual global flat continuation, rather than a claim of a complete smoothing.

The construction realizes the exceptional possibility left by [flag-post-merger-q-obstruction.md](flag-post-merger-q-obstruction.md): its first-order values are
\[
\phi(F_{ac})|_Q=-T^2,\qquad \phi(uv)|_Q=T^2.
\]
They occur precisely at the resonant value \(1+\delta\rho=0\). The generic-parameter obstruction does not apply at this value.

## Equation

Use
\[
u=a_0,\quad v=b_0,\quad a=a_1,\quad b=b_1,\quad
c=a_7,\quad d=b_{22},\quad x=b_2,\quad y=a_2,
\]
with preparation vertices \(p,q\) and first recurrence vertex \(T\). The central equations are
\[
\begin{array}{lll}
ac=u^2-sT^2,&pc=ub,&ab=(u-v)p,\\
aq=ud,&pq=sT^2,&pd=va,\\
cd=(u-v)q,&bq=vc,&bd=-v^2+sT^2.
\end{array}
\tag{2}
\]
Retain the rolling equations
\[
Tx=up,\qquad Ty=va,
\tag{3}
\]
and replace seven more nonedges by
\[
\begin{array}{lll}
uv=sT^2,&uy=sTa,&vx=sTp,\\
xq=sTu,&xd=sTa,&yq=sTd,\\
yc=sT(u-v).
\end{array}
\tag{4}
\]
Every other original nonedge remains zero. Equations (2)–(4) change exactly 18 original nonedges. At \(s=0\), they recover the indicated member of the existing four-parameter family.

The nine equations in (2) are the \(2\times2\) minors of
\[
\begin{pmatrix}
u&a&p\\
c&u-v&b\\
q&d&v
\end{pmatrix}
\tag{5}
\]
after using \(uv=sT^2\). This explains the central compatibility. The extra equations in (4) supply the companions required by the exterior and rolling relations; the minors alone would not establish a deformation of the full threefold.

## Flatness

The ambient variables and original nonedges are those of the \(n=30\) sphere in [low-chern-flag.md](low-chern-flag.md). Give \(u,v\) weight one, the six central link variables \(a,p,b,c,q,d\) weight two, \(T\) weight zero, \(x,y\) weight four, and every other variable weight one. First compare total variable degree, then weight, then a monomial tie-breaker. This is a monomial order; the zero weight of \(T\) causes no problem because total degree is compared first.

Each right-hand monomial of (2)–(4) has strictly smaller weight than its original nonedge on the left. Over the coefficient ring \(\mathbf Z[s]\), all leading coefficients are one. Pairs of unchanged monomial relations vanish immediately; pairs with coprime leading terms satisfy the product criterion. The remaining 549 shared-factor pairs are checked exactly by [flag-resonant-continuation-calculation.py](flag-resonant-continuation-calculation.py):

~~~sh
uv run python research/calabi-yau-threefold-deformation-finiteness/work/flag-resonant-continuation-calculation.py
~~~

The script constructs the prepared sphere directly using the earlier combinatorial definitions, and reduces the new S-pairs over \(\mathbf Z[s]\). It does not invoke an old tangent-space enumeration. Its completed working-copy run took about 0.04 seconds and returned zero nonzero remainders.

Consequently the original Stanley–Reisner standard monomials form a free basis over \(\mathbf Z[s]\). After base change to characteristic zero, every fiber has the original squarefree Cohen–Macaulay initial ideal, homogeneous-ring dimension four, degree \(198\), and Hilbert numerator
\[
1+30z+136z^2+30z^3+z^4.
\tag{6}
\]
In particular every fiber is reduced and Cohen–Macaulay. This is flatness of the complete projective family, including the unchanged exterior components.

## Integral open set

Work over a characteristic-zero field and fix \(s\ne0\). On \(T\ne0\), equations \(uv=pq=sT^2\) make \(u,v,p,q\) units. Every exterior variable except \(x,y\) is killed by its unchanged product with \(T\). Eliminate
\[
v=\frac{sT^2}{u},\qquad q=\frac{sT^2}{p},\qquad
b=\frac{pc}{u},\qquad d=\frac{saT^2}{up},\qquad
x=\frac{up}{T},\qquad y=\frac{sTa}{u}.
\tag{7}
\]
Substitution into all remaining equations leaves exactly
\[
R_s[T^{-1}]
\cong
\mathbf k[u^{\pm1},p^{\pm1},T^{\pm1},a,c]/
(ac-u^2+sT^2).
\tag{8}
\]
Conversely (7) satisfies every equation, so (8) is an isomorphism of the full localized ring. The polynomial \(ac-(u^2-sT^2)\) is irreducible over the Laurent coefficient ring: it is primitive and linear in \(a\) over the fraction field in \(u,p,T,c\), with \(c\) relatively prime to its nonzero constant term. Thus (8) is a domain. Its derivative with respect to \(u\) is the unit \(-2u\), so it is smooth.

On the projective chart \(T=1\), the description is especially simple:
\[
\mathbf k[u^{\pm1},p^{\pm1},a,c]/(ac-u^2+s).
\tag{9}
\]
This is a smooth integral threefold chart. Hence there is exactly one irreducible component of the full fiber meeting \(T\ne0\).

The merger along \(Q\) can also be seen without first inverting \(s\). On \(bvT\ne0\), the exact localized family is
\[
\mathbf k[s,b^{\pm1},v^{\pm1},T^{\pm1},p,c]/
\left(pc-\frac{s bT^2}{v}\right).
\tag{10}
\]
At \(s=0\), this is the two-branch crossing \(pc=0\); at \(s\ne0\), it is smooth and integral. Thus the nonzero tangent coefficient on \(Q\) genuinely integrates to a merger.

## Remaining exterior

For example, the unchanged relation \(a_3a_5=0\) persists, while both degree-one coordinate classes remain nonzero. Since the homogeneous rings are Cohen–Macaulay of dimension four, their ideals are saturated; the projective fiber therefore remains reducible. The new family does not yet merge all exterior components, and no assertion is made that its unique component meeting \(T\ne0\) is smooth along its boundary \(T=0\).

The construction shows why the generic obstruction must retain its parameter hypothesis. The earlier flat four-parameter family reaches \(\delta\rho=-1\), where the new direction appears and integrates. It does not prove a complete smoothing of the flag sphere, an all-order obstruction at generic parameters, or a new infinite family of smooth Calabi–Yau threefolds.
