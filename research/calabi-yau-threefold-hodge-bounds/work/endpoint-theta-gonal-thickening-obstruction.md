# Endpoint theta gonal thickening obstruction

Date: 2026-10-25. Status: a new obstruction package for the actual first neighbourhood of the endpoint curve, pending separate mathematical review. An extension of the finite gonal algebra over its fixed target is equivalent to the vanishing of the normal class one wants to prove. The reduced curve's theta pairing does not extend unchanged to that neighbourhood: the two-direction neighbourhood is not Gorenstein, and each one-direction ribbon has canonical bundle $\mathcal O(3H)$. These facts prevent a circular finite-algebra argument; they do not prove dependence of the two actual normal classes.

## Result

Retain the actual complete-intersection curve

$$
C=V_X(\ell_1,\ell_2),\qquad A=H|_C,\qquad
K_C=2A,\qquad J=A^{-1},\qquad d=\deg A,
\tag{1}
$$

on the smooth Calabi–Yau source. Let $\phi:C\to\mathbf P^1$ be a degree-$k$ gonality map, with $E=\phi^*\mathcal O(1)$, and let $R_\phi$ be its ramification divisor. The [normal-class theorem](endpoint-theta-normal-gaussian-factorization.md#conormal-class-and-differential-of-the-pencil) identifies the two unmodified normal classes as

$$
\eta_i=\rho_E\kappa_i\in H^1(2E-A),\qquad
\kappa_i\in H^1(-3A),\qquad
\rho_E=d\phi\in H^0(K_C+2E).
\tag{2}
$$

There is a canonical exact sequence

$$
\boxed{
0\longrightarrow H^0\bigl((2E-A)|_{R_\phi}\bigr)
\longrightarrow H^1(-3A)
\xrightarrow{\rho_E}H^1(2E-A)\longrightarrow0.
}
\tag{3}
$$

The first term is canonically $\operatorname{Ext}^1_C(\Omega_{C/\mathbf P^1},J)$ and has dimension $2d+2k$. It classifies the square-zero curve extensions that retain a map to the fixed gonal target. A prescribed ribbon direction $a\kappa_1+b\kappa_2$ belongs to this subspace exactly when

$$
a\eta_1+b\eta_2=0.
\tag{4}
$$

If its map lifts, that lift is unique. Thus assuming globally defined finite $\mathcal O_{\mathbf P^1}$-algebra extensions in a desired normal direction already assumes the corresponding vanishing in (4).

## The actual first neighbourhood

Put $I=I_{C/X}$ and $C^{(1)}=V_X(I^2)$. It has the square-zero sequence

$$
0\longrightarrow J\otimes\mathbf C^2
\longrightarrow\mathcal O_{C^{(1)}}
\longrightarrow\mathcal O_C\longrightarrow0.
\tag{5}
$$

Its two extension components are the actual classes $\kappa_1,\kappa_2$ in (2). This follows also from $\Omega_{C^{(1)}}|_C=\Omega_X|_C$: the derivatives of $I^2$ vanish after restriction to $C$.

A quotient $J\otimes\mathbf C^2\to J$ gives a one-direction ribbon $D\subset C^{(1)}$ with class $a\kappa_1+b\kappa_2$. Concretely it is the first neighbourhood $2C$ inside the corresponding surface of the pencil through $C$.

The reduced finite algebra $B=\phi_*\mathcal O_C$ is defined over $\mathbf P^1$. The middle term of (5) has no supplied $\mathcal O_{\mathbf P^1}$-algebra structure: one needs a lift of the homomorphism $\phi^{-1}\mathcal O_{\mathbf P^1}\to\mathcal O_C$ to obtain one. Such a lift is exactly a morphism $C^{(1)}\to\mathbf P^1$ extending $\phi$. The same observation applies to each ribbon. Once a lift exists, the map is finite and flat, since its reduction is finite and its source is a Cohen–Macaulay curve with no vertical component.

For the full two-direction neighbourhood the lift exists if and only if both $\eta_i$ vanish. For at least one ribbon it exists if and only if the two $\eta_i$ are dependent. Hence a construction that starts with the required cover-algebra structure cannot then use its multiplication to establish that dependence.

## The ramification-supported liftable subspace

Since $\phi$ is separable, its cotangent sequence is exact:

$$
0\longrightarrow\phi^*\Omega_{\mathbf P^1}
\xrightarrow{d\phi}\Omega_C
\longrightarrow\Omega_{C/\mathbf P^1}\longrightarrow0.
\tag{6}
$$

The relative cotangent complex is represented by the first two terms and is quasi-isomorphic to the torsion sheaf $\Omega_{C/\mathbf P^1}$. Dualizing (6) against $J$ gives

$$
0\longrightarrow T_C\otimes J
\xrightarrow{\rho_E}\phi^*T_{\mathbf P^1}\otimes J
\longrightarrow(2E-A)|_{R_\phi}\longrightarrow0.
\tag{7}
$$

Here the first two line bundles are $-3A$ and $2E-A$. Their spaces of global sections vanish because $d>2k$ in the endpoint range. The last term has finite support. Taking cohomology proves (3), and its length is $\deg R_\phi=2g(C)-2+2k=2d+2k$.

Equivalently, applying global Ext to (6) identifies the first term of (3) with $\operatorname{Ext}^1_C(\Omega_{C/\mathbf P^1},J)$. The classification of square-zero algebra extensions and the obstruction to lifting algebra homomorphisms are the usual cotangent-complex statements; see [Stacks Project, Lemmas 91.2.1 and 91.2.3](https://stacks.math.columbia.edu/tag/08S3). In this case the same assertion can be read directly from Čech cocycles: applying a normal derivation to a local coordinate of $\phi$ multiplies the conormal cocycle by $d\phi$. A zero obstruction can be corrected by local derivations, and two corrections differ by $H^0(2E-A)=0$.

The kernel is concrete even at higher ramification. In a local coordinate with $t=z^e$, compatible cover-algebra extensions are represented by

$$
t=z^e+\epsilon a(z),\qquad a(z)\pmod{z^{e-1}}.
\tag{8}
$$

Changing $z$ by a first-order term changes $a$ by a multiple of $e z^{e-1}$. Thus each point contributes its ramification length, exactly as in (7).

## Why first-order associativity gives no mixed equation

Locally the ring in (5) is the split square-zero extension $\mathcal O_C\oplus(J\otimes\mathbf C^2)$. On overlaps, an automorphism inducing the identity on the quotient and on the ideal has the form

$$
(a,m)\longmapsto(a,m+d_{ij}(a)),
\qquad d_{ij}\in\operatorname{Der}_{\mathbf C}(\mathcal O_C,J\otimes\mathbf C^2).
\tag{9}
$$

It is multiplicative exactly when $d_{ij}$ is a derivation. Composition adds these derivations: their products take values in the square of the ideal, which is zero. The cocycle condition therefore separates into the two components of $H^1(T_C\otimes J)\otimes\mathbf C^2$. There is no mixed quadratic first-order associativity condition forcing those components to be dependent.

One also has $\operatorname{Ext}^2_C(\Omega_{C/\mathbf P^1},J')=0$ for any line bundle $J'$. Indeed the local Ext-one sheaf is supported at ramification, its first cohomology is zero, and a smooth curve has no higher local Ext contribution here. This is an unobstructedness statement for freely varying cover-source extensions. It does not extend a lift to the prescribed higher neighbourhood inside $X$, whose source algebra is fixed in advance.

Neither statement constructs a new endpoint threefold or asserts that arbitrary conormal pairs arise from its projective embedding. They locate where additional embedded geometry, rather than intrinsic first-order cover multiplication, is necessary.

## The theta pairing changes on the actual neighbourhood

The theta identity on the reduced curve makes $\phi_*A$ an invertible $B$-module with a perfect multiplication pairing into $B^*\otimes\mathcal O(-2)$. That identity cannot be carried unchanged to $C^{(1)}$.

First, $C^{(1)}$ is not Gorenstein. Its transverse algebra is $\kappa[x,y]/(x,y)^2$, whose socle has dimension two. There is also a global calculation using the actual equations. Their squared ideal has the resolution

$$
0\longrightarrow\mathcal O_X(-3H)^2
\longrightarrow\mathcal O_X(-2H)^3
\longrightarrow\mathcal O_X
\longrightarrow\mathcal O_{C^{(1)}}\longrightarrow0.
\tag{10}
$$

Since $K_X\simeq\mathcal O_X$, duality identifies $\omega_{C^{(1)}}$ with the cokernel of $\mathcal O_X(2H)^3\to\mathcal O_X(3H)^2$. This map has entries among $\ell_1,\ell_2$, so

$$
\omega_{C^{(1)}}\otimes\mathcal O_C\simeq A^3\oplus A^3.
\tag{11}
$$

It is therefore not an invertible sheaf. No invertible module can have its tensor square equal to this dualizing module. In particular an unchanged perfect theta pairing on a hypothetical finite cover algebra of $C^{(1)}$ is incompatible with the actual neighbourhood.

Each ribbon $D$ is Gorenstein, but its canonical power is different. It is locally and globally a complete intersection of a member of $|H|$ and the square of another such member. Adjunction gives

$$
\boxed{\omega_D\simeq\mathcal O_D(3H),\qquad
\omega_D|_C\simeq3A.}
\tag{12}
$$

Thus the supplied line bundle $\mathcal O_D(H)$ is a cube root of the ribbon's canonical bundle. Its square restricts to $2A$, so it cannot be a theta characteristic of $D$. This is a feature of the actual complete-intersection neighbourhood, not a failure to choose an extension of $A$ as a line bundle.

Finally, trivial determinant of the restricted cotangent bundle does not repair the issue. Every extension $0\to A^{-1}\oplus A^{-1}\to G\to K_C\to0$ already has

$$
\det G=A^{-2}\otimes K_C\simeq\mathcal O_C.
\tag{13}
$$

The Calabi–Yau determinant condition on $\Omega_X|_C$ consequently adds no relation on its two extension components beyond the established theta identity.

## The bounded fixed-divisor ambiguity

With residual fixed divisor $F$, put $P=E+F$ and $\nu=\deg F$. The actual modified class in the boundary criterion is $\eta_{P,i}=\sigma_F^2\eta_i$. The accepted degree inequality $d>2(k+\nu)$ makes both $2E-A$ and $2P-A$ negative. Therefore

$$
\boxed{\dim\ker[H^1(2E-A)\xrightarrow{\sigma_F^2}H^1(2P-A)]=2\nu.}
\tag{14}
$$

This follows from the exact sequence with quotient $(2P-A)|_{2F}$. Combining it with (3) gives

$$
0\longrightarrow H^0\bigl((2P-A)|_{R_\phi+2F}\bigr)
\longrightarrow H^1(-3A)
\xrightarrow{\rho_E\sigma_F^2}H^1(2P-A)\longrightarrow0.
\tag{15}
$$

Thus vanishing of a modified normal class is weaker than an actual lift of the original gonality map when $F\ne0$. It can be interpreted as the lift problem after pushing out the square-zero normal ideal along $J\to J(2F)$, but that pushout is a modified neighbourhood, not the prescribed ribbon in $X$.

The unresolved question is whether the actual embedded normal two-plane meets the liftable subspace in (3), or its modified counterpart in (15). The [mixed Gaussian factorization](endpoint-theta-normal-gaussian-factorization.md) isolates the relevant embedded restriction. The finite-algebra and theta arguments above supply no additional dependence theorem, and the large multiplication cokernel at the Artinian boundary remains compatible with this obstruction description. No uniform Hodge bound is obtained here.
