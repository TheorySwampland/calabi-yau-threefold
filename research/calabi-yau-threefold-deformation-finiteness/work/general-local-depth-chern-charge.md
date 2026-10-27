# Local depth and exceptional Chern charge

Date: 2026-10-27. Status: an exact local-duality and exceptional-colength bridge, with two actual cotangent calibrations. The local depth defect is detected by a constant term of a paired colength polynomial; the exceptional second-Chern charge is a linear coefficient. A cubic hypersurface cone has quintic symmetric depth growth but only cubic unnormalized initial charge. On the scalar quotient, a positive cotangent hull width disappears entirely under divisorial pullback. A finite-cover pushforward proposition retains higher images and hull widths with a favorable sign. These results identify why the present numerical estimates do not imply local depth vanishing at Chern equality. They do not give a compact Chern-equality counterexample, and the new deductions await independent mathematical review.

This continues the [cotangent extraction ledger](general-initial-defect-extraction-ledger.md), [relation compensation](general-cotangent-relation-compensation.md), and [hypersurface-cover detector](general-cotangent-hypersurface-detector.md). The three quantities kept separate are a local Ext length, a finite cotangent hull width, and a divisor pairing with the second Chern character.

## Setting

Let \((Y,y)=\operatorname{Spec}R\) be an isolated complex Gorenstein canonical threefold germ, and let
\[
f:X\longrightarrow Y
\tag{DC1}
\]
be a projective smooth crepant resolution, an isomorphism away from \(y\). The discussion may equally be made after shrinking an algebraic neighborhood or completing the local base. All lengths are at \(y\). Intersections on \(X\) have proper support in the exceptional fiber; no absolute noncompact Chern number is used.

Let \(M\) be a reflexive \(R\)-module of rank \(r\), locally free on the puncture, and set
\[
B=(f^*M)^{**},
\qquad
\epsilon(M)=\ell_R\operatorname{Ext}^1_R(M,R),
\qquad
h_i(B)=\ell_R R^if_*B.
\tag{DC2}
\]
The principal application is
\[
M=M_m=\operatorname{Sym}^{[m]}\Omega_Y^1,
\qquad r=r_m=\binom{m+2}{2},
\qquad\epsilon_m=\epsilon(M_m).
\tag{DC3}
\]
On the smooth threefold \(X\), the reflexive sheaf \(B\) is locally free off finitely many points. Write
\[
e_X(B)=\ell_R f_*\mathcal Ext_X^1(B,\mathcal O_X).
\tag{DC4}
\]
This is a point defect upstairs. It is distinct from \(\epsilon(M)\), which is measured downstairs.

## Exact depth bridge

The full reflexive pullback has
\[
f_*B=M,
\qquad f_*B^*=M^*.
\tag{DC5}
\]
For the first equality, the adjunction map includes \(M\) into the pushforward, while restriction to the puncture embeds that pushforward into the reflexive extension \(M\). For the second, pull back the evaluation pairing. At every codimension-one point of \(X\), the torsion-free pullback of \(M\) is already free and equals \(B\); a pulled-back functional therefore acts regularly on \(B\). Reflexive extension gives \(f^*M^*\to B^*\), and the same two inclusions prove the result. This does not assert \(B^*=(f^*M^*)^{**}\); the latter inclusion can have a divisorial quotient.

There is also a useful vanishing particular to this full pullback:
\[
\boxed{R^2f_*B=0.}
\tag{DC6}
\]
Indeed, let \(A\) be the torsion-free image of \(f^*M\) in \(B\). A finite set of generators of \(M\) gives a surjection \(\mathcal O_X^s\to A\). The target is rational, so \(R^{>0}f_*\mathcal O_X=0\), and fibers have dimension at most two. The long exact sequence gives \(R^2f_*A=0\). The quotient \(B/A\) is supported on curves and points in the fiber, so its second higher direct image vanishes, proving (DC6).

Local Gorenstein duality gives \(\operatorname{Ext}^{i\ge2}_R(M,R)=0\), while the first Ext module has finite length. Its length is also \(\dim H^1(Y\setminus\{y\},M)\). The duality statement used here is [Stacks Project, Lemma 47.18.4](https://stacks.math.columbia.edu/tag/0AAK).

Crepancy identifies \(f^!\mathcal O_Y\) with \(\mathcal O_X\). Proper duality therefore gives
\[
Rf_*R\mathcal Hom_X(B,\mathcal O_X)
\simeq R\operatorname{Hom}_R(Rf_*B,R).
\tag{DC7}
\]
This is [Stacks Project, Section 48.19, item 2 and item 4(c)](https://stacks.math.columbia.edu/tag/0AU3), with the Gorenstein dualizing complexes trivialized and shifted by dimension three.

Here is a finite-length derivation that does not infer lengths from an equality in the ordinary Grothendieck group of \(R\). Put
\[
D=\operatorname{Ext}^1_R(M,R),
\qquad H=R^1f_*B,
\qquad T=f_*\mathcal Ext_X^1(B,\mathcal O_X).
\]
Dualize the truncation triangle \(M\to Rf_*B\to H[-1]\), using (DC6). If \(A_1,A_2\) denote the degree-one and degree-two cohomology of its dual middle complex, the resulting finite sequence is
\[
0\longrightarrow A_1\longrightarrow D
\longrightarrow H^\vee\longrightarrow A_2\longrightarrow0,
\tag{DC8}
\]
where \(\vee\) is Matlis duality. On the other side of (DC7), the only nonzero sheaf Exts of \(B\) have degrees zero and one. Their truncation gives
\[
0\longrightarrow R^1f_*B^*
\longrightarrow A_1\longrightarrow T
\longrightarrow R^2f_*B^*
\longrightarrow A_2\longrightarrow0.
\tag{DC9}
\]
Taking alternating finite lengths in these two exact sequences yields
\[
\boxed{
\epsilon(M)
=e_X(B)+h_1(B)+h_1(B^*)-h_2(B^*).
}
\tag{DC10}
\]
In symmetric form one may insert the zero term \(-h_2(B)\). In particular,
\[
\epsilon(M)\le e_X(B)+h_1(B)+h_1(B^*).
\tag{DC11}
\]
The potentially adverse \(h_2(B^*)\) must be retained; it does not vanish merely because the target is rational.

If \(B\) is a vector bundle, the two sequences combine into
\[
0\longrightarrow R^1f_*B^*
\longrightarrow\operatorname{Ext}^1_R(M,R)
\longrightarrow(R^1f_*B)^\vee
\longrightarrow R^2f_*B^*
\longrightarrow0.
\tag{DC12}
\]
If the resolution has fibers of dimension at most one, the last term is zero, so the depth defect is exactly the sum of the two first-image heights. It is still not a divisor Chern pairing.

## Exceptional colength polynomial

Let \(F\ge0\) be an integral exceptional Cartier divisor over \(y\). Define actual submodules
\[
M_k=f_*B(-kF)\subset M,
\qquad
M_k'=f_*B^*(-kF)\subset M^*,
\tag{DC13}
\]
and their finite colengths
\[
\lambda_B(k)=\ell(M/M_k),
\qquad
\lambda_{B^*}(k)=\ell(M^*/M_k').
\tag{DC14}
\]
These are the filtrations furnished by the two actual lattices on \(X\); an arbitrary adic filtration is not being substituted.

Multiplication by the equation of \(kF\) is injective on the torsion-free sheaf \(B\). Riemann–Roch applied to the resulting sheaf on the proper thickening \(kF\) gives
\[
\begin{aligned}
\chi(kF,B|_{kF})
={}&\frac r6k^3F^3
-\frac12k^2c_1(B)F^2\\
&+k\left(\operatorname{ch}_2(B)F
+\frac r{12}c_2(X)F\right).
\end{aligned}
\tag{DC15}
\]
The formula follows by multiplying \(\operatorname{ch}(B)\operatorname{td}(X)\) by \(1-e^{-kF}\). The term \(\operatorname{ch}_3(B)\), including its point-defect information, drops out. Since \(c_1(B^*)=-c_1(B)\) and \(\operatorname{ch}_2(B^*)=\operatorname{ch}_2(B)\), adding the two formulas cancels the quadratic coefficient.

Set
\[
H_F(k)=h_1(B(-kF))+h_1(B^*(-kF))
-h_2(B(-kF))-h_2(B^*(-kF)).
\tag{DC16}
\]
The two restriction long exact sequences, (DC5), and (DC10) give the exact identity for every integer \(k\ge0\):
\[
\boxed{
\begin{aligned}
\lambda_B(k)+\lambda_{B^*}(k)+H_F(k)
={}&\frac r3F^3k^3\\
&+2k\left(\operatorname{ch}_2(B)F
+\frac r{12}c_2(X)F\right)
+\epsilon(M)-e_X(B).
\end{aligned}
}
\tag{DC17}
\]
No sign is assigned to \(H_F(k)\). This term is required when \(-F\) is only relatively nef, as may happen for an actual prepared negative part.

If \(-F\) is relatively ample, relative Serre vanishing makes \(H_F(k)=0\) for sufficiently large \(k\). Thus
\[
\boxed{
\begin{aligned}
\lambda_B(k)+\lambda_{B^*}(k)
={}&\frac r3F^3k^3
+2k\left(\operatorname{ch}_2(B)F
+\frac r{12}c_2(X)F\right)\\
&+\epsilon(M)-e_X(B)
\qquad(k\gg0).
\end{aligned}
}
\tag{DC18}
\]
The vanishing threshold may depend on \(M\). No threshold uniform in the symmetric degree is asserted.

This separates the two numerical roles precisely. After the cubic rank term is removed, the second-Chern pairing is the linear coefficient. The local depth defect, corrected by the upstairs point defect, is the constant coefficient. Taking finite differences in \(k\) to extract the Chern pairing removes that constant. Conversely, recovering the constant requires the actual colengths or heights, not the intersection numbers of \(F\) alone. Positivity of those colengths supplies no general upper bound for a positive constant coefficient.

For a rational prepared divisor \(N\), apply (DC17) to an integral multiple of \(N\). Relative nefness by itself does not permit replacing (DC17) by (DC18). Scaling \(N\) also scales a Chern pairing while leaving \(\epsilon_m\) unchanged; a quantitative comparison must specify the normalization and the nonzero support of its divisor.

## Cubic cone calibration

Let \(S\subset\mathbf P^3\) be a smooth cubic surface, put \(H=-K_S\), and contract the zero section
\[
f:X=\operatorname{Tot}(K_S)\longrightarrow Y=C(S,H).
\tag{DC19}
\]
The target is an actual isolated cubic hypersurface singularity, and \(f\) is smooth, projective over \(Y\), and crepant. With \(E=S\), one has \(E^3=3\), \(-E\) relatively ample, and \(c_2(X)E=6\). Thus \(N=E\) is a nonzero effective anti-nef point divisor and its supported square form is positive.

For this hypersurface, the ordinary symmetric differential module has a length-one free presentation and is already reflexive. The actual full pullbacks are
\[
M_m=\operatorname{Sym}^m\Omega_Y^1,
\qquad
B_1=\Omega_X^1(\log E)(-E),
\qquad
B_m=\operatorname{Sym}^mB_1.
\tag{DC20}
\]
For the last equality, ordinary pullback commutes with ordinary symmetric power, and its image at every exceptional discrete valuation ring is the symmetric power of the differential image. Both reflexive extensions then agree. This argument uses the actual hypersurface presentation; it does not exchange arbitrary reflexive symmetric powers with divisorial pullback.

Put
\[
a_m=\binom{m+3}{4}
=\frac{r_m m(m+3)}{12}.
\]
Here \(c_1(B_1)=-2E\) and
\(\Theta(B_1)E=8\), where
\(\Theta(B)=-\operatorname{ch}_2(B)+c_1(B)^2/6\).
The rank-three symmetric-character formula gives the exact charge
\[
\boxed{
I_m:=-\operatorname{ch}_2(B_m)E
=8a_m-\frac23r_m m^2
=2r_m m.
}
\tag{DC21}
\]
It is cubic in \(m\).

The local depth has a different order. Let \(W\) be the Atiyah extension on \(S\):
\[
0\longrightarrow\Omega_S^1\longrightarrow W
\longrightarrow\mathcal O_S\longrightarrow0.
\]
The [punctured-cone calculation](general-local-symmetric-defect-selection.md#punctured-cone-identity) gives the actual local-cohomology identity
\[
\epsilon_m=\sum_{j\in\mathbf Z}
 h^1\bigl(S,\operatorname{Sym}^mW(jH)\bigr).
\tag{DC22}
\]
Its surface Riemann–Roch polynomial is
\[
\frac{\chi(S,\operatorname{Sym}^mW(jH))}{r_m}
=1+\frac32j(j+1)-mj-\frac12m^2-\frac52m.
\tag{DC23}
\]
The leading polynomial in \(t=j/m\) is
\(3t^2/2-t-1/2\), negative on \((-1/3,1)\). Summing \(h^1\ge-\chi\) over that interval gives
\[
\boxed{
\liminf_{m\to\infty}\frac{\epsilon_m}{r_m m^3}
\ge\int_{-1/3}^{1}\left(-\frac32t^2+t+\frac12\right)dt
=\frac{16}{27}.
}
\tag{DC24}
\]
Thus the actual symmetric depth grows at least quintically, although (DC21) grows only cubically. In particular, neither
\[
\epsilon_m\le C I_m
\qquad\text{nor}\qquad
\epsilon_m\le C m I_m
\tag{DC25}
\]
can hold for a constant independent of \(m\), even for this fixed actual crepant contraction and nonzero anti-nef divisor.

All the \(B_m\) are vector bundles, so \(e_X(B_m)=0\). Their depth defect is carried by the higher direct images in (DC10), rather than by isolated nonfree points of the pulled-back sheaf. Determinant normalization does not remove the order discrepancy: for \(3\mid m\),
\[
\widetilde B_m=B_m\otimes\mathcal O_X(2mE/3),
\qquad
c_1(\widetilde B_m)=0,
\qquad
-\operatorname{ch}_2(\widetilde B_m)E=8a_m,
\tag{DC26}
\]
which is quartic, still one order below \(\epsilon_m\). The centered lattice can have different pushforward widths, so it is not substituted into (DC10) without those corrections.

This is a local obstruction to uniform proportional depth-to-initial-charge estimates. It does not assert that \(E\) is the negative part of a specified compact movable class, nor that a compact Chern-zero class realizes this singularity with positive fixed coefficient. In particular, it is not a counterexample to the existing strict complete-intersection compensation theorem.

## Scalar cotangent hull width

There is also an actual cotangent example where a finite point width creates no divisorial change at all. Let
\[
R=\mathbf C[x,y,z]^{\boldsymbol\mu_3},
\qquad
A=\Omega_R^1/\operatorname{tors},
\qquad M=\Omega_R^{[1]},
\tag{DC27}
\]
with the scalar action, and work at the vertex. Then
\[
\boxed{\ell_R(M/A)=8.}
\tag{DC28}
\]
To calculate this, use the Veronese grading \(R_n=\operatorname{Sym}^{3n}V\), where \(V\) is spanned by the coordinate functions. The covariant module has
\[
M_n=\operatorname{Sym}^{3n-1}V\otimes V.
\]
In degree one, \(\dim M_1=18\), while \(dR_1\) has dimension ten. In degree two, the multiplication-differentiation map
\[
\operatorname{Sym}^3V\otimes\operatorname{Sym}^3V
\longrightarrow\operatorname{Sym}^5V\otimes V,
\qquad a\otimes b\longmapsto a\,db
\tag{DC29}
\]
is surjective. Its target is the sum of the two multiplicity-one representations \(\operatorname{Sym}^6V\) and \(\mathbb S_{(5,1)}V\). The images of \(x^3d(x^3)\) and
\(x^3d(x^2y)-x^2y\,d(x^3)=x^5dy-x^4y\,dx\)
are nonzero in these respective summands. Multiplication by \(R\) then gives surjectivity in every degree at least two. Hence the only hull width is the degree-one difference \(18-10=8\).

On the actual smooth crepant resolution
\[
f:X=\operatorname{Tot}\mathcal O_{\mathbf P^2}(-3)\longrightarrow\operatorname{Spec}R,
\]
the two torsion-free pullbacks coincide, and are already locally free:
\[
\boxed{
(f^*A)/\operatorname{tors}
=(f^*M)/\operatorname{tors}
=\Omega_X^1(\log E)(-E).
}
\tag{DC30}
\]
For a direct check on the chart with homogeneous coordinate \(x\ne0\), use
\(u=x^3\), \(a=y/x\), \(b=z/x\).
The ordinary differentials \(du,d(ua),d(ub)\) generate
\(du,u\,da,u\,db\).
Every pulled-back quadratic-coefficient covariant form belongs to the same lattice; for instance,
\[
x^2dx=\tfrac13du,
\qquad x^2dy=\tfrac a3du+u\,da,
\qquad x^2dz=\tfrac b3du+u\,db.
\tag{DC31}
\]
The other charts give the same conclusion. Thus the positive finite hull width in (DC28) is invisible to every upstairs determinant and second-Chern change between these two actual cotangent lattices.

In this example \(\epsilon(M)=0\): a quotient covariant module is a direct summand of a finite sum of the regular covering ring, hence is maximal Cohen–Macaulay. Therefore (DC28) is not an Ext-depth computation. The example shows precisely why a finite hull width, including a large width in a symmetric degree, cannot be converted to a lower divisorial charge from its length alone. The actual pullback map and its saturation remain necessary.

## Chern equality and cumulative growth

In the current relation-compensation argument the bulk coefficient is
\(a_m\asymp m^4\), while the proved initial estimate has the form
\[
I_m\ge-C_Nm^3.
\tag{DC32}
\]
At Chern equality the nonnegative transport and endpoint terms therefore satisfy only
\[
Q_m+R_m\le C_Nm^3.
\tag{DC33}
\]
The [hypersurface-cover detector](general-cotangent-hypersurface-detector.md#result) supplies
\[
\sum_{m=1}^{M}\epsilon_m
\ge\frac1{|G|}\binom{M+3}{4}+O(M^3).
\tag{DC34}
\]
A proposed lower bound \(Q_m\ge c\epsilon_m\) would be compatible with (DC33)–(DC34): both cumulative quantities may be quartic. Nonnegative weighted summation multiplies the allowed error and the proposed depth contribution by the same weights. It does not create a missing asymptotic power. An extra factor of \(m\), an independent strict finite-rank initial sign, or a stronger estimate on the actual heights would be a new substantive input. The cubic-cone calibration rules out obtaining such a universal amplification merely from local Chern-versus-depth proportionality.

Summing (DC18) over \(m\) also leaves \(\sum\epsilon_m\) in the constant coefficient with respect to the exceptional-thickening parameter \(k\). The cubic and linear coefficients sum separately. Thus cumulative local Euler length is detected by the full colength polynomial, but is erased by the finite differences that isolate its Chern coefficient.

There is one already-established qualitative bridge at an actual flop. [Zero-wall descent](general-reflexive-zero-wall-descent.md#result) says that zero transport cost is equivalent to local freeness of the common reflexive pushforward. If that pushforward has independently been identified with the intrinsic module \(M_m\) of the relevant germ, zero cost forces \(\epsilon_m=0\) there. The identification is necessary: the transported lattice at an intermediate contraction can retain other exceptional boundary data. Moreover, (DC33) does not assert zero cost in any fixed degree.

Finally, no estimate against an initial fixed part can detect a germ whose actual limiting coefficient cycle \(N_y\) is zero. The local module and its depth do not disappear when that coefficient vanishes. The present formulas therefore provide an exact bridge and concrete limits to its use, rather than a proof that Chern equality annihilates all local symmetric depth defects.

## Finite-cover pushforward correction

There is a favorable actual-sheaf correction for the new finite-cover construction, independent of any proposed inequality between depth and Chern charge. Suppose \(V\to Y\) is a finite Galois cover with group \(G\), étale away from the isolated point. Normalize \(X\times_YV\), and choose a \(G\)-equivariant smooth resolution unchanged over that puncture. Its map to \(X\) factors as
\[
\widetilde X\xrightarrow{r}Z\xrightarrow{q}X,
\qquad p=q\circ r,
\tag{DC35}
\]
where \(Z\) is normal, \(q\) is finite, and \(r\) is birational. Let \(\mathcal A\) be a \(G\)-equivariant reflexive sheaf on \(\widetilde X\), locally free on the punctured cover, whose restriction there descends to a vector bundle on \(X\setminus f^{-1}(y)\). Define
\[
P=(p_*\mathcal A)^G,
\qquad H=P^{**},
\qquad W=H/P,
\qquad T_i=(R^ip_*\mathcal A)^G.
\tag{DC36}
\]
Then \(P\) is torsion-free: multiplication by a nonzero function on \(X\) is injective on the torsion-free sheaf \(\mathcal A\), and taking invariants is a direct-summand operation. Étale descent makes \(P\) locally free off \(f^{-1}(y)\). Consequently \(W\) has only curve and point support in that fiber.

A birational morphism to a normal threefold is an isomorphism at the generic point of each divisor. Hence \(R^1r_*\mathcal A\), and therefore \(T_1\), has support of dimension at most one. The locus of two-dimensional fibers is zero-dimensional: a family of such fibers over a curve would have dimension three inside the proper exceptional subset of the irreducible threefold. Cohomological dimension, or formal functions on the fibers, therefore makes \(T_2\) point-supported and kills \(T_i\) for \(i>2\). Every one of these supports is vertical over \(y\), since the construction is finite étale and unchanged on the puncture.

Write \(K=(Rp_*\mathcal A)^G\) for the actual derived invariant pushforward. Since \(\operatorname{ch}_2(T_2)=0\), additivity gives the exact formula
\[
\boxed{
-\operatorname{ch}_2(H)N
=-\operatorname{ch}_2(K)N
-N[T_1]_2-N[W]_2
\ge-\operatorname{ch}_2(K)N
}
\tag{DC37}
\]
for every effective exceptional \(N\) with \(-N\) \(f\)-nef. Both curve cycles are effective and vertical, so their intersections with \(N\) are nonpositive. All invariant functors here are exact because the ground field has characteristic zero.

Reflexive nonfree points of \(\mathcal A\) produce no omitted codimension-two term: on smooth \(\widetilde X\) they form a finite set, whose direct image remains zero-dimensional. Their contribution to derived pushforward is already contained in (DC36). The formula requires neither local freeness of \(\mathcal A\) everywhere nor vanishing of \(R^1p_*\mathcal A\).

Thus a virtual initial lower bound obtained upstairs passes to the actual reflexive sheaf \(H\) with a favorable correction. This proposition supplies the pushforward step only; the upstairs leading sign and the equivariant Riemann–Roch estimate are separate inputs. It constructs a new lattice on \(X\), and does not identify that lattice with the ordinary reflexive pullback of the downstairs symmetric cotangent module or equate its Chern pairing with \(\epsilon_m\).
