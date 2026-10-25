# Equidimensional Chern-null contraction and product cover

Date: 2026-10-25. Status: a derived cover theorem and an exclusion consequence for the earlier local-defect selectors. The new deductions await independent review. Rational selection outside their hypotheses, movable-ray attainment and unrestricted deformation finiteness remain unresolved.

## Result

Let \(Y\) be a normal projective Gorenstein canonical threefold with \(\omega_Y\simeq\mathcal O_Y\), and let \(g:X\to Y\) be a projective smooth strict crepant resolution. Set

\[
c_Y(L)=c_2(X)g^*L.
\tag{EC1}
\]

A prime divisor is fully \(D\)-null if the pullback of \(D\) to a resolution of its normalization is numerically trivial. Write \(\widetilde q(Y)\) for augmented irregularity.

**Theorem.** Suppose that \(D\) is a nonzero rational semiample class with

\[
c_Y(D)=0,\qquad \nu(D)\ge2,
\qquad\text{no prime divisor is fully }D\text{-null}.
\tag{EC2}
\]

Then \(\widetilde q(Y)>0\). In particular \(Y\) has quotient singularities and admits a finite quasi-étale cover by an abelian threefold or by the product of an elliptic curve and a canonical K3 surface. If \(\nu(D)=3\), the cover can be chosen abelian.

There is a useful consequence for the selectors already established in this unit. Let \(\beta\) be a nonzero real nef Chern-zero class, with no fully \(\beta\)-null prime, and let \(W\) be its minimal rational linear envelope. Suppose either \(\nu(\beta)=2\), or \(\nu(\beta)=1\) and its ray is irrational. Under the accepted numerical-semiampleness input,

\[
\boxed{
\operatorname{span}_{\mathbb R}
\bigl(W\cap\operatorname{Nef}(Y)\cap N^1(Y)_{\mathbb Q}\bigr)=W
\quad\Longrightarrow\quad
\widetilde q(Y)>0.
}
\tag{EC3}
\]

Since \(c_Y\) is rational and vanishes on \(\beta\), it vanishes on \(W\). Thus every class in the span condition is Chern-zero. The condition really is a spanning condition; one arbitrary rational nef selector need not satisfy (EC2).

## The equidimensional case

Assume \(\nu(D)=2\). After multiplying \(D\), its semiample contraction has connected fibers and takes the form

\[
h:Y\longrightarrow B,
\qquad D=h^*A,
\tag{EC4}
\]

where \(B\) is a normal projective surface and \(A\) is ample. A two-dimensional fiber component would be a prime divisor on which \(D\) is numerically trivial. Therefore (EC2) makes \(h\) equidimensional, with fibers of dimension one. Its general fiber is a smooth genus-one curve, by generic smoothness and adjunction on the smooth locus.

The composite \(hg:X\to B\) is a Chern-zero contraction of a smooth strict Calabi–Yau threefold. The base theorem recalled in [Oguiso–Sakurai, §3 immediately before Theorem 3.6](https://arxiv.org/pdf/math/9909175#page=27) gives

\[
(B,0)\text{ klt},\qquad 12K_B\sim0.
\tag{EC5}
\]

Let \(\pi:T\to B\) be the global index-one cover. It is finite quasi-étale, \(T\) is normal with canonical surface singularities, and \(\omega_T\simeq\mathcal O_T\). In particular there is a nonzero reflexive two-form

\[
\sigma\in H^0(T,\Omega_T^{[2]}).
\tag{EC6}
\]

Normalize the dominating component of the fiber product:

\[
\begin{array}{ccc}
Y'&\xrightarrow{p}&Y\\
\scriptstyle h'\downarrow&&\downarrow\scriptstyle h\\
T&\xrightarrow{\pi}&B.
\end{array}
\tag{EC7}
\]

The geometric generic fiber of \(h\) is connected, so its function field is a regular extension of the base function field. Consequently the dominating component is integral and \(p\) is finite and surjective. Equidimensionality is preserved under the base change and under its finite normalization.

Choose a finite subset \(F\subset B\) outside which \(\pi\) is étale and containing the image of \(\operatorname{Sing}T\). Over \(Y\setminus h^{-1}F\), the fiber product is already normal, since it is étale over normal \(Y\). The finite map \(p\) is therefore étale there. Each fiber over \(F\) is one-dimensional, so

\[
\operatorname{codim}_Y h^{-1}F=2.
\tag{EC8}
\]

Thus \(p\) is quasi-étale. The finite crepant pullback preserves klt singularities and the trivial canonical bundle. Hence \(Y'\) is Gorenstein canonical with \(\omega_{Y'}\simeq\mathcal O_{Y'}\).

Pull back \(\sigma\) over \(Y'_{\mathrm{reg}}\cap(h')^{-1}(T_{\mathrm{reg}})\). Its complement in \(Y'_{\mathrm{reg}}\) has codimension at least two by equidimensionality. The resulting form therefore extends across that complement and defines

\[
0\ne\tau\in H^0(Y',\Omega_{Y'}^{[2]}).
\tag{EC9}
\]

It is nonzero because \(h'\) has generic differential rank two. By [Greb–Kebekus–Kovács–Peternell, Theorem 1.4](https://arxiv.org/pdf/1003.2913v4#page=3), it extends regularly to a projective resolution \(r:R\to Y'\). Hodge symmetry, rationality of canonical singularities, and Gorenstein Serre duality now give

\[
\begin{aligned}
0&<h^0(R,\Omega_R^2)=h^2(R,\mathcal O_R)\\
&=h^2(Y',\mathcal O_{Y'})=h^1(Y',\mathcal O_{Y'}).
\end{aligned}
\tag{EC10}
\]

This proves \(\widetilde q(Y)>0\). The [singular product-cover theorem and quotient descent](general-holonomy-inertia-selection.md#the-singular-product-factor) give the stated cover and quotient singularities. The argument does not require choosing or identifying a relatively minimal product model.

## The birational case

Assume \(\nu(D)=3\). Then (EC4) is birational and \(\dim B=3\). Apply [Oguiso–Sakurai, Theorems 3.3–3.4 and Lemma 3.5](https://arxiv.org/pdf/math/9909175#page=26) to the birational Chern-zero contraction \(hg:X\to B\). The target \(B\) is a finite quasi-étale quotient of an abelian threefold and is \(\mathbb Q\)-factorial. In the nontrivial cases its singularities are isolated: the Klein quotient has isolated fixed points; the remaining targets are finite étale quotients of the scalar order-three abelian quotient, by Lemma 3.5(iii).

The birational map \(h\) is crepant. Indeed, the common canonical form has zero divisor on \(X\), so it has zero divisor on both intermediate canonical spaces. An exceptional divisor of a crepant map cannot have its center in the smooth locus of \(B\). Since \(\operatorname{Sing}B\) is finite, every exceptional divisor of \(h\), if present, would map to a point. It would then be fully \(D\)-null, contrary to (EC2). Hence \(h\) is small.

A projective small birational morphism onto a \(\mathbb Q\)-factorial variety is an isomorphism. To see this, choose an \(h\)-ample Cartier divisor \(L\). Its pushforward is \(\mathbb Q\)-Cartier, and \(L-h^*h_*L\) is an exceptional \(\mathbb Q\)-divisor. Smallness makes that difference zero. Therefore \(L\) has zero degree on every contracted curve, contradicting relative ampleness unless there is no such curve. Properness then makes \(h\) finite and hence an isomorphism by normality. Thus \(Y=B\) and \(\widetilde q(Y)=3\).

The isolated-singularity input is used here. Absence of fully null primes by itself does not rule out an exceptional divisor mapping to a curve.

## From a rational span to one contraction

Assume the hypotheses of (EC3). Select finitely many nonzero rational nef classes \(D_1,\ldots,D_k\) spanning \(W\), and put

\[
D=D_1+\cdots+D_k.
\tag{EC11}
\]

All summands have zero Chern degree. Under the accepted semiampleness input they are semiample. For precision, apply that input on \(X\) to the pullback line bundle. Since \(X\) is strict, a numerical replacement differs by torsion; a further multiple of the original pullback is semiample. Projection formula and \(g_*\mathcal O_X=\mathcal O_Y\) then descend basepoint freeness to \(Y\). The same holds for \(D\).

For every curve \(C\), nefness gives

\[
DC=0\quad\Longleftrightarrow\quad D_iC=0\text{ for every }i.
\tag{EC12}
\]

The implication also holds after restriction to a resolution of any prime divisor. Thus a fully \(D\)-null prime would be fully \(\beta\)-null, since \(\beta\in W\), which is excluded.

Finally \(\nu(D)\ge2\). If \(D^2=0\), pair on \(X\) with a fixed ample divisor. All mixed products \(g^*D_i\,g^*D_j\,H\) are nonnegative and sum to zero. The Lorentz signature of the Hodge-index form then forces all the nonzero \(g^*D_i\) to be proportional: nef isotropic vectors with zero mutual pairing lie on the same ray. Thus \(\dim W=1\) and \(\beta\) has rational ray and numerical dimension one, contradicting either hypothesis in (EC3). The theorem now applies to \(D\).

## Local defect becomes a global exclusion

On a quotient germ \(\mathbb C^3/G\), every reflexive tensor sheaf associated to a finite-dimensional representation has a local covariant presentation

\[
\bigl(\mathcal O_{\mathbb C^3}\otimes V\bigr)^G.
\tag{EC13}
\]

It is maximal Cohen–Macaulay over the invariant ring. Indeed, a system of parameters of that ring is regular on the finite regular cover; the averaging projector makes (EC13) a direct summand of the resulting maximal Cohen–Macaulay module. Therefore, on the Gorenstein quotient target,

\[
\mathcal Ext_Y^1
\bigl(\operatorname{Sym}^{[m]}\Omega_Y^{[1]},\mathcal O_Y\bigr)=0
\qquad(m\ge0).
\tag{EC14}
\]

This also holds at points on singular curves.

Combine (EC3)–(EC14) with [reflexive-duality selection](general-reflexive-duality-selection.md). In its numerical-dimension-two ample-section setup, the ample restriction is equivalent to absence of fully null primes. Either of its positive-defect hypotheses supplies the rational span, hence forces every defect to vanish. Consequently those hypotheses are impossible on such a reduced target:

* A fixed positive defect with \(W^3=0\) is excluded.
* Linear normalized defect growth along an arithmetic progression is excluded, without a vanishing-cubic assumption.
* In particular, the covered singular hypersurface quasi-étale germs, the specified del Pezzo-cone germs and the [four-independent-fiber-class criterion](general-cotangent-fiber-defect.md) cannot occur there.

These strengthen the earlier conditional selector conclusions. They do not say that every nonquotient canonical germ has the required growth. Singularities removed by the full-null contraction can still have positive defects.

For an attained irrational square-zero ray, use the separate [fixed-index span theorem](general-square-zero-null-contraction.md#the-fixed-index-argument). With \(W^3=0\), a positive local defect likewise becomes impossible on the fully reduced target. A nonzero tensor Euler index still supplies a rational span and hence a product cover, but need not contradict quotient singularities.

If the reduced target is smooth, a finite quasi-étale cover is étale. Its positive-irregularity product cover has an elliptic or abelian factor and Euler number zero; therefore the target also has Euler number zero. The smooth square-zero, cubic-zero, nonzero-Euler, no-full-null-prime package of the earlier surface theorem is consequently excluded altogether.

## Remaining boundary

The [positive-augmented-irregularity selector](general-holonomy-inertia-selection.md) already treats every Chern-zero nef class on a target with \(\widetilde q>0\), preserving all its actual null curves. The unresolved canonical selection branch may therefore be placed in \(\widetilde q=0\), with full restricted holonomy \(\mathrm{SU}_3\), no positive symmetric differential, and failure of the spanning condition (EC3).

For numerical dimension two this branch cannot contain any germ covered by the local growth criteria above. It is not yet known whether every remaining nonquotient germ has positive or growing symmetric defect, or whether all-zero indices force a global tensor or another selector. For irrational numerical dimension one, the nonzero-cubic case and the zero-index cubic-zero case remain. None of the cover arguments establishes attainment of the original movable ray, a bound on primitive ample volume, or finiteness of ordinary smooth models in a fixed birational class.
