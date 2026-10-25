# Nodal cotangent selection on a nonquotient target

Date: 2026-10-23. Status: a rational-selection theorem on nodal canonical targets using their actual cotangent sheaf, including the Euler-zero smooth-source case. An explicit isolated terminal \(cA_4\) germ prevents extending the projective-bundle vanishing proof to every cDV singularity. The new deductions await independent review. Unrestricted deformation finiteness remains unresolved.

Continuation: [adjoint singular selection](general-adjoint-singular-selection.md) uses the Grauert–Riemenschneider adjoint ideal to remove the log-canonicity requirement on the auxiliary cotangent projectivization. It covers isolated hypersurface targets with either nonzero virtual Euler sign, and locally complete intersection targets of local embedding codimension at most two with negative virtual Euler number, allowing singular curves and crepant exceptional divisors. The ample-section and stated Euler hypotheses remain required.

## Result

Let \(Y\) be a projective normal threefold with only ordinary double points, \(K_Y\simeq\mathcal O_Y\), and a smooth strict projective Calabi–Yau small crepant resolution

\[
f:X\longrightarrow Y.
\]

Let \(n\) be the number of nodes. Write

\[
c_Y(D)=c_2(X)f^*D,
\qquad
\eta_{\rm vir}=c_3(X)-2n.
\tag{1}
\]

Let \(\beta\ne0\) be nef of numerical dimension two with \(c_Y(\beta)=0\), and let \(W\) be its minimal rational linear envelope. Assume that \(\beta|_S\) is ample for a general sufficiently ample Cartier surface \(S\subset Y\), chosen to avoid the nodes.

**Theorem.** If

\[
\eta_{\rm vir}<0,
\tag{2}
\]

then rational nef Chern-zero classes span \(W\). Every selected class annihilates every \(\beta\)-null curve. Pullback preserves all constraints from preceding smooth null flops. If \(\beta^2W=0\), the selected nonzero rational class gives a fibration under the accepted numerical-semiampleness input, and that fibration transports through the entire preceding null-flop history.

In particular, if \(c_3(X)=0\) and \(n>0\), condition (2) is automatic. No quotient chart or cubic-zero hypothesis on \(W\) is needed. Tangency is used only for the nonbig, hence fibered, endpoint.

The new ingredient is that \(\mathbb P(\Omega_Y^1)\) has canonical singularities even over a node. Its cotangent Euler characteristic has the positive correction \(2nB_m\) when the smooth source has Euler characteristic zero. This replaces the smooth-orbifold mechanism of [stratified selection](general-stratified-orbifold-selection.md).

The companion [terminal deformation theorem](general-terminal-deformation-selection.md) uses this nodal result to handle every isolated Gorenstein terminal target with a smooth small crepant resolution and negative virtual Euler number. Namikawa's projective nodal deformation and specialization of the rational pseudoeffective span bypass failure of log canonicity of the original cotangent projectivization. The direct vanishing theorem below keeps its stated local hypotheses.

The later [normalized Grassmannian theorem](general-nodal-grassmann-selection.md) supplies the opposite sign and a positive normalization correction at virtual Euler number zero. It gives the same rational nef span on every nonempty nodal target in this setup, without an Euler condition. The cotangent argument below remains the negative-sign part of that proof.

## The actual symmetric cotangent sheaf

At a node, choose analytic coordinates with

\[
R=\mathbb C[[x_1,x_2,x_3,x_4]]/(q),
\qquad q=x_1^2+x_2^2+x_3^2+x_4^2.
\]

For \(m\ge1\), put \(M_m=\operatorname{Sym}^m\Omega_Y^1\). The cotangent presentation gives

\[
0\longrightarrow
R^{\binom{m+2}{3}}
\xrightarrow{\ \cdot dq\ }
R^{\binom{m+3}{3}}
\longrightarrow M_m\longrightarrow0.
\tag{3}
\]

The first map is injective: it is multiplication by a nonzero linear polynomial in a polynomial ring over the domain \(R\). Thus \(M_m\) has depth two at the node and is locally free elsewhere. Its torsion, if any, would be supported at the node and would contradict positive depth. It is therefore reflexive.

The resolution also identifies its perfect class with the symmetric power of the virtual cotangent class. In a global regular embedding, the corresponding symmetric Koszul resolutions give the same class; locally they reduce to (3) after cancelling the smooth conormal directions. Hence locally complete intersection Riemann–Roch applies to the actual sheaf \(M_m\), not merely a proposed virtual replacement.

Let \(j:Y_{\rm reg}\hookrightarrow Y\). Smallness of \(f\), together with Hartogs extension for a vector bundle across codimension two in smooth \(X\), gives

\[
f_*\operatorname{Sym}^m\Omega_X^1
=j_*\operatorname{Sym}^m\Omega_{Y_{\rm reg}}^1
=M_m.
\tag{4}
\]

Consequently

\[
H^0(Y,M_m\otimes L)
=H^0(X,\operatorname{Sym}^m\Omega_X^1\otimes f^*L).
\tag{5}
\]

The established [tensor-section obstruction](general-orbifold-euler-selection.md#a-tensor-section-forces-pseudoeffectivity-downstairs) therefore implies that a nonzero section forces \(L\) pseudoeffective. Here no exceptional pole correction is needed: the exceptional locus is a union of curves. The trivial volume form identifies \(\Omega_X^1\) with \(\bigwedge^2T_X\), so the same quotient-determinant argument applies to cotangent tensors.

## Canonical singularities of the projectivized cotangent sheaf

Let

\[
\pi:P=\mathbb P(\Omega_Y^1)\longrightarrow Y,
\qquad \xi=c_1(\mathcal O_P(1)).
\]

Locally over the node, \(P\) is the incidence complete intersection

\[
q(x)=0,\qquad \sum_{i=1}^4x_iv_i=0
\quad\text{in }\mathbb A^4\times\mathbb P^3.
\tag{6}
\]

In the chart \(v_4=1\), eliminate \(x_4\). With \(x=(x_1,x_2,x_3)^t\) and \(v=(v_1,v_2,v_3)^t\), the remaining equation is

\[
x^t(I+vv^t)x=0.
\tag{7}
\]

The determinant is \(1+v^tv\). Where it is nonzero, the germ is a transverse \(A_1\) surface times a smooth threefold. On the smooth divisor \(1+v^tv=0\), the quadratic matrix has rank two. Splitting its nondegenerate part analytically gives

\[
uv+s z^2=0
\quad\text{times a smooth surface}.
\tag{8}
\]

This threefold hypersurface is normal and toric, and its canonical divisor is Cartier. A normal Gorenstein toric affine variety has canonical singularities: on a toric resolution, the discrepancy of a primitive new ray is its integral height above the canonical height-one hyperplane, minus one, and is nonnegative. Thus (8) is canonical. The four projective charts cover \(P\), so \(P\) is normal Gorenstein and canonical everywhere.

Adjunction in a projective bundle presentation of the cotangent sequence gives

\[
K_P\simeq\mathcal O_P(-3).
\tag{9}
\]

There is no additional divisor over a node. Indeed the node fiber is \(\mathbb P^3\), of codimension two in the fivefold \(P\). The same formula follows directly from the regular-embedding presentation: subtracting the conormal determinant leaves \(\det\Omega_Y^{\rm vir}=K_Y\), which is trivial.

For all \(m\ge0\),

\[
\pi_*\mathcal O_P(m)=M_m,
\qquad R^i\pi_*\mathcal O_P(m)=0\quad(i>0).
\tag{10}
\]

Near a node this follows from the exact sequence cutting (6) as a relative degree-one hypersurface in \(\mathbb P^3_Y\). Both \(\mathcal O(m)\) and \(\mathcal O(m-1)\) have no positive relative cohomology for \(m\ge0\). Away from the nodes it is the ordinary projective-bundle calculation.

## Vanishing for a growing symmetric degree

Suppose Cartier classes and positive integers satisfy

\[
L_j=t_j\beta+\delta_j,\quad t_j\to\infty,
\quad \delta_j\text{ bounded},\qquad m_j=o(t_j).
\tag{11}
\]

Then

\[
H^i(Y,M_{m_j}\otimes L_j)=0
\quad(i\ge2,\ j\gg0).
\tag{12}
\]

To prove this, let \(H=[S]\). Choose fixed positive integers \(a,b\) so that \(\xi+a\pi^*H\) and all \(\delta_j+bH\) are ample, and set

\[
g_j=a(m_j+3)+b.
\]

By (9), the adjoint difference for \(m_j\xi+\pi^*(L_j+g_jH)\) is ample. Kawamata–Viehweg vanishing on the canonical fivefold \(P\), followed by (10), gives all positive-degree vanishings after this twist; one may use [Fujino, Theorem 1.2](https://www.math.kyoto-u.ac.jp/~fujino/memo-on-kv2.pdf).

The surface \(S\) avoids the nodes, so \(\Omega_Y^1|_S\) is a rank-three bundle of trivial determinant. Its projective bundle has canonical class \(-3\xi+\pi^*H\). Since \(\beta|_S\) is ample and \(m_j=o(t_j)\), the class \((L_j-a(m_j+3)H)|_S\) is ample for large \(j\). The same vanishing calculation therefore kills every positive cohomology group of the layers

\[
M_{m_j}|_S\otimes(L_j+kH),\qquad1\le k\le g_j.
\]

The exact sequence for the thickened Cartier divisor \(g_jS\) now proves (12). Reflexivity gives the required injectivity before restriction; all the layers lie away from the singularities.

## The virtual Euler correction

The isolated Milnor-class formula and Chern–Schwartz–MacPherson functoriality give

\[
\begin{aligned}
c^{\rm vir}(Y)\cap[Y]
 &=c_{\rm SM}(Y)-\sum_{p\in\operatorname{Sing}Y}[p],\\
f_*\bigl(c(T_X)\cap[X]\bigr)
 &=c_{\rm SM}(Y)+\sum_{p\in\operatorname{Sing}Y}[p].
\end{aligned}
\tag{13}
\]

For the first sign, the three-dimensional nodal Milnor fiber is homotopy equivalent to \(S^3\), with reduced Euler characteristic \(-1\). For the second, a small-resolution fiber is \(\mathbb P^1\), with Euler characteristic two. These are local defect formulas; a global smoothing is not assumed. The Milnor sign is explicit in [Maxim, Proposition 4.1, equations (4.9)–(4.10)](https://people.math.wisc.edu/~lmaxim/Milnor.pdf#page=7); the intrinsic locally complete intersection class and signed convention are described in [Aluffi, equation (1.2) and Corollary 2.6](https://arxiv.org/pdf/1805.11116).

In particular,

\[
c_2^{\rm vir}(Y)=f_*c_2(X),
\qquad
\int_Yc_3^{\rm vir}(Y)=c_3(X)-2n=\eta_{\rm vir}.
\tag{14}
\]

Put

\[
r_m=\binom{m+2}{2},
\qquad
B_m=\frac{m(m+3)(2m+3)}{120}.
\]

The rank-three symmetric-power character computation, applied to the perfect class in (3), and locally complete intersection Riemann–Roch give the exact formula

\[
\boxed{
\frac{\chi(Y,M_m\otimes L)}{r_m}
=\frac{L^3}{6}
+\frac{1-m(m+3)}{12}\,c_2^{\rm vir}(Y)L
-B_m\eta_{\rm vir}.
}
\tag{15}
\]

All classes in \(W\) annihilate the rational functional \(c_2^{\rm vir}(Y)\). If \(c_3(X)=0\), (15) therefore has the positive term \(+2nB_m\). Already \(\chi(Y,\Omega_Y^1)=n\), whereas \(\chi(X,\Omega_X^1)=0\).

## Rational selection

Let \(W_0\) be the rational span of rational pseudoeffective classes in \(W\). Suppose it is proper. Minimality of \(W\) implies \(\beta\notin W_0\), so bounded-error Cartier lattice rounding gives (11) with \(L_j\notin W_0\). These classes are not pseudoeffective.

Choose \(m_j=\lfloor t_j^{3/4}\rfloor\). Equations (5) and (12) show that only degree-one cohomology can remain, so \(\chi(Y,M_{m_j}\otimes L_j)\le0\). Formula (15) gives

\[
\frac{L_j^3}{6}+B_{m_j}|\eta_{\rm vir}|\le0.
\tag{16}
\]

But \(\beta^3=0\) implies \(L_j^3=O(t_j^2)\), while the positive term has order \(t_j^{9/4}\). This is impossible. Rational pseudoeffective classes therefore span \(W\).

Pullback through the small morphism and the established integral small-fixed-part argument give a spanning collection of rational nef classes on \(X\). They lie in \(f^*W\), so they descend nef to \(Y\). Minimality of the rational envelope makes every member annihilate every \(\beta\)-null curve. The [retained-constraint transport argument](general-orbifold-euler-selection.md#smooth-selection-and-retained-null-constraint) supplies the rest of the theorem. No dual-sheaf vanishing has entered the proof.

## Why the dual shortcut is different

Let \(F_m=M_m^*\). Dualizing (3) produces a finite-length local sheaf

\[
\mathcal E_m=\mathcal Ext^1(M_m,\mathcal O_Y).
\]

Its length at each node is positive; for \(m=1\) it is one. If that local length is \(\ell_m\), global Gorenstein duality gives

\[
\chi(Y,F_m\otimes L)
+\chi(Y,M_m\otimes L^{-1})=n\ell_m.
\tag{17}
\]

The local-to-global Ext sequence also contains the nonzero term \(H^0(\mathcal E_m)\) between the relevant first and second cohomology groups. Thus (17) cannot be paired with an assumed ordinary Serre-duality vanishing for \(F_m\). The direct cotangent proof avoids this obstruction.

As a separate exact consequence of (4), (15), and the one-dimensional resolution fibers,

\[
\operatorname{length}R^1f_*\operatorname{Sym}^m\Omega_X^1
=2nr_mB_m
=n\left[\binom{m+4}{5}+\binom{m+3}{5}\right].
\tag{18}
\]

This identifies the positive nodal correction geometrically. It does not imply that the analogous tangent higher direct image vanishes.

## The general cotangent criterion

The same proof has a precise extension. Allow arbitrary isolated hypersurface singularities on \(Y\), retain the smooth small crepant resolution and the ample-section hypothesis, and assume

\[
\mathbb P(\Omega_Y^1)\text{ is log canonical},
\qquad
\int_Yc_3^{\rm vir}(Y)<0.
\tag{18a}
\]

Then all conclusions of the rational-selection theorem still hold. The local symmetric cotangent resolution, reflexivity, small-resolution section transfer, projective direct-image calculation and adjunction are unchanged. All adjoint differences used in the vanishing proof are ample. Thus canonical singularities can be weakened to log canonical singularities by [Fujino's Kodaira vanishing theorem, Theorem 1.2](https://www.math.kyoto-u.ac.jp/~fujino/KodairaForSLC.pdf).

The virtual Euler number is computable without a global smoothing:

\[
\int_Yc_3^{\rm vir}(Y)
=c_3(X)-\sum_{p\in\operatorname{Sing}Y}
\bigl(\mu_p+e(f^{-1}(p))-1\bigr),
\tag{18b}
\]

where \(\mu_p\) is the hypersurface Milnor number. The two local defects in (13) give this formula directly. Nodes satisfy the projectivized-cotangent hypothesis by (7)–(8), so their case is unconditional within the stated setup. The next calculation shows that the log-canonical hypothesis in (18a) cannot simply be suppressed for all isolated cDV singularities.

## An actual obstruction beyond nodes

The projectivized cotangent space need not even be log canonical for an isolated terminal cDV threefold. Take the isolated \(cA_4\) germ

\[
Y_5=\{xy+z^5+t^5=0\}\subset\mathbb A^4.
\tag{19}
\]

A general hyperplane section is of type \(A_4\), so this is an actual isolated terminal cDV germ. In the projective cotangent chart \(v_x=1\), write \(a=v_y\), \(b=v_z\), \(c=v_t\), and restrict to \(a\ne0\). The derivative equation eliminates \(y\). Completing the square in \(x\) gives

\[
-aX^2+z^5+t^5+
\frac{25}{4a}(bz^4+ct^4)^2=0.
\tag{20}
\]

Blow up the smooth center \(X=z=t=0\) with primitive normal weights \((5,2,2)\), leaving \(a,b,c\) as parameters. The equation has weighted order ten; the squared derivative term has larger weight. The leading form \(-aX^2+z^5+t^5\) is irreducible over the generic parameter field, so the exceptional intersection is an actual prime divisor. Its discrepancy is

\[
5+2+2-1-10=-2.
\tag{21}
\]

Thus \(\mathbb P(\Omega_{Y_5}^1)\) is not log canonical. This is a failure of the proposed general singularity hypothesis, not a proof that the desired cohomology vanishing itself fails.

The theorem consequently covers nodal targets with negative virtual Euler number, including every nonempty nodal target whose smooth small resolution has Euler characteristic zero, and the more general targets satisfying (18a). The separate [terminal deformation argument](general-terminal-deformation-selection.md) extends rational selection to every isolated Gorenstein terminal target in the stated setup, bypassing the failure of log canonicity of its original cotangent projectivization. Virtual Euler number of the opposite sign, failure of the ample-section hypothesis and attainment of an appropriate target remain outside these arguments. The original unrestricted finiteness problem is unchanged.
