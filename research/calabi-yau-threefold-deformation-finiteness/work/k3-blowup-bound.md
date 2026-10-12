# Bounded K3 gluing of two curve blowups

Date: 2026-10-12. Scope: projective two-component semistable degenerations with building blocks obtained by blowing up smooth connected curves in two copies of projective three-space. The quartic K3 surfaces, curves, and gluing isomorphism may all vary. The numerical and finite-type arguments below give finiteness at fixed Hodge bound, and an unconditional finite subclass when the matched normal class has nonpositive square. The companion [positive-square argument](k3-positive-normal.md) closes the remaining case, so the full two-blowup format is finite. These results do not cover all Tyurin degenerations.

## Result

Let

\[
Y_i=\operatorname{Bl}_{C_i}\mathbf P^3,\qquad
C_i\subset S_i^{\mathrm{orig}}\subset\mathbf P^3,
\]

where each \(C_i\) is a nonempty smooth connected curve and each \(S_i^{\mathrm{orig}}\) is a smooth quartic surface. Its strict transform \(S_i\subset Y_i\) is isomorphic to the original K3 surface and is anticanonical. Glue the two blocks along an isomorphism \(\phi:S_1\to S_2\), with matching normal bundles, and suppose the resulting simple normal crossing threefold

\[
Z=Y_1\cup_\phi Y_2
\]

is projective. Consider strict projective Calabi–Yau threefolds \(X\) of Picard number one obtained as smooth fibers of a semistable smoothing of \(Z\) with smooth total space.

Then:

* For each fixed upper bound \(Q\) on \(h^{2,1}(X)\), these \(X\) represent only finitely many smooth projective deformation classes.
* If the normal class \(n=c_1(N_{S_1/Y_1})\) has \(n^2\le0\), then

    \[
    g(C_1)+g(C_2)\le62,\qquad h^{2,1}(X)\le81.
    \]

    For strictly negative square these improve to \(g(C_1)+g(C_2)\le60\) and \(h^{2,1}(X)\le79\). In particular the entire nonpositive-normal-square subclass has finitely many deformation classes, without fixing Hodge numbers in advance.

The finiteness is proved through bounded degrees of both curves and of the graph of \(\phi\), followed by extension of a finite selection of central polarizations. A bound on every possible polarization is unnecessary. The companion [k3-positive-normal.md](k3-positive-normal.md) proves a uniform genus bound also for positive normal square. Combining the two arguments gives finitely many deformation classes for the entire format in the result, with no Hodge cutoff.

## Rank and Euler number

Identify the two boundary K3 surfaces using \(\phi\), and put on the common surface \(S\)

\[
H=\mathcal O_{S_1^{\mathrm{orig}}}(1),\qquad
H'=\phi^*\mathcal O_{S_2^{\mathrm{orig}}}(1),\qquad
C=[C_1],\qquad D=\phi^*[C_2].
\]

Thus \(H,H'\) are ample integral classes with square four. Normal matching reads

\[
n=4H-C=-4H'+D.
\tag{1}
\]

Let \(r\) be the rank of the image of

\[
H^2(Y_1,\mathbf Q)\oplus H^2(Y_2,\mathbf Q)
\longrightarrow H^2(S,\mathbf Q).
\]

Mayer–Vietoris gives \(b_2(Z)=4-r\), since \(H^1(S,\mathbf Q)=0\) and each blowup has second Betti number two. The rational semistable formula in [Lee, Theorem 3.3](https://arxiv.org/html/math/0604596v4#S3.Thmtheorem3.3) gives \(b_2(X)=b_2(Z)-1\). Consequently

\[
r=2.
\tag{2}
\]

Only this rational rank formula is needed; no integral surjectivity or integral Picard-group identification is being assumed.

Write \(g_i=g(C_i)\) and \(G=g_1+g_2\). The blowup Euler formula gives \(e(Y_i)=6-2g_i\). The two-component semistable Euler formula then yields

\[
e(X)=e(Y_1)+e(Y_2)-2e(S)=-36-2G.
\]

As \(h^{1,1}(X)=1\), this proves

\[
\boxed{h^{2,1}(X)=G+19.}
\tag{3}
\]

The case \(n=0\) is impossible: the trivial-normal construction in [k3-normal-matching.md](k3-normal-matching.md#trivial-normal-bundle-produces-a-pencil) extends a K3 pencil to every nearby smoothing, forcing Picard number at least two. This exclusion does not rely on the rank computation (2).

## Numerical bound

Set

\[
k=n^2,\quad c=C^2=2g_1-2,\quad d=D^2=2g_2-2,
\quad A=Hn,\quad B=H'n,\quad s=HH'.
\]

Expanding (1) gives

\[
A=\frac{64+k-c}{8},\qquad
B=\frac{d-64-k}{8}.
\tag{4}
\]

The two curve degrees are positive integers:

\[
\deg C_1=16-A>0,\qquad
\deg C_2=16+B>0.
\tag{5}
\]

In particular

\[
k<64+\min(c,d).
\tag{6}
\]

For fixed \(g_1,g_2\), this bounds \(k\) above. Projectivity supplies the lower bound when \(k<0\).

Choose an ample line bundle on \(Z\), with restrictions

\[
L_i=a_i\pi_i^*\mathcal O_{\mathbf P^3}(1)-b_iE_i.
\]

An exceptional fiber has degree \(b_i\), so \(b_i>0\). Their common ample boundary restriction satisfies

\[
h=(a_1-4b_1)H+b_1n
=(a_2-4b_2)H'-b_2n.
\tag{7}
\]

Suppose \(k=-t<0\). By (2), all these classes lie in a two-dimensional subspace of \(\operatorname{NS}(S)_{\mathbf R}\). It contains an ample class and is hyperbolic. In coordinates with intersection form \(x_0^2-x_1^2\), take

\[
n=(0,\sqrt t),\quad H=(x_0,x_1),\quad
H'=(y_0,y_1),\quad x_0,y_0>0.
\]

Both positive-norm classes have square four. In (7), the coefficients \(a_i-4b_i\) are positive, by comparing the positive time coordinates with that of \(h\). The spatial/time slope of \(h\) is strictly greater than \(x_1/x_0\) and strictly less than \(y_1/y_0\). Thus

\[
\frac{x_1}{x_0}<\frac{y_1}{y_0}.
\]

On the future branch \(x_0^2-x_1^2=4\), the slope is a strictly increasing function of the spatial coordinate. Hence \(x_1<y_1\), or

\[
A=-\sqrt t\,x_1>-\sqrt t\,y_1=B.
\]

Using (4),

\[
\boxed{t<64-\frac{c+d}{2}=66-G.}
\tag{8}
\]

The null case gives the same strict ordering \(A>B\). Indeed, if \(k=0\), the nonzero class \(n\) is on one of the two light-cone components. Interchange the blocks if necessary so that \(n\) is future-pointing, then write

\[
n=(\lambda,\lambda),\quad
H=2(\cosh\theta,\sinh\theta),\quad
H'=2(\cosh\theta',\sinh\theta'),\qquad\lambda>0.
\]

Pairing (7) with \(n\) shows that both coefficients \(a_i-4b_i\) are positive, since an ample class pairs positively with a future nonzero null class. Adding a positive multiple of \(n\) to a future positive vector strictly increases its rapidity; subtracting one, while remaining future positive, strictly decreases it. Thus the rapidity of \(h\) lies strictly between \(\theta\) and \(\theta'\), so \(\theta<\theta'\). Consequently

\[
A=2\lambda e^{-\theta}>2\lambda e^{-\theta'}=B.
\]

In both nonpositive cases, the strict integral inequality gives \(A-B\ge1\). Equation (4) can be written

\[
G=66+k-4(A-B).
\tag{8a}
\]

It follows that \(G\le62\) for \(k=0\). For \(k<0\), evenness of the K3 lattice gives \(k\le-2\), so \(G\le60\). Equation (3) proves both stated Hodge bounds. The case \(n=0\), in which this rapidity argument would not apply, was already excluded by the pencil construction.

More generally, if \(G\) is bounded, (6) and (8) leave only finitely many integer possibilities for \(k\), including its zero and positive values. Equations (4)–(5) then bound the two curve degrees.

It remains to bound the gluing graph degree. If \(H,H'\) are dependent, equality of their positive squares and their common positive component imply \(H=H'\), so \(s=4\). If they are independent, they span the rank-two image in (2); the Gram determinant of \(H,H',n\) vanishes:

\[
\boxed{k(16-s^2)-4A^2-4B^2+2sAB=0.}
\tag{9}
\]

For \(k\ne0\), this is a nonconstant quadratic equation in \(s\). For \(k=0\), the class \(n\) is nonzero by the earlier exclusion. Neither \(A\) nor \(B\) can vanish: a nonzero isotropic vector cannot be orthogonal to a positive vector in a hyperbolic plane. Thus (9) is a nonconstant linear equation in \(s\). A finite list of \((k,A,B)\) therefore gives a finite list of \(s\).

This also handles a restriction map of rank one on one block. It is the combined image that has rank two; injectivity of both individual restriction maps is not required.

## Finite-type gluing family

With \(G\) bounded, the smooth curves in their given copies of \(\mathbf P^3\) have finitely many Hilbert polynomials

\[
P_{C_i}(m)=(\deg C_i)m+1-g_i.
\]

Their incident smooth quartic surfaces consequently lie in a finite union of finite-type incidence schemes. Relative blowup along the universal smooth curve gives the two families of building blocks; the strict transforms of the quartics remain the original K3 families.

The graph \(\Gamma_\phi\subset\mathbf P^3\times\mathbf P^3\) has its product polarization restricting to \(H+H'\). K3 Riemann–Roch gives

\[
P_{\Gamma_\phi}(m)
=\frac{(H+H')^2}{2}m^2+2
=(4+s)m^2+2.
\tag{10}
\]

Only finitely many such polynomials occur. In their relative Hilbert schemes, the locus where both projections are isomorphisms parameterizes the gluing maps. It is a finite-type locus: for proper finitely presented families, the condition that a given projection is an isomorphism on a fiber is open. We may impose the incidence with the two universal quartics there. Normal matching may also be imposed, but the boundedness argument can work with the larger family of all such graphs.

Glue the two universal blocks along their identified boundary. Pushouts along two closed immersions exist as schemes and have the structure-sheaf exact sequence used here; see [Stacks Project, Lemma 37.67.8](https://stacks.math.columbia.edu/tag/0ECH). They are proper and of finite presentation over the base. Properness follows from the proper finite surjective map from the disjoint union of the blocks, and separatedness follows from the same pushout construction. Flatness and compatibility with arbitrary base change follow from

\[
0\longrightarrow\mathcal O_{\mathcal Z}
\longrightarrow\mathcal O_{\mathcal Y_1}\oplus\mathcal O_{\mathcal Y_2}
\longrightarrow\mathcal O_{\mathcal S}\longrightarrow0,
\tag{11}
\]

because all three terms from the component and boundary families are flat over the base. We have therefore placed all relevant \(Z\) in a proper flat finite-type family, without yet choosing a polarization on each fiber.

## Finite selection of polarization

Every fiber in this gluing family has

\[
H^1(Z,\mathcal O_Z)=H^2(Z,\mathcal O_Z)=0.
\tag{12}
\]

Indeed the blocks are blowups of \(\mathbf P^3\), so their positive-degree structure-sheaf cohomology vanishes; the boundary is a connected K3 surface, and (11) gives (12).

At a projective fiber choose one ample line bundle. Its infinitesimal extension obstruction lies in \(H^2(Z,\mathcal O_Z)\) tensored with the square-zero ideal; compare [Stacks Project, Lemma 76.11.1](https://stacks.math.columbia.edu/tag/0DNM). The relative Picard stack is algebraic for the proper flat family, by [Proposition 99.10.2](https://stacks.math.columbia.edu/tag/0D02), and is locally of finite presentation. Vanishing in (12) makes it smooth at the chosen line bundle, so the bundle extends over an étale neighborhood of that point of the base. Shrinking this neighborhood makes the extension relatively ample.

The images of these neighborhoods form an open cover of the locus of projective fibers. The base is noetherian, so this open locus is quasi-compact. A finite subcover suffices. Choose quasi-compact neighborhoods in this finite cover. Their relative ample bundles have only finitely many Hilbert polynomials, and fixed sufficiently high powers embed the corresponding families into finitely many projective spaces. Thus a finite list of central polarized Hilbert data covers every projective gluing under consideration.

This is a selection argument. It does not assert that the infinite set of possible ample line bundles on the fibers is itself bounded, or that a single bundle descends to the entire base.

## Passage to every smoothing

For each covered central fiber, extend its selected ample line bundle across an arbitrary sufficiently small smoothing, again using (12). This extension can be made on an analytic deformation neighborhood as well: the obstruction and local Picard argument are the same, or one may use the relative exponential sequence and cohomology-and-base-change vanishing. Its ampleness persists after shrinking the base.

The Hilbert polynomial stays equal to the selected central polynomial. Every nearby smooth projective Calabi–Yau fiber is therefore represented in one of finitely many Hilbert schemes, after taking the fixed powers already selected. Each such scheme has finitely many connected smooth-family pieces. Inside the smooth locus, vanishing of the intermediate structure-sheaf cohomology is open, and the Calabi–Yau condition is locally preserved under deformation. Equivalently one may use the finite stratification argument in [numerical-route.md](numerical-route.md). This gives finitely many of the smooth projective deformation classes in the original question.

An arbitrary smooth fiber of the given one-parameter smoothing is deformation equivalent to a sufficiently near smooth fiber, by restricting to the connected smooth part of its base. Hence the conclusion covers all fibers being counted, rather than only a chosen small representative.

## Limit

The result uses all of the following: two blocks, each a single blowup of \(\mathbf P^3\) along a smooth connected curve; smooth quartic boundary; normal matching; a projective central gluing; and a semistable smoothing with Picard number one. For \(n^2>0\), the companion [positive-square theorem](k3-positive-normal.md) bounds \(G\) using the block cubic and effective K3 root classes. With more general blocks, the degree and graph arguments need new input. Nonprojective central gluings with projective smooth fibers are outside the finite polarization selection above.

Together the two notes exclude an infinite sequence of deformation classes within this format, including sequences with unbounded proposed Hodge numbers. This closes one possible counterexample mechanism, not unrestricted Calabi–Yau threefold finiteness.
