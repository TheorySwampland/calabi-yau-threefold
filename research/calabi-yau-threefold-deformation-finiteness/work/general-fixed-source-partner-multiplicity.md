# Fixed-source partner multiplicity and the rational counterexample

Date: 2026-10-27. Status: the primary constructions checked here do not supply infinitely many ordinary Fourier–Mukai partners of one strict Calabi–Yau threefold. The genuine rational counterexample and infinite marked Calabi–Yau models are distinguished explicitly. A new calculation excludes the natural cyclic-cover conversion of the rational counterexample: every resulting smooth projective model has no holomorphic three-form. This exclusion awaits independent mathematical review. No universal partner bound or infinite strict Calabi–Yau collection is obtained.

## What an infinite collection would settle

Fix a smooth projective strict Calabi–Yau threefold \(X/\mathbf C\), and count partners up to ordinary isomorphism:

\[
\operatorname{FM}(X)
=\{Y:D^b(Y)\simeq D^b(X)\}/\simeq.
\tag{1}
\]

The unit's [fixed-source finite-fiber proposition](general-counterexample-construction.md#result) proves that each exact smooth projective deformation class contains only finitely many members of (1). Its inputs are the boundedness of one strict deformation class, integral polarized \(H^3/\mathrm{tors}\) invariance, and fixed-period finiteness. Consequently an infinite sequence of pairwise nonisomorphic members of (1) necessarily contains a subsequence in pairwise distinct exact deformation classes. This would disprove the original proposition; no growth of Hodge numbers is required.

The same established proposition gives only finitely many fibered partners of fixed \(X\). Thus an actual infinite collection must eventually leave that bounded sector. Infinite markings, equivalence kernels, or categorical chambers do not meet the requirement in (1).

This note does not revisit fixed-source valuative extension. The [equipped descent theorem](general-point-system-boundary-defect.md) already resolves that issue for actual geometric partners. The question here is whether there are infinitely many different geometric indices.

## The two different infinite constructions

[Lesieutre, *Derived-equivalent rational threefolds*, Theorem and Lemmas 1–3](https://arxiv.org/pdf/1311.0056) gives a genuine infinite collection of ordinary isomorphism classes with one fixed derived category. For a very general ordered eight-tuple \(\mathbf p\) in \(\mathbf P^3\), its Cremona orbit contains configurations \(\mathbf p_n\) whose blow-ups

\[
V_n=\operatorname{Bl}_{\mathbf p_n}\mathbf P^3
\tag{2}
\]

are pairwise nonisomorphic. The relevant Cremona transformations factor into flops, giving equivalences between all the categories \(D^b(V_n)\). This is actual fixed-source geometric multiplicity, not repetition of one target under autoequivalences.

However, each \(V_n\) is rational, with

\[
K_{V_n}=-4H+2\sum_{i=1}^{8}E_i\ne0,
\qquad h^{3,0}(V_n)=0.
\tag{3}
\]

It is therefore outside the strict Calabi–Yau class. In fact all the varieties (2) are in one smooth projective deformation class: blow up the eight tautological disjoint sections of \(\mathbf P^3\) over the connected smooth configuration space of eight distinct points. This gives a smooth projective family containing every ordered configuration. Thus the implication from infinitely many partners to infinitely many deformation classes genuinely uses the strict Calabi–Yau finite-fiber theorem; it does not hold for arbitrary smooth projective threefolds.

In contrast, [Fryers, *The movable fan of the Horrocks–Mumford quintic*, Introduction](https://arxiv.org/pdf/math/0102055#page=1) describes infinitely many **marked** minimal models of a Calabi–Yau threefold, but proves that every one is isomorphic to one of exactly eight ordinary models. The eight models occur in three deformation families in that description. Changing the birational identification with the original model supplies the infinite marking set, not an infinite set in (1).

These two examples fail the required construction for different reasons. Lesieutre has genuine ordinary multiplicity in the wrong geometric class; the Horrocks–Mumford example has the right geometric class and only finitely many ordinary models. Neither proves an infinite strict Calabi–Yau collection.

## A cyclic-cover obstruction for the rational source

The canonical divisor in (3) suggests a possible repair: take a cover with branch data chosen to cancel the canonical class. For the very general eight-point source, the relevant section ring prevents this repair from producing even a smooth birational Calabi–Yau model.

Let

\[
C=Q_0\cap Q_1\subset\mathbf P^3
\]

be a smooth complete intersection of two quadrics. Choose eight distinct points \(p_1,\ldots,p_8\) on \(C\), put

\[
V=\operatorname{Bl}_{p_1,\ldots,p_8}\mathbf P^3,
\qquad
D=2H-\sum_{i=1}^{8}E_i,
\tag{4}
\]

and assume that the degree-zero line bundle

\[
\delta=\mathcal O_C(2)\Bigl(-\sum_{i=1}^{8}p_i\Bigr)
\in\operatorname{Pic}^0(C)
\tag{5}
\]

is non-torsion. This is a very general condition, compatible with the source in Lesieutre's theorem. For a fixed smooth \(C\), the sum map from eight ordered points to \(\operatorname{Pic}^8(C)\) is dominant, and torsion imposes a countable union of proper conditions. Very general eight-tuples in \(\mathbf P^3\) have a smooth quadric-pencil base curve of this kind.

**Proposition.** Under (4)–(5):

* The section ring of \(D\) is a polynomial ring in the two pencil sections:

    \[
    \bigoplus_{m\ge0}H^0(V,mD)
    =\mathbf C[q_0,q_1],
    \qquad \deg q_0=\deg q_1=1.
    \tag{6}
    \]

* Let \(a\ge1\), \(r\ge2\), and take a standard cyclic cover defined by a nonzero section

    \[
    s\in H^0(V,raD),
    \qquad z^r=s,
    \tag{7}
    \]

    where \(z\) is the fiber coordinate of \(\mathcal O_V(aD)\). Every irreducible component of its normalization has a smooth projective model \(Z\) with

    \[
    H^0(Z,K_Z)=0.
    \tag{8}
    \]

    Hence no such component is birational to a smooth projective Calabi–Yau threefold.

* Among standard cyclic covers of \(V\) whose dualizing line bundle is made trivial by the usual cover formula, the only degrees and defining line bundles are

    \[
    r=2,\quad L=\mathcal O_V(2D),
    \qquad\text{or}\qquad
    r=3,\quad L=\mathcal O_V(D).
    \tag{9}
    \]

    With reduced branch, both cases have a divisor of discrepancy \(-1\) over the generic point of \(C\), so they admit no crepant resolution.

**Proof of the section-ring assertion.** A smooth member \(Q\) of the quadric pencil has strict transform

\[
\widetilde Q\simeq\operatorname{Bl}_{p_1,\ldots,p_8}Q.
\]

Writing \(\widetilde C\) for the strict transform of \(C\), one has

\[
D|_{\widetilde Q}\simeq\mathcal O_{\widetilde Q}(\widetilde C),
\qquad
\mathcal O_{\widetilde C}(\widetilde C)\simeq\delta.
\tag{10}
\]

For every \(m\ge1\), the exact sequence

\[
0\longrightarrow\mathcal O_{\widetilde Q}((m-1)\widetilde C)
\longrightarrow\mathcal O_{\widetilde Q}(m\widetilde C)
\longrightarrow\delta^{m}\longrightarrow0
\]

and \(H^0(C,\delta^m)=0\) give

\[
h^0(\widetilde Q,m\widetilde C)=1.
\tag{11}
\]

Restricting \(mD\) to \(\widetilde Q\in|D|\) therefore gives

\[
h^0(V,mD)\le h^0(V,(m-1)D)+1\le m+1.
\tag{12}
\]

The \(m+1\) monomials \(q_0^{m-i}q_1^i\) are linearly independent, because \(q_0/q_1\) is a nonconstant rational function. Equality holds throughout (12), proving (6). In particular every divisor in \(|mD|\) is a sum of \(m\) pencil members, with multiplicities, and has multiplicity \(m\) along \(\widetilde C\).

**Proof of (8).** By (6), write \(s=F(q_0,q_1)\) for a homogeneous binary form of degree \(ra\). On the function field, put

\[
t=q_0/q_1,
\qquad
u=z/q_1^a.
\]

Then the covering equation is

\[
u^r=F(t,1).
\tag{13}
\]

Thus each normalized component is birational to the base change of the quadric-pencil map \(V\dashrightarrow\mathbf P^1\) by a finite map from a smooth projective curve \(B\) whose function field is a component of (13). The geometric generic fiber of the pencil is integral, so the components correspond to the field factors of (13).

After resolving this rational map, obtain a smooth projective model with a morphism \(Z\to B\). Its general fiber is a smooth rational surface, birational to the corresponding quadric blown up at eight points. A section of \(K_Z\) restricts to a section of the canonical bundle of each smooth general fiber, because the normal bundle of a fiber is trivial. Rational surfaces have no such section. The restriction vanishes on a dense family of fibers, so the original section is zero. This proves (8). Since \(h^{3,0}\) is invariant under smooth projective birational modification, no other smooth projective model can have trivial canonical bundle.

**Proof of (9) and the discrepancy assertion.** The Picard group of \(V\) is free, \(D\) is primitive, and

\[
K_V=-2D.
\tag{14}
\]

For a standard degree-\(r\) cyclic cover defined using a line bundle \(L\), adjunction in the total space of \(L\) gives

\[
\omega_W\simeq\pi^*(\omega_V\otimes L^{r-1}).
\tag{15}
\]

If this line bundle is trivial, taking the norm and using that \(\operatorname{Pic}(V)\) is torsion-free gives

\[
(r-1)L=2D.
\tag{16}
\]

Primitivity of \(D\) leaves exactly (9).

For reduced branch, (6) makes the double cover branch over four distinct pencil members and the triple cover over three. The base curves in (13) have genus one by Riemann–Hurwitz. Consequently their smooth models also have \(h^{1,0}\ge1\), providing a second failure of strictness.

At a generic point of \(\widetilde C\), take normal coordinates \(x,y\) given by the two pencil sections. The transverse covering singularities have equations

\[
z^2=\prod_{i=1}^{4}(\alpha_i x+\beta_i y),
\qquad\text{or}\qquad
z^3=\prod_{i=1}^{3}(\alpha_i x+\beta_i y),
\tag{17}
\]

with distinct linear factors. The weighted blow-ups of the normal coordinates with weights \((1,1,2)\) and \((1,1,1)\), respectively, have hypersurface discrepancies

\[
(1+1+2)-1-4=-1,
\qquad
(1+1+1)-1-3=-1.
\tag{18}
\]

Their exceptional curves are smooth genus-one curves, so these are actual divisorial valuations after taking the product with the curve direction. The covers are noncanonical along that locus and cannot have a crepant resolution. \(\square\)

The non-torsion hypothesis in (5) is essential to this proof. At torsion configurations, higher multiples can acquire sections not generated by the pencil, and (6) has not been asserted. Nor has an arbitrary Fourier–Mukai equivalence of the rational sources been assumed to lift through a chosen branched cover. The proposition excludes the natural cyclic construction under its exact hypotheses; it does not classify all possible Calabi–Yau constructions from rational varieties.

## Consequence for the present research

The checked primary infinite examples do not meet the fixed strict-source requirement. The rational example cannot be converted by the canonical-cancelling cyclic covers above: the nominally trivial dualizing sheaf belongs to a noncanonical singular model, whose smooth models have \(h^{3,0}=0\). The Calabi–Yau marked example already has a finite ordinary model list.

An actual infinite collection of pairwise nonisomorphic strict Calabi–Yau partners would still settle the original question negatively by the finite-fiber theorem. No such collection was found here, and no bound on the remaining discrete geometric components is proved. The obstruction in this note closes one concrete conversion of a genuine infinite partner construction; it does not turn the absence of that construction into a general finiteness theorem.
