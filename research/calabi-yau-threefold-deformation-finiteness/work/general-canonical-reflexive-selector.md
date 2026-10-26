# Canonical reflexive sheaves and the initial sign

Date: 2026-10-27. Status: a structural obstruction to replacing the logarithmic sheaf by a uniform tensor representation or by the reflexive pullback of the canonical cotangent sheaf. A bundle descended from the canonical target has automatic zero initial defect but is also invisible to every flop over that target. A representation-theoretic calculation explains this tension for all finite tensor recipes built from one logarithmic sheaf. These deductions await independent mathematical review. They do not exclude different sheaf constructions, support-dependent combinations, or a global argument using additional geometry.

Continuation: [cotangent rigidity for a complete plane history](general-scalar-cotangent-rigidity.md) supplies precisely such additional global geometry. The normalized symmetric cube can be blind to an individual noncontaining step, yet its descent through an entire equality history identifies the two canonical endpoints and forces the original rational class to be nef. The [zero-wall descent criterion](general-reflexive-zero-wall-descent.md) identifies the tensor category that each zero-cost wall preserves.

## Result

The [general reflexive compensation theorem](general-reflexive-flop-compensation.md) supplies a nonnegative transport cost for
\[
-\operatorname{ch}_2(\mathcal F)
\]
for every corresponding reflexive sheaf across a directed smooth flop. On a smooth Calabi–Yau threefold, its logarithmic specialization is
\[
\mathcal F_E=
\left(\Omega_X^1+\mathcal O_X\frac{df}{f}\right)^{**},
\qquad
-\operatorname{ch}_2(\mathcal F_E)
=c_2(X)+\frac12E^2-[Z_E]
\tag{CS1}
\]
has strict cost whenever a contracted curve is outside \(E\), but its initial pairing with a crepant exceptional plane is negative. The following results concern possible uniform replacements of this sheaf.

* If \(\mathcal F\) is the pullback of a vector bundle on a common canonical target, its second Chern character pairs to zero with every exceptional prime. Its transport cost also vanishes across every flop over that target.
* At the scalar quotient \(\mathbb C^3/\mu_3\), the reflexive pullback of \(\Omega_Y^{[1]}\) to the crepant resolution is \(\Omega_X^1(\log E)(-E)\). Its initial second-character cost is \(-6\), rather than a nonnegative number.
* No fixed finite recipe consisting of algebraic \(\mathrm{GL}_3\)-representations of \(\mathcal F_E\), direct sums and boundary twists can have both nonnegative initial cost on a crepant exceptional plane and strictly positive cost for every ordinary flop whose center is outside \(E\).

The last assertion includes Schur functors, duals, determinant twists and arbitrary finite-dimensional tensor representations. It is not an enumeration of contraction types: one scalar-weight formula applies to every such representation.

## A descended bundle has no exceptional charge

Let \(f:X\to Y\) be a projective birational morphism from a smooth threefold, and let \(\mathcal V\) be a vector bundle on \(Y\). Put \(\mathcal F=f^*\mathcal V\). For every exceptional prime divisor \(E_i\), operational Chern projection gives
\[
\boxed{
-\operatorname{ch}_2(\mathcal F)E_i
=-\operatorname{ch}_2(\mathcal V)f_*[E_i]=0.
}
\tag{CS2}
\]
The pushforward is zero because the image of \(E_i\) has dimension at most one. Thus every effective exceptional combination \(N=\sum_i n_iE_i\) has zero initial pairing with this functional.

Suppose \(X\dashrightarrow X^+\) is a flop over the same \(Y\), and set \(\mathcal F^+=(f^+)^*\mathcal V\). For corresponding divisor classes \(P,P^+\), the pushforward divisor cycles agree. Therefore
\[
\boxed{
-\operatorname{ch}_2(\mathcal F)P
+\operatorname{ch}_2(\mathcal F^+)P^+=0.
}
\tag{CS3}
\]
This applies to every such flop, irrespective of the direction or singularities of its exceptional locus. The same conclusion follows from the local triviality of \(\mathcal V\) near each contraction point.

Consequently literal descent makes the initial sign automatic but cannot distinguish the smooth models lying over the target. This is a limitation of this proposed invariant, not an assertion that those models form an infinite collection. A canonical reflexive sheaf that is not locally free downstairs need not have the favorable initial sign in (CS2).

## Canonical cotangent pullback at a scalar quotient

Consider the scalar action
\[
\zeta\cdot(x_0,x_1,x_2)=(\zeta x_0,\zeta x_1,\zeta x_2),
\qquad \zeta^3=1,
\]
and the crepant resolution
\[
f:X=\operatorname{Tot}_{\mathbb P^2}\mathcal O_{\mathbb P^2}(-3)
\longrightarrow Y=\mathbb C^3/\mu_3.
\tag{CS4}
\]
Its exceptional divisor \(E\simeq\mathbb P^2\) has normal bundle \(\mathcal O_E(-3)\). Define the reflexive pullback by
\[
f^{[*]}\Omega_Y^{[1]}
=\bigl(f^*\Omega_Y^{[1]}/\mathrm{torsion}\bigr)^{**}.
\]

On the chart over \(x_0\ne0\), use regular resolution coordinates
\[
t=x_0^3,
\qquad y=x_1/x_0,
\qquad z=x_2/x_0,
\qquad E=\{t=0\}.
\tag{CS5}
\]
Reflexive one-forms downstairs are the invariant one-forms on the quotient cover. The basic invariant forms give
\[
x_0^2\,dx_0=\frac13dt,
\qquad
x_0^2\,dx_1=\frac y3dt+t\,dy,
\qquad
x_0^2\,dx_2=\frac z3dt+t\,dz.
\tag{CS6}
\]
Every invariant monomial form has total scalar weight divisible by three and lies in the \(\mathcal O_X\)-span of \(dt,t\,dy,t\,dz\). Conversely, (CS6) generates those three forms after allowing regular coefficients on \(X\). Hence the pullback image is already locally free and equals
\[
\boxed{
f^{[*]}\Omega_Y^{[1]}
\simeq\Omega_X^1(\log E)(-E).
}
\tag{CS7}
\]
The identical calculation on the other two coordinate charts identifies the sheaves globally near \(E\).

The logarithmic residue sequence restricted to \(E\) is
\[
0\longrightarrow\Omega_E^1
\longrightarrow\mathcal F_E|_E
\longrightarrow\mathcal O_E\longrightarrow0.
\tag{CS8}
\]
Its extension class is, up to sign, \(c_1(N_{E/X})=-3h\). This follows directly by comparing \(d\log t\) on overlaps of local equations for \(E\). In particular the class is nonzero. Since \(H^1(\mathbb P^2,\Omega^1_{\mathbb P^2})\simeq\mathbb C\), every nonzero extension in (CS8) has the middle term of the Euler sequence. Therefore
\[
\mathcal F_E|_E\simeq\mathcal O_E(-1)^{\oplus3},
\qquad
f^{[*]}\Omega_Y^{[1]}|_E\simeq\mathcal O_E(2)^{\oplus3}.
\tag{CS9}
\]
It follows that
\[
\boxed{
-\operatorname{ch}_2(f^{[*]}\Omega_Y^{[1]})E=-6.
}
\tag{CS10}
\]
Thus reflexive pullback of the canonical cotangent sheaf is not covered by the favorable descended-vector-bundle calculation (CS2). Its normalized rank-three discriminant is unchanged by the twist in (CS7), so that alternative recovers the existing logarithmic discriminant rather than a new initial invariant.

The example is local around a compact exceptional plane. It is used to test a proposed universal exceptional-pairing statement, not to supply a global Calabi–Yau counterexample.

## The scalar-weight obstruction

Consider a fixed recipe
\[
\mathcal H_E
=\bigoplus_{j=1}^{s}
\rho_j(\mathcal F_E)\otimes\mathcal O_X(a_jE),
\tag{CS11}
\]
where \(\rho_j\) is a finite-dimensional algebraic representation of \(\mathrm{GL}_3\), of dimension \(n_j\), and scalar matrices act on \(\rho_j\) with weight \(w_j\):
\[
\rho_j(\lambda I_3)=\lambda^{w_j}I_{n_j}.
\]
There is no loss in imposing a single scalar weight on each summand, since the center decomposes any finite-dimensional representation into its weight spaces. The integers \(a_j\) describe boundary twists. Rational values are also allowed whenever the indicated root line bundles exist in both test neighborhoods; the calculation is unchanged.

Where the logarithmic sheaf is not locally free, (CS11) means the reflexive extension from its locally free locus. Both calculations below take place where it is a vector bundle, so this extension convention does not affect them.

At a disjoint crepant exceptional plane, (CS9) gives
\[
\mathcal H_E|_E
\simeq\bigoplus_j
\mathcal O_E(-w_j-3a_j)^{\oplus n_j}.
\tag{CS12}
\]
Consequently
\[
\boxed{
-\operatorname{ch}_2(\mathcal H_E)E
=-\frac12\sum_jn_j(w_j+3a_j)^2.
}
\tag{CS13}
\]
If this initial cost is nonnegative, every square must vanish:
\[
\boxed{w_j+3a_j=0\quad\text{for all }j.}
\tag{CS14}
\]
Direct sums cannot cancel this obstruction. Negative virtual multiplicities could cancel squares, but they would no longer define an actual reflexive sheaf to which the transport theorem applies.

Now take an ordinary flop neighborhood
\[
X=\operatorname{Tot}_{\mathbb P^1}
\bigl(\mathcal O(-1)\oplus\mathcal O(-1)\bigr)
\]
with zero section \(C\). Let \(E\) be the union of the three fibers of the bundle projection over three distinct points of \(C\). This is an actual reduced SNC Cartier divisor near the whole curve, and
\[
C\not\subset E,
\qquad EC=3.
\tag{CS15}
\]
The logarithmic conormal sequence on \(C\) is
\[
0\longrightarrow N_{C/X}^*
\longrightarrow\mathcal F_E|_C
\longrightarrow\Omega_C^1(\log(E\cap C))
\longrightarrow0.
\tag{CS16}
\]
Both the conormal summands and the quotient are \(\mathcal O_C(1)\). Since \(H^1(C,\mathcal O_C)=0\), the extension splits, giving
\[
\mathcal F_E|_C\simeq\mathcal O_C(1)^{\oplus3},
\qquad
\mathcal H_E|_C
\simeq\bigoplus_j
\mathcal O_C(w_j+3a_j)^{\oplus n_j}.
\tag{CS17}
\]
Under the necessary initial-sign condition (CS14), the latter bundle is trivial.

A vector bundle trivial on the exceptional curve of an ordinary flop is relatively numerically flat for the small contraction: it and its dual have nonnegative degree on every curve contracted in their projectivizations. The [vector-bundle descent theorem used in the zero-wall characterization](general-reflexive-zero-wall-descent.md#the-descent-input-and-localization) applies to the projective contraction of this quasi-projective neighborhood onto the klt ordinary node. It descends the bundle to a vector bundle near the node. The corresponding sheaf on the other small resolution is its pullback by reflexive uniqueness. Both its normalized discriminant charge and its determinant-square charge therefore vanish. This uses actual bundle descent, without inferring convergence from a formal neighborhood calculation.

Applying this to (CS17) gives
\[
\boxed{
-\operatorname{ch}_2(\mathcal H_E)P
+\operatorname{ch}_2(\mathcal H_{E^+})P^+=0
}
\tag{CS18}
\]
at the noncontaining step (CS15). Here the sheaf on the other side is its corresponding reflexive extension. Tensor representations and boundary twists commute with this identification on the common open set.

Equations (CS13)–(CS18) prove the claimed no-go statement: every fixed recipe (CS11) that pays the exceptional-plane initial sign is blind to this source-SNC noncontaining flop. The canonical image pullback (CS7) is the choice \(w=1,a=-1\), which fails (CS14); scalar-invariant representations, such as endomorphism bundles, satisfy (CS14) without a twist but fail strictness in (CS18).

## Consequence for a canonical selector

The obstruction concerns a uniform representation of one logarithmic sheaf. It does not rule out assigning different sheaves to different parts of the support, adding geometric bundles with independently controlled second Chern class, or proving that the troublesome local step cannot occur in a particular global history. Those are additional inputs, rather than consequences of reflexive transport alone.

Likewise a bundle descended from the target can be useful for preserving categorical or representation data, even though (CS3) prevents it from detecting changes of smooth crepant model. The transport theorem separates two requirements: an initial exceptional sign, and sensitivity to a flop that must be excluded. The constructions tested here cannot supply both requirements uniformly by themselves.

For a candidate \(\mathcal F\) agreeing with \(\Omega_X^1\) away from the exceptional support, the desired Chern functional is still retained on a class \(L\) numerically trivial on that support: the difference of the second Chern characters is supported there and pairs to zero with \(L\). Thus the obstruction is not loss of the target functional. It is the sign of its exceptional contribution and, after scalar weights are removed, loss of strictness.
