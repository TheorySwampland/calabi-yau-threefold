# Two short MUM clusters force zero outer energy at the branch root

Date: 2026-10-16. Batch 36. In the \(K=1,\ k=8\) and \(K=2,\ k=7\) rows of the [single-carrier reduction](period-single-carrier-global-reduction.md#count-the-remaining-positions), the boundary component of the positive conifold branch has zero outer energy. All outer energy occurs deeper inside that branch. These statements restrict the roots; they do not exclude the two whole branches.

The new input is that every original conifold on the constant original-MUM finite cluster lies exactly in the original MUM's canonical Lagrangian. The argument uses common cluster frames and integral traces. No frame comparison is made across the infinite-order edge attaching the positive branch.

## Disappearance in the constant finite cluster

Write \(r=1\) for the eight-conifold row and \(r=2\) for the seven-conifold row. The original MUM cluster \(\mathcal M\) has only the following external ends:

\[
T_n,\quad C_1,\ldots,C_r,\quad B_{9-r},
\qquad C_i=\tau_{v_i}.
\tag{1}
\]

Each \(C_i\) is an original positive primitive conifold after integral symplectic transport. The cluster is entirely constant by the [MUM-cluster theorem](period-single-carrier-global-reduction.md#the-original-mum-cluster-is-constant). Its components are joined through exact finite-order edges. The [finite-neck comparison](period-finite-neck-image.md#bounded-relative-normalization) therefore supplies bounded relative normalizations along the cluster, including when the \(K=2\) cluster has two components.

Choose geometric paths through these component cores and finite collars and put their based peripheral matrices in one common frame. Every original peripheral is unipotent. Its pure constant component limit lies in the compact stabilizer of a polarized flag, where a unipotent element must be the identity. Bounded relative conjugacies preserve this convergence. Consequently

\[
T_n\longrightarrow I,\qquad C_i\longrightarrow I
\quad\text{in one common real frame.}
\tag{2}
\]

The paths can be chosen in the finite cluster; no uncontrolled transport across the remaining infinite collar is involved. Integral changes of marking affect the displayed representatives by integral symplectic conjugacy and leave all trace assertions below invariant.

Cutting along the cluster's external boundaries gives its actual genus-zero relation. After ordering the original markings and choosing the based loops, the positive branch sees an integrally symplectically conjugate copy of

\[
A_{9-r}=B_{9-r}^{-1}=T_nC_1\cdots C_r.
\tag{3}
\]

Equation (2) already shows that this boundary tends to the identity in the cluster frame. Its integral characteristic polynomial is therefore eventually \((X-1)^4\). A stronger conclusion follows by applying the same observation separately to each word \(T_nC_i\).

## Every cluster conifold lies in the canonical Lagrangian

Use the original matrix and conventions

\[
J=\begin{pmatrix}0&I_2\\-I_2&0\end{pmatrix},
\qquad S=-J,
\qquad \tau_v=I+vv^tJ,
\qquad
T_n=
\begin{pmatrix}
1&0&0&-2n\\
0&1&-2n&0\\
0&0&1&0\\
0&1&-2n&1
\end{pmatrix}.
\tag{4}
\]

For \(v_i=(x_i,y_i,z_i,t_i)^t\), (2) implies that \(T_nC_i\to I\). All its characteristic coefficients are integers, so \(T_nC_i\) is eventually exactly unipotent. The accepted [one-conifold insertion identities](period-central-rank-one-content.md#signed-rank-one-insertion), with coefficient one, give

\[
\det(T_nC_i-I)=4n^2z_i^2,
\qquad
\operatorname{tr}(T_nC_i)=4+y_i^2\quad\text{when }z_i=0.
\tag{5}
\]

Thus

\[
\boxed{v_i=x_ie_1+t_if_2\in P:=\operatorname{span}(e_1,f_2),
\qquad x_i,t_i\in\mathbf Z,\qquad\gcd(x_i,t_i)=1.}
\tag{6}
\]

This localization does not require the boundary root to be irreducible or positive. It uses disappearance of the original matrices inside the constant cluster. In particular, the two conifold factors in the seven-conifold case commute exactly.

The companion [two-trace proof](period-constant-cluster-conifold-flag.md) obtains (6) using only \(\operatorname{tr}(T_nC_i)\) and \(\operatorname{tr}(T_n^2C_i)\). The [orthogonal two-conifold theorem](period-tc2-constant-cluster.md#orthogonal-two-conifold-theorem) gives a more general algebraic formulation of the resulting type obstruction and records why a statement about unrestricted positive factors would fail.

## The actual boundary type

Put

\[
q=\sum_{i=1}^r t_i^2,\qquad
h=\sum_{i=1}^r x_it_i,\qquad
p=\sum_{i=1}^r x_i^2.
\tag{7}
\]

The factors in (6) commute. The accepted [two-factor normal form](period-tc2-positive-mum.md#cubic-calculation-and-sufficiency), also valid with one factor omitted, gives

\[
A_{9-r}=
\begin{pmatrix}
1&2nq-h&p-2nh&-2n\\
0&1&-2n&0\\
0&0&1&0\\
0&1-q&h-2n&1
\end{pmatrix}.
\tag{8}
\]

Its characteristic polynomial is \((X-1)^4\), and

\[
(A_{9-r}-I)^3=4n^2(1-q)e_1e_1^tJ.
\tag{9}
\]

Because \(q\) is a nonnegative integer, the exhaustive possibilities are

| Integral sum \(q\) | Exact boundary type | Primitive datum |
| --- | --- | --- |
| \(q=0\) | Positive regular MUM | Cubic content \(4n^2\) |
| \(q=1\) | Square-zero rank two | Nonzero inertia \((1,1)\) |
| \(q\ge2\) | Negative regular MUM | Cubic content \(4n^2(q-1)\) |

For the middle row, the displacement in (8) has square zero and rank two. The principal submatrix of \(S(A_{9-r}-I)\) on coordinates \(f_1,f_2\) is

\[
\begin{pmatrix}p-2nh&-2n\\-2n&0\end{pmatrix},
\qquad \det=-4n^2<0.
\tag{10}
\]

Its nonzero primitive form is therefore indefinite. For \(q=0\), every \(t_i=0\), and primitivity forces \(v_i=\pm e_1\). In particular

\[
A_{9-r}=T_n\tau_{e_1}^{\,r},\qquad
(A_{9-r}-I)^3=4n^2e_1e_1^tJ.
\tag{11}
\]

## A positive root cannot retain any row

Suppose the boundary component of either positive branch has positive outer energy. The [global irreducibility conclusion](period-single-carrier-global-reduction.md#every-positive-component-is-absolutely-irreducible) makes its limiting rank-four representation absolutely irreducible. The [carrier lattice lemma](period-carrier-lattice-compactness.md#rank-and-jordan-retention) then retains the exact real symplectic Jordan type and primitive sign of its peripheral matrix (3).

The [pure CY nilpotent criterion](period-node-sign.md#nilpotent-criterion) excludes the indefinite square-zero row and the negative regular row. A pure square-zero rank-two boundary requires negative definite primitive form; a pure regular MUM boundary requires positive cubic primitive form. Only \(q=0\) remains.

Normalize the root component and choose sixteen fixed words \(W_{i,j}\) in its component generators whose limiting matrices span \(\operatorname{End}(\mathbf R^4)\). The words and its peripheral matrix \(A_j\) are bounded in this frame. Set

\[
D_j=(A_j-I)^3\ne0.
\tag{12}
\]

Equation (11) implies, in the transported original lattice,

\[
\operatorname{tr}(D_jW_{i,j})\in4n_j^2\mathbf Z.
\tag{13}
\]

These traces are bounded. As \(n_j\to\infty\), they are eventually all zero. The actual sixteen word matrices remain a basis, so the trace pairing forces \(D_j=0\), contradicting (12).

We have proved

\[
\boxed{
 a_{\mathrm{root}(C^8)}=0\quad(K=1,r=1),
 \qquad
 a_{\mathrm{root}(C^7)}=0\quad(K=2,r=2).
}
\tag{14}
\]

The common cluster frame in (2) and the irreducible root frame used for (12) are distinct. Only conjugacy-invariant algebra and the integral divisor in (13) pass between them. No bounded comparison across their infinite-order attaching edge is assumed.

## Remaining scope

Both positive branches still have total profile \((a,b)=(1,3)\). Equation (14) puts their outer energy strictly below the boundary component. Zero outer energy need not make a root constant. In the seven-conifold row, every component outside the MUM cluster has zero defect, so its root satisfies \(b=\kappa/2>0\) and carries a nonconstant middle factor.

The exact boundary matrices in the table have displacement rank at least two. A pure zero-outer component permits only rank at most one for a unipotent peripheral. Thus some boundary rank must be lost in its normalization. The carrier retention theorem does not apply to this reducible root, and the present proof does not exclude that loss.

A further tree argument is required to control the smaller positive branches beneath these roots. No conclusion about the other six rows of the single-carrier table is asserted. The application uses accepted insertion and normal-form identities; no earlier certificate was rerun.
