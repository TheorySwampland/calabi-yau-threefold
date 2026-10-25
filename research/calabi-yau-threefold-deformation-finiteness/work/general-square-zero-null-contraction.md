# Full null contraction for an irrational square-zero ray

Date: 2026-10-25. Status: a proposed extension of compatible canonical reduction to irrational numerical-dimension-one classes, with a fixed-index selector on the resulting target. Independent review remains pending. Actual nef attainment and unrestricted deformation finiteness remain unresolved.

Continuation: [square-zero positivity on the full Chern hyperplane](general-square-zero-chern-hyperplane.md) proves a bilinear inequality on the entire pseudoeffective cone and a selector allowed to leave the minimal rational envelope. Its selection theorem requires a smooth source without fully null primes and a positive direction on the full Chern hyperplane; it uses no Euler or fixed-index hypothesis. The bilinear inequality descends to the target here, while descent of the selector still requires control of exceptional Chern correction.

Stronger consequence: the [equidimensional cover theorem](general-equidimensional-chern-cover.md) shows that a rational nef span on the reduced target forces positive augmented irregularity and quotient singularities. In the cubic-zero branch below, a positive local Ext defect is therefore impossible, while a nonzero tensor Euler index supplies a product cover. The nonzero-cubic and all-zero-index residual remains.

## Result

Let \(X\) be a smooth strict projective Calabi–Yau threefold and let \(\alpha\ne0\) be nef, with
\[
\alpha^2=0,
\qquad \mathbb R_{\ge0}\alpha\text{ not a rational ray}.
\tag{SN1}
\]
A prime is fully null when the restricted class on a resolution of its normalization is numerically trivial.

**Reduction theorem.** The fully \(\alpha\)-null primes are finite, linearly independent, and number at most \(\rho(X)-2\). There is a diagram
\[
X\dashrightarrow Z\overset{g}{\longrightarrow}Y,
\qquad \alpha_Z=g^*\beta,
\tag{SN2}
\]
where the first map is a finite sequence of smooth \(\alpha\)-null flops and \(g\) is a projective smooth crepant resolution of a projective \(\mathbb Q\)-factorial canonical Gorenstein threefold. The exceptional primes are exactly the transforms of the original fully null primes, and none remains fully \(\beta\)-null on \(Y\). The class \(\beta\) is nef, square-zero, and spans an irrational ray.

The minimal rational envelopes on \(X\) and \(Y\) are rationally isomorphic, with exactly the same nef cone, cubic and Chern functional under this identification. All original null-curve equations and previous null-flop constraints are preserved. This is the same transport conclusion as [full-null contraction in numerical dimension two](general-full-null-contraction.md), with a different finiteness and endpoint argument.

The class \(\beta\) itself cannot have ample surface restriction, because it is square-zero. There is nevertheless a useful continuation. Assume also \(c_2(X)\alpha=0\), and write \(W\) for the transported rational envelope. Set
\[
\mathcal E_m=(\operatorname{Sym}^m\Omega_Y^{[1]})^{**}.
\]

**Fixed-index selector.** Suppose \(W^3\equiv0\), and for some fixed \(m\ge1\),
\[
\chi(Y,\mathcal E_m)>0
\quad\text{or}\quad
\chi(Y,\mathcal E_m^*)>0.
\tag{SN3}
\]
Then rational nef Chern-zero classes span \(W\), both on \(Y\) and on the original \(X\). A positive sum of a finite spanning selection is a rational nef class of numerical dimension two. Accepted numerical semiampleness gives a genus-one fibration on \(X\), whose contracted curves are all \(\alpha\)-null. In particular,
\[
n(\alpha)\le2.
\tag{SN4}
\]

It suffices in (SN3) that \(\mathcal E_m\) fail to be maximal Cohen–Macaulay at one point. It also suffices that either of the two Euler characteristics be nonzero, because their sum is a nonnegative local defect. The [hypersurface-cover criterion](general-canonical-defect-cost.md) and [surface-cone criterion](general-local-symmetric-defect-selection.md) furnish such points. A nonrigid isolated point suffices already at \(m=1\). If the reduced target is smooth with nonzero Euler number, one-forms and two-forms give (SN3), recovering the [smooth surface selector](general-square-zero-surface-selection.md).

The cubic hypothesis is automatic when \(\dim W=2\). It is not automatic in higher rational rank. If (SN3) fails for every symmetric degree, both symmetric cotangent and tangent Euler characteristics vanish in every degree, and all these reflexive sheaves are maximal Cohen–Macaulay. The reduction theorem does not exclude that residual.

## Finite negative-definite support

Fix an ample Cartier divisor \(H\) on \(X\), and put \(q_H(u,v)=Huv\). It has Lorentz signature. Since \(\alpha\) is a nonzero nef isotropic vector, its orthogonal complement is negative semidefinite with radical \(\mathbb R\alpha\).

Every fully null prime \(E\) satisfies \(q_H(\alpha,E)=0\). Suppose a finite set of their numerical classes were dependent. These classes are rational, so there would be a nonzero rational relation. Split it into positive and negative parts to obtain
\[
P\equiv N,
\tag{SN5}
\]
where \(P,N\) are nonzero effective rational divisors with disjoint prime supports. Both parts are nonzero because a nonzero effective divisor has positive \(H^2\)-degree. Distinct primes have nonnegative mutual intersection against \(H\), so
\[
q_H(P,P)=q_H(P,N)\ge0.
\]
But \(P\in\alpha^{\perp_{q_H}}\), where the form is nonpositive. Equality therefore holds and \(P\) is proportional to \(\alpha\). The nonzero rational class of \(P\) makes the ray of \(\alpha\) rational, contradicting (SN1). Thus every finite collection is independent, and the entire collection is finite.

Let \(V_E\) be its rational span. The restriction of \(q_H\) to \(V_E\) is in fact negative definite. If it had a nonzero kernel, its rational Gram matrix would give a nonzero rational vector in that kernel. A zero-square vector in \(\alpha^{\perp_{q_H}}\) belongs to \(\mathbb R\alpha\), again contradicting (SN1). The largest negative-definite subspace of \(\alpha^{\perp_{q_H}}\) has dimension \(\rho(X)-2\). This proves the stated bound.

Rationality of the ray, rather than irrationality of one chosen normalization, is essential. A real multiple of a rational fibration class can have infinitely many fully null prime fibers and is not covered by this argument.

## The null program and its endpoint

Write \(D=\sum E_i\). If it is nonempty, run a terminating \((K_X+\epsilon D)\)-program for a sufficiently small positive rational \(\epsilon\). Existence and termination, numerical descent, crepancy and preservation of fully null surviving primes are exactly the arguments in [the numerical-dimension-two construction](general-full-null-contraction.md#a-terminating-null-minimal-model-program); none of those steps uses \(\alpha^2H>0\).

In particular, every negative curve lies in the current transform of \(D\), and is null for the descended class. The rational envelope descends at every step. Lift every canonical flip over its own contraction base using [the sequential smooth-lifting argument](general-full-null-contraction.md#lifting-one-flip-over-its-actual-base). This supplies a smooth crepant source at every stage, reached by smooth null flops. The canonical target remains \(\mathbb Q\)-factorial and Gorenstein with trivial canonical bundle.

At the endpoint, \(D_Y\) is effective, rational and nef, and each of its prime components is fully \(\beta\)-null. On its smooth crepant source \(g:Z\to Y\), put
\[
\alpha_Z=g^*\beta,
\qquad P=g^*D_Y.
\]
The class \(\alpha_Z\) remains square-zero. The rational envelope transport is injective, so its ray remains irrational. The pullback \(P\) is nef. If \(D_Y\ne0\), it is nonzero and effective. Every component of its support maps into \(\operatorname{Supp}D_Y\); because \(\beta\) is numerically trivial there, \(\alpha_Z\) is numerically trivial on every component of \(P\). For any ample \(H_Z\),
\[
\alpha_ZPH_Z=0,
\qquad P^2H_Z\ge0.
\tag{SN6}
\]
The smooth Hodge-index form then forces \(P\in\mathbb R\alpha_Z\). Since \(P\) is a nonzero rational class, this contradicts irrationality. Hence \(D_Y=0\): all and only the original fully null primes were contracted.

Equal pullbacks on the null steps prevent any surviving prime from becoming fully null for the first time. The final target therefore has none. The [exact envelope and Chern transport](general-full-null-contraction.md#exact-transport-of-the-rational-envelope) applies without change. It preserves square-zero, cubic-zero and rationality conditions, as well as nefness in both directions. This proves the reduction theorem.

## An auxiliary ample surface restriction

The fixed-point incidence lemma applies to any nef real class. It uses orthogonality to a fiber on a resolved incidence surface, not positive square on the original threefold. Thus, on \(Y\) with no fully null prime, every parameter component of integral \(\beta\)-null curves has dimension at most two. For any sufficiently ample Cartier \(A\), a very general normal
\[
S\in|2A|
\]
contains no such curve. Hence \(\beta|_S\) is strictly nef and square-zero.

The Cartier Hodge-index form \(q(u,v)=Suv\) on \(N^1(Y)_{\mathbb R}\) has Lorentz signature. In this klt setting one can use [Iwai–Matsumura–Müller, arXiv:2404.07568v4, Proposition 2.3 and Lemma 2.5](https://arxiv.org/html/2404.07568v4#S2.SS3): surface restriction gives the index inequality, and the numerical-triviality statement excludes a rational radical; the rational Gram matrix then excludes any radical. We use only Cartier classes.

The restriction of \(q\) to the rational space \(W\) must contain a positive vector. Otherwise it would be negative semidefinite and its radical would contain \(\beta\). That radical is rational and has dimension at most one by the ambient Lorentz signature. This would make the ray of \(\beta\) rational. Choose rational \(w\in W\) with
\[
w^2S>0,
\qquad \beta wS>0.
\tag{SN7}
\]
The restricted class \(w|_S\) is big. Write \(w|_S=B+G\), with \(B\) ample real and \(G\ge0\). For small \(\epsilon>0\), the class \((\beta+\epsilon w)|_S\) has positive square and positive degree on every curve: outside the finite support of \(G\), use \(\beta|_S+\epsilon B\), while strict nefness controls the components of \(G\). It is ample by the real surface criterion used in the incidence theorem.

Consequently the cone
\[
\mathcal U=\{u\in W:u|_S\text{ is ample}\}
\tag{SN8}
\]
is nonempty and relatively open. The original \(\beta\) is not in it, and global nefness of its other elements is not assumed.

## Fixed sheaf vanishing on the normal target

Let \(\mathcal F\) be a fixed torsion-free coherent sheaf on \(Y\). Multiplication by a local equation of the Cartier divisor \(S\) is injective on \(\mathcal F\). For any line bundle \(L\), one has the restriction sequence
\[
0\to\mathcal F(L+(k-1)S)
\to\mathcal F(L+kS)
\to(\mathcal F|_S)(L+kS)\to0.
\tag{SN9}
\]
Fujita vanishing for the fixed coherent sheaf \(\mathcal F|_S\) gives an integer \(a\) such that \(L|_S-aS|_S\) nef implies that the last term has no positive cohomology for all \(k\ge1\). Thus the first two terms have isomorphic cohomology in degrees at least two. Serre vanishing eventually kills those groups for each fixed \(L\), and iteration back gives
\[
H^q(Y,\mathcal F\otimes L)=0\qquad(q\ge2).
\tag{SN10}
\]
This is the [fixed-surface vanishing lemma](general-square-zero-surface-selection.md#hyperplane-vanishing-without-a-global-positivity-hypothesis), now used for a coherent restriction on a normal surface. No smoothness or local freeness of that restriction is required by Fujita vanishing. The final Serre twist may depend on \(L\).

For every rational \(u\in\mathcal U\), sufficiently divisible large multiples \(L=nu\) meet this hypothesis simultaneously for any fixed finite set of reflexive tensor sheaves.

## The fixed-index argument

Assume \(c_Y|_W=0\) and \(W^3\equiv0\). The singular-curve annihilation and singular Riemann–Roch calculation in [reflexive duality](general-reflexive-duality-selection.md#twisting-without-a-local-complete-intersection-hypothesis) use neither positive surface square nor numerical dimension two. They therefore give
\[
\chi(Y,\mathcal E_m\otimes L)=\chi(Y,\mathcal E_m),
\qquad
\chi(Y,\mathcal E_m^*\otimes L)=\chi(Y,\mathcal E_m^*)
\quad(L\in W).
\tag{SN11}
\]
Moreover,
\[
\chi(Y,\mathcal E_m)+\chi(Y,\mathcal E_m^*)
=d_m\ge0,
\tag{SN12}
\]
where \(d_m\) is the finite local Ext length.

Fix a symmetric degree for which (SN3) holds. For any rational \(u\in\mathcal U\), take \(L=nu\) sufficiently large and divisible for (SN10). The positive Euler characteristic in (SN11) then forces a nonzero section. The tensor-section descent on the smooth crepant source makes \(L\), hence \(u\), pseudoeffective. Rational points in the open cone \(\mathcal U\) span \(W\). Pull this rational pseudoeffective span to \(Z\), apply the existing small-fixed-part selection theorem, and transport the resulting rational nef span back to the original \(X\).

The envelope has dimension at least two. A positive sum of a finite spanning set of nonzero rational nef classes has numerical dimension two: all cubes are zero, while two independent square-zero nef classes have positive mixed intersection against an ample divisor. If a chosen summand already has positive square, the assertion is immediate. Let \(M\) be the total sum. On every curve contracted by its semiample morphism, all summand degrees vanish by nefness. Every class of \(W\), including \(\alpha\), then vanishes. This proves (SN4) and the fibration conclusion on the original model.

If a fixed \(d_m>0\), (SN12) forces (SN3). If either Euler characteristic is nonzero, the same equation ensures that one is positive. Conversely, failure of (SN3) for all \(m\) forces both indices and all \(d_m\) to vanish. By Gorenstein local duality a reflexive module on a threefold has only this possible failure of maximal Cohen–Macaulayness, so all the symmetric cotangent and tangent reflexive powers are then maximal Cohen–Macaulay.

## Remaining boundary

Fully null prime divisors are no longer an obstruction to forming a compatible canonical target for an attained irrational square-zero class. The target supplies an auxiliary surface-ample cone inside its rational envelope, even though the original class remains square-zero.

The fixed-index selector still requires an identically zero restricted cubic and a nonvanishing tensor index or local defect on that target. Smooth Euler-zero targets and canonical targets with all the displayed indices zero are not eliminated. In higher rational rank the restricted cubic may be nonzero; the existing actual norm-envelope examples prevent discarding that condition. A rational square-zero ray has a fibration by the accepted input already and needs no version of this irrational-ray contraction argument.

None of these deductions attains an originally non-nef movable ray, controls divergent wall energy, bounds primitive movable volume, or proves finiteness of all ordinary smooth models.
