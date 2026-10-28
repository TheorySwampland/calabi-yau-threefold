# Movable trace escape and an actual fixed negative class

Date: 2026-10-28. Status: a bounded transverse-orbit theorem for the actual group and a limit dichotomy, proved below and awaiting independent review. Neither alternative is asserted to produce a rational nef class or a uniform selector by itself.

## Setup and retained trace structure

Work in the cubic-zero branch of [the actual-core geometry theorem](quotient-actual-core-geometry.md#the-zero-cubic-has-a-totally-real-trace-description). Thus \(Y\) is a smooth projective strict Calabi–Yau threefold with non-elementary actual automorphism action, and its full Chern-null nef face has no nonzero rational point. Write

\[
 V=N^1(Y)_{\mathbb Q},\qquad c=c_2(Y),\qquad
 L\subset E_{\mathbb R}\subset V_{\mathbb R},\qquad F|_E=0,
\]

where \(L\) is the Lorentz core and \(E\) its rational envelope. Fix an integral ample class \(H\), normalize \(H\gamma=1\), and put

\[
 q_H(u,v)=Huv.
\]

The retained totally real field \(\mathbb F\), with embeddings \(\sigma_0,\ldots,\sigma_{m-1}\), supplies a rational linear map

\[
 a:V\longrightarrow\mathbb F,
 \qquad q_D|_E(x,y)=q_H(a_Dx,y),
 \qquad \sigma_0(a_D)=\gamma D.
 \tag{1}
\]

For a real class, \(a_D\) means its real-linear extension in

\[
 \mathbb F\otimes_{\mathbb Q}\mathbb R\simeq\mathbb R^m.
\]

The distinguished component is Lorentzian and is \(L\); the other components of \(q_H|_E\) are negative definite. Put

\[
 \Theta(D)=\operatorname{Tr}_{\mathbb F/\mathbb Q}(a_D).
 \tag{2}
\]

This differs from the retained trace detector \(\theta_{\{1\},H}\) only by the constant factor \(\dim L\). Actual ample pushforward tests have totally positive \(a_B\), and the frozen test theorem gives sequences with \(\Theta(B)/\gamma B\to\infty\).

Let \(\Gamma_0\) be the actual numerical automorphism subgroup fixing \(\gamma\). It fixes \(q_H|_E\), acts \(\mathbb F\)-linearly on \(E\), and fixes every field coordinate in (1):

\[
 a_{gD}=a_D\quad(g\in\Gamma_0).
 \tag{3}
\]

Indeed cup-product invariance expresses \(q_{gD}|_E\) as the transform of \(q_D|_E\); the \(\mathbb F\)-action commutes with \(g\), while \(q_H|_E\) is invariant. The Chern functional is invariant as well. Also \(a_x=c(x)=0\) for \(x\in L\), since \(F|_E=0\) and \(E\subset\ker c\).

## The whole movable exposed face has the same product relation

Put

\[
 \mathcal M_\gamma=
 \overline{\operatorname{Mov}}(Y)\cap\gamma^\perp.
 \tag{4}
\]

**Lemma 1.** For every \(P\in\mathcal M_\gamma\) and every \(x\in L\),

\[
 Px=(HPx)\gamma.
 \tag{5}
\]

If \(P\ne0\) and \(D\in L\) is timelike and nef, then

\[
 DP^2=0,\qquad HDP>0.
 \tag{6}
\]

**Proof.** A movable integral divisor has two general members intersecting properly in an effective curve cycle. Consequently its self-product has nonnegative degree against every nef divisor. Approximation gives

\[
 DP^2\ge0,\qquad HP^2\ge0
\]

for a closed movable real class \(P\). Also \(H^2P>0\) for \(P\ne0\); the ample complete-intersection degree is strictly positive on the nonzero pseudoeffective cone, as in the retained compact degree-slice argument.

Choose a timelike nef \(D\) in the open endpoint cone of \(L\). It has numerical dimension two and \(D^2=q_H(D,D)\gamma\). Thus \(D^2P=0\). The limiting Hodge form \(q_D(u,v)=Duv\) is Lorentzian modulo its radical, and \(D\) is a nonradical null vector. Its orthogonal complement is negative semidefinite, so \(DP^2\le0\). Equality follows. In the Lorentz quotient, the null vectors represented by \(P\) and \(D\) are proportional, giving \(DP\in\mathbb R D^2\). Intersecting with \(H\) and using \(H\gamma=1\) gives (5) for \(D\).

The vector \(P\) lies in the future closed cone of the ample Hodge form: \(HP^2\ge0\) and \(H^2P>0\). The vector \(D\) is timelike, so \(HDP>0\). Finally the timelike nef endpoint cone is open in \(L\); linearity extends (5) to every \(x\in L\). \(\square\)

The lemma uses movable intersection positivity on the actual original source. It does not make \(P\) nef, and it does not replace ordinary intersections by positive products.

## A compact transverse orbit

Define real linear spaces

\[
 R=\{P\in V_{\mathbb R}:P L\subset\mathbb R\gamma\},
 \qquad
 R_0=\{z\in V_{\mathbb R}:zL=0\}.
 \tag{7}
\]

Let \(\pi:R\to L\) be orthogonal projection for \(q_H\). Equation (5) identifies its kernel as \(R_0\), so

\[
 R=L\oplus R_0,
 \qquad q_H(L,R_0)=0,
 \qquad q_H|_{R_0}<0.
 \tag{8}
\]

The last assertion follows because \(q_H\) is Lorentzian and \(L\) contains a positive vector. Also \(R_0\subset\gamma^\perp\), by intersecting \(zD=0\) with a timelike \(D\in L\).

Both spaces and the projection are \(\Gamma_0\)-invariant. Explicitly, for \(P\in R\) and \(x\in L\),

\[
 (gP)x=g(Pg^{-1}x)
 =q_H(P,g^{-1}x)\gamma.
\]

Since \(\Gamma_0\) preserves \(q_H|_L\), this gives

\[
 \pi(gP)=g\pi(P).
 \tag{9}
\]

**Theorem 2.** Let \(0\ne P\in\mathcal M_\gamma\), and write \(P=l+n\) according to (8). The actual \(\Gamma_0\)-orbit of \(n\) is bounded. On the real span of that orbit the representation has compact closure. There is therefore a class

\[
 n_0\in V_{\mathbb R}^{\Gamma_0}\cap R_0
\]

such that

\[
 a_{n_0}=a_P,\qquad c(n_0)=c(P)\ge0.
 \tag{10}
\]

If \(a_P\ne0\) or \(c(P)>0\), this is a nonzero actual fixed class with

\[
 Hn_0^2<0.
 \tag{11}
\]

**Proof.** Every \(gP\) remains movable. Equations (8)–(9), movable self-intersection positivity, and invariance on \(L\) give

\[
 0\le H(gP)^2
 =q_H(l,l)+q_H(gn,gn).
\]

Thus the orbit satisfies the fixed bound

\[
 \|gn\|_{-q_H}^2\le q_H(l,l).
 \tag{12}
\]

Choose finitely many orbit vectors forming a basis of their span \(N_P\). Every group element takes each basis vector to another vector in the bounded orbit. Its matrix on \(N_P\) is therefore uniformly bounded, as is its inverse. The closure of the image is a compact subgroup of \(\operatorname{GL}(N_P)\).

Average \(n\) over this compact closure with Haar probability measure, obtaining \(n_0\). It is fixed by \(\Gamma_0\) and belongs to \(R_0\). Equation (3) and Chern invariance extend continuously to this compact representation. Since both \(a\) and \(c\) vanish on \(L\), averaging preserves \(a_n=a_P\) and \(c(n)=c(P)\). This proves (10). The inequality \(c(P)\ge0\) is the retained movable Chern inequality. A nonzero vector of \(R_0\) has negative \(q_H\)-square, proving (11). \(\square\)

This is a statement about an actual orbit. No compact factor of an abstract arithmetic stabilizer is being substituted for the automorphism action. It also does not assert that \(l=\pi(P)\) is nef: the future Lorentz cone in \(L\) may be larger than the actual nef endpoint cone.

The averaged class \(n_0\) is generally not movable. In fact (11) excludes movability. Therefore this compact averaging produces a fixed negative class, not an invariant movable or nef selector.

## Rationality stops at the full trace radical

Every closed movable class has nonnegative field coordinates:

\[
 \sigma_i(a_P)\ge0\quad(0\le i<m).
 \tag{13}
\]

To justify this beyond ample tests, resolve the base ideal of a movable integral system. Its free part is nef and pushes forward to the original divisor class; adding a small ample class upstairs gives actual ample pushforward tests approaching it. Passing to sums and limits proves (13).

For \(P\in\mathcal M_\gamma\), its distinguished coordinate is zero. If \(P\) is rational, field injectivity gives

\[
 \sigma_0(a_P)=0,\quad a_P\in\mathbb F
 \quad\Longrightarrow\quad a_P=0.
 \tag{14}
\]

For a real \(P\), equation (14) is unavailable: \(a_P\) lies in \(\mathbb F\otimes\mathbb R\), and the other nonnegative coordinates may survive. In particular, when \(a_P\ne0\), the fixed witness \(n_0\) in Theorem 2 cannot be rational.

There is a stronger effectiveness boundary. If a class \(P\) has a finite numerical effective real representative and \(\gamma P=0\), then \(a_P=0\). Indeed, write

\[
 P\equiv\sum_{j=1}^s t_j B_j,
 \qquad t_j>0,
\]

with effective prime divisors \(B_j\). The class \(\gamma\) is a positive multiple of a nef square, so \(\gamma B_j\ge0\). Their positive weighted sum vanishes, hence \(\gamma B_j=0\) for every \(j\). Each prime is an integral divisor class, so (14) gives \(a_{B_j}=0\), and linearity gives \(a_P=0\).

Consequently a movable limit in (4) with \(a_P\ne0\) is pseudoeffective but is **not numerically represented by any finite effective real divisor**. The same effectiveness exclusion applies to its fixed witness \(n_0\). Thus an effective real boundary, or a rational nef divisor, cannot be silently substituted for these classes in a nonvanishing or minimal-model argument. This is a conditional conclusion about any such limit; no source realizing it is asserted here.

There is a representation-theoretic refinement. Let

\[
 A_{\mathrm{fix}}=a\bigl(V^{\Gamma_0}\bigr)\subset\mathbb F,
 \tag{15}
\]

where the fixed space is rational. Theorem 2 gives

\[
 a(\mathcal M_\gamma)
 \subset (A_{\mathrm{fix}}\otimes\mathbb R)
 \cap\{(a_i):a_0=0,\ a_i\ge0\}.
 \tag{16}
\]

Thus \(\dim_{\mathbb Q}A_{\mathrm{fix}}\le1\) forces \(a_P=0\) for every \(P\in\mathcal M_\gamma\). A nonzero rational line in \(\mathbb F\) has nonzero distinguished embedding, so its realification cannot contain a nonzero vector with distinguished coordinate zero. This is a valid conditional use of rationality; it does not apply injectivity to all of \(\mathbb F\otimes\mathbb R\).

For \(g\in\Gamma_0\), an unscaled convex combination of the actual orbit of \(P\) still has field value \(a_P\). Hence orbit averaging alone cannot turn nonzero transverse trace data into zero. Rescaling an escaping orbit can kill those data, but then it need only recover existing irrational nef limit directions.

## The limit dichotomy for actual tests

Let \(B_j\) be actual ample pushforward tests, rescaled so that

\[
 \Theta(B_j)=1,\qquad \gamma B_j\longrightarrow0.
 \tag{17}
\]

This is the retained trace escape, written with the normalization (2). Each \(B_j\) is movable. Its field components are nonnegative and sum to one.

**Corollary 3.** If the sequence \(H^2B_j\) has a bounded subsequence, that subsequence has a movable limit \(P\ne0\) with

\[
 \gamma P=0,\qquad \Theta(P)=1.
\]

It therefore supplies a nonzero class \(n_0\) fixed by the actual \(\Gamma_0\)-action, satisfying

\[
 n_0L=0,\qquad Hn_0^2<0,\qquad
 a_{n_0}=a_P\in\{a_0=0,\ a_i\ge0,\ \textstyle\sum a_i=1\},
 \qquad c(n_0)\ge0.
 \tag{18}
\]

If no fixed class with the properties (18) exists, then every sequence (17) satisfies \(H^2B_j\to\infty\). Every accumulation point of the source-degree-normalized classes

\[
 P_j=\frac{B_j}{H^2B_j}
 \tag{19}
\]

is nonzero and movable and belongs to the full trace radical:

\[
 H^2P=1,\qquad a_P=0.
 \tag{20}
\]

If additionally \(c\in W_\gamma\), all these limits are Chern-null and nef.

**Proof.** The pseudoeffective cone intersected with a bounded \(H^2\)-degree slice is compact; the retained proof uses the ample perturbations \(H\pm\epsilon D_i\) and the nondegenerate ample Hodge form to bound numerical coordinates. A bounded subsequence of (17) therefore converges after passage to a subsequence. The closed movable cone contains its limit; the trace condition makes it nonzero. Theorem 2 gives (18).

Absence of (18) excludes every bounded-degree subsequence, so the degree tends to infinity. The slice \(H^2P_j=1\) is compact. Moreover

\[
 \Theta(P_j)=\frac1{H^2B_j}\longrightarrow0.
\]

All field components are nonnegative, so each tends to zero. This proves (20). Since \(W_\gamma\) is the rational envelope of the functional \(\sigma_0\circ a\), its annihilator is \(\ker a\). Thus \(c\in W_\gamma\) implies \(c(P)=0\). The retained equality

\[
 \overline{\operatorname{Mov}}(Y)\cap\ker c
 =\operatorname{Nef}(Y)\cap\ker c
\]

from [the Chern-zero movable lemma](quotient-rank-two-small.md#a-chern-zero-movable-class) makes \(P\) nef. \(\square\)

When \(c\in W_\gamma\), the [frozen character argument](quotient-hyperbolic-action.md#remaining-obstruction) also makes the character on \(\gamma\) trivial. Then \(\Gamma_0\) is the whole numerical automorphism image, so the fixed class in (18) is fixed by every actual automorphism.

## Exact unresolved step

The trace degeneration has two actual source-geometric outcomes: a fixed negative-square class carrying its nonzero transverse field data, or escape to infinite source degree followed by a limit in the full trace radical. Under \(c\in W_\gamma\), the second limit is nef. The first class need not be movable, and the second need not be rational. Neither outcome alone bounds the trace ratio, produces a fibration, or controls all finite-subgroup conjugacy classes.

The field coordinates therefore identify where an additional geometric input is needed. One could exclude the fixed cone (18), or control the residual radical escape in (20); neither exclusion is supplied by positivity at one real embedding, compactness of the other field components, or averaging over the actual group. No abstract trace representation has been presented as a compact CY construction.
