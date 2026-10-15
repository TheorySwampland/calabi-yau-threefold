# The Atiyah map for a persistent null elliptic curve

Date: 2026-10-16. Status: new restriction and obstruction calculation. It gives a conditional torsion-specialization mechanism and identifies the maps still requiring geometric control.

## Setting and result

Keep the canonical endpoint and notation of [Picard classes and locally trivial deformations](canonical-picard-atiyah-deformation.md). Let $C\subset Y_{\mathrm{reg}}$ be a smooth $D$-null curve, put $N=N_{C/Y}$, and write $\rho=\rho(Y)$. The [persistence theorem](elliptic-null-curve-deformation-persistence.md) gives a finite flat relative Hilbert germ $T\to B$, where $B$ is the smooth locally trivial deformation germ of $Y$, and

$$
k=h^0(C,N)=h^1(C,N)\in\{0,1,2\}.
$$

For any line bundle $L$ on $Y$ of degree zero on $C$, the differential of the restriction section $L_t|_{C_t}\in\operatorname{Pic}^0(C_t)$ is computed by an explicit restriction map of Atiyah sheaves. There are two additional maps, neither determined by the Picard-rank calculation:

$$
\kappa_C:H^1(Y,T_Y)\longrightarrow H^1(C,N),
\qquad
a_{N,\nabla}(L)\in H^1(C,N^*).
\tag{1}
$$

The first is the obstruction to carrying the curve along a first-order ambient deformation. The second is the normal Atiyah class defined below using the unitary flat connection $\nabla$ on $L|_C$.

They give the following concrete criterion:

$$
\boxed{
\kappa_C\text{ surjective and }a_{N,\nabla}(L)\ne0
\ \Longrightarrow\
L_t|_{C_t}\text{ takes torsion values arbitrarily near }[C]\in T.
}
\tag{2}
$$

Under the first hypothesis, $T$ is smooth of dimension $\rho$, although its finite map to $B$ can be ramified. The second hypothesis forces the Betti differential to have real rank two at the central point. In particular, (2) applies to $L=\mathcal O_Y(D)$ if the two stated conditions can be established.

Criterion (2) does not assert that $D$ stays nef at the torsion parameters. Nor are its two hypotheses consequences of the current endpoint results. The obstruction space left after marking a full Picard basis has dimension at most two, but it need not vanish.

## Operators preserving the curve

Let $\mathcal A_L$ be the Atiyah sheaf of $L$, with scalar-symbol sequence

$$
0\longrightarrow\mathcal O_Y\longrightarrow\mathcal A_L
\longrightarrow T_Y\longrightarrow0.
$$

Let $\mathcal I=\mathcal I_C$. Define $\mathcal A_{L,C}$ to be the subsheaf of operators whose symbol preserves $\mathcal I$. With $i:C\hookrightarrow Y$, there are exact sequences

$$
0\longrightarrow\mathcal A_{L,C}
\longrightarrow\mathcal A_L
\longrightarrow i_*N\longrightarrow0
\tag{3}
$$

and

$$
0\longrightarrow\mathcal I\mathcal A_L
\longrightarrow\mathcal A_{L,C}
\xrightarrow{\mathrm{res}}i_*\mathcal A_{L|_C}
\longrightarrow0.
\tag{4}
$$

Both assertions are local near $C$, where $Y$ is smooth. Choose coordinates $(x,y,z)$ with $C=(x=y=0)$ and trivialize $L$. An operator is a function plus a vector field. Its symbol preserves $\mathcal I$ precisely when its $\partial_x$ and $\partial_y$ coefficients lie in $\mathcal I$. Restriction keeps the scalar coefficient and the $\partial_z$ coefficient. Its kernel consists exactly of operators all of whose coefficients lie in $\mathcal I$, proving (3)–(4). Away from $C$, the assertions are immediate.

First-order locally trivial deformations of the triple $(Y,C,L)$ are represented by $H^1(Y,\mathcal A_{L,C})$. Indeed, after choosing local trivializations of the smooth embedding and of the line bundle, first-order transition automorphisms are precisely the sections defining this sheaf. Restricting their Čech cocycles computes the induced deformation of $(C,L|_C)$. Thus its tangent map is

$$
r_L:H^1(Y,\mathcal A_{L,C})
\longrightarrow H^1(C,\mathcal A_{L|_C}).
\tag{5}
$$

This is the same Atiyah description used for the ambient Picard marking, now with a curve-preservation condition. The general connection formulation of the Atiyah deformation complex is given in [Chan–Suen, *A differential-geometric approach to deformations of pairs*](https://arxiv.org/abs/1406.6753); the local operator calculation above supplies the required restriction statement.

## Selecting the Betti derivative

The degree-zero line bundle $L|_C$ has a unitary flat connection $\nabla$. Its holomorphic connection splits the curve Atiyah sequence:

$$
\mathcal A_{L|_C}\simeq\mathcal O_C\oplus T_C.
\tag{6}
$$

Let $\pi_\nabla:\mathcal A_{L|_C}\to\mathcal O_C$ be the scalar projection. Define

$$
\beta_{L,C}=H^1(\pi_\nabla)\circ r_L:
H^1(Y,\mathcal A_{L,C})\longrightarrow H^1(C,\mathcal O_C).
\tag{7}
$$

For an actual family of triples, composing its Kodaira–Spencer map with (7) is the infinitesimal variation of $L|_C$ relative to constant unitary monodromy. This follows directly from the splitting: deforming the complex structure of $C$ while keeping the underlying flat connection fixed lies in the $T_C$ summand, whereas changing the degree-zero line bundle contributes to the $\mathcal O_C$ summand.

Equivalently, choose local periods $1,\tau$ and a logarithm $z=a+b\tau$ of the restriction section, with $a,b$ real. At the central point, (7) is, up to the nonzero normalization of $H^1(C,\mathcal O_C)$, the complex-linear form

$$
dz-b\,d\tau=da+\tau\,db.
\tag{8}
$$

Hence a nonzero value of (7) on the tangent space of a smooth actual parameter space forces the real Betti map $(a,b)$ to have rank two. Its local image contains an open subset of $\mathbf R^2$, and rational Betti coordinates give torsion line bundles. This proves the torsion conclusion once nonvanishing on an actual smooth parameter space is known.

## The normal Atiyah class

Restricting $\mathcal A_L$ to $C$ gives another exact sequence:

$$
0\longrightarrow\mathcal A_{L|_C}
\longrightarrow\mathcal A_L|_C
\longrightarrow N\longrightarrow0.
\tag{9}
$$

The first term is naturally the preimage of $T_C\subset T_Y|_C$ under the symbol map. Its identification with $\mathcal A_{L|_C}$ is again the local restriction calculation. Quotient (9) by the horizontal subbundle $\nabla(T_C)\subset\mathcal A_{L|_C}$. The resulting extension is

$$
0\longrightarrow\mathcal O_C
\longrightarrow\mathcal E_{N,\nabla}(L)
\longrightarrow N\longrightarrow0.
\tag{10}
$$

Define

$$
a_{N,\nabla}(L)=[(10)]
\in\operatorname{Ext}^1_C(N,\mathcal O_C)=H^1(C,N^*).
\tag{11}
$$

This definition retains the connection choice needed for a Betti derivative; it does not identify an arbitrary splitting of the curve Atiyah sequence with the unitary one.

Since the global sections of $\mathcal A_L$ are scalar operators, (3) gives an injection

$$
\partial_C:H^0(C,N)\hookrightarrow H^1(Y,\mathcal A_{L,C}).
\tag{12}
$$

Naturality of connecting maps in (3) and (9), followed by the quotient defining (10), gives

$$
\boxed{
\beta_{L,C}\bigl(\partial_C(v)\bigr)
=v\mathbin{\lrcorner}a_{N,\nabla}(L)
\in H^1(C,\mathcal O_C).
}
\tag{13}
$$

An overall sign depends only on the convention for extension classes and is irrelevant to nonvanishing. Curve Serre duality, with $\omega_C\simeq\mathcal O_C$, makes the pairing

$$
H^0(C,N)\times H^1(C,N^*)\longrightarrow H^1(C,\mathcal O_C)
$$

perfect. Thus a nonzero normal Atiyah class is exactly a nonzero Betti derivative on some first-order embedded-curve direction.

When $k=0$, the group in (11) is zero. This test then says nothing about the derivative in ambient directions. When $k=1$ or $2$, the embedded directions can belong to a nonreduced isolated Hilbert fiber, so (13) alone does not ensure variation on a reduced analytic family. The next section gives a sufficient condition removing that problem.

## The remaining curve obstruction after full Picard marking

Choose line bundles $L_1,\ldots,L_\rho$ forming a basis of $\operatorname{Pic}(Y)\otimes\mathbf C$. Their simultaneous Atiyah sheaf $\mathcal A_{\mathbf L}$ satisfies the accepted identities

$$
H^1(Y,\mathcal A_{\mathbf L})\simeq H^1(Y,T_Y),
\qquad H^2(Y,\mathcal A_{\mathbf L})=0.
$$

The curve-preserving subsheaf fits into

$$
0\longrightarrow\mathcal A_{\mathbf L,C}
\longrightarrow\mathcal A_{\mathbf L}
\longrightarrow i_*N\longrightarrow0.
\tag{14}
$$

Its cohomology sequence gives

$$
\begin{aligned}
0&\longrightarrow H^0(C,N)
\longrightarrow H^1(Y,\mathcal A_{\mathbf L,C})
\longrightarrow H^1(Y,T_Y)
\xrightarrow{\kappa_C}H^1(C,N)\\
&\longrightarrow H^2(Y,\mathcal A_{\mathbf L,C})
\longrightarrow0.
\end{aligned}
\tag{15}
$$

Here $\kappa_C$ is induced by $T_Y\to i_*N$, so it is exactly the first-order obstruction to extending the embedded curve. Therefore

$$
\boxed{
H^2(Y,\mathcal A_{\mathbf L,C})\simeq\operatorname{coker}\kappa_C,
\qquad
\dim H^2(Y,\mathcal A_{\mathbf L,C})\le k\le2.
}
\tag{16}
$$

As for the ambient Atiyah sheaf, Čech gluing makes this a complete obstruction space for locally trivial deformations of the marked triple. No additional local embedding obstruction occurs, because $C$ is regularly embedded in the smooth locus.

If $\kappa_C$ is surjective, (16) vanishes and (15) gives tangent dimension $\rho$. The marked triple deformation germ is consequently smooth of dimension $\rho$. Forgetting the line bundles changes no isomorphism classes, since $H^1(Y,\mathcal O_Y)=H^2(Y,\mathcal O_Y)=0$. Thus the relative Hilbert germ $T$ itself is smooth. Its embedded tangent directions (12) are now tangent vectors on an actual smooth space. Combining (13) with (8) proves criterion (2).

There is also a useful dual description of the unresolved map. Duality for the regular codimension-two embedding and $\det N\simeq\mathcal O_C$ gives

$$
H^1(C,N)^*\simeq H^0(C,N^*),
\qquad
H^1(Y,T_Y)^*\simeq H^2(Y,\Omega_Y^{[1]}).
$$

Thus the dual of $\kappa_C$ is the Gysin map

$$
\kappa_C^*:H^0(C,N^*)
\longrightarrow H^2(Y,\Omega_Y^{[1]})
\tag{17}
$$

induced by the dual of $T_Y\to i_*N$. A trivialization of $\det N$ identifies $N^*$ with $N$. In the smooth ambient case this is, up to the volume-form identification, the usual infinitesimal Abel–Jacobi map; its contraction pairing is described in [Clemens, *The infinitesimal Abel–Jacobi mapping for hypersurfaces*, §1](https://sites.lsa.umich.edu/idolga/wp-content/uploads/sites/1334/2024/08/coxeter86.pdf). Formula (17), defined by duality, is the statement used here for the canonical endpoint.

## Exact unresolved conditions

Full Picard marking removes the ambient obstruction space but leaves the cokernel in (16). The isomorphism $\operatorname{Pic}(Y)_{\mathbf C}\simeq H^1(Y,\Omega_Y^{[1]})$ does not imply injectivity of the separate map (17), whose target has cohomological degree two. Nor does it make the normal Atiyah class (11) nonzero. Both failures are consistent with the currently established cohomology dimensions.

Even when (2) produces torsion parameters, the fixed-endpoint nef-face theorem gives nefness on one variety; it does not transport nefness through the whole deformation germ. A final abundance argument would need a nefness or nef-model transport statement at one of those torsion parameters, together with the hypotheses excluding torsion for a nonsemiample divisor. These are precise further geometric requirements, rather than consequences of persistence alone.
