# A nef limit on one marked blowup

Date: 2026-10-16. Status: a complete transfer lemma for the remaining sequential two-plus-one boundary problem. It realizes the limiting divisor as a nef real divisor on one smooth projective threefold. It does not prove rationality or semiampleness of that divisor.

## Marked family

Let \(T\) be an irreducible complex variety and let
\[
\pi:\mathcal Y\longrightarrow T
\]
be a smooth projective family. Let \(\mathcal L_1,\ldots,\mathcal L_r\) be line bundles on \(\mathcal Y\). For \(a=(a_1,\ldots,a_r)\in\mathbb R^r\), write
\[
D_t(a)=\sum_{\nu=1}^r a_\nu c_1(\mathcal L_\nu|_{\mathcal Y_t}).
\tag{1}
\]

Assume there are points \(t_i\in T(\mathbb C)\) and vectors \(a_i\to a_0\) for which \(D_{t_i}(a_i)\) is ample.

**Transfer lemma.** There is a point \(t_*\in T(\mathbb C)\) such that \(D_{t_*}(a_0)\) is nef. More precisely, there are rational vectors \(b_i\to a_0\) for which every \(D_{t_*}(b_i)\) is ample.

This assertion does not require the points \(t_i\) to be dense in \(T\), and does not require constancy of the entire Néron–Severi lattice.

## Proof

The ample cone in the real numerical divisor space of each fiber is open. Therefore choose \(b_i\in\mathbb Q^r\), with \(\|b_i-a_i\|<1/i\), such that \(D_{t_i}(b_i)\) is ample.

Choose a positive integer \(m_i\) clearing the denominators of \(b_i\). The class \(m_iD_t(b_i)\) is represented by the restriction of the globally defined line bundle
\[
\mathcal M_i=\bigotimes_{\nu=1}^r
\mathcal L_\nu^{\otimes m_i b_{i,\nu}}.
\tag{2}
\]
Its fiberwise ample locus
\[
U_i=\{t\in T:\mathcal M_i|_{\mathcal Y_t}\text{ is ample}\}
\tag{3}
\]
is open and contains \(t_i\). The openness follows from [Stacks Project, Lemma 37.50.3, Tag 0D2S](https://stacks.math.columbia.edu/tag/0D2S). Since \(T\) is irreducible, each \(U_i\) is dense.

The countable intersection \(\bigcap_iU_i(\mathbb C)\) is nonempty. For example, choose a closed analytic ball inside a coordinate neighborhood of the smooth locus of \(T\). Each proper algebraic closed subset \(T\setminus U_i\) meets this ball in a nowhere dense closed subset. The Baire theorem gives a point outside their union. A zero-dimensional irreducible \(T\) is immediate.

Choose \(t_*\) in that intersection. Then every \(D_{t_*}(b_i)\) is ample. For any integral curve \(\Gamma\subset\mathcal Y_{t_*}\),
\[
D_{t_*}(a_0)\Gamma
=\lim_i D_{t_*}(b_i)\Gamma\ge0.
\tag{4}
\]
Thus \(D_{t_*}(a_0)\) is nef.

The same choice can preserve any additional countable list of marked rational divisor classes which are each ample on at least one fiber of this irreducible family. Add their nonempty ample loci to the intersection above. The additional coefficient vectors need not be bounded or converge. In particular, if an escape argument supplies rational ample lifts \(T_i\) on the original fibers, the fixed fiber can be chosen so that all their marked classes \(T_i\) are ample at once, while \(D_0\) is nef. This preserves the numerical inputs needed for a Riemann–Roch argument using that whole sequence.

## Application to the sequential format

Fix the first local intersection data in the sequential two-center format. The original Picard-rank-one Fano threefolds, their smooth anticanonical K3 surfaces, and the two ordered curves with these fixed Hilbert polynomials are parametrized by finitely many algebraic families. After the standard finite stratification into smooth families of marked ordered blowups, these families carry the global divisor classes
\[
J,\qquad E_1,\qquad E_2,\qquad S=J-E_1-E_2.
\tag{5}
\]
Here the exceptional classes use the total-transform convention. Requiring that the intermediate first blowup be Fano is an open condition and can be incorporated into the parameter space.

Given a sequence of such blocks, pass to an infinite subsequence in one irreducible stratum. Suppose its normalized ample divisors have coefficients
\[
D_i=J-p_iE_1-q_iE_2,\qquad
(p_i,q_i)\longrightarrow(p,q).
\tag{6}
\]
The transfer lemma produces one member \(Y_*\) of the same marked family on which
\[
D_0=J-pE_1-qE_2
\tag{7}
\]
is actually nef.

All intersection polynomials in the marked classes have the prescribed values on this family. Consequently, any coefficient identity already established for the limit transfers unchanged to \(Y_*\). In the residual negative-normal case these identities are
\[
S=-K_{Y_*},\qquad
n=S|_S,\qquad n^2=k<0,
\qquad f=D_0|_S\ne0,
\tag{8}
\]
and
\[
f^2=nf=0,\qquad
D_0^3=0,\qquad
D_0^2=\lambda D_0S
\quad\text{in }N_1(Y_*)_{\mathbb R},
\qquad\lambda>0.
\tag{9}
\]
The last equality can be checked against the marked divisor basis: a smooth Picard-rank-one Fano followed by two smooth connected curve blowups has Picard rank three.

In particular,
\[
D_0^2J=\lambda fJ>0,\qquad D_0^3=0.
\tag{10}
\]
Thus the nef divisor \(D_0\) has numerical dimension two. Its restriction \(f\) is nef on the fixed K3 surface \(S\). The fixed-fiber statement is stronger than merely having a limiting cubic tensor of ample divisors on varying threefolds.

## Remaining issue

The transfer gives no rationality statement for the ray \(\mathbb R_{\ge0}f\), and no semiampleness statement for \(D_0\). Neither conclusion follows just from nefness and numerical dimension two.

In the present boundary configuration,
\[
(D_0+tS)^3=kt^3<0
\qquad(t>0),
\tag{11}
\]
because all three mixed terms vanish by (9). Hence \(D_0+tS=D_0-tK_{Y_*}\) is not nef. This rules out a direct application of the usual nef-and-big adjoint hypothesis along this particular perturbation.

If a suitable geometric theorem forces the nef class to descend through a morphism to a surface, the K3 restriction provides a further obstruction. Namely, suppose
\[
D_0=\varphi^*A,\qquad
\varphi:Y_*\longrightarrow B,\qquad \dim B=2,
\tag{12}
\]
where \(A\) is an ample real divisor on the projective surface \(B\). Since \(D_0^2S=0\), the surface \(S\) cannot dominate \(B\). Its image is a curve, because \(f\ne0\). After Stein factorization of \(\varphi|_S\), the class \(f\) is a positive real multiple of a fiber class. Therefore its ray is rational.

This conditional observation excludes an irrational \(f\) once such a morphism is obtained. Producing that morphism is not asserted by the transfer lemma. In the sequential escape problem, the remaining irrational class is instead excluded by combining the [anticanonical section-growth argument](k3-anticanonical-section-volume.md) with the [Mori obstruction](k3-irrational-boundary-mori-obstruction.md).
