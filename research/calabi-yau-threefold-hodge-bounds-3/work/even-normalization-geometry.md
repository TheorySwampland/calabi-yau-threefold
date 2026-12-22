# Exact even normalization quotient from cubic residues

Date: 2026-11-01. This batch continues from `358bd80`. The new main result identifies the entire normalization quotient of the complete double system when each reduced base point has an arithmetic-genus-one degree-one witness. It is a direct sum of actual line modules, with no additional surface, point, vertex, thickness, or extension term. The proof uses the original cubic restriction quotient, so it does not assign section atomicity to $2H$. New deductions remain pending separate mathematical review; no uniform volume or Hodge bound follows yet.

## Scope and notation

Retain the actual minimum-selector, finite-curvilinear, small ordinary-graph scope of [quadratic recovery](quadratic-recovery-geometry.md). Put

$$
R_m=H^0(X,mH),\qquad V=H^3,\qquad
I=\mathfrak b_{|H|},\qquad B_0=V(I),\qquad\Delta=\ell(B_0).
$$

The inherited free double gives the finite birational normalization of its complete image

$$
f:X\to T,\qquad H=f^*A,\qquad
\nu_2:T\to W_2\subset\mathbf P(R_2^*).
$$

Write

$$
\mathcal B=R^{(2)}=\bigoplus_{j\ge0}R_{2j},\qquad
S=\operatorname{Sym}R_2,\qquad
C=\mathbf C[R_2],\qquad Q=\mathcal B/C,
\qquad n=\dim R_2.
$$

The grading assigns degree one to source quadratics. The preceding batch proves that $\mathcal B$ is a finite Cohen–Macaulay self-dual $S$-module of dimension four, generated in degrees zero and two, and that

$$
g:=\dim Q_2\le\Delta.
$$

The canonical half-root module for the original first map is a different module:

$$
N_j=H^0(X,jH\otimes I^{j-1})\quad(j\ge1),\qquad N_0=\mathbf C.
$$

It is generated over $\operatorname{Sym}R_1$ in degrees zero and two. This half-root module supplies the first support theorem below; the later exact decomposition concerns the full even quotient $Q$.

The other actual input used in the decomposition is

$$
\boxed{
R_3\twoheadrightarrow H^0(B_0,3H),\qquad
R_5/(R_1R_4)\xrightarrow{\sim}H^0(B_0,5H).
}
$$

These are restriction and multiplication identities, not merely equal dimensions. They are recorded in `work/finite-base-cubic-recovery.md`, Sections 1–3, linked by the [pinned source-recovery result at e2eebb6](https://github.com/TheorySwampland/research-atlas-cache/blob/e2eebb6e4c082f76f1e357648eac7e90867335c5/problem/0002-calabi-yau-threefold-hodge-bound/attempt/20261028-source-recovery-threshold/output/result.md).

## The double image has no divisorial normalization defect

Let $\mathcal G\to T$ be the original ordinary base blowup, with exceptional Cartier divisor $E$, and let

$$
b:\mathcal G\to Y_1
$$

be its small morphism to the normalized first $H$-image. Write $P=\beta^*A$, $L=P-E=b^*B_{\mathrm{first}}$, and $\Theta=b_*\mathcal O_{\mathcal G}(E)$. The positive-dimensional $b$-fibers have finite image $\Sigma\subset Y_1$ in the retained branch.

**Theorem.** Throughout the retained finite-curvilinear scope, the projective support of $Q$ has dimension at most one. More precisely, the inverse image of the nonnormal locus of $W_2$ is contained in the original finite base and the images on $T$ of the finitely many positive-dimensional first-graph fibers. No Picard-rank or genus-one-witness assumption is needed.

**Proof.** Choose $s\in R_1$. On the chart where the corresponding first-image coordinate is nonzero, let $A_1$ be the raw first-image coordinate ring and let $B_1$ be its finite normalization, the chart ring of $Y_1$. On the double-image chart $s^2\ne0$, put

$$
A_2=C[(s^2)^{-1}]_0,\qquad
B_2=\mathcal B[(s^2)^{-1}]_0
=H^0(T_s,\mathcal O_{T_s}).
$$

The inclusion $\mathcal O_{Y_1}\hookrightarrow\Theta$, divided by its canonical rational section, embeds $B_1$ into the localized half-root module. Every element of that module is, by generation in degrees zero and two, an $A_1$-linear combination of $1$ and fractions $q/s^2$ with $q\in N_2\subset R_2$. Moreover $A_1\subset A_2$, because $s_i/s=(s_i s)/s^2$. Consequently

$$
\boxed{B_1\subset (N[s^{-1}])_0\subset A_2\subset B_2.}
$$

The middle object is used only as a fractional module. No algebra structure is assigned to $N$. These inclusions define an actual factorization of the double-image chart through the normalized first-image chart.

Consider $y\notin\Sigma$. The map $b$ is an isomorphism near $y$, so $E$ is locally Cartier on $Y_1$ there; let $e$ be a local equation. Every double-coordinate fraction $q/s^2$ has poles of order at most two along $E$. Thus, after localizing over $B_{1,y}$,

$$
A_2\otimes_{B_1}B_{1,y}\subset B_{1,y}[1/e].
$$

If $e$ is a unit the reverse inclusion already follows from $B_1\subset A_2$. If $y\in E$, choose $q\in R_2$ nonzero at the original base point $\beta(y)$, using the adopted quadratic restriction surjection. In the graph chart, $q/s^2$ is a unit times $e^{-2}$. Since all regular local coefficients from $B_{1,y}$ lie in the intermediate algebra, this supplies $e^{-2}$ and then $e^{-1}$. Therefore

$$
\boxed{A_2\otimes_{B_1}B_{1,y}=B_{1,y}[1/e],}
$$

which is normal. The finite normalization $T_s\to\operatorname{Spec}A_2$ is an isomorphism there.

The possible remaining defect on this chart lies over $\Sigma$. Its inverse image in $T_s$ has dimension at most one because the original graph fibers have dimension at most one, and the normalization map to the double image is finite. Finally, outside the union of the charts $s^2\ne0$ for $s\in R_1$, the source preimage consists of the finite original base $B_0$. This proves both assertions. $\square$

This theorem leaves possible curve and point defect, and says nothing by itself about a graded defect supported only at the affine vertex.

## Actual line quotients in the genus-one sector

Assume now that every point $p$ of $B_0$ is reduced and has an integral degree-one witness $C_p\subset X$ with

$$
p_a(C_p)=1,\qquad p\in(C_p)_{\mathrm{sm}},\qquad
H|_{C_p}\simeq\mathcal O_{C_p}(p).
$$

The curves may be singular away from their marked points. The stronger inequalities $r-9\Delta\ge2$ and $d>8\Delta$ are not assumed in this section or in the exact decomposition below.

The [actual conductor-line construction](even-conductor-line.md) proves the following facts from these witnesses and the actual restriction maps:

* Each $C_p$ embeds in the full ample model $T$ and maps finite flat of degree two to an actual line $\ell_p\subset W_2$.
* These lines are distinct, and no $\ell_p$ contains the double-image base point belonging to another original point.
* The restricted even section ring is the rank-two algebra $\mathbf C[\ell_p]\oplus\mathbf C[\ell_p](-2)$.
* Actual restriction induces a surjection

$$
\rho:Q\twoheadrightarrow\bigoplus_p\mathbf C[\ell_p](-2),
$$

and $\rho_2$ is an isomorphism. In particular $g=\Delta$ in this entire genus-one witness sector, without the stronger volume-ratio assumptions.

Choose a nonzero section $\sigma_p$ of $H|_{C_p}$, and write

$$
s|_{C_p}=\lambda_p(s)\sigma_p\qquad(s\in R_1).
$$

The functional $\lambda_p$ is nonzero. Choose $s_p\in R_1$ with $\lambda_p(s_p)=1$, and choose $t_p\in R_3$ whose values on the whole reduced base are one at $p$ and zero at every other point, using compatible local trivializations. Set

$$
q_p=s_pt_p\in R_4.
$$

The tangent first-jet description makes their classes a basis of $Q_2$, normalized so that $\rho(q_p)$ has only its $p$th component nonzero. It also gives the actual degree-two relation

$$
\boxed{[st_p]=\lambda_p(s)[q_p]\quad\text{in }Q_2.}
$$

In what follows $q_p$ also denotes its class in $Q$.

## The degree-five identity removes the whole kernel

**Theorem.** In the reduced-base genus-one witness sector just specified,

$$
\boxed{
Q\simeq\bigoplus_{p\in B_0}(S/I_{\ell_p})(-2),
}
$$

where $I_{\ell_p}$ is the actual homogeneous linear ideal of $\ell_p\subset\mathbf P(R_2^*)$. This is an equality of the full graded normalization module, including its affine-vertex behavior.

**Proof.** First, source associativity and the preceding degree-two relation give, for $u,v\in R_1$,

$$
(uv)q_p=(vs_p)[ut_p]
=\lambda_p(u)(vs_p)q_p
=\lambda_p(u)\lambda_p(v)s_p^2q_p
\quad\text{in }Q_3.
$$

Here $uv$ and $s_p^2$ are genuine linear coordinates in the even ambient ring $S$. Thus

$$
\boxed{(uv)q_p=\lambda_p(u)\lambda_p(v)s_p^2q_p.}
$$

Let $a\in R_2$ have value zero at $p$. Since $t_p$ vanishes at every other original base point, the product $at_p\in R_5$ vanishes on the **whole** $B_0$. The actual degree-five restriction identity gives

$$
at_p=\sum_i u_i v_i,
\qquad u_i\in R_1,\quad v_i\in R_4.
$$

Multiply by $s_p$ and pass to $Q_3$. Each $v_i$ can be replaced modulo $C_2$ by a constant combination of the $q_j$. The boxed product relation then shows that

$$
aq_p\in U:=\operatorname{span}_{\mathbf C}\{s_j^2q_j:j\in B_0\}\subset Q_3.
$$

The map $\rho$ is injective on $U$: its displayed generators map to different direct summands, and $s_j^2|_{\ell_j}$ is a nonzero linear section. On $C_p$, a quadratic section vanishing at $p$ belongs to the one-dimensional space

$$
H^0(C_p,\mathcal O_{C_p}(2p)(-p))
=\mathbf C\sigma_p^2.
$$

Write $a|_{C_p}=c_p\sigma_p^2$. Then $\rho(aq_p)$ is $c_p\rho(s_p^2q_p)$ in the $p$th summand and zero elsewhere. Injectivity on $U$ proves the stronger actual relation

$$
\boxed{aq_p=c_p s_p^2q_p\qquad(a(p)=0).}
$$

In particular every $a\in(I_{\ell_p})_1$ vanishes identically on $C_p$, so it annihilates $q_p$. Since $I_{\ell_p}$ is generated by its linear part, there is an $S$-linear map

$$
\bigoplus_p(S/I_{\ell_p})(-2)\longrightarrow Q
$$

sending its standard generators to the $q_p$. It is surjective because $Q$ is generated by $Q_2$. Its composite with $\rho$ is the identity on the direct sum, by the normalization of the generators. Hence it is also injective and is inverse to $\rho$. $\square$

The key step is the actual vanishing of $at_p$ on every base point, followed by the degree-five restriction identity. A linear presentation or an abstract Hilbert function alone would not remove this kernel.

## Conductor, Hilbert series, and the unique deficiency module

Let $\mathfrak c=(C:\mathcal B)$ be the common conductor ideal. By definition,

$$
\mathfrak c=\operatorname{Ann}_C Q.
$$

The exact decomposition therefore gives

$$
\boxed{
C/\mathfrak c\simeq S/\bigcap_p I_{\ell_p}.
}
$$

Thus the full projective conductor is exactly the reduced union of the actual distinct lines. No additional point or embedded conductor structure is being suppressed by passage to a reduced support. The geometry of its inverse conductor is recorded in [even-conductor-line.md](even-conductor-line.md).

For every integer $j\ge2$,

$$
\boxed{\dim Q_j=\Delta(j-1),\qquad Q_0=Q_1=0.}
$$

Consequently

$$
\operatorname{Hilb}_C(t)=
\frac{
1+(n-4)t+(8V-2n+6-\Delta)t^2
+(n-4+2\Delta)t^3+(1-\Delta)t^4
}{(1-t)^4}.
$$

This is the actual image ring's Hilbert series. Its numerator need not be nonnegative, since the ring is not Cohen–Macaulay when $\Delta>0$.

Put $c=n-4$. Each summand of $Q$ is Cohen–Macaulay of dimension two and has regularity two. From $0\to C\to\mathcal B\to Q\to0$, graded local duality or the corresponding Ext sequence gives

$$
\boxed{
\operatorname{Ext}^{c}_S(C,S(-n))\simeq\mathcal B,
\qquad
\operatorname{Ext}^{c+1}_S(C,S(-n))
\simeq\bigoplus_p S/I_{\ell_p},
}
$$

with every other Ext module zero. Indeed the grade of $Q$ is $c+2$, and

$$
\operatorname{Ext}^{c+2}_S((S/I_{\ell_p})(-2),S(-n))
\simeq S/I_{\ell_p}.
$$

In particular, for $\Delta>0$,

$$
\boxed{\operatorname{depth}_{S_+}C=3,\qquad\operatorname{reg}_S C=4.}
$$

The canonical module of the image ring is its full even normalization, and its only deficiency module is the unshifted direct sum of these line rings. This is a module statement; it does not make the image normal or Gorenstein.

Sheafifying gives the exact cohomology consequences

$$
H^1(W_2,\mathcal O_{W_2}(j))=0,
\qquad
h^2(W_2,\mathcal O_{W_2}(j))
=\Delta\max(1-j,0)
\quad(j\in\mathbf Z),
$$

while $H^3(W_2,\mathcal O_{W_2}(j))$ agrees with $H^3(T,2jA)$. The formula uses the full graded quotient above, so there is no unaccounted saturation term at the vertex.

## A broader linear presentation in Picard rank one

There is also a valid linear-presentation statement outside the genus-one witness sector. Assume the retained source has Picard rank one, $H$ is numerically primitive, and

$$
n\ge9,\qquad n-4>r:=h^0(X,H).
$$

These hold in the retained high-volume range because $n=V+2r$. Then $H$ is ample, and for every prime divisor $D\equiv aH$,

$$
\boxed{h^0(X,2H-D)\le r.}
$$

For $a=1$, Kodaira vanishing and Riemann–Roch give exactly $r$ for the ample numerical equivalent of $H$; possible torsion twists do not alter the calculation. For $a=2$ a numerically trivial line bundle has at most one section, and for $a\ge3$ the bundle is negative.

**Theorem.** In this Picard-one scope, without assuming genus-one witnesses, the actual quotient has a linear presentation

$$
\boxed{S(-3)^h\longrightarrow S(-2)^g\longrightarrow Q\longrightarrow0.}
$$

**Proof.** The image $W_2$ has codimension $c=n-4$ and degree $8V\ge2n-6$. [Green's next-to-last linear-syzygy theorem, in Kim–Moon–Park, Theorem 1.1(3)](https://arxiv.org/html/2404.03293v1), would put $W_2$ on a fourfold of minimal degree if $K_{c-1,1}(C)\ne0$. Its degree is $c\ge5$, so the classification makes it a rational normal scroll, possibly a cone. A general ruling $\mathbf P^3$ meets $W_2$ in a surface. Pulling back a prime component supplies $n-4$ independent sections of $2H-D$, contradicting the new bound $h^0(2H-D)\le r<n-4$. Hence this linear Koszul group vanishes. The same restriction bound also excludes a plane in $W_2$.

The linear Koszul strands of $C$ and $\mathcal B$ agree because their degree-zero and degree-one spaces agree and $C_2\hookrightarrow\mathcal B_2$. Self-duality of the minimal resolution gives

$$
\beta_{1,j}(\mathcal B)=\beta_{c-1,n-j}(\mathcal B).
$$

For $j=4$ the right side is the vanishing next-to-last linear strand. For $j=5$ it is the degree-zero Koszul strand, which vanishes by the usual exterior differential on $\mathcal B_0=\mathbf C$, $\mathcal B_1=S_1$; larger degrees give negative weights and vanish. Thus all first module relations among the minimal generators $1,q_1,\ldots,q_g$ have degrees two or three. Degree-two relations have zero components in the minimal quadratic-generator summands, and degree-three relations have linear components there. Quotienting the presentation by its unit summand gives the claimed presentation of $Q$. $\square$

This proof re-derives the needed restriction bound for $2H$. It does not invoke the original section-atomic inequality for the doubled class. In the genus-one witness sector the exact line decomposition is stronger and requires neither Picard rank one nor these extra inequalities.

## Remaining source operation

The finite base has become an explicit conductor: its marked genus-one curves map to reduced lines, and the entire even normalization quotient is now known. This removes the former ambiguity about hidden curve, point, vertex, and collision contributions in that sector.

The presentation still uses the complete divisor $2H$, of volume $8V$. Its explicit normalization and conductor do not yet produce an integral movable divisor of smaller complete volume or a uniform bound for $\Delta$. The original atomic-minimum arguments cannot simply be transferred to $2H$. Outside the genus-one witness sector, rational witnesses and nonreduced original base remain, although the universal support theorem still excludes every projective divisorial normalization defect.
