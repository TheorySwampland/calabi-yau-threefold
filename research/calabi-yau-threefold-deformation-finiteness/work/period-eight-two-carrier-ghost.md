# Two four-conifold descendants force a square-zero eight-side bridge

Date: 2026-10-16. Batch 36. Consider the remaining C8 branch in the single-carrier table, and suppose its zero-outer root has two positive descendants. Then the branch has exactly a constant three-point root and two unsplit C4 MUM carriers. The exact bridge from the original MUM component to this root must be square zero of rank two with indefinite primitive form. A regular MUM bridge of either sign is impossible.

The square-zero bridge is not excluded here. Its two-dimensional kernel permits different invariant lines on the two sides of the infinite-order collar; the argument does not identify those lines.

## The two-carrier tree

Use the C8 row of the [single-carrier reduction](period-single-carrier-global-reduction.md#count-the-remaining-positions). The original MUM finite cluster is one constant three-point component with the original MUM, one original conifold, and the C8 attachment. The C8 branch has total degrees

\[
(A,B)=(1,3).
\tag{1}
\]

Suppose its root has zero outer arrow and two positive child branches. Each child contains at least four conifolds, so both contain exactly four. There are no conifolds left on the root or elsewhere between the root and these children. Stability makes the root three-pointed.

The [generic C4 theorem](period-four-conifold-generic-filter.md#filter-for-the-full-ten-puncture-family) makes each child an unsplit carrier with outer degree at most \(1/2\). Equation (1) forces both profiles to be

\[
(a_4,b_4)=(1/2,3/2).
\tag{2}
\]

Their middle degrees already exhaust (1), so the root has \(a=b=0\) and is constant. It sees two exact nodes \(B_1,B_2\) with scalar semisimple part \(-I\) and negative regular MUM logarithm. The opposite signs are retained on the absolutely irreducible C4 carriers.

Write \(C=\tau_v\) for the original conifold on the MUM component. With compatible peripheral orientations, the middle bridge and root relation are

\[
Q=T_nC,
\qquad Q B_1B_2=I.
\tag{3}
\]

Changing the based order conjugates the products and does not affect the argument.

## A scalar limit gives an exact unipotent flag

We use a simple integral character lemma. Suppose integral matrices \(U_{1,j},\ldots,U_{s,j}\in\operatorname{GL}_d(\mathbf Z)\) have a common real normalization in which every \(U_{i,j}\to I\). Then for all sufficiently large \(j\), their generated group is simultaneously upper unitriangular over \(\mathbf R\).

Here is a finite argument. Let \(\mathcal A_j\subseteq\operatorname{End}_{\mathbf R}(\mathbf R^d)\) be their unital generated algebra. Words of length at most \(d^2-1\) span \(\mathcal A_j\): the increasing word spaces strictly grow until they stabilize. For every such word \(W\),

\[
\operatorname{tr}\bigl((U_{i,j}-I)W_j\bigr)\longrightarrow0.
\tag{4}
\]

The traces are integers. There are finitely many words under consideration, so (4) is eventually exactly zero for all of them. Thus each \(U_{i,j}-I\) lies in the radical of the trace pairing on \(\mathcal A_j\).

For a real matrix algebra acting faithfully on a finite-dimensional real vector space, this trace radical is its Jacobson radical. Indeed, the trace factors through the semisimple quotient and is the sum of the traces on its simple constituents with positive multiplicities. On every real, complex, or quaternionic matrix factor that trace pairing is nondegenerate. The Jacobson radical itself has zero trace pairing because it is a nilpotent ideal. Consequently

\[
U_{i,j}-I\in\operatorname{rad}(\mathcal A_j).
\tag{5}
\]

The filtration by powers of this nilpotent ideal, refined to a full flag, has trivial action on every successive quotient. This proves the lemma. It requires only finitely many exact trace equalities, not convergence of an infinite set of words.

Apply it on the constant root to

\[
U_1=-B_1,\qquad U_2=-B_2.
\]

Both tend to \(I\): their limiting representations are unitary and their eigenvalues are all one. Hence they generate an exact unipotent group for sufficiently large sequence index. This group has a common real isotropic flag. One may construct it from a common fixed vector, then use the induced unipotent action on its symplectic quotient. Since both \(U_i\) are regular, this flag is their unique canonical flag. It is also preserved by \(Q=(U_1U_2)^{-1}\).

## The bridge normal form

The original MUM and the original conifold both tend to the identity in their constant component frame. Therefore \(Q=T_n\tau_v\to I\), and its integral characteristic polynomial is eventually \((X-1)^4\).

Use the original integral basis \((e_1,e_2,f_1,f_2)\) and write \(v=(x,y,z,t)\). The accepted [signed insertion identity](period-central-rank-one-content.md#signed-rank-one-insertion) gives

\[
\det(T_n\tau_v-I)=4n^2z^2,
\qquad
\operatorname{tr}(T_n\tau_v)=4+y^2\quad(z=0).
\]

Thus

\[
v=xe_1+tf_2,
\qquad
(Q-I)^3=4n^2(1-t^2)e_1e_1^tJ.
\tag{6}
\]

When \(t^2\ne1\), the operator \(Q\) is regular and has the same canonical line and Lagrangian as \(T_n\):

\[
\ell=\mathbf R e_1,
\qquad P=\langle e_1,f_2\rangle.
\tag{7}
\]

The common unipotent flag obtained above is then necessarily this flag, because a regular unipotent has a unique complete invariant flag. All three root matrices therefore preserve \(\ell\).

On the integral unimodular quotient

\[
\overline L=(\ell^\perp\cap\mathbf Z^4)/\mathbf Ze_1,
\]

the original MUM is \(\tau_{\bar f_2}^{-1}\) and the conifold is \(\tau_{\bar f_2}^{t^2}\). Hence

\[
\overline Q=\tau_{\bar f_2}^{t^2-1}.
\tag{8}
\]

For each negative regular MUM \(U_i\), the induced nontrivial quotient unipotent is positive, by the same primitive-form sign reversal used in the [central quotient theorem](period-central-mum-quotient.md). The common flag makes their directions equal. Integrality gives positive integer widths

\[
\overline U_i=\tau_{\bar f_2}^{m_i},
\qquad m_i\in\mathbf Z_{>0}.
\tag{9}
\]

The two scalar signs in (3) cancel. Restricting that relation to the quotient gives

\[
t^2-1+m_1+m_2=0,
\qquad
m_1+m_2=1-t^2\le1.
\tag{10}
\]

This contradicts \(m_1+m_2\ge2\). No sign assumption on the regular bridge \(Q\) was made.

## The remaining bridge

Consequently

\[
\boxed{t=\pm1.}
\tag{11}
\]

In this case \(Q-I\) is square zero of rank two, with indefinite primitive form, as in the [short-cluster boundary calculation](period-short-cluster-zero-root.md#the-actual-boundary-type). The scalar-limit lemma still supplies the common canonical flag of the two negative MUM carrier nodes on the constant root. It no longer forces that flag's line to be \(\mathbf Re_1\), because the bridge is no longer regular. Equation (8) therefore cannot be imposed on that root flag.

This is the precise residual possibility: two constant components are separated by an exact indefinite square-zero bridge, with a distinct pair of positive MUM C4 carriers attached on the C8 side. No comparison of their invariant lines across the infinite-order collar has been proved.

The new ingredient is the scalar integral-character lemma and its application to this root. The matrix identities are accepted earlier inputs; no old algebra certificate is rerun.
