# Transverse energy and the measured null direction

Date: 2026-10-14. Status: new quantitative sufficient criterion, proved below; the required transverse energy and defect estimates are not established for the residual Green current. Independent review remains pending. The final residual exclusion uses the residue-theorem input already isolated in the foliation-obstruction note.

The measurable direction of the laminar orbit square has a canonical smooth approximation. A uniform \(W^{1,p}\) bound with \(p>4-2\alpha\), together with two explicit ambient defects tending to zero, promotes that approximation to a coherent invariant line. Here \(\alpha\) is a Hölder exponent of the orbit-current potential. The trace estimate proved below ensures that the resulting coherent line retains the prescribed direction on the possibly singular current measure. At \(p=2\), a Kato condition on that measure gives an alternative sufficient criterion. A local Lipschitz example shows that ordinary \(W^{1,2}\) control does not ensure this identification, even with exact projection identities and vanishing CR defect.

## Input

Retain the accepted orbit-current construction and laminarity in [quotient-null-orbit-support.md](quotient-null-orbit-support.md) and [quotient-null-transversality.md](quotient-null-transversality.md). Fix a smooth Hermitian metric on \(E=T_X\), its associated form \(\omega\), and a smooth volume form \(dV\). Write
\[
R=P^2,\qquad \mu=R\wedge\omega\ne0,
\qquad \Pi(x)=\operatorname{pr}_{\ell_x}\in\operatorname{End}(E_x).
\tag{1}
\]
Thus \(\Pi\) is the orthogonal projection onto the measured null line, defined \(\mu\)-almost everywhere. The accepted conclusions used here are:

* \(P\) has locally \(\alpha\)-Hölder potentials for some \(0<\alpha\le1\), and \(R\) is laminar with direction \(\ell\).
* \(\mu\) charges no proper analytic subset of \(X\).
* For every \(g\in G\), \(g^*\mu\) and \(\mu\) are equivalent measures, and \(Dg_x\ell_x=\ell_{gx}\) on an invariant full-measure carrier.
* \(P\ge T_++T_-\), after the established normalization, so \(R\ge2T_+\wedge T_-\).

The scaling and Chern–Levine–Nirenberg argument in [the local mass estimate](quotient-null-foliation-obstruction.md#local-mass-estimate) gives a uniform bound
\[
\mu(B(x,r))\le Cr^s,\qquad s=2+2\alpha.
\tag{2}
\]
For a mixed product whose two local potentials have exponents \(a,b\), the same argument gives \(s=2+a+b\). All the arguments below use only this growth bound until the residual application.

Sobolev norms are ambient norms with respect to \(dV\) and fixed smooth connections. They are not leafwise norms or norms against \(\mu\). The operator \(\bar\partial_E\) is the Dolbeault operator on \(\operatorname{End}(E)\).

## Compact trace above the threshold

**Proposition.** Let \(\mu\) be a finite measure on a compact real six-manifold satisfying (2), where \(2<s\le4\). If
\[
p>6-s,
\tag{3}
\]
then restriction of smooth functions extends to a compact operator
\[
J:W^{1,p}(X)\longrightarrow L^p(\mu)
\longrightarrow L^2(\mu).
\tag{4}
\]
The same assertion holds for sections of a smooth finite-rank bundle. In particular the sufficient exponent for (1) is
\[
\boxed{p>4-2\alpha.}
\tag{5}
\]

**Proof.** Work first in a Euclidean coordinate chart. For a smooth function and standard convolution at scale \(\delta\), the fundamental theorem of calculus gives
\[
|u(x)-u_\delta(x)|\le C I_{1,\delta}(|\nabla u|)(x),
\quad
I_{1,\delta}f(x)=\int_{|x-y|<\delta}|x-y|^{-5}|f(y)|\,dy.
\tag{6}
\]
Choose \(6-s<t<\min\{p,6\}\). Hölder's inequality yields
\[
|I_{1,\delta}f(x)|^p
\le C\delta^{p-t}
\int_{|x-y|<\delta}|f(y)|^p|x-y|^{t-6}\,dy.
\tag{7}
\]
Indeed the other Hölder factor is integrable precisely because \(p>t\). A dyadic annulus sum using (2) gives
\[
\int_{|x-y|<\delta}|x-y|^{t-6}\,d\mu(x)
\le C\delta^{t-6+s},
\tag{8}
\]
because \(t-6+s>0\). Integrating (7), applying Tonelli, and then using (6) proves
\[
\|u-u_\delta\|_{L^p(\mu)}
\le C\delta^{\vartheta}\|\nabla u\|_{L^p(dV)},
\qquad \vartheta=1-\frac{6-s}{p}>0.
\tag{9}
\]
Charts and a partition of unity give smoothing operators \(S_\delta\) with the corresponding global estimate
\[
\|u-S_\delta u\|_{L^p(\mu)}
\le C\delta^{\vartheta}\|u\|_{W^{1,p}}.
\tag{10}
\]
For a fixed scale, smoothing is compact from \(W^{1,p}\) to continuous functions, and hence to \(L^p(\mu)\). Equation (10) first bounds restriction on smooth functions and then expresses its extension as an operator-norm limit of compact maps. This proves compactness. Since (3) implies \(p>2\), finiteness of \(\mu\) gives the last inclusion in (4). Applying the construction to finitely many local bundle components proves the bundle statement. \(\square\)

The trace inequality also implies \(\mu(K)\le C\operatorname{Cap}_{1,p}(K)\) for compact sets, by applying it to smooth functions at least one near \(K\). Thus the trace agrees with the usual quasicontinuous representative. For the application below, its simpler locality property suffices: on an open set where a Sobolev section equals a smooth section, their traces agree.

## Canonical smooth approximation

**Proposition.** Every measurable field \(\Pi\) of orthogonal rank-one projections over a finite measure \(\mu\) on \(X\) admits explicitly constructed smooth fields \(Q_\delta\), \(0<\delta\to0\), such that
\[
Q_\delta=Q_\delta^*\ge0,\qquad
\operatorname{tr}Q_\delta=1,\qquad
Q_\delta\longrightarrow\Pi\quad\mu\text{-almost everywhere and in }L^q(\mu)
\tag{11}
\]
for every finite \(q\). No trace or Sobolev assumption is needed for this construction.

**Proof.** Choose finitely many coordinate charts with smooth unitary frames and a smooth partition of unity \(\rho_j\) compactly supported in those charts. Fix a nonnegative radial nonincreasing smooth kernel \(\eta\), supported in the unit ball and positive on the ball of radius \(1/2\), with integral one. In chart \(j\), set
\[
A_{j,\delta}(x)=\int\delta^{-6}\eta\!\left(\frac{z_j(x)-z_j(y)}\delta\right)
\rho_j(y)\Pi_j(y)\,d\mu(y).
\tag{12}
\]
Convert this matrix back to an endomorphism at \(x\), multiply by \(\rho_j(x)\), and sum over \(j\). The resulting field \(B_\delta\) is globally smooth and positive semidefinite. Let \(m_\delta=\operatorname{tr}B_\delta\), and, with \(r_E=\operatorname{rank}E\), define
\[
Q_\delta=\frac{B_\delta+\delta I/r_E}{m_\delta+\delta}.
\tag{13}
\]
This is everywhere defined and has the stated positivity and trace identities.

At almost every point for \(\rho_j\mu\), differentiation of measures gives convergence of the \(\rho_j\mu\)-averages of \(\Pi_j\) over all sufficiently small balls to \(\Pi_j(x)\). Expressing the radial decreasing kernel as a positive superposition of ball indicators shows
\[
\frac{A_{j,\delta}(x)}{\operatorname{tr}A_{j,\delta}(x)}\longrightarrow\Pi_j(x)
\tag{14}
\]
whenever \(\rho_j(x)>0\), outside a \(\mu\)-null set. This argument does not require a doubling measure. There are finitely many charts, so every active summand has the same limiting projection at almost every point. Hence \(B_\delta/m_\delta\to\Pi\).

For completeness, the background in (13) is negligible without a lower growth hypothesis on \(\mu\). For any finite measure \(\nu\) on a bounded subset of \(\mathbb R^6\), a covering by \(O(r^{-6})\) balls centered in
\[
E_r=\{x:\nu(B(x,r))<r^{6+1/2}\}
\]
shows \(\nu(E_r)\le Cr^{1/2}\). Apply Borel–Cantelli at dyadic radii and use monotonicity between them. For \(\nu\)-almost every \(x\), eventually
\[
\nu(B(x,r))\ge c r^{6+1/2}.
\tag{15}
\]
Apply this to each coordinate pushforward of \(\rho_j\mu\). Positivity of \(\eta\) on the half-ball gives \(m_\delta(x)\ge c_x\delta^{1/2}\) in an active chart, eventually at almost every point. Thus \(\delta/m_\delta\to0\), proving the pointwise assertion in (11). Finally, \(0\le Q_\delta\le I\), so dominated convergence proves convergence in every finite \(L^q(\mu)\). \(\square\)

This supplies the measure alignment automatically. It supplies no bound for \(\nabla Q_\delta\), and it does not imply that the idempotency or CR defect tends to zero in ambient volume. Those are separate analytic conditions. In particular, on an open region disjoint from \(\operatorname{supp}\mu\), the choice (13) is eventually \(I/r_E\); when \(r_E>1\), its idempotency defect is nonzero there. The same alignment proof permits replacing \(I/r_E\) in (13) by any fixed smooth positive semidefinite Hermitian field of trace one, but constructing a suitable ambient extension and controlling its defects remains additional work.

## Promotion to a coherent line

**Theorem.** Let \(X\) be a compact complex manifold, \(E\) a holomorphic Hermitian bundle, and \(\mu\) a finite measure charging no proper analytic subset. Assume restriction is compact from \(W^{1,p}(E\otimes E^*)\) to \(L^2(\mu)\), for some \(p\ge2\). Suppose smooth Hermitian positive semidefinite fields \(Q_n\) satisfy
\[
\begin{gathered}
\operatorname{tr}Q_n=1,\qquad
\sup_n\|Q_n\|_{W^{1,p}}<\infty,\\
\|Q_n^2-Q_n\|_{L^2(dV)}\longrightarrow0,\\
(I-Q_n)\bar\partial_E Q_n\longrightarrow0
\quad\text{in distributions},\\
Q_n\longrightarrow\Pi\quad\text{in }L^2(\mu),
\end{gathered}
\tag{16}
\]
where \(\Pi\) is a prescribed measurable orthogonal rank-one projection. Then a coherent rank-one subsheaf of \(E\) has orthogonal projection equal to \(\Pi\), \(\mu\)-almost everywhere on its regular locus. When \(E=T_X\), saturation gives a rank-one coherent foliation.

**Proof.** Passing to a subsequence, Rellich compactness and weak Sobolev compactness give
\[
Q_n\rightharpoonup Q\text{ in }W^{1,p},\qquad
Q_n\to Q\text{ strongly in }L^2(dV)
\text{ and almost everywhere}.
\tag{17}
\]
Positivity and trace one give \(\|Q_n\|_{L^\infty}\le1\). The algebraic defect and (17) therefore imply
\[
Q=Q^*=Q^2,\qquad \operatorname{tr}Q=1.
\tag{18}
\]
Strong \(L^2\) convergence of \(Q_n\) and weak \(L^2\) convergence of \(\bar\partial_EQ_n\) pass the product to the limit distributionally. More explicitly, the term with \(Q_n-Q\) is bounded against a smooth test field by \(C\|Q_n-Q\|_2\|\bar\partial_EQ_n\|_2\), and the remaining term converges weakly. Hence
\[
(I-Q)\bar\partial_EQ=0.
\tag{19}
\]
Since \(Q\in W^{1,2}\), the weakly holomorphic subbundle theorem applies: [Popovici, *A simple proof of a theorem by Uhlenbeck and Yau*, Theorem 0.1.1](https://arxiv.org/pdf/math/0311031#page=2), supplies a coherent subsheaf whose orthogonal projection is \(Q\) off an analytic set \(S\) of complex codimension at least two. Its rank is one by (18).

Compactness of the trace map gives, after a further subsequence, \(JQ_n\to JQ\) strongly in \(L^2(\mu)\). Equation (16) identifies \(JQ=\Pi\). On relatively compact subsets of \(X\setminus S\), the projection onto the resulting holomorphic subbundle is smooth and equals \(Q\) in ambient Sobolev space. Locality of the trace identifies its pointwise projection with \(JQ\) there. Finally \(\mu(S)=0\). This is the required identification on the measured carrier. Saturation does not change the generic line, and rank-one holomorphic distributions are involutive. \(\square\)

In the residual setting, (2) and (5) provide the compact trace required by the theorem. One may take \(Q_n=Q_{\delta_n}\) from (13), so the last condition in (16) is already proved. A sufficient stronger formulation of the CR condition is
\[
\|(I-Q_n)\bar\partial_E Q_n\|_{L^1(dV)}\longrightarrow0.
\tag{20}
\]

## Invariance and the energy obstruction

The foliation furnished above is \(G\)-invariant. Indeed, for each \(g\in G\), quasi-invariance of \(\mu\) and equivariance of \(\ell\) make the two coherent lines \(\mathcal F\) and \(g_*\mathcal F\) agree \(\mu\)-almost everywhere. If two saturated coherent lines are different, their equality locus away from singularities is contained in a proper analytic subset, defined locally by the wedge of their holomorphic generators. Equivalently their globally defined wedge morphism has a proper analytic zero locus. Such a set has zero \(\mu\)-mass. Since \(\mu\ne0\), the two lines must agree.

Matching \(\Pi\) makes \(R=P^2\) directed by \(\mathcal F\). Since \(0\le2T_+\wedge T_-\le R\), positivity of the matrix-valued measures makes \(T_+\wedge T_-\) directed by the same line. The accepted general obstruction in [quotient-null-foliation-obstruction.md](quotient-null-foliation-obstruction.md#stronger-bridge-through-the-segre-class) therefore excludes this foliation on its explicitly stated McQuillan preprint-theorem input. This deduction requires no full-support assertion and no propagation of \(P\)-nullness to leaves outside the measured carrier.

There is consequently a quantitative compactness obstruction. Fix \(p>4-2\alpha\) and \(E_0<\infty\). Among smooth positive semidefinite Hermitian fields \(Q\) of trace one with \(\|Q\|_{W^{1,p}}\le E_0\), define
\[
\mathcal D(Q)=
\|Q^2-Q\|_{L^2(dV)}
+\|(I-Q)\bar\partial_E Q\|_{L^1(dV)}
+\|Q-\Pi\|_{L^2(\mu)}.
\tag{21}
\]
Whenever this class is nonempty,
\[
\inf\mathcal D(Q)>0.
\tag{22}
\]
Otherwise a sequence with defect tending to zero would satisfy the promotion theorem and contradict the accepted residue obstruction. The proof gives no explicit numerical lower bound in (22).

In particular, if the natural fields \(Q_\delta\) have both ambient defects in (21) tending to zero, then
\[
\|Q_\delta\|_{W^{1,p}}\longrightarrow\infty
\qquad(p>4-2\alpha).
\tag{23}
\]
A bounded subsequence would already be enough for the contradiction. Thus the remaining analytic task is concrete: control transverse derivatives and the two ambient defects of normalized smoothing. The established Hölder bound and laminarity alone do not provide these estimates.

## Kato endpoint

**Proposition.** On a compact real six-manifold, let \(\mu\) be finite and suppose
\[
K_\mu(r):=\sup_{x\in X}\int_{d(x,y)<r}d(x,y)^{-4}\,d\mu(y)
\longrightarrow0\qquad(r\downarrow0).
\tag{24}
\]
Then restriction extends compactly from \(W^{1,2}(X)\) to \(L^2(\mu)\). Thus (16), and the residual consequence (22), also hold with \(p=2\) under (24).

**Proof.** Give \(H^1=W^{1,2}\) the inner product associated with \(1+\Delta\), where \(\Delta\ge0\). Its positive Green kernel \(G(x,y)\) is smooth off the diagonal and satisfies
\[
0\le G(x,y)\le C(1+d(x,y)^{-4}).
\tag{25}
\]
The kernel operator \(Kf(x)=\int G(x,y)f(y)\,d\mu(y)\) is bounded on \(L^2(\mu)\) by Schur's test. Here (24) bounds the near-diagonal integral uniformly and the finite mass of \(\mu\) bounds the remainder. The Green energy identity, initially by regularizing finite measures, gives
\[
\|f\mu\|_{H^{-1}}^2
=\iint G(x,y)f(x)\overline{f(y)}\,d\mu(x)d\mu(y)
\le C\|f\|_{L^2(\mu)}^2.
\tag{26}
\]
Duality therefore defines the bounded trace \(J:H^1\to L^2(\mu)\), agreeing with restriction on smooth functions, and \(JJ^*=K\).

Choose a symmetric cutoff that removes the region \(d(x,y)<r\) and equals one when \(d(x,y)>2r\). The cut-off kernel defines a Hilbert–Schmidt operator \(K_r\), since it is bounded and \(\mu\) is finite. By Schur's test again,
\[
\|K-K_r\|\le C K_\mu(2r)\longrightarrow0.
\tag{27}
\]
The harmless constant term in (25) is absorbed by the same bound for small \(r\). Hence \(K\), and therefore \(J\), is compact. Finite local trivializations give the bundle version. \(\square\)

This is a compact-manifold proof of the relevant Kato embedding principle; compare [Kuwae–Mori, Theorem 1.1](https://arxiv.org/pdf/2011.00762).

A sufficient endpoint improvement of the ball bound is
\[
\mu(B(x,r))\le\frac{Cr^4}{\log(e/r)^{1+\varepsilon}},\qquad\varepsilon>0.
\tag{28}
\]
Stieltjes integration gives
\[
K_\mu(r)\le C_\varepsilon\log(e/r)^{-\varepsilon}\longrightarrow0.
\tag{29}
\]
Neither (24) nor (28) follows from the currently established Hölder estimate (2). Even the Lipschitz case \(\alpha=1\) gives only the critical power \(r^4\).

## Endpoint identification can fail

Work on a bounded chart in \(\mathbb C^3\), with \(z_j=x_j+iy_j\), and set
\[
P=dd^c(|x_1|+|x_2|),\qquad
R=P^2=2dd^c|x_1|\wedge dd^c|x_2|.
\tag{30}
\]
The potential is bounded and Lipschitz on the chart. With the Euclidean Hermitian form,
\[
\mu=R\wedge\omega=c\mathcal H^4|_M,
\qquad M=\{x_1=x_2=0\},\qquad c>0.
\tag{31}
\]
The current is laminar along the \(z_3\)-lines. It has \(P^3=0\), and its trace charges no proper analytic subset: restriction of a nonzero holomorphic function to \(M\) is a nonzero real analytic function, by uniqueness on the transverse totally real plane; its zero set has zero \(\mathcal H^4\)-measure.

Let \(r=(x_1^2+x_2^2)^{1/2}\), and choose \(\chi\in C^\infty(\mathbb R)\) equal to zero on \(( -\infty,0]\) and one on \([1,\infty)\). Put
\[
\theta_n(r)=\frac\pi2\chi\!\left(\frac{-\log r-n}{n}\right),\qquad
v_n=\cos\theta_n\,e_1+\sin\theta_n\,e_3,
\qquad \pi_n=v_nv_n^*.
\tag{32}
\]
Use the constant value \(\theta_n=\pi/2\) at \(r=0\). The fields are smooth, since they are constant when \(r\le e^{-2n}\); they are exact rank-one orthogonal projections. On \(M\), every \(\pi_n\) is the actual plaque projection \(\Pi=e_3e_3^*\). Outside the tube \(r<e^{-n}\), it is \(\pi_0=e_1e_1^*\). Direct integration in the two normal real variables gives
\[
\|\pi_n-\pi_0\|_{L^2(dV)}^2=O(e^{-2n}),\qquad
\|\nabla\pi_n\|_{L^2(dV)}^2
\le\frac C{n^2}\int_{e^{-2n}}^{e^{-n}}\frac{dr}{r}
\le\frac Cn.
\tag{33}
\]
Consequently
\[
\pi_n\to\pi_0\text{ strongly in }W^{1,2},\qquad
\|(I-\pi_n)\bar\partial\pi_n\|_{L^2(dV)}\longrightarrow0,
\tag{34}
\]
while \(\pi_n=\Pi\) \(\mu\)-almost everywhere and \(\pi_0\ne\Pi\) there. Thus exact measure alignment can disappear in an ambient Sobolev limit, despite exact projection identities and vanishing CR defect. The same logarithmic cutoff shows that compact pieces of \(M\) have zero \(W^{1,2}\) capacity.

This example isolates failure of trace identification at the critical exponent. Its actual plaque line extends holomorphically, so it does not disprove foliation existence in the example and is not a counterexample to the residual Calabi–Yau statement. It shows why control of analytic exceptional sets alone cannot replace the compact trace input.
