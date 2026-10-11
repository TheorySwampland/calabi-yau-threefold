# Rank-two fibration and absolute birational saturation

Later continuation: [finite covers of rank-two Mori dream threefolds](finite-cover.md) control an additional full birational subclass; smooth toric targets give a bounded alternating closure. The general fibered seed need not admit the required everywhere finite presentation.

The subsequent [horizontal-flop calculation](horizontal-flop.md) resolves the entire quartic-scroll subclass: its full alternating closure has exactly six deformation classes and is bounded. It also treats the Gross–Popescu (1,8) example, while the general fixed-orbit problem remains open.

Date: 2026-10-12. Status: a finite-seed reduction, a geometric obstruction to replacing birational saturation by fibered deformation saturation, and a formal numerical construction. No general absolute model-finiteness theorem for every fibered rank-two threefold is proved here.

## Result

Let \(\mathcal F_2\) be the collection of smooth projective strict Calabi–Yau threefolds of Picard rank two admitting an actual fibration onto a positive-dimensional lower-dimensional projective base. Write \(B,D,C\) for smooth birational saturation, smooth deformation saturation, and their arbitrary finite alternating closure, as in [the closure note](rank-two-closure.md).

There are finitely many **actual fibered** threefolds \(X_1,\ldots,X_s\in\mathcal F_2\) such that

\[
\boxed{C(\mathcal F_2)=\bigcup_{i=1}^s D(B(X_i)).}
\tag{1}
\]

Consequently the full alternating closure of the fibered rank-two collection is deformation-finite if and only if each of these finitely many fixed absolute birational orbits represents finitely many deformation classes. No uniform bound in the choice of a fibered threefold, no simultaneous construction over all source families, and no control of arbitrarily repeated deformation steps remains necessary for this reduction.

Every \(X_i\) has finite birational automorphism group. The possible infinite chamber chain therefore occurs at the **other**, irrational, non-big boundary of its movable cone; the fibration closes the rational end only. In the simply connected subcollection, (1) reduces boundedness of the entire alternating closure equivalently to finiteness of smooth projective models in each fixed orbit, by Wilson and Szendrői as explained in [the rank-two note](rank-two-orbit.md).

Two tempting stronger deductions fail with the available input:

* A genus-one threefold can have a smooth flop whose entire deformation class is nonfibered; an explicit Pfaffian example is given below.
* The identities of a K3 fiber, \(L^2=0\) and \(c_2L=24\), do not by themselves rule out the remaining infinite chamber tail. The formal construction below has precisely this endpoint data and infinitely many integral cubic discriminants. It is not realized by an actual threefold.

## Finite-seed reduction

[Engel–Filipazzi–Greer–Mauri–Svaldi, Corollary 8.3](https://arxiv.org/html/2507.00973v1#S8) bounds the actual fibered collection, including genus-one, K3, and abelian-surface fibrations. Restricting to smooth strict fibers and taking finitely many smooth connected strata gives finitely many smooth deformation classes. Picard rank is constant in such a strict family: \(h^{2,0}=0\), so it is the topological invariant \(b_2\). Choose one actual fibered representative \(X_i\) for each class meeting \(\mathcal F_2\). Thus

\[
D(\mathcal F_2)=\bigcup_{i=1}^s D(X_i).
\]

The previously established equality \(BD=DB=C\) now gives (1) directly. This use of the closure result is essential: without its reverse-extension argument, bounded sources alone would leave a family-uniform orbit problem.

For the simply connected subcollection, finiteness of the deformation classes on the right of (1) gives finitely many integral cubic and \(c_2\) forms. [Wilson, Theorem 0.3](https://arxiv.org/abs/1706.01268) then bounds their union. Conversely, boundedness implies deformation finiteness. On each individual birational orbit the bounded ample-volume consequence and [Szendrői, Corollary 4.4](https://people.maths.ox.ac.uk/szendroi/finite_JLMS.pdf) imply finitely many isomorphism classes. These are equivalences in this simply connected rank-two scope, not a proof of any of the equivalent missing assertions.

## Relative geometry does not control the other end

Let \(f:X\to S\) be one of these fibrations and let \(L=f^*H\), with \(H\) ample. Then \(L\) is a nonzero rational nef non-big class. It lies on the boundary of the pseudo-effective cone, hence on a boundary ray of the closed movable cone. The rank-two rational-ray argument makes \(\operatorname{Bir}(X)\) finite; see [Lazić–Peternell, §3](https://arxiv.org/html/1207.3653v3#S3) and the existing rank-two note.

Also \(\rho(S)=1\). For a surface base this follows because \(f^*N^1(S)\) has codimension at least one: a relatively ample divisor is not pulled back. For a curve base it is automatic. Thus \(\rho(X/S)=1\). All curves contracted by \(f\) have the same numerical direction, and the contraction in that direction is fiber type. No nontrivial projective flop from \(X\) is over \(S\). Every first flop, if there is one, crosses the other wall and contracts curves with \(L\cdot C>0\).

This is why a relative cone theorem or a bound on relative models does not supply the missing absolute statement. After the first flop, the strict transform of \(L\) need not be nef. Recovering a morphism to the same base is precisely what cannot be assumed.

For a genus-one seed, the endpoint argument in [Căldăraru, Proposition 2.3](https://people.math.wisc.edu/~andreic/publications/7sec.pdf#page=7) allows at most two smooth models in the fixed orbit that themselves carry genus-one fibrations. It does not bound the intermediate models: both walls of an intermediate chamber can be small. An infinite chain would have no second fibered endpoint. The same rank-two chamber observation applies to any non-big nef fibration ray, while the numerical restrictions on the generic fiber differ.

The rational endpoint therefore places fibered rank-two examples squarely inside the remaining finite-birational-group problem. The [irrational-accumulation argument](rank-two-orbit.md) identifies the only possible infinite direction, but the initial fibration does not provide the missing bound there.

## A genus-one flop leaving every fibered deformation class

Use the smooth rank-two Pfaffian threefold in [Căldăraru's thesis, Example 6.2.2, pp. 89–90](https://people.math.wisc.edu/~caldararu/publications/ThesisSingleSpaced.pdf#page=99). For its hyperplane classes \(D,H\), the recorded data are

\[
D^3=0,\qquad D^2H=5,\qquad DH^2=9,\qquad H^3=5.
\]

It has a genus-one fibration of multisection degree five. The \(H\)-contraction has 52 curves of \(D\)-degree one and one of degree two. Its three nef chambers have ordered boundary rays

\[
D,\quad H,\quad4H-D,\quad11H-3D.
\]

The following nonfibered-deformation conclusion is our deduction from those data. By the cubic flop formula, the middle model has

\[
F'(a,b)=-60a^3+15a^2b+27ab^2+5b^3,
\tag{2}
\]

because \(52\cdot1^3+1\cdot2^3=60\). A nonzero rational zero with \(a\ne0\) would give a rational root of

\[
5t^3+27t^2+15t-60.
\]

Its values modulo seven at \(t=0,\ldots,6\) are

\[
3,1,6,6,3,6,3.
\]

Since its leading coefficient remains nonzero modulo seven, the cubic is irreducible over \(\mathbb Q\). If \(a=0\), (2) gives \(b=0\). Hence \(F'\) has no nonzero rational zero.

Every fibration of a projective threefold over a lower-dimensional positive-dimensional base supplies a nonzero rational class with cube zero by pulling back an ample class. Smooth deformation preserves the integral cup-product cubic. Thus **every threefold in the middle model's smooth deformation class is nonfibered**, although the starting model has an actual genus-one fibration. This example has only three chambers, so it is not an infinite-orbit example. It rules out replacing the right side of (1) by \(D(\mathcal F_2)\), even for genus-one seeds.

## Why a Jacobian does not restore the sectioned case

There are two distinct obstructions. First, a nontrivial genus-one torsor over \(K=\mathbb C(S)\) is not birational over \(K\) to its Jacobian: a birational map between smooth projective curves is an isomorphism, and the Jacobian has a \(K\)-point. Passing to the Jacobian consequently changes the birational problem over the base.

Second, a smooth projective replacement of the Jacobian need not exist crepantly. [Căldăraru, Theorem 6.4.4 and Remark 6.4.5, pp. 100–101](https://people.math.wisc.edu/~caldararu/publications/ThesisSingleSpaced.pdf#page=110) gives rank-two examples whose Jacobians have ordinary double points and equal ranks of the Weil and Cartier divisor class groups; they have no projective small resolution. The analytic resolutions used for derived categories do not supply objects in the present projective class.

A multisection base change can split the torsor, but changes the function field and may change the canonical class and Picard rank through ramification. No comparison of the original absolute chamber system follows. Likewise, bounded torsor data classify generic fiber structures, whereas every model along one absolute flop chain already has the same threefold function field. This data do not count its chambers.

## A formal K3 endpoint with an infinite tail

The following adapts [the earlier formal fan](formal-rank-two-fan.md), adding a rational endpoint with the exact elementary intersection data of a primitive K3 fiber. Everything in this section is an algebraic construction of numerical data. **No variety, actual fibration, or enumerative realization is asserted.**

### Lattice and initial chamber

Let

\[
v_0=(1,0),\quad v_1=(0,1),\quad
v_{n+2}=3v_{n+1}-v_n\quad(n\geq0),
\]

and let \(C_n=\mathbb R_{\geq0}v_n+\mathbb R_{\geq0}v_{n+1}\). Consecutive pairs are unimodular bases. The chambers have disjoint interiors and fill the cone between the included ray \(v_0\) and the excluded irrational ray

\[
r_+=(-1,\lambda),\qquad \lambda=(3+\sqrt5)/2.
\]

In the first chamber assign

\[
F_0(x,y)=18xy^2+6y^3,\qquad c_0(x,y)=24(x+y).
\tag{3}
\]

The primitive endpoint \(L=v_0\) therefore satisfies

\[
L^2=0,\qquad c_0(L)=24,\qquad L\cdot v_1^2=6.
\tag{4}
\]

Here \(L^2=0\) means its pairing with every lattice class is zero. Thus (4) includes the K3 fiber Euler number and an even positive degree-six polarization of that fiber. These identities are necessary numerical data, not a semiampleness assertion.

### Tail and wall formula

Set \(Q(x,y)=x^2+3xy+y^2\), and

\[
F_*(x,y)=6x^3+27xy(x+y)+6y^3.
\]

For \(n\geq1\), define \((A_1,B_1)=(0,1)\) and

\[
(A_{n+1},B_{n+1})=(B_n,3B_n-A_n).
\]

They satisfy \(A_n^2+B_n^2-3A_nB_n=1\), are nonnegative, and both grow without bound after the first term. In the basis \((v_n,v_{n+1})\) assign

\[
F_n=F_*+9Q(A_nx+B_ny),\qquad
c_n=24(x+y)+6(A_nx+B_ny).
\tag{5}
\]

In fixed global coordinates \((u,v)\), the added terms are the single global cubic \(-9u(u^2+3uv+v^2)\) and the single global linear form \(-6u\). Therefore they do not affect any subsequent wall change.

Across each wall old coordinates and new coordinates obey \(x=-Y,\ y=X+3Y\), with primitive wall functional \(\ell=x\). At the first wall, substitution in (3) gives

\[
F_1(X,Y)=6X^3+36X^2Y+54XY^2+15Y^3,
\qquad c_1(X,Y)=24X+30Y,
\]

and, as forms on the fixed lattice,

\[
F_1=F_0-15\ell^3,\qquad c_1=c_0+18\ell.
\tag{6}
\]

This is exactly the flop jump \((N,M)=(15,9)\), with nonnegative multiplicities \(n_1=7,n_2=1\): \(7+8=15\) and \(7+2=9\). At every later wall the baseline identity from the earlier fan gives

\[
F_{n+1}=F_n-12\ell_n^3,\qquad c_{n+1}=c_n+24\ell_n,
\tag{7}
\]

corresponding to \(n_1=12\). Thus this modification respects the full linked cubic/\(c_2\) flop rule, not merely a free choice of cubic jumps.

### Integrality and positivity

All forms are diagonals of integral symmetric trilinear forms. For (3), \(F_0/6+c_0/12=3xy^2+y^3+2(x+y)\) is integral. For (5), write \(L_n=A_nx+B_ny\). The additional Riemann–Roch term beyond the integral baseline is

\[
\frac{9QL_n}{6}+\frac{6L_n}{12}
=\frac{(3Q+1)L_n}{2}\in\mathbb Z.
\]

Indeed \(Q\) is odd whenever at least one of \(x,y\) is odd; when both are even, \(L_n\) is even. This proves the congruence on the entire integral lattice.

Every coefficient of (5) is positive, so \(F_n,c_n>0\) on \(C_n\setminus\{0\}\). In (3), \(F_0>0\) except on the specified fiber ray, and \(c_0>0\) everywhere in the chamber away from zero. The initial Hessian determinant is \(-1296y^2\). For (5) it is

\[
\det\operatorname{Hess}F_n=-324(Px^2+Rxy+Ty^2),
\]

where

\[
\begin{aligned}
P&=6A^2-3AB+B^2+7A+3,\\
R&=3A^2+AB+3B^2+6A+6B+5,\\
T&=A^2-3AB+6B^2+7B+3.
\end{aligned}
\]

The quadratic parts of \(P,T\) are positive definite, and \(R>0\). Hence the cubic has the required rank-two Hodge signature on every chamber interior, with the expected degeneration at \(L^2=0\).

The piecewise cubic is \(C^2\) across walls by (6)–(7). The same homogeneous Hessian argument as in the earlier construction makes its cube root concave. To check the irrational boundary, normalize \(-u=1\) in the far tail. Then \(A_nx+B_ny=1\), so for \(m_n=\min(A_n,B_n)\) one has \(x+y\leq m_n^{-1}\), and

\[
0<F_n\leq\frac{33}{4m_n^3}+\frac{45}{4m_n^2}\longrightarrow0.
\]

The volume also tends to zero at the rational endpoint by (3). There is no chamber accumulation in the positive-volume region.

### Unbounded integral invariant

Set \(S_n=A_n+B_n=1,4,11,29,76,\ldots\). Expanding the binary-cubic discriminant of (5) and substituting \(A_nB_n=(S_n^2-1)/5\) gives

\[
\boxed{\Delta(F_n)=\frac{8748}{5}
\left(5S_n^3+24S_n^2+15S_n+31\right).}
\tag{8}
\]

These values strictly increase. Since the discriminant is invariant under \(\mathrm{GL}_2(\mathbb Z)\), the tail has infinitely many inequivalent integral cubic forms. Positive coefficients and the unimodular chamber basis also give the formal ample minimum

\[
\min_{\Lambda\cap\operatorname{int}C_n}F_n
=F_n(1,1)=66+45S_n\longrightarrow\infty.
\tag{9}
\]

The first values are \(111,246,561,1371,\ldots\), while the initial minimum is \(24\). Equations (6)–(9) and the Hessian expressions were also checked by direct symbolic expansion. The formulas above supply the argument for all \(n\).

Thus even after fixing one initial cubic, one initial \(c_2\) form, a rational fiber ray, and the precise elementary K3-fiber data, the tested numerical constraints allow an infinite nonperiodic tail. A proof for actual K3-fibered rank-two threefolds must use a geometric restriction absent from this formal construction.

## Remaining question

The unresolved geometric assertion is now finite in its source quantifier: for each of the finitely many actual fibered deformation representatives in (1), must its absolute smooth birational orbit be deformation-finite? A proof for all such representatives would settle the full alternating closure of the fibered rank-two sector; in the simply connected sector it would also give boundedness. Neither relative model finiteness, torsor finiteness, nor the tested K3 endpoint identities settle the irrational tail. The unrestricted finiteness problem still includes classes with no fibered member anywhere in their alternating closure.
