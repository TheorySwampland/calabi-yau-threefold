# Free-spinor nonplane valuation bound

## Status

This note proves the normalized valuation bound for every finite rank-six vertex at which at least one of the two reflexive spinor hulls is free. No initial-form, equal-order, Jacobian, or normal-image hypothesis is needed. The argument uses the bounded Artinian intersection from [spinor linkage](arbitrary-finite-vertex-spinor-linkage-bound.md) and a finite-factor lemma in a valuation-graded domain.

For a nonplane Rees valuation \(v\), the result is

\[
\boxed{\frac{v(I)}{v(\mathfrak m)}\le2m,}
\tag{1}
\]

where \(m=(e(I)-N)/2\) is the compatible local curve-intersection length. Strict truncation then gives nonplane Samuel charge at most \((2m+1)^3\). Under the established global bound \(\sum m_p\le22\), the total contribution from such vertices is at most \(45^3=91\,125\).

Consequently, the finite rank-six degree problem is bounded for the entire subclass in which at least one spinor hull is free at every vertex. Vertices at which both hulls are nonfree remain outside this theorem. These are new deductions pending independent mathematical review; the established linkage, finite-base projection, truncation, and numerical-envelope results are used as inputs.

## Local presentation

Let \(R\) be the local ring of a smooth complex threefold at a point, or its completion, with maximal ideal \(\mathfrak m\). Suppose one spinor hull is free. Trivialize it and write its canonical four sections as the columns of

\[
A=
\begin{pmatrix}
a_1&a_2&a_3&a_4\\
b_1&b_2&b_3&b_4
\end{pmatrix}.
\tag{2}
\]

The six Plücker coordinates are its maximal minors, up to their common unit from the determinant trivialization. Thus

\[
I=I_2(A)
\tag{3}
\]

is \(\mathfrak m\)-primary. The resulting rational map has values in \(\operatorname{Gr}(2,4)\), with the row-space convention.

After a general constant change of columns, let the first three columns be \(g,h,k\), and let \(p_{ij}\) denote their pairwise minors. The compatible Serre curves have ideals

\[
I_C=(g_1,g_2),\qquad
I_D=I_2(g,h,k)=(p_{12},p_{13},p_{23}).
\tag{4}
\]

Here the first curve comes from the zero of a section of the free hull. The residual curve is the Hilbert–Burch curve of the three selected columns. For the general compatible choices in the linkage theorem, these are Cohen–Macaulay curves linked by \((p_{12},p_{13})\). In particular their intersection ideal is exactly

\[
K=I_C+I_D=(g_1,g_2,p_{23}),\qquad
\ell_R(R/K)=m.
\tag{5}
\]

The value \(m\) is constant on the open set of compatible general choices, by the accepted identity \(2m=e(I)-N\). Formula (5) is also a direct local definition of the integer required for the argument below. The proof needs the finite length in (5); it does not require analytic irreducibility of either curve.

The [Artinian intersection result](artinian-linkage-nonplane-truncation.md) implies

\[
\mathfrak m^m\subset K
\tag{6}
\]

for every choice in that open set. The inclusion itself only uses that \(R/K\) is a local algebra of length \(m\).

If \(m=0\), the accepted linkage theorem says that \(I\) is a complete intersection, and all its exceptional images are planes. We therefore assume \(m>0\) in the valuation argument.

## Finite homogeneous factor

**Lemma.** Let \(G=\bigoplus_{j\ge0}G_j\) be a graded domain over \(\mathbb C\), with \(G_0=\mathbb C\) and every \(G_j\) finite-dimensional. For nonnegative integers \(r,s\), a fixed nonzero element of \(G_{r+s}\) has only finitely many projective factors in \(\mathbb P(G_r)\).

**Proof.** Multiplication defines a morphism

\[
\mathbb P(G_r)\times\mathbb P(G_s)
\longrightarrow\mathbb P(G_{r+s}).
\tag{7}
\]

It has no base point because \(G\) is a domain. Its pullback of \(\mathcal O(1)\) is \(\mathcal O(1,1)\), which is ample. Every fiber is therefore zero-dimensional: a positive-dimensional projective fiber would contain a curve on which this ample bundle had degree zero. Since the morphism is projective, its fibers are finite. The projective factors of a fixed element are projections of one such fiber. \(\square\)

No finite-generation, factoriality, or normality assumption on \(G\) is used.

Let \(v\) now be a divisorial valuation centered at \(\mathfrak m\), with primitive integer normalization. Its associated graded ring is

\[
G=\operatorname{gr}_vR
=\bigoplus_{j\ge0}\mathcal P_j/\mathcal P_{j+1},
\qquad
\mathcal P_j=\{f\in R:v(f)\ge j\}.
\tag{8}
\]

It is a domain, \(G_0=\mathbb C\), and all its graded pieces are finite-dimensional. Indeed, if \(b=v(\mathfrak m)>0\), then \(\mathfrak m^t\subset\mathcal P_{tb}\); a sufficiently large \(t\) makes \(R/\mathcal P_{j+1}\) a quotient of the finite-dimensional algebra \(R/\mathfrak m^t\). The lemma applies even if the full graded ring is not finitely generated.

## Valuation theorem

**Theorem.** In (2)–(6), let \(v\) be a Rees valuation of \(I\), and set

\[
q=v(I),\qquad b=v(\mathfrak m),\qquad u=\min_{i,j}v(A_{ij}).
\tag{9}
\]

If

\[
q>u+mb,
\tag{10}
\]

then the corresponding exceptional image in \(\operatorname{Gr}(2,4)\) is a plane. Consequently every nonplane Rees valuation satisfies (1).

**Proof.** First,

\[
u\le mb.
\tag{11}
\]

For a general first column \(g\), its two entries have minimum valuation \(u\), while \(v(p_{23})\ge q\ge2u\). Hence \(v(K)=u\), and (6) gives (11).

Exchange the two rows if necessary, and fix an entry \(a=a_j\) of valuation \(u\) in the first row. Let \(\widetilde b=b_j\) be the entry below it. Choose \(\tau\in\mathfrak m\) with \(v(\tau)=b\). For every compatible general first column \(g\), (6) supplies coefficients \(r,s,t\in R\) such that

\[
\tau^m=r g_1+s g_2+t p_{23}.
\tag{12}
\]

Multiplying by \(a\) and using the minor relation gives

\[
a\tau^m
=g_1(ar+\widetilde b s)
+s(ag_2-\widetilde b g_1)+atp_{23}.
\tag{13}
\]

The last two terms belong to \(I\). This is true although the first column varies: \(ag_2-\widetilde b g_1\) is a constant linear combination of the minors of the original matrix. Under (10), these error terms have valuation strictly greater than \(u+mb\).

For general \(g\), \(v(g_1)=u\). Taking initial forms in \(G\) in degree \(u+mb\), (13) becomes

\[
a^*(\tau^*)^m=g_1^* H_g,
\qquad H_g\in G_{mb}.
\tag{14}
\]

Thus every general initial first-column entry divides the same fixed nonzero homogeneous element on the left.

Let \(V\subset G_u\) be the span of the degree-\(u\) initial forms of the first-row entries, assigning zero to entries of larger valuation. A general constant first column gives a general element of \(V\). The open set of good constant frames projects dominantly to the space of first columns, so this remains true while imposing (5). Formula (14) and the finite-factor lemma force

\[
\dim_{\mathbb C}V=1.
\tag{15}
\]

Consequently there is a fixed nonzero vector \(w\in\mathbb C^4\) such that the leading first row is a scalar multiple of \(w\).

To interpret this on the exceptional divisor, work over the valuation discrete valuation ring and divide the first row by a uniformizer to order \(u\). It becomes a primitive vector in the saturated rank-two row lattice. Its nonzero residue is a scalar multiple of \(w\). Therefore the limiting two-dimensional row space contains the fixed line \(\mathbb Cw\). The exceptional image lies in

\[
\{U\in\operatorname{Gr}(2,4):\mathbb Cw\subset U\}
\simeq\mathbb P^2.
\tag{16}
\]

A Rees divisor has two-dimensional image in the projective generator space: the normalization is finite over the ordinary blow-up, whose exceptional fiber embeds in that space. Hence its image is precisely the plane in (16).

For a nonplane image, (10) is impossible. Combining its negation with (11) gives

\[
q\le u+mb\le2mb,
\]

as claimed. \(\square\)

The proof identifies the role of the free hull. It supplies two actual rows with coefficients in \(R\), and the compatible intersection ideal is generated by one column together with one minor. An arbitrary rational row presentation of a nonfree reflexive hull does not provide (12)–(13) with the same valuation threshold.

## Charge and global consequence

For an exceptional prime divisor \(F\) with image \(S_F\), write

\[
\operatorname{ch}(F)
=v_F(I)\,[\mathbb C(F):\mathbb C(S_F)]\deg S_F.
\tag{17}
\]

This is its contribution to Samuel multiplicity. Let \(\mu_{\mathrm{np}}(I)\) be the sum over nonplane images. Apply the [strict truncation theorem](artinian-linkage-nonplane-truncation.md) with

\[
s=2m+1.
\]

The valuation theorem gives \(v(I)<s\,v(\mathfrak m)\) for every nonplane divisor. All of these divisors and their charges survive in \(I+\mathfrak m^s\). Therefore

\[
\boxed{\mu_{\mathrm{np}}(I)\le e(I+\mathfrak m^{2m+1},R)
\le(2m+1)^3.}
\tag{18}
\]

Now let \(X\) be a strict Calabi–Yau threefold with \(\operatorname{Pic}(X)=\mathbb Z[H]\), where \(H\) is primitive and very ample. Suppose its embedding lies on a rank-six quadric with finite vertex scheme, and

\[
c_2(X)H\ge2H^3.
\tag{19}
\]

The accepted projection and linkage results give \(L^3\le48\) and \(\sum m_p\le22\). Set \(g(t)=(2t+1)^3\) for positive integers. It is superadditive because

\[
g(a+b)-g(a)-g(b)
=24ab(a+b)+24ab-1>0
\quad(a,b\ge1).
\tag{20}
\]

Complete-intersection points contribute no nonplane charge. At every remaining point with a free hull, (18) applies. Summing and using (20) yields

\[
\boxed{\sum_{p:\text{a spinor hull is free at }p}
\mu_{\mathrm{np}}(I_p)\le45^3=91\,125.}
\tag{21}
\]

If the sum is empty its value is zero; otherwise apply superadditivity to the positive intersection lengths of the contributing points.

In particular, if at least one hull is free at every vertex, the [finite-center numerical envelope](finite-center-numerical-envelope-bound.md) gives

\[
\boxed{H^3\le C(48,91\,125).}
\tag{22}
\]

This is a qualitative absolute bound supplied by that envelope. The constant \(91\,125\) bounds the exceptional nonplane charge, not \(H^3\) itself. The result allows arbitrary higher-order terms and arbitrary nonnormal projection image. Complete-intersection vertices are included because their local normal form has a free spinor hull.

## Weighted family

The following family shows that the valuation order can grow with \(m\), and that the nonplane charge can grow quadratically with \(m\). For \(n\ge2\), take

\[
A_n=
\begin{pmatrix}
z&x^n&y^n&0\\
0&z&x&y
\end{pmatrix}.
\tag{23}
\]

Its maximal-minor ideal is

\[
I_n=(z^2,zx,zy,x^{n+1}-zy^n,x^ny,y^{n+1})
=(z^2,zx,zy,x^{n+1},x^ny,y^{n+1}).
\tag{24}
\]

It is primary and has zero Jacobian. The free hull is the target \(R^2\) of the displayed canonical matrix. The other spinor defect is the length of its cokernel; the free hull has zero extension defect.

Write the cokernel generators as \(e_1,e_2\). The relations are

\[
ze_1=0,\qquad x^ne_1+ze_2=0,\qquad
y^ne_1+xe_2=0,\qquad ye_2=0.
\tag{25}
\]

They give an exact sequence

\[
0\longrightarrow
R/(z,x^{n+1},x^ny,y^{n+1})\,e_1
\longrightarrow\operatorname{coker}A_n
\longrightarrow\mathbb C\,e_2\longrightarrow0.
\tag{26}
\]

For completeness, the first module injects: on its direct sum as a vector space with \(\mathbb Ce_2\), define \(xe_2=-y^ne_1\), \(ye_2=0\), and \(ze_2=-x^ne_1\). The three actions commute precisely using the displayed annihilators of \(e_1\), and this constructs an inverse to the quotient presentation (25). The first module has basis \(x^iy^j e_1\) for \(0\le i<n\), \(0\le j\le n\), together with \(x^ne_1\). Thus

\[
N_n=\ell\operatorname{coker}A_n=n^2+n+2.
\tag{27}
\]

The Newton polyhedron of (24) has exactly two compact facets. Their primitive normal vectors and ideal orders are

\[
v_0=(1,1,1),\quad v_0(I_n)=2;
\qquad
v_1=(1,1,n),\quad v_1(I_n)=n+1.
\tag{28}
\]

For monomial ideals, these facet valuations are precisely the Rees valuations; see [Swanson, *Rees valuations*, Example 2, page 5](https://www.math.purdue.edu/~iswanso/reesvals.pdf#page=5). Equivalently, the polyhedron is given in the positive octant by

\[
X+Y+Z\ge2,\qquad X+Y+nZ\ge n+1.
\tag{29}
\]

Monomial counting in dilates of this polyhedron gives Samuel multiplicity as six times the volume of its complement. Put \(r=X+Y\). That volume is

\[
\int_0^1r(2-r)\,dr
+\frac1n\int_1^{n+1}r(n+1-r)\,dr
=\frac23+\frac{n(n+3)}6.
\]

Consequently

\[
\mu_n=n^2+3n+4,\qquad
m_n=\frac{\mu_n-N_n}{2}=n+1.
\tag{30}
\]

At \(v_0\), only the coordinates \(z^2,zx,zy\) survive. They give a plane image birationally, so the charge is two. At \(v_1\), the surviving coordinates are

\[
zx,\ zy,\ x^{n+1},\ x^ny,\ y^{n+1}.
\tag{31}
\]

These five distinct monomials are linearly independent, so the image spans \(\mathbb P^4\) and is nonplanar. The ratios recover \(x/y\) and \(z/y^n\), which generate the residue function field of \(v_1\); hence the map onto this image is birational. Since the two valuations in (28) account for all the multiplicity,

\[
\deg S_{v_1}=n+2,\qquad
\mu_{\mathrm{np}}(I_n)=(n+1)(n+2)=m_n(m_n+1),
\qquad
\frac{v_1(I_n)}{v_1(\mathfrak m)}=m_n.
\tag{32}
\]

This example is consistent with (1), and excludes any valuation bound independent of the intersection length. It also excludes a bound \(\mu_{\mathrm{np}}\le C m\) with a constant independent of unrestricted \(m\). It is not a counterexample at fixed \(m\).

A new Macaulay2 calculation checked (27) and (30) for \(n=2,\ldots,8\), using `degree coker A_n` and `multiplicity minors(2,A_n)` from `ReesAlgebra`. It returned \((N,\mu,m)=(8,14,3),(14,22,4),\ldots,(74,92,9)\). This is a check on the new family; the uniform formulas above have independent algebraic and polyhedral derivations.

## Residual case

The remaining local problem consists of vertices where both reflexive spinor hulls are nonfree. A rational two-row factorization always exists over the fraction field, but clearing its denominators introduces a divisor factor into the maximal minors. The free-hull proof cannot simply be applied to that presentation: the compatible curve-intersection ideal no longer has the entry-and-minor form (5) with the required valuation control.

The new theorem therefore bounds all free-hull nonplane charge while leaving a precise module-theoretic obstruction. It makes no assertion that a free hull must exist at every finite vertex.
