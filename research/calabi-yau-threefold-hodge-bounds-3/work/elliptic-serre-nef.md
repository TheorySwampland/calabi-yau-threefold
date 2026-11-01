# Serre sections reduce curve positivity to the actual base fibre

Date: 2026-11-01. Fourth-batch continuation. The Hartshorne–Serre bundle of a supplied smooth elliptic witness gives an actual nefness criterion for the curve blowup: only the curve components of one degree-one subsystem base need to be checked. If its reduced curve support is the witness alone, the curve Seshadri constant is at least one. This does not supply the threshold two needed for the proposed adjoint-volume decrease. New deductions await separate mathematical review.

## Retained Serre data

Use the actual smooth strict projective CY source $X$, nef-big minimum selector $H$, finite complete degree-one base, and section atomicity

$$
h^0(X,H-D)\le1\qquad(0<D\text{ integral effective}).
\tag{1}
$$

Let $C$ be a supplied smooth elliptic degree-one witness through a reduced complete base point $p$, with

$$
H|_C=\mathcal O_C(p),\qquad HC=1,\qquad
N:=N_{C/X}\text{ semistable of degree zero},\qquad H^0(C,N)=0.
\tag{2}
$$

Retain the Hartshorne–Serre bundle and its section from the [Serre operation](elliptic-serre-operation.md):

$$
0\longrightarrow\mathcal O_X\xrightarrow{s}\mathcal E
\longrightarrow I_C\longrightarrow0,\qquad
\det\mathcal E=\mathcal O_X,\qquad
\mathcal E|_C\simeq N.
\tag{3}
$$

Put $\mathcal F=\mathcal E(H)$, $r=h^0(X,H)$, and

$$
U=H^0(X,H I_C),\qquad
A=H^0(X,H)\,s\subset H^0(X,\mathcal F).
$$

The restriction of $H$ to $C$ has full rank one, so $\dim U=r-1$. Nef-big vanishing gives a surjection $H^0(\mathcal F)\twoheadrightarrow U$, hence $h^0(\mathcal F)=2r-1$.

The actual base of $U$ has no prime component when $r\ge3$, by (1). Away from the original finite complete base, it is the raw degree-one-map fibre through the image of $C$. If that raw image is nonnormal, it may include more than one fibre of the normalized first-image morphism. The statements below use $\operatorname{Bs}(U)$ itself and do not identify those fibres.

## Generation away from this base

At any $x\notin\operatorname{Bs}(U)$ choose $u\in U$ with $u(x)\ne0$ and a lift $v\in H^0(\mathcal F)$. Such $x$ is outside $C$ and outside the original complete base. Choose $h\in H^0(H)$ nonzero at $x$. The two sections $hs$ and $v$ satisfy

$$
(hs)\wedge v=h\,u\in H^0(X,2H),
\tag{4}
$$

up to the fixed determinant sign. This is nonzero at $x$, so $\mathcal F$ is generated there.

Consequently any negative-degree line quotient of the pullback of $\mathcal F$ to the normalization of an integral curve must occur on a curve contained in $\operatorname{Bs}(U)$. The restriction $\mathcal F|_C=N\otimes\mathcal O_C(p)$ is semistable of positive slope, so $C$ itself supplies no negative quotient.

## A finite curve criterion

For each integral curve component $D\ne C$ of $\operatorname{Bs}(U)$, let $\nu_D:\widetilde D\to D$ be its normalization. Define $Z_D$ to be the zero divisor of the pulled-back section $\nu_D^*s$ after taking its common vanishing factor, and put $m_D=\deg Z_D$. Equivalently, its ideal is the invertible image of $I_C\mathcal O_{\widetilde D}$; $m_D$ is the total order of contact with the smooth curve centre. Saturating the section in the rank-two bundle gives

$$
0\longrightarrow\mathcal O_{\widetilde D}(Z_D)
\longrightarrow\nu_D^*\mathcal E
\longrightarrow\mathcal O_{\widetilde D}(-Z_D)
\longrightarrow0.
\tag{5}
$$

Twisting by $\nu_D^*H$, both line bundles in (5) are nef exactly when the smaller degree is nonnegative. Extensions of nef line bundles on a smooth curve are nef. Conversely, the displayed quotient has negative degree if $HD<m_D$.

**Proposition.** Under (1)–(3),

$$
\boxed{\mathcal E(H)\text{ is nef}
\quad\Longleftrightarrow\quad
HD\ge m_D
\text{ for every curve component }D\ne C
\text{ of }\operatorname{Bs}(U).}
\tag{6}
$$

**Proof.** The inequality is necessary by the explicit quotient in (5). If it holds, the preceding generation argument handles every curve not contained in the subsystem base; (5) handles its other curve components, and (2) handles $C$. A curve in the projectivized bundle mapping to a point has positive tautological degree. These cases exhaust the nefness test. $\square$

Thus a source curve of $H$-degree zero attached to $C$ gives a real obstruction: its $m_D$ is positive and the quotient in (5) is negative. A disjoint $H$-null component has $m_D=0$ and causes no such obstruction.

## Exact identification with the curve blowup

Let $\pi:W=\operatorname{Bl}_C X\to X$ and write $E_C$ for its exceptional divisor. Use the quotient convention for $\mathbf P(\mathcal E)$ and write $\xi=\mathcal O_{\mathbf P(\mathcal E)}(1)$.

The zero divisor of the tautological section induced by $s$ is precisely $W$. Locally, the regular section has components generating the two-generator ideal of $C$; its vanishing equation in the projective bundle is the graph equation of that blowup. The quotient $\pi^*\mathcal E\twoheadrightarrow I_C\mathcal O_W$ gives

$$
\xi|_W=\mathcal O_W(-E_C).
\tag{7}
$$

It follows that

$$
\boxed{\mathcal E(H)\text{ nef}
\quad\Longleftrightarrow\quad
\pi^*H-E_C\text{ nef}.}
\tag{8}
$$

One implication is restriction of the nef tautological line bundle $\xi+H$ to $W$. Conversely, a curve inside $W$ is handled by the asserted restriction; a curve outside $W$ has nonnegative intersection with the effective Cartier divisor $W\sim\xi$, and nonnegative intersection with the nef pullback of $H$.

Combining (6) and (8) gives a criterion for $\epsilon(H;C)\ge1$ using only the finitely many curve components of the actual subsystem base. In particular,

$$
\boxed{\operatorname{Bs}(U)_{\mathrm{red}}
\text{ has no curve component other than }C
\quad\Longrightarrow\quad
\epsilon(H;C)\ge1.}
\tag{9}
$$

**Single-base-point corollary.** If $H$ is ample and the entire complete base is the single reduced point $p$, then $C$ is automatically the only curve component of $\operatorname{Bs}(U)$. Hence $\epsilon(H;C)\ge1$ without an additional clean-fibre hypothesis.

**Proof.** The first derivatives of $U$ span both conormal directions at $p$. Since $U\subset H I_C$, Nakayama's lemma gives equality of the subsystem ideal with $I_C$ on a neighborhood of $p$. Suppose another integral curve $D$ were contained in its base. As $U$ has codimension one in $H^0(H)$, the complete degree-one restriction to $D$ has rank at most one; it is nonzero because the complete base is finite. Its unique nonzero section has positive-degree zero divisor, since $H$ is ample. Every zero is a complete base point, so $D$ passes through $p$. But the subsystem base germ there is exactly $C$, forcing $D=C$. This contradiction proves the assertion. $\square$

### Genus saturation controls the entire base fibre

There is a stronger many-base-point result. Assume $H$ is ample, every complete base point is reduced and has a selected integral arithmetic-genus-one degree-one witness $C_p$, and retain

$$
r-9\Delta\ge2,\qquad V-\Delta>8\Delta.
\tag{9a}
$$

The exact Artin-defect theorem of [quadratic-recovery-geometry.md](quadratic-recovery-geometry.md) then gives, for the whole reduced normalized first-image fibre,

$$
p_a(F_y)=m_y:=\#\{p:b(q_p)=y\}.
\tag{9b}
$$

Because $H$ is ample, the full ample model is $X$ itself. The inherited ordinary-graph closed immersion identifies this reduced fibre with its actual reduced source curve. It contains the $m_y$ distinct selected witness components indexed by those points.

**Theorem.** Under (9a), if all selected witnesses are smooth, then each of their Serre bundles satisfies

$$
\boxed{\mathcal E_p(H)\text{ is nef},\qquad
\epsilon(H;C_p)\ge1.}
\tag{9c}
$$

More generally, for one smooth selected witness $C=C_p$, the conclusion holds if $C$ avoids the singular points of the other selected witnesses in its normalized first-image fibre.

**Proof.** Write the irreducible components of $F_y$ as $D_1,\ldots,D_t$. The exact sequence from the disjoint union of these components has a finite gluing quotient $T_y$ and gives

$$
p_a(F_y)=\sum_i p_a(D_i)+\ell(T_y)-t+1.
$$

Connectedness implies $\ell(T_y)\ge t-1$. The selected components already contribute $m_y$ to the sum of arithmetic genera. Equation (9b) therefore forces every unselected component to have arithmetic genus zero, hence to be a smooth $\mathbf P^1$, and forces $\ell(T_y)=t-1$.

This is minimal intercomponent gluing. At an intersection of $k$ distinct components its local length is at least $k-1$; the connected incidence relation needs at least $t-1$ such identifications. Equality therefore leaves no further jet identification or incidence cycle. Any two distinct components meet at most once, and their scheme-theoretic intersection, when nonempty, is one reduced point. If the component meeting $C$ is smooth there, its contact $m_D$ on its normalization is consequently at most one. Ampleness and integrality give $HD\ge1$, so $HD\ge m_D$.

It remains to handle curve components of the actual subsystem base belonging to a different normalized fibre over the same raw projective point. Such a component cannot meet $C$ away from the original complete base, where the ordinary graph is an isomorphism to the source and distinct normalized fibres are disjoint. Nor can it meet $C$ at its only complete base point $p$, since the subsystem base ideal is exactly $I_C$ near $p$ by the Nakayama argument above. Its contact with $C$ is therefore zero. Apply the finite curve criterion (6). $\square$

### A singular attachment forces one exceptional normal type

The distinction between gluing length and normalization contact is necessary. A singular selected arithmetic-genus-one component may meet $C$ with gluing length one while contributing contact two on its normalization. The theorem does not silently treat such a component as smooth.

There is, however, a further exclusion using the actual first jets. Keep (9a) and suppose a smooth selected $C$ meets another selected witness $D$ at a singular point $q$ of $D$. The earlier degree-one curve algebra makes that singularity nodal or cuspidal, with a two-dimensional Zariski tangent space. Minimal gluing gives a reduced length-one intersection, so $T_qC+T_qD=T_qX$. Every actual section of $U=H^0(HI_C)$ also vanishes on $D$. Its differential therefore annihilates both tangent spaces and is zero at $q$.

The first normal map of $U$ surjects onto $H^0(C,N^*\otimes\mathcal O_C(p))$: both its target dimension and its evaluation rank at $p$ are two. Hence all sections of this bundle vanish at $q$, and

$$
h^0\bigl(C,N^*\otimes\mathcal O_C(p-q)\bigr)=2.
$$

This is a semistable degree-zero rank-two bundle. Two independent sections trivialize it: otherwise their saturated rank-one image would be a degree-zero line bundle with two sections, which is impossible. Thus

$$
\boxed{N_{C/X}\simeq P^{\oplus2},\qquad
P=\mathcal O_C(p-q),\quad P^2\simeq\mathcal O_C,\quad P\ne\mathcal O_C.}
\tag{9d}
$$

Consequently (9c) holds for a smooth selected $C$ even when other selected witnesses are singular, provided its normal bundle is not this doubled nontrivial two-torsion type. In particular the odd-index lc normal types from [elliptic-torsion.md](elliptic-torsion.md) satisfy this condition. No lc boundary is constructed by this argument.

When $V=H^3>3$, this supplies the actual integral nef-big divisor $\pi^*H-E_C$, of cube $V-3$. But $K_W=E_C$, so its adjoint is $\pi^*H$ and has volume $V$. This neutral operation preserves the adjoint volume. The doubled subtraction $\pi^*H-2E_C$ would require the stronger threshold $\epsilon(H;C)\ge2$, which is not proved here.

For the same actual blowup, $K_W(\pi^*H-E_C)^2=2$. Thus the sufficient canonical integer from [adjoint-cube.md](adjoint-cube.md) satisfies $\gamma(X)\le2V-4$ in this sector. This is not a uniform bound and does not identify the new pair as its global minimizer.

## The decomposable wedge kernel

There is also an exact restriction on the determinant map

$$
\bigwedge^2H^0(\mathcal F)\longrightarrow H^0(2H).
$$

**Proposition.** Two independent sections of $\mathcal F$ have zero wedge if and only if both belong to $A$. Consequently, for any $v\notin A$,

$$
\ker\{H^0(\mathcal F)\xrightarrow{\,v\wedge-\,}H^0(2H)\}
=\mathbf C v,\qquad
\dim\operatorname{im}(v\wedge-)=2r-2.
\tag{10}
$$

**Proof.** A pair with zero wedge generates a rank-one subsheaf. Its saturation in the locally free $\mathcal F$ is a reflexive rank-one sheaf, hence a line bundle $\mathcal O_X(D)$, with at least two independent sections. If its composition with $\mathcal F\twoheadrightarrow H I_C$ is nonzero, it gives an effective divisor $H-D$ containing $C$. This divisor is nonzero, while $h^0(D)\ge2$, contradicting (1). The composition is therefore zero, so both sections lie in the original rank-one subsheaf $H$ and belong to $A$. The converse follows from that subsheaf. Equation (10) follows. $\square$

This identifies the decomposable part of the determinant kernel without assuming a globally generated bundle. The resulting determinants still lie in the doubled source class $2H$; their existence does not produce an integral divisor of smaller complete source volume.
