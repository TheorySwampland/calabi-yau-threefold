# The generic nef cone and bounded polarization

Date: 2026-10-12. Status: derived theorem and conditional quotient theorem, with complete arguments below; independent review remains pending. The geometric input is Lutz's 2026 version, arXiv:2410.05949v3. The boundedness assertions below are deductions, not statements quoted from that paper.

## Result

Use the strict Calabi–Yau convention: smooth projective complex threefolds with trivial canonical bundle and \(h^1(\mathcal O)=h^2(\mathcal O)=0\).

**Theorem A.** The threefolds in any one smooth deformation class of strict Calabi–Yau threefolds form an algebraically bounded collection. In fact, they admit ample integral divisors with one common pair of numerical invariants \((H^3,c_2\cdot H)\).

Consequently, for any collection of strict Calabi–Yau threefolds, finiteness of its smooth deformation classes is equivalent to algebraic boundedness. This implication does not bound the number of deformation classes and does not settle the main finiteness problem.

For the quotient statement, fix a deformation class and its marked very-general nef cone \(C\), free Picard lattice \(\Lambda\), cubic \(F\), and linear form \(c=c_2\cdot(-)\). Put
\[
\Gamma=\{\gamma\in\operatorname{GL}(\Lambda):
\gamma C=C,\quad F\circ\gamma=F,\quad c\circ\gamma=c\}.
\tag{1}
\]

**Theorem B.** Consider finite free strict Calabi–Yau quotients of members of the fixed deformation class. If their images on the free degree-two cohomology lattice occupy finitely many conjugacy classes of finite subgroups of \(\Gamma\), then the quotients form an algebraically bounded collection. In particular, the conclusion holds for all such quotients if \(\Gamma\) has finitely many conjugacy classes of finite subgroups.

Theorem B uses the free-action order bound proved below, extending [finite-quotient.md](finite-quotient.md) to covers with torsion in their Picard group. More generally, the polarization argument applies whenever the acting group orders are bounded. Faithfulness on \(H^2\) is unnecessary.

Neither theorem assumes positivity of \(c_2\) on the generic nef cone. Theorem A does not assume the cone conjecture or any finiteness property of \(\Gamma\). The finite-conjugacy hypothesis in Theorem B is retained explicitly. For actions trivial on degree-two cohomology the only image is the identity subgroup, so this hypothesis is automatic, for every Euler characteristic.

## A common cone for the deformation class

Fix one member and identify the free integral degree-two cohomology with \(\Lambda\). The exponential sequence gives \(\operatorname{Pic}(Y)\cong H^2(Y,\mathbb Z)\) for every strict Calabi–Yau threefold \(Y\). Thus all degree-two classes remain algebraic under deformation, and every element of the free lattice has a line-bundle lift. Torsion is irrelevant to ampleness and the two intersection invariants used below.

Full Kuranishi families are smooth and locally projective. Their nef cones are constant away from a countable union of proper closed analytic subsets. [Lutz, §3.1 and Proposition 3.1](https://arxiv.org/html/2410.05949v3#S3.SS1) supplies this local setup.

The corresponding generic cones agree on overlaps of full Kuranishi neighborhoods. To see this, shrink around a shared fiber so that both families are versal there; their Kuranishi germs identify after the chosen fiber identification. A sufficiently small common open neighborhood contains a point outside the two countable unions of exceptional analytic subsets, by the Baire category theorem. At that point both generic cones are the same actual nef cone. Parallel transport therefore identifies them on the overlap.

Every deformation path can be covered by a finite chain of such neighborhoods. Transport along the chain consequently identifies the local generic cones with one cone
\[
C\subset V:=\Lambda\otimes_{\mathbb Z}\mathbb R.
\tag{2}
\]
The choice of path may change the marking by monodromy, but that monodromy preserves \(C\), \(F\), and \(c\). We do not require a preferred marking independent of the path.

The cone \(C\) is closed, convex, pointed, and full dimensional: it is the nef cone of a very general fiber, and its interior is that fiber's ample cone. In particular, \(\operatorname{int}C\) contains rational points and lies in the big cone of that very general fiber. For each marked member \(Y\), write \(D_Y=\operatorname{Nef}(Y)\); then \(D_Y\subset C\).

Let \(W_Y=W_Y^{\mathrm{sm}}\) be the small Wilson group. The precise geometric inputs are the following.

* [Lutz, Proposition 3.10](https://arxiv.org/html/2410.05949v3#S3.SS2) expresses \(D_Y\) as \(C\) intersected with the closed half-spaces \(v\cdot\ell_E\ge0\) associated to elliptic quasi-ruled surfaces \(E\subset Y\).
* The corresponding reflections \(s_E(v)=v+(v\cdot\ell_E)[E]\) are integral involutions. They preserve \(C\) by [Corollary 4.14](https://arxiv.org/html/2410.05949v3#S4.SS4), and preserve \(F,c\) by their monodromy realization in [§4.5](https://arxiv.org/html/2410.05949v3#S4.SS5). Thus \(W_Y\subset\Gamma\).
* [Lutz, Theorem 1.4(1)](https://arxiv.org/html/2410.05949v3#S1) says that \(D_Y\cap\operatorname{Big}(Y)\) is a fundamental domain for \(W_Y\) acting on \(C\cap\operatorname{Big}(Y^{\mathrm{gen}})\).
* [Lutz, Lemma 4.6 and Corollary 4.8](https://arxiv.org/html/2410.05949v3#S4.SS1) give uniqueness in the strict chamber: if \(u\in W_Y\) carries a point satisfying all the strict inequalities \(v\cdot\ell_E>0\) to another such point, then \(u=1\).

Only the small Wilson group is used. The big Wilson group can involve flops and need not preserve the cubic and second Chern form.

## Properness in the cone interior

**Lemma 1.** Let \(C\subset V\) be a closed pointed convex cone with nonempty interior, and let \(\Lambda\subset V\) be a full lattice. Every subgroup \(\Gamma\subset\operatorname{GL}(\Lambda)\) preserving \(C\) acts properly on \(\operatorname{int}C\): for each compact subset \(K\subset\operatorname{int}C\),
\[
\{\gamma\in\Gamma:\gamma K\cap K\ne\varnothing\}
\quad\text{is finite}.
\tag{3}
\]

**Proof.** Write \(x\le_C y\) when \(y-x\in C\), and choose \(e\in\operatorname{int}C\). Each order interval
\[
[-te,te]_C=\{v:-te\le_C v\le_C te\}
\tag{4}
\]
is compact. It is closed. If it were unbounded, a sequence of its elements, divided by their norms, would have a subsequence converging to a nonzero vector in \(C\cap(-C)\), contradicting pointedness.

Compactness of \(K\) inside the interior gives constants \(0<\alpha\le\beta\) such that
\[
\alpha e\le_C x\le_C\beta e\qquad(x\in K).
\tag{5}
\]
For the lower bound, a sufficiently small common displacement in the direction \(-e\) stays in \(C\); for the upper bound, a sufficiently large multiple of the interior vector \(e\) dominates the bounded set \(K\).

If \(x,y\in K\) satisfy \(\gamma x=y\), then
\[
\alpha\gamma e\le_C y\le_C\beta e,
\qquad\gamma e\le_C(\beta/\alpha)e.
\tag{6}
\]
Choose an integral basis \(u_1,\ldots,u_r\) and \(M>0\) with \(\pm u_j\le_C Me\) for all \(j\). Applying \(\gamma\) and then (6) yields
\[
\pm\gamma u_j\le_C M(\beta/\alpha)e.
\tag{7}
\]
Thus every column of the integral matrix \(\gamma\) lies in the same compact order interval. There are only finitely many such integral matrices. \(\square\)

Call \(s\in\Gamma\) a reflection if \(s^2=1\) and \(\operatorname{rank}(s-1)=1\). Its mirror is the rational hyperplane \(H_s=\ker(s-1)\).

**Corollary 2.** The set of mirrors of all reflections in \(\Gamma\) is locally finite in \(\operatorname{int}C\).

**Proof.** If \(H_s\) meets a compact set \(K\subset\operatorname{int}C\), then \(s\) fixes a point of \(K\), so \(sK\cap K\ne\varnothing\). Lemma 1 gives only finitely many such \(s\). \(\square\)

**Corollary 3.** There is an integral \(a\in\operatorname{int}C\) lying on no mirror of a reflection in \(\Gamma\).

**Proof.** Take a closed ball contained in \(\operatorname{int}C\). Only finitely many mirrors meet it, so its interior contains a rational point avoiding all mirrors. Multiply that point by a positive integer. The mirrors are linear hyperplanes and \(C\) is a cone, so the resulting integral point still has the required property. \(\square\)

Local finiteness is used here to produce a rational point; merely avoiding a countable union of hyperplanes over the reals would not establish this.

## Proof of Theorem A

Choose \(a\) as in Corollary 3 for the group (1). Since \(a\in\operatorname{int}C\), it is ample, hence big, on a very general fiber. It therefore belongs to the exact domain \(C\cap\operatorname{Big}(Y^{\mathrm{gen}})\) in Lutz's Theorem 1.4(1). For any member \(Y\), that theorem supplies \(w\in W_Y\) such that
\[
b=w(a)\in D_Y\cap\operatorname{Big}(Y).
\tag{8}
\]

The point \(b\) is still in \(\operatorname{int}C\). It lies on no mirror of \(\Gamma\), since conjugation by \(w\in\Gamma\) permutes the reflections of \(\Gamma\). In particular, every defining inequality \(b\cdot\ell_E\ge0\) for \(D_Y\) is strict.

This already places \(b\) in the strict Wilson chamber, but ampleness needs an interior statement for the actual nef cone. Choose a small closed ball about \(b\) inside \(\operatorname{int}C\). Only finitely many \(\Gamma\)-mirrors meet that ball. Shrinking the ball further avoids them all. Every defining half-space for \(D_Y\) then contains this smaller ball, since its boundary is one of these mirrors and its inequality is positive at \(b\). Proposition 3.10 consequently places the whole ball in \(D_Y\). Thus
\[
b\in\operatorname{int}D_Y=\operatorname{Amp}(Y).
\tag{9}
\]

Lift \(b\in\Lambda\) to a line bundle \(H_Y\) on \(Y\). It is ample because its numerical class is ample. Since \(w\in\Gamma\),
\[
H_Y^3=F(a),\qquad c_2(Y)\cdot H_Y=c(a).
\tag{10}
\]
These two integers are independent of \(Y\). Riemann–Roch gives the common polynomial
\[
\chi(Y,H_Y^{\otimes n})=\frac{F(a)}6n^3+\frac{c(a)}{12}n.
\tag{11}
\]
The uniform very-ampleness theorem makes \(10H_Y\) very ample; see [Oguiso–Peternell, Theorem I(3)](https://doi.org/10.1007/BF01446628), also recorded in [finite-quotient.md](finite-quotient.md). Kodaira vanishing fixes its space of sections from (11). These embeddings place every \(Y\) in one Hilbert scheme of fixed projective space and fixed Hilbert polynomial. This proves Theorem A.

The same argument applies to each of finitely many deformation classes and gives a finite union of Hilbert schemes. Conversely, an algebraically bounded collection has finitely many smooth deformation classes by restricting a finite-type bounding family to its smooth locus and taking a finite stratification; smooth proper fibers in a connected stratum are deformation equivalent. This gives the stated equivalence for strict Calabi–Yau collections.

## An invariant point before folding

Let \(P\subset\Gamma\) be finite and put \(V_P=V^P\). This is a rational subspace. Averaging a point of \(\operatorname{int}C\) over \(P\) shows that
\[
U_P=\operatorname{int}C\cap V_P
\tag{12}
\]
is nonempty. The average remains in the interior by convexity and cannot be zero because \(C\) is pointed.

**Lemma 4.** There is an integral point \(a_P\in U_P\) avoiding every \(\Gamma\)-reflection mirror which does not contain the whole subspace \(V_P\).

**Proof.** Take a small closed ball in \(V_P\) contained in \(U_P\). This ball is also a compact subset of \(\operatorname{int}C\), so only finitely many mirrors meet it. Mirrors not containing \(V_P\) cut proper hyperplanes in \(V_P\). A rational point in the relative interior can avoid all of them; rationality of \(V_P\) is essential here. Scale to an integral point. \(\square\)

**Lemma 5.** Suppose \(P\) is the cohomological image of a finite group of automorphisms of a marked member \(Y\). Then an integral point \(a_P\) chosen by Lemma 4 can be carried by \(W_Y\) to a \(P\)-invariant ample integral class \(b\), with
\[
F(b)=F(a_P),\qquad c(b)=c(a_P).
\tag{13}
\]

**Proof.** Automorphisms of \(Y\) preserve \(D_Y\) and permute the elliptic quasi-ruled surfaces and their ruling classes. Hence \(P\) normalizes \(W_Y\). They preserve the generic cone as well: an automorphism acts on the full Kuranishi family and carries a very general fiber to a very general fiber, as in [Lutz, Proposition 5.4 and the proof of Theorem 6.11](https://arxiv.org/html/2410.05949v3#S5.SS2).

Average any ample class on \(Y\) over \(P\), obtaining
\[
h\in\operatorname{Amp}(Y)\cap V_P.
\tag{14}
\]
No mirror of a reflection belonging to \(W_Y\) can contain \(V_P\): otherwise that reflection would fix \(h\), contrary to the triviality of stabilizers in the strict Wilson chamber (Lemma 4.6). It follows from Lemma 4 that \(a_P\) avoids every reflection mirror of \(W_Y\).

Use Theorem 1.4(1) to choose \(w\in W_Y\) with \(b=w(a_P)\in D_Y\cap\operatorname{Big}(Y)\). Conjugation by \(w\) permutes the reflections of \(W_Y\), so \(b\) avoids their mirrors. As in the proof of Theorem A, local finiteness of the containing \(\Gamma\)-arrangement and Proposition 3.10 imply that \(b\) is ample.

For \(p\in P\), the point \(p(b)\) is ample on \(Y\) and
\[
p(b)=(pwp^{-1})(a_P)\in W_Y a_P,
\tag{15}
\]
because \(p(a_P)=a_P\) and \(P\) normalizes \(W_Y\). Thus \(b\) and \(p(b)\) are in the same \(W_Y\)-orbit and both lie in the strict chamber. Chamber uniqueness makes them equal. This proves \(P\)-invariance. Equation (13) follows from \(w\in\Gamma\). \(\square\)

The construction avoids only those ambient mirrors not containing \(V_P\). This distinction matters: a reflection in \(P\) itself can fix \(V_P\) pointwise, so avoiding every ambient mirror in the fixed subspace would be impossible. Such a reflection cannot belong to the Wilson group of a chamber preserved by \(P\), as (14) proves.

## The free-action order with Picard torsion

**Lemma 6.** The orders of finite groups acting freely on members of any fixed strict Calabi–Yau deformation class are uniformly bounded, without a simply connectedness assumption.

**Proof.** Let \(N\ge1\) annihilate the torsion subgroup of \(\operatorname{Pic}(Y)\cong H^2(Y,\mathbb Z)\); take \(N=1\) if that subgroup is trivial. This choice is constant throughout the deformation class. For a free action of \(G\), put \(K=\ker(G\to\operatorname{GL}(\Lambda))\). Every \(g\in K\) fixes the free class of each line bundle \(L\), so \(g^*L\otimes L^{-1}\) is torsion and \(g^*(L^{\otimes N})\cong L^{\otimes N}\).

Choose individual such isomorphisms for \(g\in K\). Their scalar composition cocycle is canceled by the inverse cocycle on the dual bundle. Consequently
\[
M=L^{\otimes N}\boxtimes L^{\otimes(-N)}
\]
has a \(K\)-linearization for the diagonal action on \(Y\times Y\). That action is free, so \(M\) descends to a line bundle \(\overline M\) on the finite étale quotient \(Q=(Y\times Y)/K\). Hirzebruch–Riemann–Roch, étale pullback of the Todd class, and the Künneth formula give
\[
|K|\,\chi(Q,\overline M)
=\chi(Y\times Y,M)
=\chi(Y,L^{\otimes N})\chi(Y,L^{\otimes(-N)})
=-\chi(Y,L^{\otimes N})^2,
\]
where the last equality is Serre duality in dimension three. Hence \(|K|\) divides \(\chi(Y,L^{\otimes N})^2\) for every \(L\).

Define the positive integer
\[
\iota_N=\gcd_{L\in\operatorname{Pic}(Y)}\chi(Y,L^{\otimes N}).
\]
It is nonzero because ample powers have nonzero Euler characteristic. Riemann–Roch expresses each value, for the free class \(\ell=c_1(L)\), as
\[
\chi(Y,L^{\otimes N})=\frac{N^3F(\ell)}6+\frac{Nc(\ell)}{12}.
\]
Every free class has a line-bundle lift, so \(\iota_N\) depends only on the deformation-invariant data \(N,\Lambda,F,c\). The greatest common divisor of the squares is \(\iota_N^2\), giving \(|K|\mid\iota_N^2\).

Finally, reduction modulo \(3\) injects each finite subgroup of \(\operatorname{GL}(\Lambda)\) into \(\operatorname{GL}_{r}(\mathbb F_3)\), where \(r=\operatorname{rank}\Lambda\); the congruence argument and its primary source are recorded in [finite-quotient.md](finite-quotient.md). Therefore
\[
|G|=|K|\,|G/K|
\le\iota_N^2\,|\operatorname{GL}_{r}(\mathbb F_3)|.
\]
The right side is fixed on the deformation class. \(\square\)

## Proof of Theorem B

Choose representatives \(P_1,\ldots,P_t\) for the finitely many \(\Gamma\)-conjugacy classes of cohomological images realized by the actions under consideration, and choose the integral points \(a_i=a_{P_i}\) of Lemma 4 once and for all.

Let \(q:Y\to X=Y/G\) be one of the finite free quotients in question, and put \(m=|G|\). Its cohomological image is a finite subgroup of \(\Gamma\). Change the marking by an element of \(\Gamma\) so that this image is some \(P_i\). This is a change of lattice coordinates; no geometric automorphism realizing the conjugating matrix is asserted or needed. The same change conjugates \(W_Y\) and carries \(D_Y\) to its newly marked cone, preserving all inputs to Lemma 5.

Choose the invariant ample class \(b\) from Lemma 5 and a line-bundle lift \(H\). The norm bundle descends along the free quotient:
\[
q^*A\cong\bigotimes_{g\in G}g^*H.
\tag{16}
\]
The right side has its canonical permutation linearization. Since each factor is ample, \(A\) is ample. Numerical \(G\)-invariance of \(b\) gives \(c_1(q^*A)=mb\), even when some line-bundle identifications differ by torsion. Étaleness and the projection formula therefore give
\[
A^3=m^2F(a_i),\qquad c_2(X)\cdot A=c(a_i).
\tag{17}
\]

Lemma 6 bounds \(m\) uniformly on the fixed covering deformation class, including when the cover is not simply connected. There are only finitely many choices of \(i\), so (17) gives finitely many Hilbert polynomials. Using \(10A\) again gives a finite union of Hilbert schemes containing every quotient. This proves Theorem B.

## The cohomologically trivial kernel

**Corollary.** Fix finitely many smooth deformation classes of strict Calabi–Yau threefolds. All finite free strict quotients whose deck groups act trivially on \(H^2(-,\mathbb Q)\) form an algebraically bounded collection. This holds for positive, zero, and negative Euler characteristic.

**Proof.** In each covering class the realized cohomological image is always \(P=\{1\}\). Apply Theorem B, or directly norm the ample classes from Theorem A: numerical invariance gives precisely (17), with just one value of \(i\) per covering class. \(\square\)

More generally, for any finite free strict quotient \(Y/G\) with \(Y\) in these classes, set
\[
K=\ker\bigl(G\longrightarrow\operatorname{GL}(H^2(Y,\mathbb Q))\bigr).
\tag{18}
\]
The intermediate quotients \(Z=Y/K\) form an algebraically bounded collection by the corollary. They are strict Calabi–Yau threefolds: the holomorphic volume form descends because the original quotient is strict, and the lower \(\mathcal O\)-cohomology vanishes by finite étale pullback and trace. Transfer gives
\[
H^2(Z,\mathbb Q)\xrightarrow{\sim}H^2(Y,\mathbb Q)^K
=H^2(Y,\mathbb Q).
\tag{19}
\]
This isomorphism is \(G/K\)-equivariant. Hence the residual free action of \(G/K\) on \(Z\) is faithful on \(H^2(Z,\mathbb Q)\). Thus the general quotient problem reduces, after passing to finitely many intermediate deformation classes, to actions faithful on degree-two cohomology.

This kernel conclusion uses bounded polarizations, not a claim that every cohomologically trivial automorphism extends throughout every deformation. It strengthens the zero-Euler-characteristic kernel conclusion in [quotient-kernel.md](quotient-kernel.md) to every Euler characteristic by a different argument.

## Scope of the finite-conjugacy condition

The condition holds if \(\Gamma\) is finite. It also holds if \(\Gamma\) is an arithmetic subgroup of a linear algebraic group over \(\mathbb Q\), by [Borel–Serre, Proposition 3.3(ii), p. 134](https://www.college-de-france.fr/media/jean-pierre-serre/UPL6720771035987925133_Borel_Serre_Theoremes_de_finitude.pdf). For example, it applies when \(\Gamma\) has finite index in the integral stabilizer of \(F,c\).

The unrestricted integral stabilizer of \(F,c\) is arithmetic, but the additional condition of preserving the generic nef cone need not have been shown to cut out an arithmetic subgroup. Finite-subgroup conjugacy finiteness does not pass to an arbitrary subgroup. Thus the arithmetic theorem cannot simply be applied to (1) without an extra argument. Further sufficient geometric conditions, including a rational polyhedral covering domain for the cone action, are developed in [quotient-cone-criterion.md](quotient-cone-criterion.md).

Theorem A supplies bounded polarizations on the covers even if \(\Gamma\) has infinitely many finite-subgroup conjugacy classes. It does not make those polarizations invariant under every finite action with bounded numerical cost. Lemma 5 resolves that issue one conjugacy class at a time; Theorem B requires finitely many such classes. This is the precise residual condition in this cone argument.

The conclusion also separates two finiteness problems. Finitely many deformation classes of strict Calabi–Yau threefolds are now enough for algebraic boundedness of the threefolds themselves, by Theorem A. Passing from finitely many simply connected covering classes to all their finite free quotients still requires Theorem B's condition or another quotient mechanism, such as those in [quotient-c2.md](quotient-c2.md) and [quotient-kernel.md](quotient-kernel.md).
