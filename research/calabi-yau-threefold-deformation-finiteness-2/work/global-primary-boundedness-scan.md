# Recent boundedness input and elliptic suspension

Date: 2026-10-28. Status: targeted primary-source search and direct deductions; awaiting independent review.

## Result

The recent primary results located in this search do not supply an unrestricted bounded birational presentation of the threefolds in the problem. A concrete candidate interface can be closed: raising dimension by an elliptic suspension preserves the missing minimum-volume invariant, while every elliptic lift over any birational model of the original threefold lies in the product-type sector. More strongly, it cannot satisfy the intermediate-form vanishing in the recent elliptic Calabi–Yau fourfold boundedness theorem.

For every smooth projective threefold \(X\) in the target class and every fixed elliptic curve \(E\), write

\[
\eta_4(X\times E)=\min\{A^4:A\text{ an integral nef-big line bundle on }X\times E\}.
\]

Then

\[
\boxed{\eta_4(X\times E)=4\eta(X).}
\tag{1}
\]

The threefold-fibered projection \(X\times E\to E\) has zero discriminant and zero Hodge/moduli b-divisor for every \(X\). Thus its moduli b-divisor has Cartier index one independently of the quantity in (1). This is an actual compact universal construction, not a formal scaling example or an infinite-family counterexample to the original proposition.

## Primary source boundary

The following papers were absent from [the source record](../source.md) at the time of this search. Their ordinary primary-source status is retained; none acquires the special authority of the three supplied manuscripts.

* Filipazzi–Xu, [*On the boundedness of elliptic Calabi–Yau 4-folds*, arXiv:2607.27048v1](https://arxiv.org/html/2607.27048v1), 2026-07-29. Theorem 4.4 gives a b-Cartier index for the moduli part of an lc-trivial fibration of relative dimension three, depending only on the horizontal boundary multiplicities. In particular it is uniform for zero boundary. Theorem 1.1 bounds elliptic Calabi–Yau fourfolds outside product type; Theorem 4.1 retains an orbibundle exclusion. Definition 2.4 imposes vanishing of intermediate reflexive forms on every quasi-étale cover. Lemma 2.12 converts a klt elliptic K-trivial fourfold with \(\kappa(-K_{B'})=0\) on a small Q-factorialization of its base into a crepant-birational orbibundle.
* Serebrennikov, [*Towards the Global Torelli Theorem*, arXiv:2608.27441v1](https://arxiv.org/html/2608.27441v1), 2026-08-27, Theorems A and B. Theorem A concerns connected fibers of the period map of a given smooth projective family. Theorem B fixes the dimension and polarization degree \(N\), and gives finiteness of polarized points in that moduli space belonging to one fixed birational class. Neither statement produces the family, the degree bound, or finitely many birational classes.
* Constantin–Lukas–Sheridan, [*Global Sections and Birational Geometry of Calabi–Yau Type Varieties*, arXiv:2609.36034v1](https://arxiv.org/html/2609.36034v1), 2026-09-28, Theorems 1.2–1.4. These give chamberwise section formulae and subtraction algorithms for supplied divisors and birational data on a fixed variety. In the Calabi–Yau-type case, the assertions concern big divisors; they do not produce a nonbig nef direction, bound the number of chambers uniformly, or bound the smallest integral big volume.
* Anderson–Gray–Nally–Taylor, [*An elliptic approach to Reid's fantasy*, arXiv:2606.08427v1](https://arxiv.org/html/2606.08427v1), arXiv record 2026-06-07, displayed manuscript date 2026-08-24, §§I–III. The one-divisor transition to a fibered geometry is established for nonfibered toric hypersurface and projective-product CICY datasets. The quantifier does not range over arbitrary smooth projective Calabi–Yau threefolds, and an extremal transition is not the problem's smooth projective deformation relation.
* Jiang–Jiao–Zhu, [*Boundedness of Polarized Log Calabi–Yau Fibrations with Bounded Bases*, arXiv:2504.05243v2](https://arxiv.org/html/2504.05243v2), 2026-07-13, Theorem 1.1. Its inputs include dimension and singularity control, an actual K-trivial fibration, an integral relatively ample divisor of bounded general-fiber volume, a bounded-degree very ample base divisor, and the stated pseudoeffectivity condition. Vanishing general-fiber irregularity improves codimension-one boundedness to boundedness, while retaining those inputs. The later Zhu theorem already recorded in [general existence input](general-existence-input.md) does not remove this production problem.

This was a targeted search through 2026-10-28, not a certification that every relevant theorem has been located. Seminar summaries were used only to locate manuscripts; no mathematical result is imported from a seminar abstract.

## Exact volume of the product

**Proposition.** Let \(X\) be a smooth projective threefold with \(h^1(X,\mathcal O_X)=0\), and let \(E\) be an elliptic curve. Then (1) holds.

**Proof.** Since \(H^1(X,\mathbf Z)=0\) and the integral cohomology of \(E\) is torsion-free, the integral Künneth decomposition gives

\[
H^2(X\times E,\mathbf Z)/\mathrm{tors}
=H^2(X,\mathbf Z)/\mathrm{tors}\oplus H^2(E,\mathbf Z).
\tag{2}
\]

For an actual line bundle \(A\), its restrictions to \(X\times\{e\}\) and \(\{x\}\times E\) give line bundles \(L\) and \(M\) realizing its two components. Therefore

\[
A\equiv p_X^*L+p_E^*M,
\qquad m=\deg M\in\mathbf Z.
\tag{3}
\]

Restricting to the two factors shows that nefness of \(A\) implies nefness of \(L\) and \(m\ge0\). Conversely, these two conditions make the right side of (3) nef. Its fourth self-intersection is

\[
A^4=4mL^3.
\tag{4}
\]

For a nef divisor, bigness is equivalent to positivity of its top self-intersection. Thus if \(A\) is nef-big, then \(m\ge1\), \(L\) is nef-big, and \(A^4\ge4\eta(X)\). Conversely, choose a line bundle attaining \(\eta(X)\) and any degree-one line bundle on \(E\). Their exterior tensor product is nef-big and attains equality. ∎

The same argument in dimension \(n\) gives \(\eta_{n+1}(X\times E)=(n+1)\eta_n(X)\) whenever \(h^1(X,\mathcal O_X)=0\). It concerns minimum integral volumes, so replacing the selected ample class by a multiple does not cause the equality.

**Corollary.** For any collection \(\mathcal C\) in the target class and one fixed elliptic curve \(E\), the collection \(\{X\times E:X\in\mathcal C\}\) is bounded if and only if \(\mathcal C\) is bounded. Equivalently, by the retained [minimum-volume/deformation theorem](../source.md#retained-research-input), boundedness of these products is equivalent to a uniform \(\eta\) bound and to the exact smooth projective deformation finiteness for \(\mathcal C\).

**Proof.** A bounded projective family for \(\mathcal C\) gives one for the products by taking its product with \(E\). Conversely, on a bounded family of smooth fourfolds, relative ample line bundles and a finite flat stratification supply a uniform upper bound for their fourth powers, hence for \(\eta_4\). Equation (1) gives a uniform \(\eta(X)\) bound. The retained threefold theorem, which uses the boundedness result of Martinelli–Schreieder–Tasin, then bounds \(\mathcal C\) and supplies the stated exact deformation equivalence. No dimension-four upgrade of that retained theorem is required. ∎

## Every elliptic lift over the birational class

**Proposition.** Let \(X\) be a smooth projective threefold with \(K_X\simeq\mathcal O_X\). Let \(V\) be a normal projective klt fourfold with \(K_V\sim_{\mathbf Q}0\), and let

\[
f:V\longrightarrow B
\]

be a connected-fiber morphism whose general fiber is a smooth genus-one curve. Suppose the normal projective base \(B\) is birational to \(X\). Then:

1. The canonical-bundle-formula discriminant on \(B\) vanishes, the moduli b-divisor is numerically trivial on a nef determination model, and \(B\) is canonical with \(K_B\simeq\mathcal O_B\).
2. The elliptic fibration is crepant birational to a K-trivial orbibundle \((\widehat B\times E_0)/G\to\widehat B/G\).
3. \(H^0(V,\Omega_V^{[3]})\ne0\). In particular, neither \(V\) nor any normal birational model admitting the induced dominant rational map to \(X\) can be a Calabi–Yau fourfold in Filipazzi–Xu Definition 2.4.

**Proof.** The zero-boundary fibration is lc-trivial. Its canonical bundle formula has the form

\[
K_B+B_f+M_B\sim_{\mathbf Q}0,
\qquad B_f\ge0,
\tag{5}
\]

and its moduli b-divisor is represented by an absolute nef rational divisor on a projective determination model. Effectivity of \(B_f\) also follows directly at the generic point of a base divisor: the pullback has an effective positive-integral-multiplicity component, so its log canonical threshold is at most one.

Apply the retained [anti-nef adjoint rigidity proposition](general-existence-input.md#anti-nef-adjoint-rigidity) to (5) and the birational map \(B\dashrightarrow X\). It gives the first conclusion. A small Q-factorialization \(B'\to B\) is crepant, hence \(K_{B'}\sim0\) and \(\kappa(-K_{B'})=0\). The second conclusion is now precisely the application of Filipazzi–Xu Lemma 2.12 cited above. This application permits singular bases and arbitrary birational elliptic models; it does not assume that the original total space is already a product.

For the last conclusion, compose \(f\) with \(B\dashrightarrow X\) to obtain a dominant rational map \(g:V\dashrightarrow X\). Since \(X\) is proper and \(V\) is normal, \(g\) is defined at every codimension-one point. On the smooth locus where it is defined, pull back a nowhere-zero top form \(\Omega_X\). Generic smoothness in characteristic zero makes \(g^*\Omega_X\) nonzero. The omitted subset has codimension at least two, so the resulting form extends to a nonzero section of the reflexive sheaf \(\Omega_V^{[3]}\). The same argument applies to any normal birational model. Already the identity quasi-étale cover therefore violates Definition 2.4. ∎

The target input uses \(K_X\simeq\mathcal O_X\) and \(h^1=h^2=0\). Filipazzi–Xu additionally require the intermediate-form vanishing on all quasi-étale covers in their definition of a Calabi–Yau variety, and reserve “strict” for simply connected smooth members. These conventions are not silently identified.

## Why the uniform Hodge index is insufficient here

For the product projection

\[
\pi:X\times E\longrightarrow E,
\]

the generic fiber is the original arbitrary threefold \(X\). The total space is smooth, the boundary is zero, and

\[
K_{X\times E}=\pi^*K_E=0,
\qquad B_E=0,
\qquad\mathbf M=0.
\tag{6}
\]

Indeed the relative canonical line bundle is trivial, its pushforward is \(H^0(X,K_X)\otimes\mathcal O_E\), and every fiber is reduced and smooth. Thus all the new b-Cartier-index information is already satisfied at index one, with one fixed base and no boundary coefficients. Equation (1) simultaneously retains the original unknown \(\eta(X)\) exactly.

Consequently an argument from the Hodge-index theorem must use some additional nonconstant geometry that is absent from (6). The theorem does not provide such a varying family for every \(X\), a positive moduli part, a bound on a supplied polarization's degree, or an upper bound for the minimum volume. Nor can the opposite projection \(X\times E\to X\), or a birational elliptic replacement over the same birational class, enter the available elliptic fourfold boundedness theorem: the preceding proposition proves the obstruction.

No claim is made that \(\eta(X)\) is actually unbounded. The proved conclusion is the exact failure of this proposed universal theorem interface, together with the numerical identity that any successful enlargement of the fourfold theorem would have to overcome.
