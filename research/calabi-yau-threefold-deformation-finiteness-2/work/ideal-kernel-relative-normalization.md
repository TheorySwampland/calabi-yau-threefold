# Relative theta normalization and vertical support

Author: Lacia. Date: 2026-10-28. Status: a full vertical-support bound and an exact source-fibration criterion for the actual theta twist; new deductions await independent mathematical review. Frozen predecessor notes are unchanged.

## Result

Retain the actual no-common-point genus-two ideal-kernel sector of the [degree-selection packet](ideal-kernel-degree-selection.md). The parameter threefold has the established bounded abelian-surface fibration

\[
f:Y\longrightarrow\mathbf P^1,
\qquad H^2F\le d^2/2,
\qquad d\le K,
\tag{R1}
\]

while the theta parameter gives a rational quotient \(g:X\dashrightarrow\mathbf P^1\) on the original source.

**Theorem.** Every actual point sheaf whose full divisorial support is vertical for \(f\) belongs to one bounded family in the original target frame. This includes arbitrary passive, reducible and nonreduced support, without a regular full tangent section or a supplied nef shift.

Consequently, if \(g\) extends to a morphism on every source under consideration, their whole point families are bounded and they meet only finitely many of the exact smooth projective deformation classes of the input problem.

There is also an exact categorical characterization of that extra hypothesis. Put

\[
L=\mathcal O_Y(-F),\qquad
\Psi=T_L\circ\Theta.
\tag{R2}
\]

Then the following global conditions are equivalent:

* The quotient \(g\) extends on the original \(X\).
* Every full divisorial support \(S_x\) is vertical.
* Every actual point transform \(\Psi(\mathcal O_x)\) is a coherent sheaf.
* Every actual point transform \(\Psi(\mathcal O_x)\) has support strictly smaller than \(Y\).

In this case \(\Psi\) is represented by a flat sheaf on \(X\times Y\) scheme-theoretically supported on \(X\times_{\mathbf P^1}Y\). The implication from the source fibration to all-point coherence uses the complete theta family and full orthogonality; it does not follow just from ordinary coherence.

The source fibration has not been proved automatic. If a horizontal \(S_x\) occurs, the actual normalized point object is a genuine complex with full support on \(Y\). Thus the ordinary relative theta transform does not remove the remaining horizontal case.

## The original object and its complete charge

The supplied equivalence is

\[
\Theta=\Phi_{I_{\mathcal Z}}^{X\to Y},
\qquad p:\mathcal Z\to X,
\quad e:\mathcal Z\to Y.
\tag{R3}
\]

Both factors are smooth strict projective Calabi–Yau threefolds. The map \(e\) is flat with connected reduced nodal curve fibers and smooth general fiber. There is no common source point, and the generic transposed fiber is smooth and geometrically integral. In the quotient branch its ordinary curve \(D\) is a principal theta curve on a smooth abelian fiber, so

\[
g(D)=2,\qquad HD=d,\qquad
P_D(n)=dn-1.
\tag{R4}
\]

Every original point transform \(M_x=\Theta(\mathcal O_x)\) is a sheaf. The retained [full special-object structure](source-point-object.md#the-torsion-line-and-its-nef-companion) gives

\[
0\longrightarrow i_*T\longrightarrow M_x
\longrightarrow I_C(-S)\longrightarrow0,
\qquad
T=\omega_S\otimes\lambda^{-1},
\tag{R5}
\]

where \(S=S_x\) is the full effective Cartier divisorial fiber, \(C\) is the full residual lci curve, and \(\lambda\) is nef on every integral curve of the full scheme \(S\). These are the actual endpoints, including all multiplicities and residual components contained in \(S\). The case \(S=0\) is allowed.

The Chern character is constant in the point family. Write \(\gamma=[D]\), so \(\operatorname{ch}_2(M_x)=-\gamma\). Cartier-immersion Riemann–Roch and \(\omega_S=\mathcal O_S(S)\) give

\[
\begin{aligned}
\operatorname{ch}_2(i_*T)
&=i_*c_1(T)-\frac12S^2
=\frac12S^2-i_*c_1(\lambda),\\
\operatorname{ch}_2(I_C(-S))
&=\frac12S^2-[C].
\end{aligned}
\tag{R6}
\]

Thus the full identity is

\[
\boxed{
H\,i_*c_1(\lambda)+HC=d+HS^2.
}
\tag{R7}
\]

Nefness and effectivity make both terms on the left nonnegative. In particular

\[
HS^2\ge-d\ge-K.
\tag{R8}
\]

Equation (R7) is the [whole-support Chern identity](point-object-moduli.md#all-noncommon-sheaves-are-bounded), now used before bounding \(S\). Its validity does not require writing \(T\) as the negative of an effective tangent curve.

## Orthogonality removes every whole fiber

The [theta-twist calculation](ideal-kernel-theta-twist.md#orthogonality-excludes-an-effective-whole-fiber-part) gives, for every \(x\),

\[
\boxed{H^0(Y,\mathcal O_Y(S_x-F))=0.}
\tag{R9}
\]

The argument is short and uses the full point family. Choose an ordinary \(x'\ne x\). The actual containment \(D_{x'}\subset F_b\) gives a sheaf injection

\[
L\hookrightarrow M_{x'}=I_{D_{x'}}.
\]

Full faithfulness makes \(\operatorname{Hom}(M_x,M_{x'})=0\), hence \(\operatorname{Hom}(M_x,L)=0\). From (R5), absence of maps from torsion to a line bundle and extension across the codimension-two \(C\) identify this last group with \(H^0(\mathcal O_Y(S-F))\).

In particular, no effective decomposition \(S\ge F_b\) is possible for any full fiber, since every \(F_b\) is linearly equivalent to \(F\). This removes the null direction of the fiber intersection form. It is stronger here than merely bounding how many whole fibers can be extracted.

## The negative fiber form bounds every vertical coefficient

Assume \(S\) is vertical. On each fiber meeting it write

\[
F_b=\sum_{i=1}^{r_b}m_iP_i,
\qquad S_b=\sum_{i=1}^{r_b}n_iP_i,
\qquad Q_{ij}=HP_iP_j.
\tag{R10}
\]

Zero coefficients \(n_i\) are retained. The [bounded-pencil theorem](ideal-kernel-genus-two-quotient.md#the-fiber-pencil-and-the-null-prime-are-bounded) bounds all these component families, multiplicity vectors and intersection matrices. It also bounds the number of singular fibers. The intersection matrix is negative semidefinite with kernel \(\mathbf R(m_i)\); every proper principal submatrix is negative definite. These are the fiber-intersection statements on a general smooth hyperplane surface, whose fiber curves are connected.

Different fibers are disjoint, so

\[
HS^2=\sum_b n_b^{\mathsf T}Q_bn_b\le0.
\tag{R11}
\]

Combining (R8) and (R11),

\[
\boxed{
0\le -n_b^{\mathsf T}Q_bn_b\le d\le K
\quad\text{for every }b.
}
\tag{R12}
\]

By (R9), each vector has an index \(j\) with \(n_j<m_j\). Set

\[
t=\frac{n_j}{m_j}\in[0,1),
\qquad u=n-tm,
\qquad u_j=0.
\tag{R13}
\]

If \(r_b\ge2\), delete row and column \(j\), calling the resulting negative-definite matrix \(Q'\). Since \(Qm=0\),

\[
u_{\ne j}^{\mathsf T}(-Q')u_{\ne j}
=-n^{\mathsf T}Qn\le K.
\tag{R14}
\]

Only finitely many such matrices occur. Their positive least eigenvalues have a positive common lower bound \(\delta\). Hence

\[
|u_i|\le\sqrt{K/\delta},
\qquad
0\le n_i<m_i+\sqrt{K/\delta}.
\tag{R15}
\]

For a one-component fiber, the anchor alone says \(0\le n_1<m_1\). In particular a reduced irreducible fiber contributes nothing to \(S\). All components that can contribute therefore occur among the boundedly many bad fibers. Their degrees and multiplicities are bounded, and (R15) bounds every coefficient. It follows that

\[
\boxed{H^2S\le R(K,\mathscr Y,H)}
\tag{R16}
\]

for one constant in the supplied bounded target frame.

This argument includes passive components and their repeated layers. It uses neither a regular tangent curve on \(S\) nor nefness of \(S+qH\). The energy in (R12) comes directly from the original nef line \(\lambda\), so there is no replacement of that line by a divided tangent line.

## From support to the whole vertical point family

The support bound retains the original Cartier schemes: on a smooth ambient threefold an effective divisor is determined by its prime cycle with multiplicities. The bounded component family and (R15) therefore bound \(S\) itself.

Moreover, (R7) and (R11) give the stronger numerical estimates

\[
0\le H\,i_*c_1(\lambda)\le d,
\qquad 0\le HC\le d.
\tag{R17}
\]

The [nef-line boundedness lemma](point-object-moduli.md#nef-line-bundles-on-bounded-cartier-surfaces) applies to these full bounded Cartier surfaces. Its integral-prime proof uses Hodge index, bounded canonical degree and Simpson boundedness; its finite filtration by repeated prime divisors retains every nonreduced layer. It follows that \(i_*\lambda\) is bounded. Cartier duality then bounds the actual torsion endpoint

\[
i_*T\simeq\mathcal Ext_Y^1(i_*\lambda,\mathcal O_Y).
\tag{R18}
\]

The point polynomial is

\[
P_{M_x}(n)=P_{\mathcal O_Y}(n)-dn+1.
\tag{R19}
\]

Consequently (R5) leaves only finitely many polynomials for \(I_C(-S)\). This quotient is a subsheaf of the bounded line bundle \(\mathcal O_Y(-S)\). Relative Quot schemes bound its full residual quotient and ideal, including contained residual curves; finite-type relative extension spaces then bound the middle sheaves \(M_x\).

This is the proof of the [whole-support completion](point-object-moduli.md#all-noncommon-sheaves-are-bounded), used with genus parameter \(b=1\). Its argument requires the bounded target, finite point polynomial, actual sequence (R5), nefness of \(\lambda\), and bounded \(S\). It does not use a common point. Thus the conclusion applies to every actual vertical point sheaf in the present sector, even if its source also has other horizontal supports.

When all supports are vertical, this bounds the whole point family. The retained [relative-generator realization theorem](../../calabi-yau-threefold-deformation-finiteness/work/general-relative-generator-finiteness.md) then gives finiteness for the exact source deformation relation. No stability of the normalized special objects is needed for this conclusion.

## The source pencil and the actual relative transform

The [source-pencil companion](ideal-kernel-source-pencil.md) proves the global equivalence stated at the start. The geometric part identifies precisely what extension of the rational quotient means here.

Let \(\Gamma\subset X\times\mathbf P^1\) be the closure of the graph of \(g\). The actual incidence gives a proper dominant map

\[
(p,f\circ e):\mathcal Z\longrightarrow\Gamma.
\tag{R20}
\]

If \(g\) is undefined at \(x\), the graph fiber over \(x\) is all of \(\mathbf P^1\). Every fiber of (R20) has dimension at least one, since the dimensions of source and target are four and three. Thus some component of \(\mathcal Z_x\) has dimension at least two and dominates the base. The no-common-point assumption excludes a three-dimensional fiber. This component is a horizontal prime of the full \(S_x\).

Conversely, when \(g\) is a morphism, equality \(g\circ p=f\circ e\) holds on the full integral incidence by equality on its ordinary dense open. Every transposed fiber, and hence every \(S_x\), lies in the corresponding \(f\)-fiber. This proves

\[
\boxed{g\text{ extends on }X\quad\Longleftrightarrow\quad
S_x\text{ is vertical for every }x.}
\tag{R21}
\]

For the categorical statement define the actual perfect complex and convolution

\[
\begin{gathered}
\mathcal A=R\pi_{X*}
\bigl(I_{\mathcal Z}\otimes\pi_Y^*\mathcal O_Y(F)\bigr),\\
\mathcal Q=\operatorname{Cone}\!\left(
\pi_X^*\mathcal A\otimes\pi_Y^*L
\longrightarrow I_{\mathcal Z}\right).
\end{gathered}
\tag{R22}
\]

The [full theta-twist calculation](ideal-kernel-theta-twist.md#the-convolution-retains-every-special-point) identifies \(\Phi_{\mathcal Q}=\Psi\) and \(\mathcal Q_x=\Psi(\mathcal O_x)\) for every point. Ordinary points satisfy

\[
\operatorname{RHom}(L,I_D)=\mathbf C[0],
\qquad
\mathcal Q_x=i_*\mathcal O_{F_b}(-D).
\tag{R23}
\]

At any point, the exact cone cohomology shows that \(\mathcal Q_x\) has support strictly smaller than \(Y\) if and only if

\[
H^0(M_x(F))=\mathbf C,
\quad H^1(M_x(F))=H^2(M_x(F))=0,
\quad L\longrightarrow M_x\text{ has rank one}.
\tag{R24}
\]

These are also exactly the conditions making \(\mathcal Q_x\) a coherent sheaf. The natural ideal augmentation makes this sheaf annihilated by the equation of one full fiber, retaining the torsion in (R5).

Globally, (R24) says that \(\mathcal A\) is a line bundle and its natural map

\[
\mathcal A\longrightarrow
H^0(Y,\mathcal O_Y(F))\otimes\mathcal O_X
\simeq\mathcal O_X^{\oplus2}
\tag{R25}
\]

has no zero on any fiber. This supplies the morphism \(g\) and the graph-supported sheaf kernel. Without assuming coherence, the kernel of \(\mathcal O_X^{\oplus2}\to p_*e^*\mathcal O_Y(F)\) is the line \(\mathcal H^0(\mathcal A)\), and its two dual sections give the original rational pencil. Higher cohomology of \(\mathcal A\) and pencil base points cannot be discarded from (R22).

The converse uses more than this pencil description. If \(g\) is a morphism, a general original source fiber is itself abelian. Its theta parameter map is a birational morphism between abelian surfaces, hence an isomorphism, and the complete actual incidence is the universal theta divisor. Therefore its point transforms run through all \(\operatorname{Pic}^0\)-twists of a negative theta line on the corresponding \(Y\)-fiber. That complete family spans the fiber derived category by the abelian Fourier–Mukai equivalence.

For any other source point, full orthogonality makes the derived restriction of its transformed object to that general fiber zero. Varying the general fiber excludes support equal to all of \(Y\). The pointwise dichotomy (R24) now forces coherence at every point, including points over singular fibers. The [source-pencil proof](ideal-kernel-source-pencil.md) retains the Cartier incidence, spanning-family and adjunction steps. This proves the remaining equivalences without assuming that generic coherence is closed.

## The horizontal case is still an actual source problem

If \(S_x\) is horizontal, then \(H^0(\mathcal O_Y(F-S_x))=0\), because every effective divisor in \(|F|\) is a full fiber. Hence every degree-zero evaluation in (R22) lands in the torsion of \(M_x\), and (R24) fails. The exact cone has at least two nonzero cohomology sheaves of positive rank. Its support is the whole target.

Thus a relative moduli space of coherent sheaves on the fibers cannot contain the actual full normalized point family in this case. Choosing a stable or perverse compactification, or replacing the source by a birational model carrying the fibration, would be additional work. One must still relate that model to the original source and control the resulting models for the exact deformation relation. Finiteness of models over a supplied base does not by itself include a source whose quotient is only rational.

No autoequivalence fixing the ordinary point objects is asserted geometric. Nor is a global example with horizontal support constructed here. A horizontal section flop is a possible mechanism to investigate, but a complete eligible ideal kernel and nodal incidence would have to be verified before it could establish such an example.

The new support theorem removes the regular-section and nef-shift conditions from the entire vertical sector. The remaining bounded-degree genus-two problem is therefore the original-source horizontal case, equivalently failure of extension in (R21). Uniform ordinary-degree selection and universal production of the initial eligible kernel remain separate open inputs to unrestricted Calabi–Yau deformation finiteness.
