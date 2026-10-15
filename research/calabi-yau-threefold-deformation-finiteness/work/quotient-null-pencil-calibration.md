# Convex calibration and excess decay for a conditioned pencil

Date: 2026-10-16. Status: a new variational interpretation and a proved local mean-excess regularity theorem. Uniform rank conditioning on a whole ball suffices; no small essential angular range is required. The actual conditioning sets supplied by the current construction are measurable sets, so the theorem does not yet produce an open regularity region for the residual Calabi–Yau pencil.

## Input

Let \(V\) be the real vector space of triples of real \((1,1)\)-forms on \(\mathbf C^3\), with any fixed Euclidean coefficient norm. Write
\[
P_A=(i\,a\wedge\bar a,\ i\,b\wedge\bar b,\
i(a\wedge\bar b+b\wedge\bar a)),
\qquad A=(a,b)\in\operatorname{Mat}_{3\times2}(\mathbf C).
\]
The nonzero rank-two congruence pencils form a smooth embedded manifold \(\mathcal M\). Put
\[
\mathcal C_\kappa=\{0\}\cup
\{P_A:s_{\min}(A)\ge\kappa\|A\|_F\},
\qquad 0<\kappa<1/\sqrt2.
\tag{1}
\]
This is a closed conic set, not a convex set. Its amplitudes are unrestricted.

Let \(\mathscr D\) apply \(d\) to each member. The new [null-Lagrangian note](quotient-null-pencil-null-lagrangian.md) supplies a constant-coefficient quadratic form
\[
q(U,V,C)\,dV_0=
\bigl[-K(U\wedge U+V\wedge V)-C\wedge C-U\wedge V\bigr]\wedge h_0,
\qquad K>3/2,
\tag{2}
\]
with the following properties:

* \(q(P-Q)\ge c_\kappa|P-Q|^2\) for \(P,Q\in\mathcal C_\kappa\).
* If \(\mathscr DP=0\) and \(\psi\) is a smooth compactly supported closed triple, then \(\int Dq(P)\cdot\psi=0\).
* Every \(\mathcal C_\kappa\)-valued closed \(L^2\) field satisfies
  \[
  \int_{B_{r/2}}|\nabla P|^2
  \le C_\kappa r^{-2}\int_{B_r}|P-Q|^2
  \quad\text{for every constant }Q\in V.
  \tag{3}
  \]

The last statement includes the existence of the weak first derivative. Its proof uses the quadratic secant bound on difference quotients and the Cartan primitive of a translated closed form. Subtracting a constant \(Q\) in that primitive gives exactly the centered right-hand side in (3). No conditioning is required of the comparison constant.

The [quantitative chord estimate](quotient-null-pencil-chord.md) separately gives
\[
|\sigma_{\mathscr D}(\xi)(P-Q)|
\ge2^{-18}\kappa^4|\xi|\,|P-Q|
\quad(P,Q\in\mathcal C_\kappa),
\tag{4}
\]
with the norms specified there. In particular, restriction of \(\mathscr D\) to \(T_{P_0}\mathcal M\) is elliptic at every \(P_0\in\mathcal M\).

For the actual positive Hölder-potential pencil, the [amplitude estimate](quotient-null-pencil-amplitude.md) supplies local \(L^2\) integrability whenever the field is \(\mathcal C_\kappa\)-valued almost everywhere on the whole ball. Thus \(L^2\) is not an additional assumption in that application.

## A globally finite convex calibration

**Proposition.** For each fixed \(\kappa\), there is \(F_\kappa\in C^{1,1}(V)\) and constants \(0<a_\kappa\le L_\kappa<\infty\) such that
\[
\begin{gathered}
F_\kappa(P)=q(P),\qquad DF_\kappa(P)=Dq(P)
\quad(P\in\mathcal C_\kappa),\\
F_\kappa-a_\kappa|\cdot|^2\text{ is convex},\qquad
\operatorname{Lip}(DF_\kappa)\le L_\kappa,\\
a_\kappa|X|^2\le F_\kappa(X)\le \tfrac12L_\kappa|X|^2
\quad(X\in V).
\end{gathered}
\tag{5}
\]

**Proof.** Choose \(0<a_\kappa<c_\kappa\), and on \(\mathcal C_\kappa\) prescribe the jets
\[
f(P)=q(P)-a_\kappa|P|^2,\qquad
G(P)=Dq(P)-2a_\kappa P.
\]
Since \(q\) is quadratic,
\[
f(P)-f(Q)-G(Q)\cdot(P-Q)
=q(P-Q)-a_\kappa|P-Q|^2
\ge(c_\kappa-a_\kappa)|P-Q|^2.
\tag{6}
\]
The map \(G\) is the restriction of a linear Lipschitz map. If \(L_0\) is a Lipschitz constant, then (6) implies
\[
f(P)-f(Q)-G(Q)\cdot(P-Q)
\ge\frac{1}{2M}|G(P)-G(Q)|^2
\]
for \(M\ge L_0^2/[2(c_\kappa-a_\kappa)]\).

This is precisely the convex Whitney condition in [Azagra–Mudarra, Definition 1.1 and Theorem 1.3](https://arxiv.org/pdf/1603.00241#page=2). Their theorem gives a convex \(C^{1,1}\) extension \(\widetilde F\) of the jets. Set \(F_\kappa=\widetilde F+a_\kappa|\cdot|^2\). Since zero belongs to the prescribed set, \(F_\kappa(0)=DF_\kappa(0)=0\). Strong convexity and the global Lipschitz bound on the derivative give the last line of (5). \(\square\)

**Corollary.** Every closed \(L^2\) field \(P\) taking values in \(\mathcal C_\kappa\) is a local minimizer of
\[
\mathcal F(P)=\int F_\kappa(P).
\]
More precisely, for each smooth compactly supported closed triple \(\psi\),
\[
\int\bigl[F_\kappa(P+\psi)-F_\kappa(P)\bigr]
\ge a_\kappa\int|\psi|^2.
\tag{7}
\]

Indeed, the strong convexity inequality bounds the left-hand side below by \(\int DF_\kappa(P)\cdot\psi+a_\kappa\int|\psi|^2\). The linear term equals \(\int Dq(P)\cdot\psi=0\). The same conclusion extends by \(L^2\) approximation to compactly supported exact variations in the natural Sobolev closure.

This is a calibration identity for the actual closed field. It does not require \(P+\psi\) to remain positive or to take values in the congruence cone.

## Smooth jets near a nonzero target

The extension in (5) can also be made smooth near any chosen nonzero \(P_0\in\mathcal C_\kappa\), while preserving its jets on \(\mathcal C_\kappa\).

Use \(\mathcal C_{\kappa/2}\) in the construction so that \(P_0\) is an interior point of its rank-conditioned portion of \(\mathcal M\). The secant estimate implies
\[
q(Z)\ge c|Z|^2\qquad(Z\in T_{P_0}\mathcal M).
\tag{8}
\]
On a tubular neighborhood of \(P_0\), let \(\pi\) be the smooth nearest-point projection onto \(\mathcal M\), and define
\[
f_0(X)=q(X)+\Lambda|X-\pi(X)|^2.
\tag{9}
\]
For sufficiently large \(\Lambda\), \(D^2f_0(P_0)\) is positive definite. To see this, the Hessian of the squared distance at \(P_0\) is twice the orthogonal projection onto the normal space, while (8) controls the tangent block; a large positive normal block absorbs the bounded mixed block. After shrinking to a ball \(B_R(P_0)\), \(f_0\) is uniformly strongly convex there. On \(\mathcal M\) in that ball,
\[
f_0=q,\qquad Df_0=Dq.
\tag{10}
\]

Prescribe the original \(q\)-jets on \(\mathcal C_{\kappa/2}\) and the \(f_0\)-jets on a smaller full ball \(B_r(P_0)\). These jets agree on the intersection. They satisfy a uniform quadratic supporting-plane gap on their union:
\[
f(X)-f(Y)-G(Y)\cdot(X-Y)\ge c'|X-Y|^2.
\tag{11}
\]
For both points in \(B_R(P_0)\), this is the strong convexity of \(f_0\). For \(X\in\mathcal C_{\kappa/2}\setminus B_{R/2}(P_0)\) and \(Y\in B_r(P_0)\), begin with the secant gap \(q(X-P_0)\ge c|X-P_0|^2\). Replacing \(P_0\) by \(Y\), and its jets by those of \(f_0\), changes either oriented supporting-plane gap by at most
\[
C r|X-P_0|+Cr^2.
\]
Choosing \(r\) sufficiently small compared with \(R\) proves (11) for these remaining pairs. The combined gradient jet is globally Lipschitz: use the smooth local jet for nearby pairs and the separation \(R/2-r\) for the remaining mixed pairs.

Subtract a small multiple of \(|X|^2\), apply the same convex Whitney theorem to this enlarged jet set, and add it back. The resulting extension satisfies (5), with possibly different constants, and equals the smooth function \(f_0\) on \(B_r(P_0)\).

Thus local smoothing of the calibration can preserve its values and first derivatives on every conditioned pencil. Arbitrary convolution of a convex extension would not preserve those identities.

## Mean-excess regularity

**Theorem.** Fix \(\kappa>0\) and a nonzero \(P_0\in\mathcal M\). There is \(\varepsilon>0\), depending on \(\kappa\) and a small compact nondegenerate neighborhood of \(P_0\) in \(\mathcal M\), with the following property. Suppose
\[
\mathscr DP=0,\qquad
P\in L^2(B_1;V),\qquad P(x)\in\mathcal C_\kappa\text{ a.e.},
\qquad
\fint_{B_1}|P-P_0|^2<\varepsilon^2.
\tag{12}
\]
Then \(P\) has a continuous representative on \(B_{1/2}\), its values there are nonzero and belong to \(\mathcal M\), and \(P\) is smooth on \(B_{1/2}\).

The assertion remains true after scaling the ball. It uses small mean-square excess, rather than a hypothesis on the essential angular range.

**Proof.** The essential step is excess decay; details are included to specify the smoothness requirement on the integrand.

Let \(Q_j\in\mathcal M\) stay in a compact nondegenerate neighborhood of \(P_0\), and suppose that closed \(\mathcal C_\kappa\)-valued fields \(P_j\) have
\[
e_j^2=\fint_{B_1}|P_j-Q_j|^2\longrightarrow0.
\]
Set \(v_j=(P_j-Q_j)/e_j\). The centered estimate (3) gives a uniform \(W^{1,2}(B_{3/4})\) bound for \(v_j\). After passing to a subsequence, \(Q_j\to Q\) and
\[
v_j\longrightarrow v\quad\text{strongly in }L^2(B_{2/3}).
\tag{13}
\]
In particular, the squares \(|v_j|^2\) are uniformly integrable there.

The manifold constraint linearizes:
\[
v(x)\in T_Q\mathcal M\quad\text{a.e.},\qquad \mathscr Dv=0.
\tag{14}
\]
Here is the concentration point in this passage. On \(\{|P_j-Q_j|\le\delta\}\), the smooth local defining equation for \(\mathcal M\) gives a normal remainder bounded by \(C e_j|v_j|^2\), which tends to zero in \(L^1\). On its complement, \(|v_j|\ge\delta/e_j\); uniform integrability in (13) makes the \(L^1\) contribution of \(v_j\) tend to zero. The possible value \(P_j=0\) lies in this latter set once \(\delta\) is smaller than the distance of the comparison neighborhood from zero. Thus it causes no additional branch in the limiting tangent space.

The constant-coefficient operator \(\mathscr D|_{T_Q\mathcal M}\) has injective symbol. Its normal operator is strongly elliptic, so (14) yields an interior estimate
\[
\sup_{B_{1/3}}|\nabla v|
+|v(0)|\le C\|v\|_{L^2(B_{2/3})}\le C.
\tag{15}
\]
All constants are uniform for \(Q\) in the chosen compact neighborhood. Hence, for \(0<\theta<1/4\),
\[
\fint_{B_\theta}|v-v(0)|^2\le C\theta^2.
\tag{16}
\]
Choose smooth tangent identifications along \(Q_j\to Q\), and use a local chart of \(\mathcal M\) to choose \(Q'_j\in\mathcal M\) with
\[
Q'_j=Q_j+e_j v(0)+o(e_j).
\]
The tangent identification is understood in this formula; its error is \(o(e_j)\). Strong convergence (13) gives
\[
\limsup_{j\to\infty}
\frac{\fint_{B_\theta}|P_j-Q'_j|^2}{e_j^2}
\le C\theta^2,\qquad
|Q'_j-Q_j|\le C e_j.
\tag{17}
\]

Fix any \(0<\alpha<1\), and then choose \(\theta\) so that \(C\theta^2<\tfrac12\theta^{2\alpha}\). A contradiction argument using (17) gives a uniform small-excess threshold below which a comparison point \(Q'\in\mathcal M\) satisfies
\[
\fint_{B_\theta}|P-Q'|^2
\le\theta^{2\alpha}\fint_{B_1}|P-Q|^2,
\qquad
|Q'-Q|\le C\left(\fint_{B_1}|P-Q|^2\right)^{1/2}.
\tag{18}
\]
Iteration keeps the comparison points in the fixed nondegenerate chart because their increments are summable. It gives decay \(Cr^{2\alpha}\) of the mean-square excess.

For every center in \(B_{1/2}\), first apply this iteration on a fixed smaller ball contained in \(B_1\). Its initial excess is bounded by a fixed volume factor times the excess in (12), so a sufficiently small single threshold works for all these centers. The Campanato characterization of Hölder continuity then gives a \(C^{0,\alpha}\) representative, with its supremum distance from \(P_0\) bounded by \(C\varepsilon\). Taking \(\varepsilon\) still smaller keeps the representative away from zero.

Finally, continuity places the field in a sufficiently small smooth chart of \(\mathcal M\) on each smaller neighborhood. The frozen elliptic chart argument in the [pencil ellipticity note](quotient-null-pencil-ellipticity.md), or its homogeneous version in the [amplitude note](quotient-null-pencil-amplitude.md), bootstraps the closed equation to smoothness. \(\square\)

**Corollary.** If a nonzero closed \(L^2\) pencil takes values in one \(\mathcal C_\kappa\) on a whole open ball, then almost every point where its value is nonzero lies in an open smooth region.

Indeed, almost every such point is an \(L^2\) Lebesgue point with a nonzero value in \(\mathcal M\). On sufficiently small rescaled balls, (12) holds. In particular, a nonzero field with whole-ball uniform conditioning has a nonempty open smooth region.

## The exact role of partial regularity theory

[Li–Raiţă, Theorem A and its closed-form instance Theorem E](https://arxiv.org/pdf/2412.10363#page=2) establish partial regularity for strongly \(\mathscr A\)-quasiconvex \(p\)-growth integrands under constant-rank hypotheses. Their stated smoothness assumption is global \(C^2\), with a Hessian growth bound in Theorem A. Therefore the merely \(C^{1,1}\) extension (5) is not a direct application of that theorem.

For the pencil problem, the proof above supplies the needed localized epsilon theorem independently. Its compactness input is the centered estimate (3), and its linearization uses only the smoothness of \(\mathcal M\) near the nonzero target. The local smooth-jet extension is compatible with this proof; global \(C^2\) smoothing is unnecessary. In fact, after (3) has been proved, the excess argument needs no regularity assertion about \(F_\kappa\) at all.

The new conclusion is stronger than the earlier small-essential-angle criterion. It still requires one rank-conditioning constant on the whole ball. Restricting the actual field to a measurable set \(E_\kappa\) does not preserve its closed equation: differentiating \({\bf1}_{E_\kappa}P\) introduces an uncontrolled distribution at the boundary of that set. Neither the conditioned \(L^2\) estimate nor the weighted fractional shape estimate supplies the whole-ball hypothesis in (12).

## Why the full cone has a different extension problem

There is a concrete obstruction to extending these same jets as a globally finite convex \(C^1\) function on the entire unconditioned cone. Let \(h_1=i\,dz_1\wedge d\bar z_1\), and put
\[
R=(h_1,0,0).
\]
This is the limit of rank-two congruence pencils and
\[
q(tR)=0\quad(t>0),\qquad
Dq(tR)=tDq(R),\qquad Dq(R)\ne0.
\tag{19}
\]
For example, the \(U\)-derivative at \(R\) pairs nontrivially with \(i\,dz_2\wedge d\bar z_2\) in (2).

If a globally finite convex \(C^1\) function matched \((q,Dq)\) on every nondegenerate congruence pencil, continuity would force it to match these jets on the whole ray \(tR\). A differentiable convex function that is affine on a segment has the same gradient at both endpoints: its supporting plane at one endpoint also supports it at the other, where the subgradient is unique. Applying this to two points of the ray contradicts (19).

Thus a full-cone supporting-envelope calibration must lose finiteness on a neighborhood of such a ray or lose differentiability there. Global nonnegative secant gaps alone do not put it into the finite \(C^2\), quadratic-growth framework above. Separately, matching \(q(tP)=t^2q(P)>0\) on a nondegenerate ray also excludes a global upper linear-growth bound. These are specific obstructions for the actual quadratic calibration, not claims that every possible regularity method fails.
