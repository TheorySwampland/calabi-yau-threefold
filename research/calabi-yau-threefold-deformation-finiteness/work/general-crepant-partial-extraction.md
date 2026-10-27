# Rigidity of crepant models over a cotangent-MCM germ

Date: 2026-10-27. Status: a complete deduction from the local blowdown construction, local unobstructedness, and the cotangent Picard theorem, subject to independent mathematical review. The argument applies to any number of exceptional prime divisors. It does not assume finiteness of the general morphism between the deformation spaces of a resolution and its target.

## Result

Let \((X,x)\) be an isolated Gorenstein canonical complex threefold germ, and let

\[
f:Y\longrightarrow X
\tag{PE1}
\]

be a smooth projective crepant resolution. Write \(U=X\setminus\{x\}\), after choosing a sufficiently small representative. If

\[
\Omega_X^{[1]}\quad\text{is MCM},
\tag{PE2}
\]

then

\[
\boxed{H^1(Y,T_Y)=0.}
\tag{PE3}
\]

Here cohomology is understood on the germ of the resolution along its exceptional fiber, equivalently after sufficiently shrinking the Stein representative of \(X\). No assumption on higher cotangent tensors is used.

There is also a statement for a singular partial model. Fix \(X\) as above, retaining the existence of the smooth projective crepant resolution \(Y\), and assume that every holomorphic line bundle on \(U\) is torsion after shrinking. A proper normal crepant family of modifications

\[
F:\mathcal Z\longrightarrow X\times\Delta
\tag{PE4}
\]

which is an isomorphism over \(U\times\Delta\), and whose central model \(Z_0\to X\) is normal, projective, and crepant, is a product over \(X\) after shrinking:

\[
\boxed{\mathcal Z\simeq Z_0\times\Delta
\quad\text{over }X\times\Delta.}
\tag{PE5}
\]

The word crepant in (PE4) refers to the total modification: \(K_{\mathcal Z}=F^*K_{X\times\Delta}\). For an arbitrary deformation of a singular partial model this is a substantive condition. In contrast, the smooth-resolution deformation used to prove (PE3) is shown below to satisfy it automatically.

## Input from cotangent depth

Two previously established results give precisely the hypotheses used here. The [first-defect identity](general-canonical-defect-cost.md#the-first-defect-is-the-deformation-dimension) gives

\[
T^1_X=0,
\tag{PE6}
\]

and the [cotangent Picard theorem](general-cotangent-picard.md#result) gives

\[
\operatorname{Pic}_{\mathrm{hol}}(U)\otimes\mathbf Q=0
\tag{PE7}
\]

in the sense of germs. In particular \(X\) is analytically Q-factorial. The proof below uses the stronger holomorphic statement (PE7), not an identification between the analytic and completed class groups.

## Fixed crepant valuation

Let \(E_1,\ldots,E_r\) be the exceptional prime divisors of the fixed smooth crepant model \(Y\). The exceptional divisorial valuations of discrepancy zero over \(X\) are exactly

\[
v_i=\operatorname{ord}_{E_i},\qquad 1\leq i\leq r.
\tag{PE8}
\]

Indeed, properness gives a center on \(Y\) for every divisorial valuation over \(X\). Since \(K_Y=f^*K_X\), the discrepancy over \(Y\) equals that over \(X\). A valuation with center of codimension at least two on the smooth space \(Y\) has strictly positive discrepancy. Thus a discrepancy-zero valuation must already be a divisor on \(Y\).

Apply the same argument to

\[
f\times\operatorname{id}:Y\times\Delta\longrightarrow X\times\Delta.
\tag{PE9}
\]

Its source is smooth and crepant. Consequently every exceptional discrepancy-zero valuation over the product is one of

\[
w_i=\operatorname{ord}_{E_i\times\Delta}.
\tag{PE10}
\]

In particular there is no exceptional discrepancy-zero valuation supported only over \(X\times\{0\}\). Every exceptional prime divisor of a normal crepant modification (PE4) represents one of the fixed valuations (PE10). Some of these valuations may be unextracted on a singular partial model; this causes no problem in the section-algebra argument below.

## Extension of a polarization

We first prove that a family (PE4) has an actual relatively ample holomorphic line bundle. This avoids relying on formal extension alone.

Choose a relatively ample line bundle \(L_0\) on \(Z_0\to X\). Put \(p=(x,0)\) and \(K=F^{-1}(p)\). Because \(X\times\Delta\) is rational and \(\mathcal Z\) is canonical, hence rational, a resolution of \(\mathcal Z\) gives

\[
RF_*\mathcal O_{\mathcal Z}=\mathcal O_{X\times\Delta}.
\tag{PE11}
\]

To justify the use of canonical singularities here, crepancy implies that discrepancies over \(\mathcal Z\) agree with those over the canonical target. After restricting to a Stein neighborhood of \(p\), (PE11) gives

\[
H^1(\mathcal Z,\mathcal O_{\mathcal Z})
=H^2(\mathcal Z,\mathcal O_{\mathcal Z})=0.
\tag{PE12}
\]

[Proper base change in topology](https://stacks.math.columbia.edu/tag/09V6) identifies

\[
\varinjlim_{p\in W}
H^2(F^{-1}W,\mathbf Z)
\simeq H^2(K,\mathbf Z).
\tag{PE13}
\]

Thus \(c_1(L_0|_K)\) lifts to an integral class on \(\mathcal Z\) after shrinking. The exponential sequence and (PE12) give a holomorphic line bundle \(\mathcal L\) with this class. On \(Z_0\), the Chern classes of \(\mathcal L|_{Z_0}\) and \(L_0\) agree on \(K\). Applying (PE13) to \(Z_0\to X\) makes their difference zero on a smaller representative. The vanishing of \(H^1(Z_0,\mathcal O_{Z_0})\) then gives

\[
\mathcal L|_{Z_0}\simeq L_0.
\tag{PE14}
\]

Since \(\mathcal L|_K\) is ample, openness of relative ampleness for a fixed line bundle on a proper analytic map makes \(\mathcal L\) relatively ample after another shrink. This analytic statement is used explicitly in [Kollár, proof of Proposition 19, p. 9](https://arxiv.org/pdf/2105.06242#page=9). A formulation via relative negativity and relative embedding is given in [Colțoiu–Diederich–Joița, Lemma 1 and the discussion preceding Theorem 6](https://imar.ro/~cjoita/Papers/Coltoiu,Diederich,Joita-SingLocus.pdf#page=5).

All shrinking can be followed by restriction to a smaller product neighborhood \(V\times\Delta'\). We retain the notation \(X\times\Delta\).

## Exceptional divisor of the polarization

The space \(X\times\Delta\) is Cohen–Macaulay, and \(\{x\}\times\Delta\) has codimension three. Local cohomology, followed by Stein vanishing, gives

\[
H^1(U\times\Delta,\mathcal O)=0.
\tag{PE15}
\]

Restriction to the central slice induces an isomorphism on integral topological cohomology, since \(\Delta\) is contractible. By (PE7), some positive power of \(\mathcal L|_{U\times\{0\}}\) is trivial after shrinking. The exponential sequence and (PE15) therefore give

\[
\mathcal L^{\otimes N}|_{U\times\Delta}\simeq\mathcal O_{U\times\Delta}
\quad\text{for some }N>0.
\tag{PE16}
\]

An arbitrary punctured holomorphic trivialization need not visibly have finite-order poles along the exceptional set. We obtain a meromorphic trivialization from coherence instead. The sheaf

\[
\mathcal M=F_*\mathcal L^{\otimes N}
\tag{PE17}
\]

is coherent and torsion-free of rank one. Its reflexive hull is trivial: it restricts to \(\mathcal O\) over the complement of a codimension-three subset, and reflexive extension on a normal space is unique. Hence \(\mathcal M\) embeds in \(\mathcal O_{X\times\Delta}\). A local nonzero section of \(\mathcal M\), divided by its image in \(\mathcal O\), defines a meromorphic generator of \(\mathcal L^{\otimes N}\). These generators agree where both are defined. The generator is a unit over \(U\times\Delta\), so

\[
\mathcal L^{\otimes N}\simeq\mathcal O_{\mathcal Z}(B),
\qquad
B=\sum_{i\in I}b_i\mathcal E_i,
\tag{PE18}
\]

where \(B\) is Cartier, \(b_i\in\mathbf Z\), and \(\mathcal E_i\) represents \(w_i\). This uses only those valuations extracted on \(\mathcal Z\).

## Product section algebra

For a normal space, a meromorphic section of a divisorial sheaf is regular precisely when it has the required order at every prime divisor. Because the divisor in (PE18) is exceptional, regularity at every nonexceptional prime forces the underlying meromorphic function to be holomorphic on the normal base. Consequently

\[
F_*\mathcal L^{\otimes Nm}
=\left\{h\in\mathcal O_{X\times\Delta}:
w_i(h)+mb_i\geq0\text{ for }i\in I\right\}.
\tag{PE19}
\]

On the fixed smooth model \(Y\), put

\[
B_Y=\sum_{i\in I}b_iE_i,
\qquad
\mathcal I_m=f_*\mathcal O_Y(mB_Y).
\tag{PE20}
\]

For an omitted valuation \(v_j\), the coefficient in \(B_Y\) is zero. Its inequality \(v_j(h)\geq0\) is automatic for a holomorphic function on \(X\). Thus the right side of (PE19) is exactly the pushforward of \(\mathcal O_{Y\times\Delta}(m(B_Y\times\Delta))\). Flat base change for the fixed proper map \(f\), with \(p_X:X\times\Delta\to X\), gives

\[
F_*\mathcal L^{\otimes Nm}\simeq p_X^*\mathcal I_m.
\tag{PE21}
\]

These identifications are compatible with multiplication: both sides are identified with the same subsheaves of meromorphic functions. Therefore they identify the entire graded algebra, not only its individual terms.

Relative ampleness now recovers the source:

\[
\begin{aligned}
\mathcal Z
&\simeq\operatorname{Proj}_{X\times\Delta}
\bigoplus_{m\geq0}F_*\mathcal L^{\otimes Nm}\\
&\simeq
\left(\operatorname{Proj}_X\bigoplus_{m\geq0}\mathcal I_m\right)
\times\Delta.
\end{aligned}
\tag{PE22}
\]

The section algebra is locally finitely generated because \(\mathcal L\) is relatively ample; equivalently one can take a sufficiently high Veronese and a relative projective embedding. Restricting (PE22) to \(t=0\) identifies the first factor with \(Z_0\). This proves (PE5).

No identification of the extracted subset on the total space with a previously chosen subset on the central partial model was needed. The central model is recovered from the product section algebra itself.

## Smooth-resolution deformation

We now prove (PE3). The local blowdown construction gives a morphism from deformations of the resolution to deformations of the singularity; in the analytic setting at issue this is the construction used by [Friedman–Laza, p. 2](https://arxiv.org/pdf/2203.11738#page=2), citing Wahl. Its infinitesimal hypothesis is \(R^1f_*\mathcal O_Y=0\), supplied by rationality. A proper family of germs \((\mathcal Y,E)\to\Delta\) therefore blows down to a proper family of modifications of a deformation of \(X\).

Since \(T^1_X=0\), that target deformation is analytically trivial. After choosing the trivialization, the blowdown is

\[
F:\mathcal Y\longrightarrow X\times\Delta,
\qquad F_0=f.
\tag{PE23}
\]

The total space is smooth near the central fiber. We check total crepancy before applying the preceding result. Let \(\omega\) be a local generator of \(\omega_X\). Since \(X\times\Delta\) is canonical, the rational pullback

\[
F^*(\omega\wedge dt)
\tag{PE24}
\]

extends to a holomorphic top form on \(\mathcal Y\). The parameter \(t\) is a smooth local coordinate normal to the central fiber. By adjunction, division by \(dt\) and restriction to the central fiber gives \(f^*\omega\), which is nowhere zero by crepancy of \(f\). Thus the zero divisor of (PE24) misses the central fiber. Properness allows shrinking the target to remove the image of this zero divisor. The pullback is then nowhere zero, so \(F\) is crepant.

Over the smooth locus \(U\times\Delta\), this nonvanishing top Jacobian makes \(F\) a local biholomorphism. Properness and birationality make it an isomorphism there. Thus (PE23) satisfies the hypotheses of the product statement, and every actual disc deformation of \(Y\) is trivial.

Finally, [Gross, Proposition 3.4](https://arxiv.org/pdf/alg-geom/9506022#page=24) says that the local deformation space of a crepant resolution of an isolated rational Gorenstein threefold singularity is smooth. In particular every tangent vector in \(H^1(Y,T_Y)\) integrates to an analytic disc in a semiuniversal deformation germ. Every such disc has just been shown to be a product. Its Kodaira–Spencer class is zero, proving (PE3).

This last use of unobstructedness is essential: triviality of actual reduced families alone would not rule out infinitesimal deformations supported on a nonreduced deformation space.

## Good exceptional boundary

Suppose additionally that the reduced exceptional fiber \(E=\bigcup_iE_i\) is a simple normal crossing divisor. Then all the surfaces \(E_i\) and all connected double curves are rational, and

\[
H^3(E,\mathbf Q)=0.
\tag{PE25}
\]

First, [Friedman–Laza, Theorem 2.6(ii),(v)](https://arxiv.org/pdf/2203.11738#page=7) and (PE3) give

\[
0=H^0(E,\mathcal T^1_E)
\simeq\bigoplus_iH^1(E_i,\omega_{E_i}).
\tag{PE26}
\]

Serre duality gives \(q(E_i)=0\).

Next choose an \(f\)-ample line bundle. By (PE7), a positive power is the line bundle of an exceptional Cartier divisor. The negativity lemma makes its negative an effective exceptional divisor \(Z=\sum_i z_iE_i\), and every coefficient is positive. Indeed, if a coefficient were zero, a general curve on that exceptional surface would have nonnegative intersection with the remaining effective divisor, contradicting ampleness of \(-Z\). Thus

\[
z_i>0,
\qquad -Z\text{ is }f\text{-ample}.
\tag{PE27}
\]

Adjunction on \(E_i\) gives

\[
Z|_{E_i}=z_iK_{E_i}+\sum_{j\ne i}z_j(E_j|_{E_i}),
\tag{PE28}
\]

which is antiample. Intersecting with an ample class on \(E_i\) shows that \(K_{E_i}\) is not pseudoeffective. The classification of smooth projective surfaces makes \(E_i\) ruled, and \(q(E_i)=0\) makes it rational.

The restriction isomorphism in [Friedman–Laza, Proposition 3.1(ii)](https://arxiv.org/pdf/2203.11738#page=10) now gives \(H^1(E_i\cap E_j,\mathcal O)=0\), so every connected double curve is rational. Proposition 3.1(iv) gives the surjectivity of

\[
\bigoplus_iH^2(E_i,\mathbf Q)
\longrightarrow
\bigoplus_{i<j}H^2(E_i\cap E_j,\mathbf Q).
\tag{PE29}
\]

The Mayer–Vietoris spectral sequence for the SNC divisor now proves (PE25): the possible degree-three contributions from the surfaces, double curves, and triple points all vanish. This conclusion is restricted to a crepant model whose exceptional boundary is already good. Blowing up a general boundary to make it SNC need not preserve crepancy.

## Partial extraction and remaining obstruction

A singular one-prime partial extraction can exist when the original smooth crepant resolution has several prime divisors. The unextracted crepant valuations then have centers inside its canonical singular locus. The product theorem applies to actual crepant deformations of this partial model over the fixed target, and proves that those deformations cannot change the model.

It does not prove \(T^1_{Z_0}=0\). An infinitesimal deformation of the singular partial model may be obstructed, may fail to preserve total crepancy, or may not occur in a family of modifications of the fixed target. Likewise, the theorem does not produce a smoothing of the partial model or a logarithmic extension of the punctured tangent connection.

For the all-Schur-MCM problem, (PE3) and (PE25) exclude deformation directions and odd cohomology that could otherwise occur on the exceptional geometry. They leave the main quotient-detection problem open: a rigid configuration of rational exceptional components can still have several crepant valuations. Neither vanishing of \(H^3(E,\mathbf Q)\) nor rigidity by itself supplies a tilting object, an ordinary derived algebra model, or a finite Jacobian differential detector.

The proof has not used the general finiteness question raised in [Friedman–Laza, Remark 2.7(i)](https://arxiv.org/pdf/2203.11738#page=9). Its replacement is the explicit product section algebra over a fixed target with torsion punctured Picard group, followed by Gross's local unobstructedness only for the smooth resolution.

Continuation on 2026-10-27: [rigid hypersurface quotients](general-cotangent-rigid-hyperquotient.md) show that this rigidity does not force a quotient singularity. The [higher symmetric detector](general-cotangent-hypersurface-detector.md) detects every singular finite hypersurface cover. With an actual algebraic tangent connection and an entire crepant fiber that is SNC without triple points, the [good-tree theorem](general-cotangent-tree-quotient.md) now proves quotient uniformization through weighted stack contractions.
