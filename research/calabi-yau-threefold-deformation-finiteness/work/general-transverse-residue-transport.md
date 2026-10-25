# Transverse residue transport and specialization

Date: 2026-10-25. Status: an exact ordinary-flop residue-debt formula, strict compensation for arbitrary compatible plane-branch product singularities, and a specialization principle for simultaneous flop families. The product hypothesis is explicit; no general bound for arbitrary transverse residue debt or automatic extension of a prescribed divisor to a deformation of a flop is claimed. These deductions await independent mathematical review. The full canonical selector and unrestricted deformation finiteness remain unresolved.

Continuation: [normal translation](general-normal-translation-compensation.md) removes the compatible-product restriction for ordinary flops with center not contained in the reduced divisor: specialization pays the entire old residue debt, with no restriction on its contacts. The local construction needs no global divisor deformation and gives compensation, without asserting strictness for arbitrary residue contact. Contained centers meeting noncentral residue and unrestricted nonordinary histories remain unresolved.

## Result

Use the intrinsic logarithmic class from the [discriminant construction](general-log-discriminant-compensation.md):
\[
\Theta_E=c_2(X)+\frac23E^2-[Z_E],
\qquad
Z_E=[\mathcal G_E^{**}/\mathcal G_E]_2,
\qquad
\mathcal G_E=\Omega_X^1+\mathcal O_X\frac{df}{f}.
\tag{TR1}
\]
Here \(X\) is a smooth projective Calabi–Yau threefold and \(E\) is reduced. The cycle \(Z_E\) is effective and is supported in the singular locus of \(E\).

Consider a directed ordinary flop with center \(C\), assume \(C\not\subset E\), and put
\[
k=EC\ge0,
\qquad P C=-\delta<0,
\qquad P^+C^+=\delta.
\tag{TR2}
\]
The old residue cycle is now permitted to meet \(C\). Its exact contribution is measured by a nonnegative intersection number \(m_C(Z_E)\) on the common blow-up. If \(z_+\) is the coefficient of \(C^+\) in \(Z_{E^+}\), then
\[
\boxed{
\Theta_EP-\Theta_{E^+}P^+
=\delta\left(2-\frac23k^2+z_+-m_C(Z_E)\right).
}
\tag{TR3}
\]
Thus the previous residue-avoidance hypothesis removes a genuine old-cycle term. Merely bounding \(z_+\) in terms of \(k\) does not pay that term.

There is a general class of transverse contacts for which it is paid strictly. Suppose, in a standard Atiyah chart with coordinates \((t,x,y)\), that
\[
C=\{x=y=0\},
\qquad
E=\{f(t,y)=0\},
\tag{TR4}
\]
where \(f\) defines an arbitrary irreducible plane-curve germ, is independent of \(x\), and all of \(E\cap C\) lies at \(t=0\). Let
\[
k=\operatorname{ord}_t f(t,0).
\]
For \(k\ge2\), the compensation factor in (TR3) satisfies
\[
\boxed{
2-\frac23k^2+z_+-m_C(Z_E)
>\frac{k^2-9k+24}{12}>0.
}
\tag{TR5}
\]
In particular, this includes singular product divisors whose old residue curve meets the flop center. The plane branch may have arbitrary Puiseux complexity and arbitrary analytic moduli. The assertion is not restricted to a list of singularity types.

A separate family result extends monotonicity to any simultaneous flop family with ordinary general fiber and exceptional specialization defects of the residue cycles. Its exact hypothesis and proof are given below. The standard deformation theorem for a smooth threefold flop alone does not supply the required family of the prescribed divisor.

## The old residue debt

Let
\[
p:W\longrightarrow X,
\qquad q:W\longrightarrow X^+
\]
be the common blow-up, with exceptional quadric \(Q\). Since \(C\not\subset E\), it is not a component of \(Z_E\). Write \(\widetilde Z_E\) for the strict transform of that cycle and define
\[
m_C(Z_E):=Q\widetilde Z_E\ge0.
\tag{TR6}
\]
For a possibly singular irreducible residue curve \(\Gamma\), its contribution can equivalently be computed on its normalization: it is the total vanishing order of the ideal of \(C\) pulled back to that normalization, multiplied by the coefficient of \(\Gamma\) in \(Z_E\). This definition includes tangential contacts and does not require an intersection product of two curves on the threefold.

The divisor transform satisfies
\[
q^*P^+=p^*P+(PC)Q=p^*P-\delta Q.
\tag{TR7}
\]
For every old residue component, intersecting (TR7) with its strict transform gives
\[
P^+Z_E^{\mathrm{str}}=PZ_E-\delta m_C(Z_E).
\tag{TR8}
\]
The two pole sheaves agree on the common open set away from the flop loci. Therefore, as codimension-two cycles,
\[
Z_{E^+}=Z_E^{\mathrm{str}}+z_+[C^+].
\]
Consequently
\[
P^+Z_{E^+}-PZ_E
=\delta\bigl(z_+-m_C(Z_E)\bigr).
\tag{TR9}
\]
Combine this with the ordinary flop formulas
\[
c_2(X^+)P^+-c_2(X)P=-2\delta,
\qquad
(E^+)^2P^+-E^2P=\delta k^2
\]
to obtain (TR3). The exact local positivity threshold is therefore
\[
z_+-m_C(Z_E)\ge\frac23k^2-2.
\tag{TR10}
\]
The [central-residue theorem](general-central-residue-compensation.md) treats a different missing case, allowing the center itself to be a residue component while requiring the noncentral residue to avoid it. Equation (TR10) isolates the debt from contact with those noncentral components.

## A compatible plane-branch product

Assume (TR4). By Weierstrass preparation, after multiplying by a unit one can take
\[
f(t,y)=t^k+a_1(y)t^{k-1}+\cdots+a_k(y),
\qquad a_i(0)=0.
\tag{TR11}
\]
When the plane germ is singular, its product singular locus near the center is the smooth curve
\[
\Gamma=\{t=y=0\}.
\]
The third derivative of the defining equation, in the \(x\)-direction, is zero. Thus the absolute Jacobian length at the generic point of \(\Gamma\) equals the plane Tjurina number
\[
\tau(f)=\dim_{\mathbb C}\mathbb C\{t,y\}/(f,f_t,f_y).
\]
Since \(\Gamma\) meets \(C\) with \(m_C(\Gamma)=1\),
\[
m_C(Z_E)=\tau(f).
\tag{TR12}
\]
The same formula holds when the plane germ is smooth, with both sides zero.

The standard flop coordinates on the relevant chart of the common blow-up are
\[
u=x,\qquad v=tx,\qquad s=y/x.
\tag{TR13}
\]
At the generic point of \(C^+\), the equation of the transformed divisor is
\[
F_s(u,v)=u^k f(v/u,su).
\tag{TR14}
\]
The Weierstrass form (TR11) makes this a convergent power series in \(u,v\). Its leading homogeneous form is \(v^k\). Put
\[
F_1(U,V)=U^k f(V/U,U).
\tag{TR15}
\]
This is an irreducible plane-curve germ of multiplicity \(k\); one blow-up at its origin has strict transform \(f(t,y)=0\), with \(y=U\) and \(t=V/U\). There is no extra branch on \(U=0\), because (TR15) contains the term \(V^k\).

The parameter \(s\) does not introduce an additional Jacobian quotient in this case. Over \(\mathbb C(s)\), the coordinate change
\[
U=su,\qquad V=sv
\]
gives
\[
F_s(u,v)=s^{-k}F_1(su,sv),
\qquad
s\,\partial_sF_s=u\,\partial_uF_s+v\,\partial_vF_s-kF_s.
\tag{TR16}
\]
Hence the derivative in the curve direction lies in the ideal generated by \(F_s,\partial_uF_s,\partial_vF_s\). The **absolute** residue length is therefore
\[
z_+
=\operatorname{length}\frac{\mathbb C(s)[[u,v]]}
{(F_s,\partial_uF_s,\partial_vF_s,\partial_sF_s)}
=\tau(F_1).
\tag{TR17}
\]
This equality follows from the coordinate identity, rather than from a general replacement of absolute Jacobian length by a transverse Tjurina number.

[Wang, *Monotonic invariants under blowups*, Theorem 1.1](https://arxiv.org/pdf/1904.08588#page=1), proves that \(3\mu-4\tau\) strictly increases under the blow-up of a singular irreducible plane-curve germ. The [Milnor-number change recorded in §2.2](https://arxiv.org/pdf/1904.08588#page=4) is
\[
\mu(F_1)-\mu(f)=k(k-1).
\]
For \(k\ge2\), these statements give
\[
\tau(F_1)-\tau(f)>\frac34k(k-1).
\tag{TR18}
\]
Substituting (TR12) and (TR17) into (TR3) yields (TR5), since
\[
2-\frac23k^2+\frac34k(k-1)
=\frac{k^2-9k+24}{12}
=\frac{(k-9/2)^2+15/4}{12}>0.
\]
For \(k=1\), both relevant plane germs are smooth, and the already known cost is \(4\delta/3\).

The compatibility in (TR4) is a hypothesis on the pair inside a standard flop chart. Merely knowing that the normalization has one branch, or that its singular curve is smooth and transverse to the center, does not establish this coordinate description. No such automatic straightening assertion is used here.

## Specialization of the residue cycle

Let \(\mathcal X\to B\) be a smooth family of threefolds over a smooth pointed curve, with parameter \(b\), and let \(\mathcal E\) be a relative Cartier divisor whose fibers are reduced. Work over a small neighborhood or a discrete valuation base at \(b=0\). The relative singularity module is locally
\[
\mathcal M=
\mathcal O_{\mathcal X}/
(f,\partial_1f,\partial_2f,\partial_3f),
\tag{TR19}
\]
using all three ambient derivatives relative to \(B\). Changes of a local equation or of relative smooth coordinates preserve this ideal, so the quotient is globally defined.

For each fiber, its codimension-two cycle is exactly \(Z_{E_b}\). Indeed, at a generic curve point the local ring is regular of dimension two, the completed differential module has rank three, and the pole sheaf has a four-generator presentation with its single relation given by the three derivatives and \(-f\). Duality identifies the length of its finite reflexive-hull quotient with the length of (TR19) on that fiber. The derivative tangent to the curve is included in this argument.

Let \(\mathcal T\subset\mathcal M\) be the subsheaf annihilated by some power of \(b\), and put
\[
\mathcal M^{\mathrm{fl}}=\mathcal M/\mathcal T.
\]
The quotient is torsion-free, hence flat, over the discrete valuation base. Tensoring with the special fiber is exact on the left because this quotient is flat:
\[
0\longrightarrow\mathcal T/b\mathcal T
\longrightarrow\mathcal M_0
\longrightarrow\mathcal M^{\mathrm{fl}}_0
\longrightarrow0.
\tag{TR20}
\]
Taking one-dimensional cycles and using flat specialization gives
\[
\boxed{
Z_{E_0}=\operatorname{sp}(Z_{E_\eta})+V,
\qquad V=[\mathcal T/b\mathcal T]_1\ge0.
}
\tag{TR21}
\]
Reducedness of the fibers ensures that these singularity modules have no surface component on a fiber. The effective correction in (TR21) describes the failure of the residue cycle to form a flat family. No base-change assertion about the reflexive hull itself is needed.

## Transport through a simultaneous flop family

Suppose there is a simultaneous flop
\[
\mathcal X\dashrightarrow\mathcal X^+
\]
over \(B\), with smooth threefold fibers, compatible relative reduced Cartier divisors \(\mathcal E,\mathcal E^+\), and divisor classes \(P_b,P_b^+\) extending across the families. Assume that intersection numbers of the extended Chern, divisor and flat curve classes are conserved; this holds for proper smooth families, and the same proof applies to a local construction with the corresponding conservation-of-number hypothesis.

Let \(V_-\) and \(V_+\) be the effective corrections (TR21) on the two sides. Assume
\[
\operatorname{Supp}V_-\subseteq\operatorname{Exc}(X_0\to Y_0),
\qquad
\operatorname{Supp}V_+\subseteq\operatorname{Exc}(X_0^+\to Y_0),
\tag{TR22}
\]
and assume \(P_0\) is negative on all old exceptional curves and \(P_0^+\) is positive on all new exceptional curves. Then
\[
\boxed{
\Theta_{E_0}P_0-\Theta_{E_0^+}P_0^+
=\bigl(\Theta_{E_\eta}P_\eta-
\Theta_{E_\eta^+}P_\eta^+\bigr)
-P_0V_-+P_0^+V_+
\ge\Theta_{E_\eta}P_\eta-
\Theta_{E_\eta^+}P_\eta^+.
}
\tag{TR23}
\]
The identity follows directly from (TR1) and (TR21); each of the last two terms has the favorable sign. Therefore an ordinary general fiber satisfying one of the established local monotonicity theorems gives monotonicity for the possibly nonordinary special flop. The special inequality is strict if the generic inequality is strict or either exceptional correction is nonzero.

One useful sufficient condition for (TR22) is that both special residue cycles are entirely exceptional, because \(V_\pm\) are effective subcycles of those cycles. Another is flatness of the relative singularity module away from the exceptional locus. These are geometric conditions on the divisor family, not consequences of deformation invariance of the ordinary cubic and Chern terms alone.

The obstruction to applying this proposition to every smooth flop is specific. [Wilson, *Flops, Type III contractions and Gromov–Witten invariants of Calabi–Yau threefolds*, proof of Proposition 2.1](https://arxiv.org/pdf/alg-geom/9707008#page=4), uses local holomorphic deformations to disjoint ordinary curves and a simultaneous flop. His intersection calculation extends selected very ample test divisors; the global construction is an almost-complex patching argument. It does not extend an arbitrary prescribed reduced divisor together with its singularity module. Thus that deformation result by itself does not establish the family hypotheses above.

In particular, smoothing a nonexceptional singular curve that meets the center can create a specialization correction outside the exceptional locus. Its contribution need not have the sign used in (TR23); in an ordinary flop it is measured explicitly by the debt in (TR3). Semicontinuity on one side alone therefore does not prove general logarithmic monotonicity.

## A sufficient divisor-extension criterion

The prescribed divisor can be extended under the following explicit hypotheses on a representative of the simultaneous deformation. Suppose
\[
\mathfrak f:\mathcal U\longrightarrow\mathcal V
\]
is projective and birational over the parameter disc, \(\mathcal V\) is Stein, \(\mathcal U\) and its flopped counterpart are smooth, every fiber of \(\mathfrak f\) has dimension at most one, and \(K_{\mathcal U}\equiv_{\mathfrak f}0\). Require also:

* The restriction \(H^2(\mathcal U,\mathbb Z)\to H^2(U_0,\mathbb Z)\) is surjective, as it is for a differentiably trivial representative.
* The central contraction has rational target singularities, and every nearby contracted curve class specializes to an effective cycle of central contracted curves.
* The given \(\mathcal O_{U_0}(E_0)\) is relatively generated, \(E_0\) is reduced, and \(Z_{E_0}\) is supported on the central exceptional curves.
* The deformation has ordinary disjoint general flopping curves and the local intersection conservation required in (TR23).

These hypotheses imply the existence of a compatible divisor family to which (TR23) applies, after shrinking around the compact exceptional set. They are additional representative hypotheses; they are not asserted to follow from Wilson's construction in every case.

First, the bound on fiber dimension and Cartan's theorem B give
\[
H^2(\mathcal U,\mathcal O_{\mathcal U})=0.
\tag{TR25}
\]
The exponential sequence and the surjectivity on integral \(H^2\) extend the Chern class of \(\mathcal O(E_0)\) to a holomorphic line bundle \(\mathcal L\) on \(\mathcal U\). Rationality of the central target gives \(H^1(U_0,\mathcal O_{U_0})=0\), so its central restriction is the specified line bundle, rather than merely one with the same Chern class.

Relative generation makes \(E_0\) nonnegative on every central contracted curve. The assumed specialization of nearby contracted curves then makes \(\mathcal L\) \(\mathfrak f\)-nef. Since \(\mathfrak f\) is birational and \(K_{\mathcal U}\equiv_{\mathfrak f}0\), the bundle \(\mathcal L-K_{\mathcal U}\) is both \(\mathfrak f\)-nef and \(\mathfrak f\)-big. The analytic relative Kawamata–Viehweg theorem, in [Fujino–Moriyama, Theorem 2.4](https://www.math.kyoto-u.ac.jp/~fujino/VanishingForSurfaces.pdf#page=3), therefore gives
\[
R^i\mathfrak f_*\mathcal L=0\quad(i>0),
\qquad H^1(\mathcal U,\mathcal L)=0.
\tag{TR26}
\]
The second vanishing uses that \(\mathcal V\) is Stein. Multiplication by the disc parameter now shows that
\[
H^0(\mathcal U,\mathcal L)
\longrightarrow H^0(U_0,\mathcal O(E_0))
\]
is surjective. Lift the prescribed defining section and finitely many sections generating \(\mathcal O(E_0)\) near the compact exceptional set. Their lifts remain generating on a smaller neighborhood. Adding the parameter times a general linear combination of these lifts to the prescribed section gives a divisor whose general fiber is smooth near, and does not contain, the ordinary flopping curves. This is the usual Bertini argument for a generated linear system, with the central section fixed.

Take its strict transform on the other smooth total space. Smallness makes it Cartier with the prescribed central strict transform, and reducedness persists after shrinking. The special residue cycles on both sides are exceptional: away from the exceptional curves the flop is an isomorphism and the old special residue cycle is zero. Hence (TR22) holds automatically. The ordinary general fibers satisfy the earlier noncontaining-center monotonicity theorem, so (TR23) proves monotonicity for the central, possibly nonordinary, flop.

This construction supplies an actual family under the listed hypotheses, not merely compatible formal sections. It does not remove the conditions on the representative, relative generation, exceptional support of the initial residue cycle, or intersection conservation.

## Consequence for complete histories

The strict steps of (TR5) can be inserted into a complete directed history alongside the steps of the [central-residue theorem](general-central-residue-compensation.md). Under the same exact negative-part setup, common endpoint and nonnegative initial weighted logarithmic defect, every such step has nonnegative cost. The telescope from the [shared-history identity](general-log-discriminant-compensation.md#a-complete-conditional-compensation-theorem) still gives
\[
c_2(X)L
=N_0\Theta_{E_X}
+\Theta_{E_{Z'}}g^*\beta
+\sum_j\bigl(\Theta_{E_j}P_j-
\Theta_{E_{j+1}}P_{j+1}\bigr)
\ge0.
\tag{TR24}
\]
If equality holds, no compatible plane-branch contact step can occur, because its contribution is strictly positive. Consequently the initial-SNC equality-to-nef argument in the central-residue theorem continues to apply after adjoining these strict steps to its allowed histories. This conclusion does not require a classification of the plane branches.

The specialization proposition also supplies nonnegative steps whenever its full hypotheses are established. Its zero-cost case needs separate care in a global equality argument: (TR23) alone does not prove that such a nonordinary step preserves the positive residue curves used in that argument.

The remaining ordinary problem is the general inequality (TR10), without the compatible-product hypothesis. The remaining deformation problem is construction of a compatible family of the prescribed reduced divisor with controlled specialization defects. Neither is resolved by this note.
