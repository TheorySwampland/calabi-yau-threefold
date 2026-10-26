# Reflexive discriminant across an ordinary flop

Date: 2026-10-27. Status: a local argument proving logarithmic compensation for every reduced divisor across an ordinary Atiyah flop, including arbitrary higher normal terms, nonreduced exceptional normal cones and all noncentral residue contact. The argument applies more generally to corresponding reflexive sheaves. These deductions await independent mathematical review. They do not resolve nonordinary flops, the initial weighted logarithmic defect, or unrestricted deformation finiteness.

## Result

Let \(X\dashrightarrow X^+\) be an ordinary Atiyah flop with exceptional curves \(C,C^+\). Let \(E\) be any reduced Cartier divisor near the whole old curve, and let \(E^+\) be its reduced strict transform. Write
\[
a=\operatorname{mult}_C E,
\qquad b=\operatorname{mult}_{C^+}E^+,
\qquad k=EC=b-a.
\tag{RF1}
\]
For the intrinsic residue cycles, write
\[
Z_E=z_-[C]+Z_{\mathrm{rem}},
\qquad
Z_{E^+}=z_+[C^+]+Z_{\mathrm{rem}}^{\mathrm{str}}.
\]
On the common blow-up, with exceptional quadric \(Q\), put
\[
m=Q\widetilde Z_{\mathrm{rem}}.
\]
Then the full ordinary cost satisfies
\[
\boxed{
\kappa=2-\frac23k^2+z_-+z_+-m
=w+h+\frac{d(3-d)}6\ge0,
\qquad d\in\{0,1,2\},\quad d\equiv-k\pmod3,
}
\tag{RF2}
\]
where \(w,h\) are lengths of coherent sheaves supported at a smooth surface point. In particular,
\[
\kappa\ge\frac13\quad\text{if }3\nmid k.
\tag{RF3}
\]
No assumption on the exceptional normal cone, any finite normal jet, or the singularities of \(E\) is used.

Thus, for a corresponding divisor class with \(PC=-\delta<0\), the exact transport identity gives
\[
\boxed{\Theta_EP-\Theta_{E^+}P^+=\delta\kappa\ge0.}
\tag{RF4}
\]
Here
\[
\mathcal F_E=
\left(\Omega_X^1+\mathcal O_X\frac{df}{f}\right)^{**},
\qquad
\Theta_E=c_2(\mathcal F_E)-\frac13c_1(\mathcal F_E)^2
=c_2(X)+\frac23E^2-[Z_E].
\tag{RF5}
\]
This is the same normalized discriminant as in the [logarithmic discriminant construction](general-log-discriminant-compensation.md). Its rank is three and \(c_1(\mathcal F_E)=E\).

## A surface in the flop

Use the standard old neighborhood
\[
X=\operatorname{Tot}_{\mathbb P^1}
\bigl(\mathcal O(-1)\oplus\mathcal O(-1)\bigr)
\]
near its zero section. A fixed one-dimensional subspace of the two normal summands gives a smooth surface
\[
S=\operatorname{Tot}_{\mathbb P^1}\mathcal O(-1)
\subset X.
\]
Its normal degree along \(C\) is \(-1\), so \(SC=-1\). Under the flop its strict transform \(S^+\) is the smooth normal-plane fiber over the corresponding point of \(C^+\). The induced map is
\[
\pi:S\longrightarrow S^+,
\qquad
S\simeq\operatorname{Bl}_0S^+,
\qquad C^2_S=-1.
\tag{RF6}
\]
Only a sufficiently small neighborhood of the exceptional curve and of the origin is needed.

Choose the normal direction generically. It can avoid the finite nonfree locus of \(\mathcal F_{E^+}\) on \(C^+\) and all points where a strict noncentral residue curve meets \(C^+\). Consequently
\[
B=\mathcal F_E|_S,
\qquad
V=\mathcal F_{E^+}|_{S^+}
\tag{RF7}
\]
have the following properties: \(V\) is locally free near the origin, \(B\) is torsion-free, and their restrictions agree under \(S\setminus C\simeq S^+\setminus\{0\}\).

The torsion-free assertion includes all isolated nonfree points of \(\mathcal F_E\) on \(C\). Indeed, a reflexive sheaf on a smooth threefold is locally free away from a set of codimension at least three. At each of its nonfree points it has depth at least two. The local equation of \(S\) is a nonzerodivisor on this sheaf, so the restriction has depth at least one. Its possible torsion would therefore be supported at finitely many points, and that is excluded by depth at least one. The same nonzerodivisor observation gives
\[
\operatorname{Tor}_1^{\mathcal O_X}
(\mathcal F_E,\mathcal O_S)=0.
\tag{RF8}
\]
Thus ordinary restriction equals derived restriction, and the Chern class restriction retains the finite singularity contributions instead of discarding them.

## The surface discriminant lemma

Let \(\pi:S\to U\) be the blow-up of a smooth surface at a point \(o\), with exceptional curve \(C\). Let \(B\) be a rank-\(r\) torsion-free sheaf near \(C\), and let \(V\) be a rank-\(r\) vector bundle near \(o\). Suppose \(B\) and \(\pi^*V\) are identified off \(C\). Define
\[
\mathfrak d_r(B)
=c_2(B)-\frac{r-1}{2r}c_1(B)^2
=\frac1{2r}c_1(B)^2-\operatorname{ch}_2(B).
\tag{RF9}
\]
All differences below are relative Chern numbers supported on \(C\). Write
\[
c_1(B)-\pi^*c_1(V)=d_0[C].
\tag{RF10}
\]
Choose \(n\in\mathbb Z\) so that \(d=d_0+rn\) lies in \(\{0,\ldots,r-1\}\), and put
\[
B_n=B\otimes\mathcal O_S(nC),
\quad
w_n=\ell\bigl(V/\pi_*B_n\bigr),
\quad
h_n=\ell\bigl(R^1\pi_*B_n\bigr).
\tag{RF11}
\]
Then
\[
\boxed{
\mathfrak d_r(B)-\mathfrak d_r(V)
=w_n+h_n+\frac{d(r-d)}{2r}\ge0.
}
\tag{RF12}
\]
The convention in (RF9) is \(\Delta/(2r)\); in rank three it is \(\Delta/6\).

To prove the formula, first \(\pi_*B_n\) is torsion-free and agrees with \(V\) off \(o\), hence its reflexive hull is \(V\). It therefore embeds in \(V\) with a finite-length quotient. Properness and the isomorphism off \(C\) make \(R^1\pi_*B_n\) a finite-length sheaf as well. Both integers in (RF11) are nonnegative.

Relative surface Riemann–Roch gives
\[
\operatorname{ch}_2(B_n)-\operatorname{ch}_2(\pi^*V)
=-w_n-h_n-\frac d2.
\tag{RF13}
\]
For an explicit local verification, use the given identification off \(C\). For sufficiently large \(N\), clearing its finite pole order gives an injection \(\pi^*V(-NC)\hookrightarrow B_n\). Both quotients \(T=B_n/\pi^*V(-NC)\) and \(T_0=\pi^*V/\pi^*V(-NC)\) are supported on \(C\). Thus the relative class is the actual supported difference \([T]-[T_0]\); its derived pushforward has Euler length \(-w_n-h_n\). On the generators \(i_*\mathcal O_C(j)\) of the supported Grothendieck group,
\[
c_1\bigl(i_*\mathcal O_C(j)\bigr)=[C],
\quad
\operatorname{ch}_2\bigl(i_*\mathcal O_C(j)\bigr)=j+\frac12,
\quad
\chi\bigl(C,\mathcal O_C(j)\bigr)=j+1.
\]
Thus the relative Euler length equals the relative second Chern character plus half the coefficient of \(C\), proving (RF13) by additivity. This also explains why no compactification or subtraction of infinite ordinary Euler characteristics is needed.

Since \(C^2=-1\) and \(\pi^*c_1(V)C=0\), the relative square of the first Chern class is \(-d^2\). Substitution in (RF9) gives
\[
\mathfrak d_r(B_n)-\mathfrak d_r(V)
=w_n+h_n+\frac d2-\frac{d^2}{2r}.
\]
The normalized discriminant is unchanged by tensoring with a line bundle, so this is (RF12). Notice that normalization is essential: the raw expression \(d_0(r-d_0)/(2r)\) need not be nonnegative, while twisting changes the two local lengths and leaves the discriminant fixed.

## Identification with the residue cost

Apply the lemma to (RF7), with \(r=3\). Because \(c_1(\mathcal F_E)C=EC=k\), equation (RF10) gives
\[
-d_0=c_1(B)C=k,
\qquad d_0=-k.
\tag{RF14}
\]
It remains to identify the relative discriminant of the two surface restrictions with the full expression \(\kappa\), including noncentral residue contact.

The normal-direction surface has local degree \(-1\) on the old flopping curve and its transform meets the new curve transversely once. Therefore the central residue contributions to the old minus new pairing are \(-z_--z_+\).

For a normalization branch of a noncentral residue curve through \(C\), use old coordinates \((t,x,y)\), with \(C=\{x=y=0\}\). Its contribution to \(m\) is
\[
\min\{\operatorname{ord}x,\operatorname{ord}y\}.
\tag{RF15}
\]
A generic fixed normal direction makes the equation of \(S\) a generic linear combination of \(x,y\), whose order on that branch is exactly (RF15). Thus the old local intersection with \(S\) contributes the entire number \(m\), with residue-cycle multiplicities. The corresponding strict residue curves miss the chosen transverse origin of \(S^+\). The relative old minus new residue contribution is consequently
\[
Z_ES-Z_{E^+}S^+=-z_--z_++m.
\tag{RF16}
\]

The relative square of \(E\) is \(-k^2\), either by (RF14) or by the ordinary cubic transport formula with \(SC=-1\). The relative ambient second Chern number is two. This last value can also be seen directly on the surface: the split normal summands give
\[
\Omega_X^1|_S\simeq\Omega_S^1\oplus\mathcal O_S(-C),
\qquad
\Omega_{X^+}^1|_{S^+}\simeq\mathcal O_{S^+}^{\oplus3}.
\]
For the blow-up map, the relative cotangent quotient is \(i_*\Omega_C^1=i_*\mathcal O_C(-2)\), while \([\mathcal O_S(-C)]-[\mathcal O_S]=-[i_*\mathcal O_C]\). Their relative first Chern classes cancel and their relative second Chern characters add to \(-2\), giving a relative second Chern number of two.

Using (RF5) and (RF16), the relative discriminant is therefore exactly
\[
\mathfrak d_3(B)-\mathfrak d_3(V)
=2-\frac23k^2+z_-+z_+-m
=\kappa.
\tag{RF17}
\]
Equations (RF12), (RF14) and (RF17) prove (RF2). This calculation includes higher normal terms and nonreduced exceptional sections automatically; no comparison with a homogeneous normal cone occurs.

## Equality and the reverse orientation

Formula (RF12) gives an exact equality criterion:
\[
\mathfrak d_r(B)-\mathfrak d_r(V)=0
\iff d=0,\quad \pi_*B_n=V,\quad R^1\pi_*B_n=0.
\tag{RF18}
\]
Under these conditions \(B_n\simeq\pi^*V\). Indeed, adjunction gives \(\pi^*V\to B_n\), an isomorphism off \(C\). The determinant difference is zero. After composing with \(B_n\hookrightarrow B_n^{**}\), its determinant is thus a unit, so the map is an isomorphism onto \(B_n^{**}\). Its image already lies in \(B_n\), which forces \(B_n=B_n^{**}\). The converse follows from \(\pi_*\mathcal O_S=\mathcal O_U\) and \(R^1\pi_*\mathcal O_S=0\).

For the logarithmic sheaf, \(\kappa=0\) therefore implies
\[
3\mid k,
\qquad
\mathcal F_E\text{ is locally free along }C,
\qquad
\mathcal F_E|_C\simeq
\mathcal O_C(k/3)^{\oplus3}.
\tag{RF19}
\]
To see freeness on the threefold, the normalized surface restriction is locally free at every point of \(C\). Lifting a basis across the local equation of \(S\), Nakayama's lemma gives a surjection from a free module to \(\mathcal F_E\); the absence of the Tor term in (RF8) makes its kernel vanish. Thus the sheaf itself is locally free there. Restriction of \(B_n\simeq\pi^*V\) to \(C\), with \(n=k/3\) and \(\mathcal O_S(C)|_C=\mathcal O_C(-1)\), gives the displayed splitting.

The reverse flop has degree \(-k\). Applying the same construction to a generic surface containing \(C^+\) gives
\[
\kappa=w^++h^++\frac{d^+(3-d^+)}6,
\qquad d^+\equiv k\pmod3,
\quad d^+\in\{0,1,2\}.
\tag{RF20}
\]
The coefficient is the same \(\kappa\): the expression in (RF2) is symmetric in the two central multiplicities and uses the common contact number \(m\); equivalently, reverse (RF4) with the auxiliary class \(-P^+\). Since the fractional remainders agree, \(w+h=w^++h^+\), although the two summands need not agree separately. In particular, equality also forces
\[
\mathcal F_{E^+}\text{ locally free along }C^+,
\qquad
\mathcal F_{E^+}|_{C^+}\simeq
\mathcal O_{C^+}(-k/3)^{\oplus3}.
\tag{RF21}
\]

## A chain of surface blow-ups

The surface lemma also gives an exact formula for any finite sequence of point blow-ups between smooth surfaces,
\[
S_N\xrightarrow{\pi_N}S_{N-1}
\longrightarrow\cdots\longrightarrow
S_1\xrightarrow{\pi_1}S_0,
\qquad \pi=\pi_1\circ\cdots\circ\pi_N.
\tag{RF22}
\]
Let \(B\) be any rank-\(r\) torsion-free sheaf on \(S_N\). Work either on smooth projective surfaces, or with relative Chern numbers near the compact exceptional locus and the finitely many sheaf singularities under consideration. Set
\[
A_N=B^{**},\qquad
\ell_0=\ell(A_N/B),\qquad
A_{i-1}=(\pi_{i*}A_i)^{**}.
\tag{RF23}
\]
All \(A_i\) are vector bundles because the surfaces are smooth. Moreover \(A_0\simeq(\pi_*B)^{**}\): successive reflexive hulls agree with the direct one away from finitely many points, which uniquely determines a reflexive sheaf on a smooth surface.

Let \(C_i\subset S_i\) be the exceptional curve of \(\pi_i\), and write
\[
c_1(A_i)-\pi_i^*c_1(A_{i-1})=d_i^0[C_i].
\]
Choose \(n_i\in\mathbb Z\) so that
\[
d_i=d_i^0+rn_i\in\{0,\ldots,r-1\},
\qquad \widetilde A_i=A_i(n_iC_i),
\]
and define the point lengths
\[
w_i=\ell\bigl(A_{i-1}/\pi_{i*}\widetilde A_i\bigr),
\qquad h_i=\ell\bigl(R^1\pi_{i*}\widetilde A_i\bigr).
\tag{RF24}
\]
Then
\[
\boxed{
\deg\!\left(\mathfrak d_r(B)-\pi^*\mathfrak d_r(A_0)\right)
=\ell_0+
\sum_{i=1}^{N}
\left(w_i+h_i+\frac{d_i(r-d_i)}{2r}\right)
\ge0.
}
\tag{RF25}
\]
The degree denotes the usual Chern number in the projective case and the relative number in the local case.

Indeed, \(A_N/B\) is zero-dimensional, so its length increases the second Chern class of \(B\) by \(\ell_0\) and leaves its first Chern class fixed. At each remaining step, \(A_i\) and \(\pi_i^*A_{i-1}\) agree off \(C_i\); (RF12) gives the corresponding summand. Chern numbers are unchanged by pullback along a smooth point blow-up, so these identities telescope. In particular, replacing an intermediate direct image by its reflexive hull does not erase a finite defect: that defect occurs in the corresponding width \(w_i\), after determinant normalization. All higher direct-image lengths are retained as \(h_i\).

Equality in (RF25) has the exact description
\[
\boxed{
\mathfrak d_r(B)-\pi^*\mathfrak d_r(A_0)=0
\text{ numerically}
\iff
B\simeq\pi^*A_0\otimes L,
}
\tag{RF26}
\]
where \(L\) is a line bundle trivial away from the exceptional locus. In the relative formulation this is an isomorphism near that locus, and no unexamined singular points are included in the assertion. For the forward implication, every nonnegative summand in (RF25) vanishes. Hence \(B=A_N\) is locally free, and (RF18) gives
\[
A_i\simeq\pi_i^*A_{i-1}\otimes\mathcal O_{S_i}(-n_iC_i)
\]
at every step. Iteration gives (RF26), with \(L\) a tensor product of the total transforms of these exceptional line bundles. Conversely, tensor invariance of the normalized discriminant and pullback invariance of the Chern number prove equality directly.

## Consequence and limit

The surface lemma applies to any pair of rank-\(r\) reflexive sheaves that agree off the two ordinary flop curves. It proves nonnegativity of their local normalized-discriminant change, with lower bound \(d(r-d)/(2r)\) determined by the first Chern degree modulo rank. The logarithmic result is its rank-three instance.

Consequently every ordinary step can now be included in the logarithmic telescoping inequality, regardless of contained-center residue contact. A complete directed ordinary history still needs the other global hypotheses of the [shared compensation construction](general-log-discriminant-compensation.md#a-complete-conditional-compensation-theorem), in particular the nonnegative initial weighted logarithmic defect and the common endpoint argument. Zero-cost ordinary steps remain possible, including the SNC grid and the arbitrarily high multiplicity homogeneous examples in [contained contact](general-contained-contact-compensation.md). Therefore nonnegativity of every local cost alone does not prove equality-to-nef for every history.

The ordinary-flop proof uses the fact that a generic transverse surface on one side becomes a single point blow-up on the other. Equation (RF25) extends the surface positivity mechanism to any finite chain of smooth point blow-ups, including infinitely near centers. The subsequent [general reflexive theorem](general-reflexive-flop-compensation.md) constructs the graph surface for every directed smooth flop and proves nonnegativity of the complete torsion correction. It also proves monotonicity for \(\Psi_E=-\operatorname{ch}_2(\mathcal F_E)\), whose zero cost forces every old flopping curve into the support. The [invariant-selection theorem](general-initial-log-defect-selection.md) combines that strictness with the exact negative part and the common endpoint, and supplies an automatic initial sign on the stated conic-resolution class.
