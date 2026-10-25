# Frame algebra, defect growth, and quotient uniformization

Date: 2026-10-25. Status: a local conditional defect-gap theorem, an unconditional special-fiber criterion, and a conditional quotient theorem for arbitrary Gorenstein canonical threefold germs, including points on singular curves. The deductions await independent review. Finite generation of the actual frame algebra, and its additional depth condition in the nonzero-defect argument, remain unproved. Unrestricted deformation finiteness is unresolved.

## Result

Let \((R,\mathfrak m)\) be the local ring of a Gorenstein canonical complex threefold germ, essentially of finite type over \(\mathbf C\), and put
\[
U=\operatorname{Spec}R\setminus\{\mathfrak m\}.
\]
Fix a generator of \(\omega_R\). Let \(E_{a,b}\) be the reflexive \(R\)-module obtained by extending the irreducible \(\mathrm{SL}_3\)-tensor of the cotangent bundle on the regular locus, of highest weight \((a,b)\), and write
\[
h=a+b,\qquad
r_{a,b}=\frac{(a+1)(b+1)(a+b+2)}2,\qquad
d_{a,b}=\ell_R\operatorname{Ext}^1_R(E_{a,b},R).
\tag{FA1}
\]
The defects are finite because reflexive modules on a normal Gorenstein threefold are maximal Cohen–Macaulay at every point of codimension at most two. Local freeness on the coarse puncture is not required.

The puncture has quotient singularities. Let \(\pi:\mathscr U\to U\) be its canonical smooth Deligne–Mumford stack and let \(P\to\mathscr U\) be its volume-preserving frame torsor. If the original singularity is isolated, \(\mathscr U=U\). The total space \(P\) is a smooth scheme affine over \(U\), as proved below. Choose representation conventions so that its function algebra and its maximal-unipotent invariant algebra are
\[
\mathcal A=\Gamma(P,\mathcal O_P)
=\bigoplus_{a,b\ge0}E_{a,b}\otimes V_{a,b}^*,
\qquad
\mathcal C=\mathcal A^N
=\bigoplus_{a,b\ge0}E_{a,b}.
\tag{FA2}
\]
Here \(N\subset\mathrm{SL}_3\) is a maximal unipotent subgroup and \(\mathcal C\) has Cartan multiplication. Dualizing the frame convention exchanges the two weight indices and does not change any criterion below. Define
\[
B=\mathcal A/\mathfrak m\mathcal A,
\qquad
D=\mathcal C/\mathfrak m\mathcal C,
\qquad
\lambda=\limsup_{a+b\to\infty}
\frac{d_{a,b}}{r_{a,b}(a+b)}.
\tag{FA3}
\]

The new conclusions are as follows.

* Without assuming finite generation, nine algebraically independent elements of \(B\), or six of \(D\), imply \(\lambda>0\). Explicit constants appear below.
* The algebras \(\mathcal A\) and \(\mathcal C\) are finitely generated over \(R\) simultaneously.
* If they are finitely generated and either algebra satisfies \(S_3\) at its primes over \(\mathfrak m\) of height at least three, then
    \[
    \boxed{
    (\exists\,d_{a,b}>0)\Longrightarrow\lambda>0.
    }
    \tag{FA4}
    \]
    Full Cohen–Macaulayness is unnecessary.
* If \(\mathcal A\) is finitely generated, \(\lambda=0\), and \(d_{2,1}=0\), then
    \[
    \boxed{
    (\operatorname{Spec}R,\mathfrak m)
    \text{ is locally analytically }(\mathbf C^3/H,0)
    \text{ for a finite }H\subset\mathrm{SL}_3.
    }
    \tag{FA5}
    \]
    In particular, finite generation and maximal Cohen–Macaulayness of every \(E_{a,b}\) imply quotient uniformization. This conclusion proves that some flat connection exists on the puncture; it does not prove that an initially chosen connection is flat.

On the reduced global targets covered by the [Schur-defect theorem](general-schur-defect-connection.md#global-exclusion), the established bound is \(\lambda=0\) at every point. Consequently, finite generation together with the stated \(S_3\) condition excludes every local Schur defect and gives (FA5). In the cubic-zero rational-envelope branch, all Schur defects already vanish, so finite generation alone would close this local quotient step at every point, including points on singular curves. Neither finite generation nor the extra \(S_3\) condition is asserted for arbitrary canonical germs.

## Orbifold puncture

The passage from isolated to arbitrary threefold germs uses the puncture's quotient structure. By [Greb–Kebekus–Kovács–Peternell, Proposition 9.3, printed page 110](https://www.numdam.org/item/10.1007/s10240-011-0036-0.pdf#page=24), a klt variety has quotient singularities outside a closed subset of codimension at least three. In dimension three, after shrinking around the chosen point, that exceptional subset contains no other point. Although the proposition describes analytic quotient charts, their completed local rings agree with those of algebraic finite linear quotients. [Artin, Corollary 2.6, printed page 28](https://www.numdam.org/item/PMIHES_1969__36__23_0.pdf#page=7) then supplies common étale neighborhoods. Thus \(U\) has algebraic quotient charts.

The canonical smooth stack \(\pi:\mathscr U\to U\) exists and agrees with \(U\) over its regular locus; see [Fantechi–Mann–Nironi, §4.1, Remark 4.5(1) and Remark 4.9](https://arxiv.org/pdf/0708.1254#page=12). It has no codimension-one stabilizers. The two line bundles \(\omega_{\mathscr U}\) and \(\pi^*\omega_U\) agree off codimension two, hence agree everywhere. The chosen Gorenstein generator therefore gives a nowhere-zero volume form on \(\mathscr U\).

The coarse pushforward is exact on quasi-coherent sheaves. This follows locally from finite-group averaging, or from [Abramovich–Olsson–Vistoli, Definition 3.1 and Theorem 3.2(b), (d), printed page 1077](https://www.numdam.org/item/10.5802/aif.2378.pdf#page=22): finite characteristic-zero stabilizers are linearly reductive. If \(\mathscr E_{a,b}\) is the corresponding tensor bundle on \(\mathscr U\), then
\[
\pi_*\mathscr E_{a,b}=E_{a,b}|_U.
\tag{FA31}
\]
Indeed, on a quotient chart it is a covariant module on a finite smooth cover, hence reflexive, and it agrees with \(E_{a,b}\) on the regular locus. It is also MCM: parameters of the invariant local ring are regular on the finite smooth cover and on its vector bundles, and the invariant module is a direct summand by averaging.

The stack frame torsor has a smooth scheme as total space. On a coarse-étale affine quotient chart \([V/H]\to\mathscr U\), it is
\[
\operatorname{Fr}_{\omega}(T_V)/H.
\tag{FA32}
\]
The frame scheme is affine over the smooth affine \(V\). An element of \(H\) fixing a frame fixes its base point and has identity derivative there. A finite-order automorphism in characteristic zero is formally linearizable at a fixed point, so such an element acts trivially in a neighborhood; effectiveness of the canonical stack forces it to be the identity. Thus \(H\) acts freely on the frame scheme, and its finite quotient is smooth and affine over \(V/H\). Affineness descends étale locally on the coarse base. The resulting algebraic space \(P\) is consequently affine over the scheme \(U\), and is itself a scheme.

In general \(P\to U\) is not a principal bundle over the coarse space. It is a principal \(\mathrm{SL}_3\)-bundle over \(\mathscr U\). What the proof needs is that \(P\) is smooth, is affine over \(U\), and has the function algebra in (FA2). Peter–Weyl decomposition on the stack and the exact coarse pushforward (FA31) give precisely that algebra.

The connection also lifts to this setting. On \(\mathscr U\), define
\[
\mathscr K=\ker\!\left[
\operatorname{Sym}^2\Omega_{\mathscr U}^1\otimes T_{\mathscr U}
\xrightarrow{\operatorname{tr}}\Omega_{\mathscr U}^1
\right]=\mathscr E_{2,1}.
\]
Torsion-free connections preserving the chosen volume form constitute a torsor under \(\mathscr K\) on the étale site. This torsor is locally nonempty: in étale coordinates, the symmetric correction
\[
A_\theta(v,w)=\frac{\theta(v)w+\theta(w)v}{4}
\]
removes the volume connection form while preserving zero torsion. Exact coarse pushforward and the puncture sequence identify its obstruction group as
\[
H^1(\mathscr U,\mathscr K)
=H^1(U,E_{2,1}|_U)
=H^2_{\mathfrak m}(E_{2,1}).
\tag{FA33}
\]
Local duality identifies the last group's Matlis dual with \(\operatorname{Ext}^1_R(E_{2,1},R)\). Hence \(d_{2,1}=0\) trivializes the connection torsor and gives an algebraic torsion-free, volume-preserving connection on \(T_{\mathscr U}\). No ordinary locally free tangent bundle or ordinary connection on the singular coarse puncture is required. Its frame scheme \(P\) carries the solder and connection coframe used below.

## Frame and Cartan algebra

The frame scheme is affine over \(U\). Peter–Weyl decomposition of \(\mathbf C[\mathrm{SL}_3]\), exact coarse pushforward, and reflexive extension across the closed point give (FA2). Taking global sections commutes with this direct sum on the quasi-compact separated puncture. The algebras are normal domains: \(\mathcal A\) is the ring of functions on a smooth integral scheme, and invariant subrings of a normal domain are normal. Moreover,
\[
\mathcal A^{\mathrm{SL}_3}=\Gamma(U,\mathcal O_U)=R.
\tag{FA6}
\]

Over the fraction field of \(R\), the frame torsor is trivial. Its fiber has dimension eight. The Cartan algebra has generic fiber
\[
\mathbf C[\mathrm{SL}_3/N]
\simeq
\frac{\mathbf C[x_1,x_2,x_3,y_1,y_2,y_3]}
{(x_1y_1+x_2y_2+x_3y_3)},
\tag{FA7}
\]
of dimension five. Indeed, \(\mathrm{SL}_3/N\) identifies with the pairs of a nonzero vector and a nonzero covector annihilating it. The complement of that orbit in the normal quadric in (FA7) has codimension two, so the rings of functions agree. Over the stack \(\mathscr U\), the associated Cartan algebra is the corresponding relative quadric algebra. On a coarse-étale quotient chart \([V/H]\), its coarse algebra is the finite-\(H\) invariant ring of that relative quadric over the smooth \(V\). The quadric algebra is Cohen–Macaulay, and so is its finite invariant ring: parameters remain regular on the finite cover, and averaging realizes the invariant ring as a direct summand. Thus \(\operatorname{Spec}\mathcal C\) is Cohen–Macaulay outside its closed fiber, including above singular curves of \(U\).

For completeness, finite generation in (FA2) is equivalent. The transfer isomorphism is
\[
\mathcal A^N
\simeq
\bigl(\mathcal A\otimes_{\mathbf C}
\mathbf C[\mathrm{SL}_3/N]\bigr)^{\mathrm{SL}_3}.
\tag{FA8}
\]
If \(\mathcal A\) is finitely generated, (FA7), (FA8), and reductive invariant theory imply that \(\mathcal C\) is finitely generated. The precise transfer theorem is stated in [Panyushev, Theorem 2.1, printed page 5](https://sfb701.math.uni-bielefeld.de/preprints/sfb11110.pdf#page=5), with attribution to Hadžiev and Grosshans. The relative local-ring statement follows by spreading out over an affine neighborhood and localizing.

Conversely, take finite \(R\)-algebra generators of \(\mathcal C\), their finite-dimensional \(\mathrm{SL}_3\)-spans, and the \(R\)-algebra \(\mathcal A'\) generated by those spans. This is finitely generated and group-stable, and contains \(\mathcal A^N\). If \(\mathcal A/\mathcal A'\ne0\), complete reducibility of rational \(\mathrm{SL}_3\)-representations gives a highest-weight vector in the quotient and an \(N\)-invariant lift in \(\mathcal A\). Such a lift cannot lie outside \(\mathcal A'\), a contradiction. Thus \(\mathcal A'=\mathcal A\).

## Generator estimate

Choose a parameter ideal \(\mathfrak q=(x,y,z)\subset R\), and let \(e=e_{\mathfrak q}(R)\). For any reflexive module \(M\), set
\[
d(M)=\ell_R\operatorname{Ext}^1_R(M,R).
\]
Then
\[
\boxed{\mu_R(M)\le e\operatorname{rank}M+d(M).}
\tag{FA9}
\]

Here is a proof retaining the defect coefficient. Reflexivity makes the first two parameters \(M\)-regular. At every point of the puncture, the local ring has dimension at most two, so reflexivity also makes \(M\) maximal Cohen–Macaulay there. Thus \(d(M)\) is finite. Put
\[
T=H^0_{\mathfrak m}\bigl(M/(x,y)M\bigr).
\]
The two local-cohomology sequences give injections
\[
T\hookrightarrow H^1_{\mathfrak m}(M/xM)
\hookrightarrow H^2_{\mathfrak m}(M).
\]
Local duality over the Gorenstein threefold ring implies \(\ell(T)\le d(M)\). The quotient of \(M/(x,y)M\) by \(T\) is one-dimensional Cohen–Macaulay. Reduction by its parameter \(z\), together with multiplicity associativity, therefore gives
\[
\ell(M/\mathfrak qM)
\le e_{\mathfrak q}(M)+\ell(T)
=e\operatorname{rank}M+\ell(T).
\]
Since \(\mu_R(M)\le\ell(M/\mathfrak qM)\), this proves (FA9).

## Special-fiber growth

Use the increasing height filtrations
\[
F_nB=
\bigoplus_{a+b\le n}(E_{a,b}/\mathfrak mE_{a,b})
\otimes V_{a,b}^*,
\qquad
F_nD=\bigoplus_{a+b\le n}E_{a,b}/\mathfrak mE_{a,b}.
\tag{FA10}
\]
Both are multiplicative. In the Cartan algebra heights add. In the frame algebra, every constituent of a tensor product has highest weight below the sum in dominance order; subtraction of either simple root decreases \(a+b\) by one. Thus multiplication never increases height beyond the sum.

Equation (FA9) gives
\[
\dim_{\mathbf C}F_nB
\le e\sum_{a+b\le n}r_{a,b}^2
+\sum_{a+b\le n}r_{a,b}d_{a,b},
\tag{FA11}
\]
\[
\dim_{\mathbf C}F_nD
\le e\sum_{a+b\le n}r_{a,b}
+\sum_{a+b\le n}d_{a,b}.
\tag{FA12}
\]
The leading coefficients of the elementary weight sums are
\[
\sum_{a+b\le n}r_{a,b}^2
=\frac{n^8}{960}+O(n^7),
\qquad
\sum_{a+b\le n}(a+b)r_{a,b}^2
=\frac{n^9}{1080}+O(n^8),
\tag{FA13}
\]
\[
\sum_{a+b\le n}r_{a,b}
=\frac{n^5}{60}+O(n^4),
\qquad
\sum_{a+b\le n}(a+b)r_{a,b}
=\frac{n^6}{72}+O(n^5).
\tag{FA14}
\]
For example, replace \(r_{a,b}\) by its top homogeneous term \(ab(a+b)/2\) and integrate over \(a,b\ge0\), \(a+b\le1\); lower-degree terms contribute only the displayed errors.

If \(B\) contains nine algebraically independent elements in \(F_cB\), all their monomials of total degree at most \(n\) are linearly independent in \(F_{cn}B\). Hence
\[
\dim F_{cn}B\ge\binom{n+9}{9}.
\]
For finite \(\lambda\), (FA11) and (FA13) give
\[
\limsup_{N\to\infty}\frac{\dim F_NB}{N^9}
\le\frac{\lambda}{1080}.
\]
Comparison proves
\[
\boxed{\lambda\ge\frac1{336c^9}.}
\tag{FA15}
\]
The conclusion is immediate if \(\lambda=+\infty\). In exactly the same way, six algebraically independent elements of \(D\) in \(F_cD\) give
\[
\dim F_{cn}D\ge\binom{n+6}{6},
\qquad
\boxed{\lambda\ge\frac1{10c^6}.}
\tag{FA16}
\]
These two criteria make no finite-generation assumption on either algebra.

## Depth and fiber dimension

Now assume finite generation. Dimension theory over the essentially finite-type local base gives
\[
\dim\mathcal A=11,\qquad \dim\mathcal C=8.
\tag{FA17}
\]
The same first two parameters \(x,y\) are regular on every summand in (FA2), hence on both algebras. Their extended maximal ideals have grade at least two. Since the radical of either extended ideal agrees with the radical of its three-generated parameter ideal, the height theorem gives
\[
2\le\operatorname{ht}(\mathfrak m\mathcal A)\le3,
\qquad
2\le\operatorname{ht}(\mathfrak m\mathcal C)\le3.
\tag{FA18}
\]
The dimension formula for primes in the closed fiber yields
\[
\dim B\in\{8,9\},\qquad \dim D\in\{5,6\}.
\tag{FA19}
\]
If the larger dimension occurs, Noether normalization supplies the required nine or six independent elements, so (FA15) or (FA16) implies \(\lambda>0\). In particular,
\[
\boxed{
\lambda=0\Longrightarrow
\dim B=8,\quad\dim D=5,
\quad\operatorname{ht}(\mathfrak m\mathcal A)
=\operatorname{ht}(\mathfrak m\mathcal C)=3.
}
\tag{FA20}
\]

Čech local cohomology on a finite set of generators of \(\mathfrak m\) commutes with direct sums, so
\[
H^2_{\mathfrak m\mathcal A}(\mathcal A)
=\bigoplus_{a,b}H^2_{\mathfrak m}(E_{a,b})\otimes V_{a,b}^*,
\tag{FA21}
\]
\[
H^2_{\mathfrak m\mathcal C}(\mathcal C)
=\bigoplus_{a,b}H^2_{\mathfrak m}(E_{a,b}).
\tag{FA22}
\]
By local duality, a nonzero Schur defect is equivalent to nonvanishing of either expression.

Suppose \(\mathcal A\) satisfies \(S_3\) at primes over \(\mathfrak m\) of height at least three. If \(\operatorname{ht}(\mathfrak m\mathcal A)=3\), every prime containing that ideal has depth at least three. The grade is therefore at least three, and (FA21) vanishes. A nonzero defect consequently forces height two, hence \(\dim B=9\), and (FA15) proves (FA4). Replacing \(\mathcal A\) by \(\mathcal C\) proves the same statement from its \(S_3\) condition using (FA22).

Outside the closed fiber, \(\mathcal A\) is smooth and \(\mathcal C\) is Cohen–Macaulay by its finite-quotient description. Thus both already satisfy \(S_3\) there. Normality gives \(S_2\) everywhere. The added assumption excludes precisely depth-two points of codimension at least three over the closed point. Without that assumption, the equations allow a nonzero defect with \(\dim B=8\) and \(\dim D=5\). No argument here excludes this possibility for an actual cotangent frame algebra.

## Connection and affine completion

Assume finite generation, \(\lambda=0\), and \(d_{2,1}=0\). The connection construction on the [orbifold puncture](#orbifold-puncture), which extends the earlier [isolated connection construction](general-schur-defect-connection.md#local-connection), gives a torsion-free algebraic connection \(\nabla\) on \(T_{\mathscr U}\) preserving the volume form. Equation (FA33) shows that only this one defect is needed.

Put \(Z=\operatorname{Spec}\mathcal A\). The canonical map identifies
\[
P=Z\setminus V(\mathfrak m\mathcal A).
\tag{FA23}
\]
Indeed, take a finite principal cover \(D(f_i)\) of \(U\). The preimage \(P_{f_i}\) is affine, and localization of global functions on the quasi-compact separated scheme \(P\) gives
\[
\mathcal A_{f_i}=\Gamma(P_{f_i},\mathcal O).
\]
These affine identifications glue to (FA23). By (FA20), its boundary has codimension at least three.

The solder form and the connection form on the frame bundle combine to an algebraic coframe
\[
\Theta:T_P\xrightarrow{\sim}
\mathcal O_P\otimes
(\mathbf C^3\oplus\mathfrak{sl}_3).
\tag{FA24}
\]
For cotangent-frame conventions the first summand is replaced by its dual; it is still the faithful three-dimensional determinant-one representation. This is the usual horizontal–vertical decomposition supplied by a connection. Curvature does not affect its invertibility.

The normal scheme \(Z\) has reflexive tangent sheaf. Hartogs extension across (FA23), applied to the isomorphism and its inverse, gives
\[
T_Z\simeq\mathcal O_Z^{\oplus11}.
\tag{FA25}
\]
Its singular locus is contained in the boundary and has codimension at least three. The Lipman–Zariski theorem in this codimension range therefore implies that \(Z\) is smooth. One precise route is [Graf, Theorem 2](https://arxiv.org/pdf/1905.01983#page=1), which extends reflexive one-forms logarithmically when the singular locus has codimension at least three, followed by [Graf–Kovács, Theorem 1.2](https://arxiv.org/pdf/1301.7315#page=2), which turns that extension property and a locally free tangent sheaf into smoothness. Neither step assumes that \(Z\) is klt or Cohen–Macaulay.

If all \(E_{a,b}\) are maximal Cohen–Macaulay, an alternative direct argument gives the needed boundary codimension: all three parameters \(x,y,z\) are regular on every summand of \(\mathcal A\), so \(\operatorname{ht}(\mathfrak m\mathcal A)\ge3\). Thus the all-MCM special case does not need the growth calculation to obtain (FA25).

## Stabilizer and quotient

The coframe now extends as an ordinary regular coframe on the smooth \(Z\). For \(\xi\in\mathfrak{sl}_3\), let \(\xi_Z\) be its fundamental vector field. The identity
\[
\Theta(\xi_Z)=(0,\xi)
\tag{FA26}
\]
holds on the dense open frame torsor, hence throughout \(Z\). Consequently every stabilizer has zero Lie algebra. In characteristic zero it is finite. Smoothness is used here: before (FA25) is converted to smoothness, a reflexive coframe cannot simply be evaluated on arbitrary Zariski tangent vectors at a singular point.

By (FA6), the affine quotient is \(\operatorname{Spec}R\). Choose a closed orbit in the fiber over \(\mathfrak m\), with stabilizer \(H\). Luna's slice theorem supplies a smooth three-dimensional slice with this finite stabilizer; the quotient germ is the quotient of its tangent space by \(H\). The smooth-slice and linear normal-space statements are in [Luna, *Slices étales*, printed page 97, theorem and Remark 1](https://www.numdam.org/item/MSMF_1973__33__81_0.pdf#page=18); printed page 98 explains the analytic local form.

The equivariance of (FA24) is
\[
R_g^*\Theta=(g^{-1}\oplus\operatorname{Ad}(g^{-1}))\Theta
\tag{FA27}
\]
in tangent-frame conventions. The orbit tangent space is exactly the \(\mathfrak{sl}_3\) summand. Thus the normal representation of \(H\) is the faithful three-dimensional standard representation, or its dual in cotangent conventions. It has determinant one. This proves (FA5).

The essentially finite-type local setting causes no additional hypothesis in this step. Finite generation, the group action, and the coframe and its inverse spread to an affine neighborhood. Since the invariant algebra localizes to \(R\), finite generation of reductive invariants permits shrinking that neighborhood until its quotient is the original base neighborhood. Apply the slice theorem at the chosen closed orbit there. Equivalently, take the corresponding analytic germs.

The resulting finite quotient carries the flat connection descended from the ordinary connection on \(\mathbf C^3\). This establishes existence of a flat connection after uniformization; the proof never equates zero torsion or volume preservation with zero curvature.

## Multiplicity does not imply finite generation

There is a concrete reason to retain the finite-generation hypothesis even when every coefficient module is MCM. The following normal-domain example has free coefficient modules and the exact regular-representation multiplicities in its special fiber. It is an obstruction to an abstract multiplicity argument, not a counterexample to the punctured-threefold assertion.

Let \(Q=\mathbf C[\mathrm{SL}_3]\), filtered by degree in matrix coordinates. Then
\[
\operatorname{gr}Q=\mathbf C[\operatorname{Mat}_3]/(\det)
\]
is a domain, so \(\deg(fg)=\deg f+\deg g\). Fix an irrational \(\alpha>0\), and define
\[
\mathcal T_\alpha=
\left\{\sum_n t^nf_n:\ n\ge\alpha\deg f_n\right\}
\subset\mathbf C[t]\otimes Q.
\tag{FA28}
\]
The function
\[
v\!\left(\sum_n t^nf_n\right)
=\min_n\{n-\alpha\deg f_n\}
\]
extends to a valuation on the fraction field. Irrationality distinguishes the possible leading pairs of integer degree and exponent, and the domain property of \(\operatorname{gr}Q\) makes leading degrees additive. Thus \(\mathcal T_\alpha\) is the intersection of the normal Laurent algebra \(\mathbf C[t,t^{-1}]\otimes Q\) with the valuation ring \(v\ge0\), and is normal. Also,
\[
\mathcal T_\alpha[t^{-1}]
=\mathbf C[t,t^{-1}]\otimes Q,
\tag{FA29}
\]
so it is an actual trivial \(\mathrm{SL}_3\)-torsor away from \(t=0\).

The matrix-coordinate degree of the \((a,b)\) Peter–Weyl block is \(a+2b\). Consequently,
\[
\mathcal T_\alpha=
\bigoplus_{a,b\ge0}
t^{\lceil\alpha(a+2b)\rceil}\mathbf C[t]
\otimes\operatorname{End}(V_{a,b}).
\tag{FA30}
\]
Every isotypic coefficient is free over \(\mathbf C[t]\), and \(\mathcal T_\alpha/t\mathcal T_\alpha\) has each irreducible representation with multiplicity exactly \(r_{a,b}\).

Nevertheless \(\mathcal T_\alpha\) is not finitely generated. Any finite generating set may be replaced by its finitely many homogeneous \(t\)-components. Among its elements of positive matrix degree, the minimum slope \(n/\deg f\) is some \(\beta>\alpha\). Products preserve the lower bound \(n\ge\beta\deg f\), and addition or cancellation cannot lower it. But
\[
t^{\lceil\alpha N\rceil}x_{11}^N\in\mathcal T_\alpha
\]
has slope tending to \(\alpha\), a contradiction.

The special fiber also displays the possible nilpotent accumulation. Each element in a nontrivial block becomes nilpotent, since for its positive degree \(d\),
\[
N\lceil\alpha d\rceil-\lceil\alpha Nd\rceil>0
\]
for all sufficiently large \(N\). These blocks form a nil ideal. It is not nilpotent: for every fixed \(N\), irrational recurrence supplies \(d\) with \(N\lceil\alpha d\rceil=\lceil\alpha Nd\rceil\), and the corresponding power of \(t^{\lceil\alpha d\rceil}x_{11}^d\) survives. Thus normality of the total algebra does not exclude an infinitely accumulating nilpotent obstruction in a parameter fiber.

In this example the degeneration occurs along the divisor \(t=0\). In particular, \(\mathcal T_\alpha\) is not the full ring of functions of its punctured torsor: that full ring contains \(t^{-1}\). The actual algebras in (FA2) are defined by reflexive extension over a puncture of codimension three. Any successful finite-generation proof must use that additional extension property; exact multiplicities, normality, and generic torsor structure alone are insufficient.

## Remaining bridge

The local nonzero-defect problem has been reduced to two concrete algebraic alternatives: produce enough independent special-fiber functions directly, or prove finite generation and rule out the indicated failure of \(S_3\). The all-Schur-MCM branch needs only finite generation. The Cartan algebra is an equivalent and smaller object for that question, with generic fiber the five-dimensional quadric (FA7).

No finite-generation theorem has been obtained from the currently available inputs. In particular, \(H^1(P,\mathcal O_P)=0\), which follows from all-Schur MCM, is not by itself the affineness hypothesis requiring cohomology vanishing for all coherent ideal sheaves. The polynomial upper bounds in (FA11)–(FA14) likewise do not prove finite generation. An ordinary connection supplies an algebraic parallelism on the existing torsor, but the proof above still requires an affine completion of finite type before applying extension and slice theorems.

No ascent of a smooth projective crepant resolution through a local quasi-étale cover is used. The quotient conclusion holds at arbitrary Gorenstein canonical threefold points through the canonical-stack construction, and does not by itself settle the separate global deformation-finiteness problem.

The continuation [Reflexive tensor finiteness and connection extension](general-reflexive-connection-extension.md#result) gives a finite-height detector for an analytic or henselian Gorenstein canonical threefold local ring, including nonisolated germs, provided a maximal modifying module exists over that same ring. If its basic representative has \(n\) indecomposable summands, vanishing of \(d_{a,b}\) for \(a+b\le2n\) implies a finite \(\mathrm{SL}_3\) quotient and finite generation of the frame algebra. Thus it closes the all-Schur-MCM branch under the MM-existence hypothesis; general MM existence, or termination of the cotangent-generated compatible modifying tower, remains unproved and does not follow here from a crepant resolution or terminalization alone.
