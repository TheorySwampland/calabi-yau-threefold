# A quintic conductor criterion for an actual quadratic-weight tangent

Date: 2026-10-25. Status: new exact normalization-lifting criterion, pending separate mathematical review. A genuine pure cotangent class with coefficients in the full section ring lifts precisely when one quintic conductor residue vanishes for each primitive cubic generator. The proof constructs a rational ambient derivation and patches its relation values into the normal ring. The lifting cost is at most $2\beta H^3$ linear conditions. A needed lower bound for the genuine source tangent space remains unproved.

## Setting and result

Let $R$ be the normal Calabi–Yau section ring in the established finite-base setting, with minimal weighted presentation

$$
R=P/I,\qquad P=P_0[z_1,\ldots,z_\beta],\qquad
P_0=\mathbf C[x_i,y_j],\qquad
\deg(x_i,y_j,z_k)=(1,2,3).
\tag{1}
$$

Put

$$
S=\mathbf C[R_1,R_2]=P_0/J,\qquad J=I\cap P_0,
\qquad C=R_3/S_3,\qquad \dim C=\beta,
\qquad K=\operatorname{Frac}R=\operatorname{Frac}S.
\tag{2}
$$

Assume $R$ is the finite birational normalization of $S$. Choose an ordered pair of linear conductor sections

$$
h,k\in\mathfrak c_1,\qquad\mathfrak c=(S:R),
\qquad h,k\text{ an }R\text{-regular sequence},
\qquad \overline R=R/(h,k).
\tag{3}
$$

Such a pair exists under the [atomic conductor theorem](socle-row-pure-relation-detection.md#the-actual-normalization-complement) when $d>2a$ and $r\ge3\beta^2+2$. In particular its stated finite-base hypotheses with $\beta\le5$ require at most $77$ sections. This note can instead be applied whenever the pair (3) is directly available.

For each primitive cubic $z_j$, choose pure quartic polynomials $a_j,b_j\in(P_0)_4$ representing $hz_j,kz_j$ in $R$. They exist by the conductor property. Then

$$
g_j=k a_j-h b_j\in J_5
\tag{4}
$$

is a genuine pure quintic relation. Define

$$
\mathcal N_2=\operatorname{Hom}_R(\Omega_{R/S},\overline R)_0.
\tag{5}
$$

The notation $T^1(S/\mathbf C,R)$ means cotangent cohomology of $S$ **with coefficients in $R$**. Its elements are compatible pure conormal maps modulo pure ambient derivatives. They are not arbitrary assignments on pure equations or tangents of an Artin quotient.

There is a well-defined map

$$
\Psi_{h,k}:T^1(S/\mathbf C,R)_{-2}\longrightarrow\mathcal N_2,
\qquad
\Psi_{h,k}([\alpha])(dz_j)
=\alpha(g_j)\bmod(h,k).
\tag{6}
$$

It fits into the exact sequence

$$
\boxed{
0\longrightarrow T_R^1(-2)
\longrightarrow T^1(S/\mathbf C,R)_{-2}
\xrightarrow{\ \Psi_{h,k}\ }\mathcal N_2.
}
\tag{7}
$$

Exactness is asserted at the first two terms, not surjectivity onto the last. Equivalently, a pure class lifts to a unique full-ring tangent class if and only if all $\beta$ residues in (6) vanish.

The finite target has the additional descriptions and bound

$$
\boxed{
\mathcal N_2\simeq T^2(R/S,R)_{-2}
\simeq\operatorname{Ext}^2_R(\Omega_{R/S},R)_{-2}
\subset\operatorname{Hom}_{\mathbf C}
\bigl(C,(0:_{\overline R}\mathfrak c)_3\bigr),
}
\tag{8}
$$

$$
\boxed{\nu_2:=\dim\mathcal N_2\le2\beta V,
\qquad V=H^3.}
\tag{9}
$$

Let $\mathcal P_2$ be the kernel of quadratic constant evaluation on $T^1(S/\mathbf C,R)_{-2}$. Then

$$
\boxed{
\ker c_2\simeq\ker(\Psi_{h,k}|_{\mathcal P_2}),\qquad
\dim\ker c_2\ge\dim\mathcal P_2-\nu_2
\ge\dim\mathcal P_2-2\beta V.
}
\tag{10}
$$

In particular $\dim\mathcal P_2>\nu_2$ produces a nonzero actual weight-minus-two class with zero quadratic constants. The note does not establish that source inequality.

## Independence of the pure choices

The pure presentation gives

$$
T^1(S/\mathbf C,R)_{-2}=
\frac{\operatorname{Hom}_S(J/J^2,R)_{-2}}
{\{D|_J:D\in\bigoplus_j\mathbf C\,\partial_{y_j}\}}.
\tag{11}
$$

Changing $a_j$ or $b_j$ by an element of $J_4$ changes $\alpha(g_j)$ by an element of $(h,k)R_2$. A constant quadratic translation fixes the linear forms $h,k$, and its value on $g_j$ is $kD(a_j)-hD(b_j)$, again in $(h,k)$. Thus (6) is independent of these choices and of the representative of the pure cotangent class.

Changing $z_j$ by a pure cubic $s$ permits replacing $a_j,b_j$ by $a_j+hs,b_j+ks$, which leaves $g_j$ unchanged. A change of basis of $C$ changes the tuple covariantly. The ordered pair $h,k$ is fixed throughout; its associated residue coordinates may change when that pair changes, but the intrinsic lifting condition (7) does not.

## Necessity and uniqueness

For a full conormal map $\varphi$, the two mixed quartic relations

$$
r_j=hz_j-a_j,\qquad s_j=kz_j-b_j
$$

satisfy $h s_j-k r_j=g_j$. Hence

$$
\varphi(g_j)=h\varphi(s_j)-k\varphi(r_j)\in(h,k)R_2.
\tag{12}
$$

Every actual full-ring class therefore has zero residue.

The conductor pair has no common height-one prime. Consequently the conductor has no height-one support. The [relative conductor argument](socle-row-pure-relation-detection.md#relative-vanishing-and-the-weight-two-detector) gives

$$
T^1(R/S,R)\simeq\operatorname{Der}_S(R,K/R)=0.
\tag{13}
$$

Indeed the conductor annihilates every such derivation value, while normality gives $(R:\mathfrak c)=R$ when the conductor is the unit ideal at every height-one localization. Cotangent transitivity makes restriction of full-ring tangent classes injective. This proves uniqueness in (7).

## Constructing the lift

Let $\alpha:J/J^2\to R$ be a genuine homogeneous conormal map of degree minus two, and suppose every residue vanishes. Since $S$ has the same characteristic-zero fraction field as $R$, its cotangent cohomology with coefficients in $K$ is zero in positive degree. Thus $\alpha$ extends generically to a homogeneous rational ambient derivation

$$
D_0:P_0\longrightarrow K,\qquad D_0|_J=\alpha.
\tag{14}
$$

One may obtain a homogeneous lift by solving the homogeneous conormal linear equations over homogeneous fractions. This is only a rational lift at this stage.

Put

$$
A_j=D_0(a_j)-z_jD_0(h),\qquad
B_j=D_0(b_j)-z_jD_0(k).
\tag{15}
$$

These are homogeneous rational elements of degree two. In $K$, the identities $a_j=hz_j$ and $b_j=kz_j$ give

$$
kA_j-hB_j=D_0(g_j)=\alpha(g_j).
\tag{16}
$$

Choose $u_j,v_j\in R_2$ with $\alpha(g_j)=hu_j+kv_j$. Extend $D_0$ to $P$ by

$$
\boxed{
D(z_j)=\frac{A_j-v_j}{h}
=\frac{B_j+u_j}{k}\in K_1.
}
\tag{17}
$$

The equality follows from (16). This extension has degree minus two, and

$$
D(r_j)=-v_j\in R_2,\qquad D(s_j)=u_j\in R_2.
\tag{18}
$$

Since $h$ is in the conductor, $S_h=R_h$. After inverting $h$, the full presentation ideal is generated by the pure ideal and the relations $r_j$: they eliminate every $z_j$ by $a_j/h$. Equations (14) and (18) therefore imply $D(I)\subset R_h$. The same argument with $k$ gives $D(I)\subset R_k$.

Normality and the lack of a common height-one divisor give

$$
R_h\cap R_k=R\quad\text{inside }K.
\tag{19}
$$

At any height-one prime, one of $h,k$ is a unit, and a normal domain is the intersection of its height-one localizations. Thus $D(I)\subset R$. The assignment $F\mapsto D(F)$ is an actual $R$-linear conormal homomorphism $I/I^2\to R$, of weight minus two, restricting to $\alpha$. It produces the required full-ring tangent and proves sufficiency in (7). No quotient tangent has been lifted without its full relation compatibility.

## The finite Jacobian target

The residues satisfy more than their evident degree condition. For an arbitrary pure class, use (15) and set $q_j=\alpha(g_j)$. Define rational ambient derivations $D^h,D^k$ by extending $D_0$ with

$$
D^h(z_j)=A_j/h,\qquad D^k(z_j)=B_j/k.
$$

They take $I$ into $R_h$ and $R_k$, respectively. For any full relation $F\in I$, put $H_F=hD^h(F)$ and $K_F=kD^k(F)$. Then

$$
\sum_j\frac{\partial F}{\partial z_j}q_j
=kH_F-hK_F\in R,
\qquad H_F\in R_h,\quad K_F\in R_k.
\tag{20}
$$

At a height-one prime containing $h$, the element $k$ is a unit and $K_F$ is integral, so (20) makes $H_F$ integral there. It is already integral at all primes not containing $h$. Normality makes $H_F\in R$, and the symmetric argument makes $K_F\in R$. Reducing (20) modulo $(h,k)$ gives

$$
\sum_j\overline{\frac{\partial F}{\partial z_j}}\,overline q_j=0
\quad\text{in }\overline R.
\tag{21}
$$

These are exactly the relations needed to send $dz_j$ to $\overline q_j$ in an $R$-linear map $\Omega_{R/S}\to\overline R$ of degree zero. This proves the codomain in (6).

If $F_\lambda$ are the full minimal equations, their weights are at most six. Only weights four through six have a nonzero derivative with respect to a primitive cubic. Therefore the target is the finite linear kernel

$$
\boxed{
\mathcal N_2=
\left\{(q_j)\in\overline R_3^\beta:
\sum_j\overline{\frac{\partial F_\lambda}{\partial z_j}}q_j=0
\text{ in }\overline R_{\deg F_\lambda}
\text{ for every }F_\lambda\right\}.
}
\tag{22}
$$

This uses only the actual full-ring Jacobian presentation of the relative differential module. It does not require presenting the pure elimination ideal by equations through weight four.

For $c\in\mathfrak c$ and $r\in R$, both $c$ and $cr$ belong to $S$, so $c\,dr=d(cr)-r\,dc=0$ in $\Omega_{R/S}$. Thus every map in (5) has image in $0:_{\overline R}\mathfrak c$, proving the final inclusion in (8). The annihilator condition also follows directly from pure relations: for a pure lift $a_{c,j}$ of $cz_j$, the identity

$$
c(ka_j-hb_j)-k(ca_j-ha_{c,j})+h(cb_j-ka_{c,j})=0
$$

makes $c\alpha(g_j)$ zero modulo $(h,k)$.

## The relative cotangent interpretation

Every homology module of $\mathbb L_{R/S}$ is supported on the conductor locus, since the normalization map is an isomorphism off that locus. Each finite such module is annihilated by some power of the conductor. In particular, powers of the regular sequence $h,k$ annihilate it, so its $\operatorname{Hom}_R(-,R)$ and $\operatorname{Ext}^1_R(-,R)$ vanish.

Truncating the relative cotangent complex at degree zero now shows that its negative-degree homology contributes to dual cohomology only in degrees at least three. Hence

$$
T^2(R/S,R)\simeq\operatorname{Ext}^2_R(\Omega_{R/S},R).
\tag{23}
$$

The two linear conductor elements annihilate $\Omega_{R/S}$ itself. The Koszul resolution of $R/(h,k)$, or equivalently change of rings for this regular sequence, gives

$$
\operatorname{Ext}^2_R(\Omega_{R/S},R)
\simeq\operatorname{Hom}_{\overline R}(\Omega_{R/S},\overline R)(2).
\tag{24}
$$

Taking degree minus two yields (8). The derivation patching above is the concrete residue form of the lifting map from the [cotangent transitivity triangle, Stacks Project, Section 92.7](https://stacks.math.columbia.edu/tag/08QR), in this ordered Koszul description. These identifications explain why the finite target in (22) controls actual normalization lifting.

If the conductor has codimension at least three, then the same support argument makes the group in (23) zero, and every pure class lifts. That stronger conductor codimension is not inferred from atomicity or from the existence of a regular pair. The explicit residue criterion is needed in the retained codimension-two case.

## Dimension cost and the remaining production problem

Since $h,k$ form a regular sequence, the degree-three quotient dimension is

$$
\dim\overline R_3=\dim R_3-2\dim R_2+\dim R_1.
\tag{25}
$$

Calabi–Yau Riemann–Roch and positive-twist vanishing give $\dim R_m=(V/6)m^3+(c_2(X)H/12)m$ for $m>0$. Substitution into (25) gives exactly $2V$. Equation (22) then proves (9), with the sharper computable bound

$$
\nu_2\le\beta\dim(0:_{\overline R}\mathfrak c)_3\le2\beta V.
\tag{26}
$$

The subsequent [bounded normalization theorem](bounded-normalization-lifting-obstruction.md) improves this cost to $\nu_2\le C_\beta$, independently of $V$, and gives $\nu_2\le20$ when $\beta=1$. Its bounded module argument leaves the exact residue map (6) unchanged.

Minimal quadratic equations are pure quadratic forms in the linear generators. Thus quadratic constants define a map on the source (11), unaffected by constant quadratic translations. Restriction from the full ring preserves those constants. Taking their kernels in (7) proves (10).

Under all additional vanishing and extension hypotheses of the [two-stage quadratic-weight integration criterion](quadratic-weight-tangent-and-integration-test.md#setting-and-result), let $K_4=\ker[T_R^2(-4)\to G_4^*]$ and let $e_4$ be the number of minimal quartic equations. That criterion and (10) imply

$$
\boxed{
\dim\mathcal P_2>\nu_2+\dim K_4+e_4
\quad\Longrightarrow\quad
\text{a nonzero actual weight-minus-two class integrates}.
}
\tag{27}
$$

The elementary sufficient version replaces $\nu_2$ by $2\beta V$. This counts the normalization-lifting conditions separately from the primary and later integration conditions. It does not supply the source dimension lower bound, assert that arbitrary pure quartic values define a class in $\mathcal P_2$, or remove the need for the cited integration hypotheses. The remaining production problem is to construct a genuine compatible source class in the kernel of (6), or prove a source lower bound exceeding this explicit cost.
