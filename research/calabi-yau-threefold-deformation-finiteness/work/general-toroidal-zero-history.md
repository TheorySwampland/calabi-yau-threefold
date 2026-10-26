# The exact negative part excludes a contained zero history

Date: 2026-10-27. Status: a global obstruction to making the positive part nef using only flops contained in its fixed support, and an equality-to-nef consequence for the complete SNC ordinary-flop theorem. The transport argument works for real pseudoeffective classes and arbitrary projective flops between smooth models. The deductions await independent mathematical review. Existence of the required SNC history and the sign of the initial weighted defect remain separate hypotheses; unrestricted deformation finiteness is unresolved.

Continuation: [invariant selection](general-initial-log-defect-selection.md) replaces the rank-three functional by \(\Psi_{\alpha,E}=c_2+\alpha E^2-Z_E\), with \(1/2\le\alpha<2/3\). The general reflexive compensation theorem makes every step nonnegative and every step leaving the fixed support strictly positive. The obstruction proved here therefore gives equality-to-nef for arbitrary smooth flop histories whenever \(N_0\Psi_{\alpha,E_0}\ge0\), without an SNC condition along the history. The initial sign is automatic for the full \(A_1/V_4\) conic-resolution sector. The noncontaining rank-three zero case discussed below is a boundary of that particular functional, and is removed by this continuation.

## Result

Let \(X\) be smooth projective, and let

\[
L=P+N,\qquad N=N_\sigma(L)\ge0,\qquad
E=\operatorname{Supp}N,\qquad L|_E\equiv0.
\tag{ZH1}
\]

Here \(L\) may be real. Numerical triviality on \(E\) means zero degree on every integral curve in every component of \(E\); components need not be smooth or normal. Consider a finite sequence of projective flops between smooth models, and denote strict transforms by a subscript \(j\).

**Contained-history obstruction.** If every curve contracted by every step is contained in \(E_j\), and \(P_r\) is nef on the last model, then

\[
\boxed{N=0,\qquad L=P\text{ is nef}.}
\tag{ZH2}
\]

In particular, for \(N\ne0\), every finite flop history making the exact positive part nef has a step contracting a curve outside the current fixed support. This statement needs neither a Chern inequality nor a normal-crossings hypothesis. It also needs no log-crepancy condition such as \(E_jC=0\).

More generally, the same conclusion holds whenever every step is \(L_j\)-numerically trivial, even if some centers are outside \(E_j\). Containment is a sufficient condition that forces this numerical triviality inductively.

Apply this to the [ordinary SNC compensation theorem](general-snc-contact-compensation.md). In its rational shared setup, assume

\[
L=P_0+N_0,\quad N_0=N_\sigma(L),\quad
L|_{\operatorname{Supp}N_0}\equiv0,\quad
N_0\Theta_{E_0}\ge0,
\tag{ZH3}
\]

and assume that a finite \(P_0\)-directed ordinary-flop history reaches a nef positive part while its reduced fixed support remains SNC on every model, including the endpoint. Then

\[
\boxed{
c_2(X)L\ge0,\qquad
c_2(X)L=0\Longrightarrow N_0=0\text{ and }P_0=L\text{ is nef}.
}
\tag{ZH4}
\]

Every directed step is absent in the equality case. In particular, under these hypotheses a nonzero actual negative part forces \(c_2(X)L>0\). The local zero-cost toroidal flop remains a valid local configuration; it cannot constitute a complete zero-cost history for the exact decomposition (ZH3).

## Numerical pullback across a trivial flop

Let \(f:X\to V\) and \(f^+:X^+\to V\) define a projective flop between smooth varieties. Let \(L^+\) be the strict transform of a real Cartier divisor \(L\). Assume only that

\[
LC=0\quad\text{for every curve contracted by }f.
\tag{ZH5}
\]

On a common projective resolution \(p:W\to X\), \(q:W\to X^+\) over \(V\), put

\[
F=p^*L-q^*L^+.
\]

The birational map is small, so \(F\) is \(q\)-exceptional. If a curve \(\Gamma\subset W\) is contracted by \(q\), its image under \(p\) is a point or a curve contracted by \(f\). Thus \(p^*L\cdot\Gamma=0\). Also \(q^*L^+\cdot\Gamma=0\), so

\[
F\equiv_q0.
\]

Negativity applied to \(F\) and \(-F\) gives \(F=0\). This is the standard exceptional-divisor form of negativity; see [BCHM, Lemma 3.6.2](https://www.ams.org/jams/2010-23-02/S0894-0347-09-00649-3/viewer/). Consequently

\[
\boxed{p^*L=q^*L^+.}
\tag{ZH6}
\]

In particular, (ZH6) is valid without assuming that \(L\) is nef, effective, or semiample. No descent of a line bundle to the potentially non-\(\mathbb Q\)-factorial space \(V\) is needed. For numerical divisor classes, (ZH6) can simply be read as numerical equality after choosing compatible representatives.

It follows at once that nefness is preserved across a step satisfying (ZH5). For example, if \(L^+\) is nef, its pullback in (ZH6) is nef; projecting degrees of curves from \(W\) shows that \(L\) is nef.

## Transport of triviality on the support

Let \(E_i\) be a prime in \(E\), and let \(\widetilde E_i\) and \(E_i^+\) be its strict transforms on \(W\) and \(X^+\). Every curve in \(\widetilde E_i\) maps under \(p\) to a point or a curve in \(E_i\). Hence

\[
(p^*L)|_{\widetilde E_i}\equiv0.
\]

By (ZH6), the same is true of \(q^*L^+\). Every integral curve in \(E_i^+\) is dominated generically finitely by an integral curve in \(\widetilde E_i\). The projection formula therefore gives

\[
\boxed{L^+|_{E_i^+}\equiv0.}
\tag{ZH7}
\]

This argument uses properness and curve degrees, so it also applies to nonnormal support components and to inverse exceptional curves. In particular, it does not merely transport the curves lying in the common isomorphism open set.

If every contracted curve is in \(E\), condition (ZH5) follows from \(L|_E\equiv0\). Induction gives (ZH6) and (ZH7) at every step of a contained history. Thus

\[
L_j|_{E_j}\equiv0\quad\text{for all }j.
\tag{ZH8}
\]

## The exact negative part under a small modification

For completeness, small modifications preserve the coefficients of the divisorial \(\sigma\)-decomposition even on the pseudoeffective boundary:

\[
\boxed{N_\sigma(L^+)=\bigl(N_\sigma(L)\bigr)^+.}
\tag{ZH9}
\]

Here is an argument that includes real classes. For a big real divisor \(D\), write

\[
o_\Gamma(D)=\inf\{\operatorname{mult}_\Gamma D':D'\ge0,
\ D'\sim_{\mathbb R}D\}.
\]

Effective real divisors and their real linear equivalences correspond under an isomorphism in codimension one, because the prime divisors and the function field are unchanged. Consequently

\[
o_\Gamma(D)=o_{\Gamma^+}(D^+).
\tag{ZH10}
\]

The usual definition of \(\sigma_\Gamma(L)\) takes the limit of \(o_\Gamma(L+\epsilon A)\) for ample \(A\). The same limit is obtained with any big perturbation \(B\). Indeed, fix ample \(H\). Choose \(u,v>0\) such that \(uH-B\) is ample and \(vB-H\) is big. Subadditivity of asymptotic order gives

\[
o_\Gamma(L+\epsilon uH)
\le o_\Gamma(L+\epsilon B),
\tag{ZH11}
\]

\[
o_\Gamma(L+\epsilon B)
\le o_\Gamma\!\left(L+\frac\epsilon vH\right)
+\frac\epsilon v\,o_\Gamma(vB-H).
\tag{ZH12}
\]

The last asymptotic order is finite because its argument is big. Taking limits in (ZH11)–(ZH12) proves independence of the big perturbation. These are the standard asymptotic orders used in [Lehmann, §3 and Proposition 3.3](https://msp.org/ant/2013/7-5/ant-v7-n5-p02-p.pdf); the displayed comparison supplies the particular boundary step needed here.

The strict transform \(A^+\) of an ample divisor is big: sections, or equivalently the interiors of the pseudoeffective cones, are preserved by the small modification. Use (ZH10) for \(L+\epsilon A\), and use the permitted big perturbation \(A^+\) on the other side. This proves (ZH9). In particular, throughout the history,

\[
N_j=N_\sigma(L_j).
\tag{ZH13}
\]

No rationality of \(L\) or of the coefficients of \(N\) was used. This is an absolute projective statement; no relative boundary asymptotic-order assertion is required.

## Proof of the contained-history obstruction

At the endpoint, \(P_r\) is nef, \(N_r\) is effective, and (ZH8) gives \(L_r|_{E_r}\equiv0\). For an integral curve \(\Gamma\subset X_r\), there are two cases. If \(\Gamma\subset E_r\), then \(L_r\Gamma=0\). Otherwise effectiveness gives \(N_r\Gamma\ge0\), and therefore

\[
L_r\Gamma=P_r\Gamma+N_r\Gamma\ge0.
\]

Thus \(L_r\) is nef. A nef class has zero divisorial negative part, so (ZH13) yields

\[
0=N_\sigma(L_r)=N_r.
\tag{ZH14}
\]

Small modifications do not delete prime divisors. Hence \(N_r=0\) implies \(N=0\). Nefness of \(L_r\) transfers back by (ZH6), proving (ZH2). Alternatively, if every step is strictly \(P_j\)-directed, then \(N=0\) makes \(L=P\), while every step was \(L_j\)-trivial; no directed step can remain. \(\square\)

The use of the actual \(\sigma\)-negative part is decisive. The corresponding conclusion is not obtained merely by assigning positive weights to four boundary branches in a local toroidal flop.

## Proof of the Chern-zero conclusion

The complete SNC compensation identity is

\[
c_2(X)L
=N_0\Theta_{E_0}
+\Theta_{E_{Z'}}g^*\beta
+\sum_j\delta_j\kappa_j,
\qquad \delta_j>0,
\tag{ZH15}
\]

and every term on the right is nonnegative under (ZH3) and the stated history hypothesis. Thus equality forces \(\kappa_j=0\) at every directed step.

The [local SNC classification](general-snc-contact-compensation.md#consequence-for-a-complete-snc-history) leaves only a center contained in two boundary branches and meeting the remaining boundary at two triple points. A noncontaining zero step would create multiplicity at least three along the inverse center and violate the SNC condition on the next model. A center in exactly one branch has strictly positive cost.

Consequently every directed center is contained in the current fixed support. The contained-history obstruction gives \(N_0=0\) and \(L=P_0\) nef. Moreover \(E_j=\varnothing\) when \(N_0=0\), and an ordinary directed flop then has \(\kappa_j=2\). Hence the directed history is empty. This proves (ZH4). \(\square\)

The additional \(P_r\)-trivial flops used to construct \(g:Z'\to T\) are irrelevant to the contained-history obstruction: it is applied immediately when \(P_r\) first becomes nef. Those appended flops need not be ordinary, contained, or SNC-preserving.

## Extension beyond simple normal crossings

The argument separates a global mechanism from the local cost theorem. For any complete flop-history compensation identity of the form (ZH15), equality-to-nef follows if:

* The initial weighted term and the endpoint term are nonnegative.
* Every directed local cost is nonnegative.
* Every zero-cost step contracts only curves contained in the current transformed fixed support.

The support may be singular, nonnormal, or have self-intersections. The zero steps may have reducible fibers or be nonordinary. They need not be log crepant for the reduced boundary, and \(E_jC=0\) is unnecessary: what matters is \(L_jC=0\), retained by (ZH7).

Accordingly, the third item can be weakened to the assertion that every zero-cost step is \(L_j\)-numerically trivial. For \(N_0\ne0\), any complete equality history must include a first step that is not \(L_j\)-trivial. Before that step the supportwise nullity is retained, so at least one contracted curve of that step lies outside \(E_j\).

For the original rank-three invariant \(\Theta_E\), the third item is not automatic: the known noncontaining zero candidates at multiplicity divisible by three remain. The [general reflexive theorem](general-reflexive-flop-compensation.md) now proves all three local requirements for the different functional \(\Psi_E=-\operatorname{ch}_2(\mathcal F_E)=c_2(X)+E^2/2-Z_E\), across arbitrary directed smooth flops. Its zero cost forces every contracted curve into the current support. The [invariant-selection theorem](general-initial-log-defect-selection.md) supplies the compatible endpoint and initial terms. Thus the global mechanism above applies without an SNC or ordinary-history hypothesis whenever the initial \(\Psi_E\)-defect is nonnegative; its sign is automatic for the stated conic-resolution class.

## Endpoint information in an arbitrary equality history

There is one further consequence that does not require the zero steps to be contained. Whenever an equality history has the nonnegative decomposition (ZH15), its common endpoint term vanishes. The [shared endpoint formula](general-log-discriminant-compensation.md#positivity-at-the-common-endpoint) is

\[
\Theta_{E_{Z'}}g^*\beta
=\widehat c_2(T)\beta
+\sum_C\left(\frac23-\frac1{|G_C|}\right)\beta C.
\tag{ZH16}
\]

Since \(\beta\) is nef and \(|G_C|\ge2\), all coefficients of the singular-curve terms are strictly positive. Therefore

\[
\widehat c_2(T)\beta=0,\qquad \beta C=0\ \text{for every singular curve }C.
\tag{ZH17}
\]

The intrinsic Chern comparison then gives

\[
c_2(Z')g^*\beta=0.
\tag{ZH18}
\]

Every exceptional prime of \(g\) maps to a point or one of those singular curves, so \(g^*\beta\) is numerically trivial on the entire exceptional support. Transport through the appended \(P_r\)-trivial flops yields

\[
\boxed{c_2(X_r)P_r=0,\qquad P_r|_{E_r}\equiv0.}
\tag{ZH19}
\]

This is an additional constraint on a putative zero-cost history that leaves the normal-crossings category. It does not transport the original conditions on \(L\) back to \(P_0\), and it does not eliminate a noncontaining zero step.

For clarity, endpoint equality and nonnegative local costs alone do not yet prove nefness on the original model. At an ordinary noncontaining zero step, write \(P_jC=-\delta\) and \(n=N_jC\ge0\). Then

\[
L_jC=n-\delta,\qquad
L_{j+1}C^+=\delta-n.
\tag{ZH20}
\]

The known local zero condition constrains the reduced intersection \(E_jC\), which is a positive multiple of three in the SNC-source case; it does not impose \(n=\delta\) on the actual weighted negative part. If \(n\ne\delta\), the inverse curve lies in \(E_{j+1}\) and has nonzero \(L_{j+1}\)-degree. Thus exactly the supportwise nullity used in (ZH8) is lost. A zero-cost history that passes through such a step has not been excluded. No compact Calabi–Yau realization satisfying all the exact-negative-part and equality hypotheses is asserted as a counterexample.

## Consequence for a constrained canonical class

Let \(f:X\to Y\) be a smooth crepant resolution of a projective canonical Calabi–Yau target, and let \(D\) be a rational effective movable class on \(Y\). Suppose that its pullback \(L=f^*D\), its actual negative part, and a history satisfy the hypotheses of (ZH4). If the intrinsic functional satisfies

\[
c_Y(D)=c_2(X)f^*D=0,
\]

then \(f^*D\) is nef, hence \(D\) is nef. Thus this subcase now has rational equality-to-nef on the original target, with every pre-existing constraint \(D\Gamma_\lambda=0\) retained unchanged.

The result does not produce a rational class from an irrational null ray. Nor does it justify approximation by rational effective classes inside a prescribed annihilator. It closes the zero-history exception under the stated history and weighted-defect hypotheses, while leaving those global selection issues explicit.
