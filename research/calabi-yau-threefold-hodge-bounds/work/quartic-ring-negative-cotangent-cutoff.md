# A quartic-ring cutoff in every Chern range

Date: 2026-10-25. Status: a new full-ring Koszul cancellation, pending separate mathematical review. The actual minimum selector's quartic generation and mixed parameter sequence improve its relation bound from twelve to eight and give a first-syzygy bound of twelve. These are absolute cutoffs for the full singular cone, without a bound on the number of quadratic, cubic, or quartic generators.

## Result

Let \(R\) be a connected graded complex Cohen–Macaulay Gorenstein algebra with \(a(R)=0\). Assume that it has a homogeneous regular system of parameters of weights \((1,1,2,2)\), is generated in weights at most four, and that its degree-one quotient by the parameters is nonzero. Then, for its minimal weighted polynomial presentation \(R=P/I\),

$$
\boxed{
I\text{ is generated in weights at most }8,\qquad
\operatorname{Tor}_2^P(R,\mathbf C)_j=0\quad(j\ge13).
}
\tag{1}
$$

Consequently its actual cotangent cohomology satisfies

$$
\boxed{
T_R^1(-m)=0\quad(m\ge9),\qquad
T_R^2(-m)=0\quad(m\ge13).
}
\tag{2}
$$

The [all-Chern quartic-ring interface](low-chern-quartic-ring-interface.md) supplies these hypotheses for the full section ring of the actual minimum selector with \(H^3\ge730\), independently of the negative Chern gap or its canonical moving defect. In particular, (2) concerns the full singular affine cone, not only tangent classes coming from a smooth resolution.

Under the established canonical ample-model and intrinsic extension hypotheses, every nonzero actual tangent of weight \(-7\) or \(-8\) therefore integrates and gives

$$
\boxed{q^3H^3\le V_4\qquad(q=7,8).}
\tag{3}
$$

There is no assertion that either tangent space is nonzero.

In the actual minimum-selector range \(V\ge137\), \(0\le c\le2V+24\), the separately established [ordinary-cotangent HN theorem](cdv-full-cone-negative-tangent-vanishing.md#result) already gives the stronger tangent cutoff \(T_R^1(-m)=0\) for \(m\ge7\), without a finite-base hypothesis. Thus the new obstruction cutoff in (2) is the relevant improvement in the present low-Chern branch; its weights seven and eight are empty. The automatic integration statement (3) remains valid under its more general algebraic hypotheses.

## Two multiplication identities in the Artin quotient

Let \(Q\) be the quotient by the parameter sequence. Gorenstein duality and \(a(R)=0\) make it an Artin Gorenstein algebra with one-dimensional socle \(Q_6\), and \(Q_j=0\) for \(j>6\).

Write \(U_j\) for the polynomial-variable space of weight \(j\), \(1\le j\le4\). The same variables generate \(Q\), though some parameter variables may now have zero image. Choose a linear combination \(\ell\in U_1\) whose image in \(Q_1\) is nonzero. Perfectness of the socle pairing gives

$$
Q_6=\ell Q_5.
\tag{4}
$$

Every monomial of weight five in variables of weights at most four has a factor of weight one or two. Indeed, its possible largest factor has weight four, three, two, or one; a weight-four factor leaves a linear factor, and a weight-three factor leaves either a quadratic or two linear factors. Consequently

$$
Q_5=U_1Q_4+U_2Q_3.
\tag{5}
$$

These two identities require no bound on the dimensions of the spaces \(U_j\).

## The two highest equation terms vanish

Use the weighted Koszul complex

$$
K_\bullet=Q\otimes\bigwedge^\bullet(U_1\oplus U_2\oplus U_3\oplus U_4).
$$

Its homology is \(\operatorname{Tor}^P_\bullet(Q,\mathbf C)\). Denote an exterior variable by \([u]\).

The highest possible weight in \(K_1\) is ten. Its weight-ten part is \(Q_6\otimes U_4\). If \(a\in Q_5\) and \(w\in U_4\), then

$$
\partial(a[\ell]\wedge[w])
=\ell a[w]-wa[\ell]=\ell a[w],
$$

because \(wa\in Q_9=0\). Equation (4) therefore makes the entire weight-ten part a boundary.

In weight nine,

$$
(K_1)_9=(Q_5\otimes U_4)\oplus(Q_6\otimes U_3).
$$

The second summand is a boundary by the same argument. For the first, use (5). If \(x\in U_1\), \(b\in Q_4\), \(y\in U_2\), \(c\in Q_3\), and \(w\in U_4\), then

$$
\partial(b[x]\wedge[w])=xb[w],\qquad
\partial(c[y]\wedge[w])=yc[w],
$$

since the omitted products have weights eight and seven. Thus the entire weight-nine part is also a boundary. All these elements are cycles because their Koszul differential lands above the socle. It follows that

$$
\operatorname{Tor}_1^P(Q,\mathbf C)_j=0\qquad(j\ge9).
\tag{6}
$$

## The two highest first-syzygy terms vanish

The highest possible weight in \(K_2\) is fourteen. Its weight-fourteen part is \(Q_6\otimes\bigwedge^2U_4\). Each element is a boundary of

$$
a[\ell]\wedge[w]\wedge[w'],\qquad a\in Q_5,\quad w,w'\in U_4,
$$

using (4); the two unwanted products lie above degree six.

In weight thirteen,

$$
(K_2)_{13}
=(Q_5\otimes\bigwedge^2U_4)
\oplus(Q_6\otimes(U_3\wedge U_4)).
$$

For the second summand, use \(a[\ell]\wedge[z]\wedge[w]\) with \(a\in Q_5\), \(z\in U_3\), and \(w\in U_4\). Its only nonzero differential term is \(\ell a[z]\wedge[w]\).

For the first summand, write its coefficient as in (5). The elements

$$
b[x]\wedge[w]\wedge[w'],\qquad
c[y]\wedge[w]\wedge[w']
$$

have boundaries \(xb[w]\wedge[w']\) and \(yc[w]\wedge[w']\), respectively. Their other coefficients again lie in degrees eight or seven. The introduced factor has smaller weight than the two quartic factors, so no repeated-variable wedge is used. A repeated pair of quartic factors is already zero.

Hence

$$
\operatorname{Tor}_2^P(Q,\mathbf C)_j=0\qquad(j\ge13).
\tag{7}
$$

This is the same mechanism as the earlier [cubic-ring cancellation](finite-base-cone-high-weight-koszul-cancellation.md), with the socle and generator weights both increased by one. It uses the actual all-Chern quotient, rather than carrying over the earlier finite-base hypotheses.

## Passage to the actual ring

Tensor a minimal \(P\)-free resolution of \(R\) with the Koszul complex on the four homogeneous parameters. Regularity on \(R\) makes the total complex a resolution of \(Q\). All differential entries have positive weight, so it remains minimal. Thus \(\operatorname{Tor}_i^P(R,\mathbf C)\) is a graded direct summand of \(\operatorname{Tor}_i^P(Q,\mathbf C)\), as in the [weighted Tor argument](section-ring-negative-cotangent-degree-bound.md#a-sharper-bound-from-a-weighted-koszul-complex). Equations (6)–(7) prove (1).

The [absolute cotangent presentation](section-ring-negative-cotangent-degree-bound.md#passage-to-the-full-cotangent-cohomology) computes \(T_R^1\) from equation values and \(T_R^2\) from homomorphisms on first syzygies modulo equation Koszul syzygies, modulo relation-cochain boundaries. The source modules are generated in weights at most eight and twelve, respectively. A map of weight \(-m\) must vanish when each generating value has negative weight. This proves (2); no local complete intersection hypothesis on the cone is needed.

## The remaining integration window

For a tangent of weight \(-q\), its order-\(n\) obstruction has weight \(-nq\). Therefore the only potentially nonzero obstruction orders are

| Initial weight | Remaining obstruction order |
| --- | --- |
| \(q=7,8\) | None |
| \(q=5,6\) | \(n=2\) |
| \(q=4\) | \(n=2,3\) |
| \(q=3\) | \(n=2,3,4\) |
| \(q=2\) | \(n=2,\ldots,6\) |
| \(q=1\) | \(n=2,\ldots,12\) |

The [intrinsic higher-weight integration theorem](nef-big-negative-weight-extension-integration.md#a-higher-weight-direction) supplies algebraization and the canonical Gorenstein Fano extension when these obstructions vanish. This proves (3). For \(q=5,6\), only a primary quadratic zero is needed; for example the strict inequality
\(\dim T_R^1(-q)>\dim T_R^2(-2q)\) suffices over \(\mathbf C\).

The bound applies even when the canonical fixed part has curves and its defect grows with the negative Chern gap. It does not bound the dimensions of the surviving cotangent groups, imply the finite-base constant-detection theorems in this larger scope, or produce a negative tangent.

## The very low ratio has the opposite tangent behaviour

The accepted full-cone HN criterion is \(c<m\delta-\delta^2/V\), with \(\delta=r-3=(2V+c-36)/12\). In particular, for an actual minimum with \(V\ge730\) and \(c\le V/8\), one has \(V/6-3\le\delta<V/2\), and

$$
\delta-\frac{\delta^2}{V}-c
\ge\frac{5V}{36}-2-\frac9V-\frac V8
=\frac V{72}-2-\frac9V>0.
$$

Hence that independent theorem gives

$$
\boxed{
V\ge730,\quad c\le V/8
\quad\Longrightarrow\quad T_R^1(-m)=0\quad(m\ge1).
}
\tag{8}
$$

This is a conditional vanishing theorem for sources in the indicated numerical range, not an assertion that such minimum selectors exist. It shows why small Chern ratio alone cannot be used as a positive-tangent production argument there. The actual canonical-section extension still exists; the [first-jet alternative](canonical-section-first-jet-and-finite-window.md) then makes its surface-cone first jet nontrivial rather than providing a negative tangent of the threefold cone.
