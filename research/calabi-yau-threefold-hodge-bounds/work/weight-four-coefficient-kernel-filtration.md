# The weight-four coefficient kernel and its finite filtration

Date: 2026-10-25. Status: a new coefficient spectral-sequence calculation and graded-duality identification, pending independent mathematical review. The result identifies the possible kernel of reduction to a mixed Artin quotient. It gives an unconditional finite filtration under the stated hypotheses, but does not bound the dimensions of its differential and conormal defects uniformly.

## The coefficient kernel

Let $R$ be a connected finitely generated graded complex algebra, and let

$$
u=(s_1,s_2,s_3,\eta),\qquad
\deg u=(1,1,1,2)
\tag{1}
$$

be a homogeneous $R$-regular sequence. Put $Q=R/(u)$ and

$$
T_R^j(M)=\operatorname{Ext}_R^j(\mathbb L_{R/\mathbf C},M),
\qquad T_R^j=T_R^j(R).
$$

There is a natural coefficient-reduction map

$$
\rho:T_R^2(-4)\longrightarrow T_Q^2(-4).
\tag{2}
$$

Define

$$
P_4=s_1T_R^2(-5)+s_2T_R^2(-5)+s_3T_R^2(-5)
+\eta T_R^2(-6)\subseteq T_R^2(-4),
\qquad \mathcal K=\ker\rho.
\tag{3}
$$

Then $P_4\subseteq\mathcal K$. The quotient $\mathcal K/P_4$ has a three-step filtration whose successive quotients are images of three spectral differentials. Their respective source spaces are subquotients of

$$
\begin{aligned}
\mathcal D_2&=T_R^3(-6)^{\oplus3}\oplus T_R^3(-7)^{\oplus3},\\
\mathcal D_3&=T_R^4(-7)\oplus T_R^4(-8)^{\oplus3},\\
\mathcal D_4&=T_R^5(-9).
\end{aligned}
\tag{4}
$$

In particular,

$$
\boxed{
\dim\mathcal K\le\dim P_4
+3\dim T_R^3(-6)+3\dim T_R^3(-7)
+\dim T_R^4(-7)+3\dim T_R^4(-8)
+\dim T_R^5(-9).
}
\tag{5}
$$

The direct sums in (4) are the relevant first-page source terms. They are not asserted to be summands of $\mathcal K$, nor is every vector in them asserted to survive to an incoming differential.

## The spectral-sequence indexing

The cotangent complex of a regular quotient is

$$
\mathbb L_{Q/R}\simeq
\bigl(Q(-1)^{\oplus3}\oplus Q(-2)\bigr)[1].
$$

The [fundamental cotangent triangle](https://stacks.math.columbia.edu/tag/08QR) and [regular-quotient calculation](https://stacks.math.columbia.edu/tag/08SH) therefore identify

$$
T_Q^j\simeq T_R^j(Q)\qquad(j\ge2).
\tag{6}
$$

Indeed the relative complex has dual Ext only in degree one. Thus the target in (2) is the actual obstruction group of $Q$.

Choose a bounded-above graded free resolution $P^\bullet$ of $\mathbb L_R$, with finite free terms. Let $K^\bullet(u;R)$ be the parameter Koszul complex, in degrees $-4,\ldots,0$. Since this complex is bounded and finite free,

$$
\operatorname{Hom}_R(P^\bullet,R)\otimes_R K^\bullet(u;R)
\simeq R\operatorname{Hom}_R(\mathbb L_R,Q).
\tag{7}
$$

Filtering by the Koszul degree and taking internal weight minus four gives

$$
E_1^{-p,q}
=\bigoplus_{\substack{J\subseteq\{1,2,3,4\}\\|J|=p}}
T_R^q\!\left(-4-\sum_{j\in J}\deg u_j\right)
\quad\Longrightarrow\quad T_R^{q-p}(Q)_{-4}.
\tag{8}
$$

There are only five columns. Hence this spectral sequence converges without a boundedness assumption on the higher cotangent cohomology groups. With the displayed indexing,

$$
d_r:E_r^{p,q}\longrightarrow E_r^{p+r,q-r+1}.
\tag{9}
$$

The first differential into $E_1^{0,2}=T_R^2(-4)$ is parameter multiplication, so

$$
E_2^{0,2}=T_R^2(-4)/P_4.
\tag{10}
$$

There is no outgoing differential from column zero. The only later incoming differentials are

$$
\begin{array}{ccl}
d_2&:&E_2^{-2,3}\longrightarrow E_2^{0,2},\\
d_3&:&E_3^{-3,4}\longrightarrow E_3^{0,2},\\
d_4&:&E_4^{-4,5}\longrightarrow E_4^{0,2}.
\end{array}
\tag{11}
$$

The edge term $E_\infty^{0,2}=E_5^{0,2}$ is a subspace of the total group $T_R^2(Q)_{-4}$, because it is the final piece of the Koszul filtration. The natural map (2) has this edge term as its image. Pulling the successive kernels of $E_2^{0,2}\to E_3^{0,2}\to E_4^{0,2}\to E_5^{0,2}$ back to $E_2^{0,2}$ gives a filtration

$$
0\subseteq B_2\subseteq B_3\subseteq B_4=\mathcal K/P_4,
\qquad B_r/B_{r-1}\simeq\operatorname{im}d_r
\tag{12}
$$

with $B_1=0$. Each source in (11) is a subquotient of the same bidegree on the first page. Choosing two, three, or four parameters of degrees $(1,1,1,2)$ gives exactly the multiplicities and weights in (4). This proves (5).

## The geometric meaning of the higher terms

Now impose the standing cone hypotheses: $R$ is the full section ring of a normal integral projective local complete intersection Calabi–Yau threefold $(Y,A)$, $A$ is ample Cartier, and $R$ is Cohen–Macaulay Gorenstein of dimension four with $\omega_R\simeq R$ as a graded module. The scalar cohomology vanishings established for the strict canonical Calabi–Yau ample model supply these ring properties. In particular the $a$-invariant is zero. The accepted cDV ample-model result supplies the local complete intersection assumption in the current application.

Write $\mathfrak m=R_{>0}$ and $U=\operatorname{Spec}R\setminus\{\mathfrak m\}$. The full-ring construction makes $U\to Y$ a principal multiplicative-group bundle even when $R$ is not generated in degree one. Therefore $U$ is normal and locally a complete intersection. Put $\Omega_R=\Omega^1_{R/\mathbf C}$ and

$$
\mathcal H_1(\mathbb L_R)=H^{-1}(\mathbb L_R).
$$

For every integer $k$, graded duality gives

$$
\boxed{
\begin{aligned}
T_R^3(-k)^*&\simeq H^1_{\mathfrak m}(\Omega_R)_k,\\
T_R^4(-k)^*&\simeq H^0_{\mathfrak m}(\Omega_R)_k,\\
T_R^5(-k)^*&\simeq\mathcal H_1(\mathbb L_R)_k.
\end{aligned}
}
\tag{13}
$$

The first is the failure of ordinary differentials to extend from the vertex complement. The second is vertex-supported differential torsion. The third is vertex-supported conormal torsion. None is identified with the ordinary cotangent cohomology $H^1(Y,\Omega_Y^1(kA))$, which is instead dual to $T_R^2(-k)$ for $k>0$.

## Verification of the duality shifts

For a graded module $M$, write $D(M)_j=\operatorname{Hom}_{\mathbf C}(M_{-j},\mathbf C)$. Set $\mathcal T=R\operatorname{Hom}_R(\mathbb L_R,R)$. Since $R$ is four-dimensional Cohen–Macaulay Gorenstein with $a(R)=0$,

$$
R\Gamma_{\mathfrak m}R\simeq D(R)[-4].
$$

Computing with $P^\bullet$ and a finite homogeneous Čech complex gives

$$
R\Gamma_{\mathfrak m}\mathcal T
\simeq\operatorname{Hom}_R(P^\bullet,R\Gamma_{\mathfrak m}R)
\simeq D(P^\bullet)[-4].
\tag{14}
$$

Thus

$$
H^i(R\Gamma_{\mathfrak m}\mathcal T)
\simeq D\bigl(H^{4-i}(\mathbb L_R)\bigr).
\tag{15}
$$

This is the graded form of [local duality](https://stacks.math.columbia.edu/tag/0A81). The finite Čech range and finite free terms justify the calculation degree by degree even if the cotangent resolution is unbounded to the left.

On $U$, normality and the local complete intersection hypothesis give $\mathbb L_U\simeq\Omega_U^1$ with projective dimension at most one. Its local Ext sheaves occur in degrees zero and one. The degree-one sheaf is supported over the singular locus of $Y$, of dimension at most one. Since $U\to Y$ is affine, its higher cohomology vanishes above degree one; the degree-zero sheaf has no cohomology above degree three. The local-to-global Ext spectral sequence therefore gives

$$
\operatorname{Ext}_U^j(\mathbb L_U,\mathcal O_U)=0\qquad(j\ge4).
\tag{16}
$$

Apply the localization triangle to $\mathcal T$. Equations (15)–(16) give

$$
0\longrightarrow T_R^3
\longrightarrow\operatorname{Ext}_U^3(\mathbb L_U,\mathcal O_U)
\longrightarrow D(\Omega_R)
\longrightarrow T_R^4\longrightarrow0,
\tag{17}
$$

and

$$
T_R^5\simeq D\bigl(\mathcal H_1(\mathbb L_R)\bigr).
\tag{18}
$$

To interpret (17), descend $\Omega_U^1$ equivariantly to its perfect Atiyah sheaf on $Y$, as in the [cone duality calculation](euler-contraction-cone-obstruction-duality.md). Gorenstein Serre duality on the threefold identifies

$$
\operatorname{Ext}_U^3(\mathbb L_U,\mathcal O_U)_{-k}^*
\simeq H^0(U,\Omega_U^1)_k.
\tag{19}
$$

Compatibility of the localization boundary with the local and Serre trace pairings makes the dual of the middle arrow in (17) the restriction map $\Omega_R\to H^0(U,\Omega_U^1)$. Thus degreewise dualization of (17) is

$$
0\longrightarrow T_R^4(-k)^*
\longrightarrow(\Omega_R)_k
\longrightarrow H^0(U,\Omega_U^1)_k
\longrightarrow T_R^3(-k)^*\longrightarrow0.
\tag{20}
$$

The ordinary local-cohomology localization sequence for $\Omega_R$ identifies its kernel and cokernel with $H^0_{\mathfrak m}\Omega_R$ and $H^1_{\mathfrak m}\Omega_R$. Together with (18), this proves all the indices in (13). The choices of canonical trivialization affect the duality isomorphisms by a common nonzero scalar, not their dimensions.

For a polynomial presentation $R=P/I$, the truncated cotangent triangle also gives

$$
\mathcal H_1(\mathbb L_R)
=\ker\bigl[I/I^2\longrightarrow\Omega_P^1\otimes_P R\bigr].
\tag{21}
$$

This kernel is the torsion submodule of $I/I^2$: the target is free over the domain $R$, and the map is injective at the generic point. It is supported only at the vertex because the punctured cone is a normal local complete intersection. This explains the last description following (13).

## A defect form of the bound

Put

$$
d_{i,k}=\dim_{\mathbf C}H^i_{\mathfrak m}(\Omega_R)_k
\quad(i=0,1),\qquad
c_k=\dim_{\mathbf C}\mathcal H_1(\mathbb L_R)_k.
$$

Then (5) becomes

$$
\boxed{
\dim\ker\rho\le\dim P_4
+3d_{1,6}+3d_{1,7}+d_{0,7}+3d_{0,8}+c_9.
}
\tag{22}
$$

If these five defect strands vanish, coefficient reduction has exactly the parameter-multiple kernel $\ker\rho=P_4$. Without those vanishings, the extra kernel is controlled by the actual differential images in (11), not automatically by every vector counted in (22).

The known degree-six constant detection theorem gives the further estimate

$$
\dim P_4\le3\dim T_R^2(-5)+\dim T_R^2(-6)
\le3\dim T_R^2(-5)+\dim G_6,
\tag{23}
$$

where $G_6$ is the minimal first-syzygy space of degree six. This uses injectivity of $\sigma_6$, and does not replace it by vanishing of $T_R^2(-6)$.

## Relation to the actual constant-detection kernel

In the finite-base presentation, the linear parameters are independent minimal linear coordinates and the invertible quadratic parameter is an indecomposable quadratic coordinate. After a weighted polynomial coordinate change, they can be eliminated from the ambient polynomial ring. Tensoring a minimal polynomial resolution of $R$ with this regular parameter quotient gives a minimal resolution of $Q$. Hence the minimal degree-four first-syzygy spaces are identified, and constant evaluation commutes with (2).

Write

$$
K_4(R)=\ker[\sigma_{4,R}:T_R^2(-4)\to G_4^*],
\qquad
K_4(Q)=\ker[\sigma_{4,Q}:T_Q^2(-4)\to G_4^*].
$$

There is consequently an exact sequence onto its image

$$
0\longrightarrow\ker\rho\longrightarrow K_4(R)
\longrightarrow K_4(Q),
\tag{24}
$$

and therefore

$$
\boxed{
\dim K_4(R)\le\dim K_4(Q)+\dim P_4
+3d_{1,6}+3d_{1,7}+d_{0,7}+3d_{0,8}+c_9.
}
\tag{25}
$$

For any subspace of actual classes whose Artin reductions have been proved to be coboundaries, the $\dim K_4(Q)$ term drops out and (22) bounds that subspace. In particular this is the appropriate coefficient bound for a normalized actual tail; an Artin cochain correction alone does not show that the original class vanishes.

The filtration and inequalities are finite and exact in scope, but the dimensions in (22) have not been bounded uniformly here. Neither the accepted vanishing $T_R^2(-m)=0$ for $m\ge7$ nor injectivity of $\sigma_6$ controls the higher cotangent groups in (4). Thus this note supplies a precise additional obstruction to full-ring descent and a dimension budget, not injectivity of $\sigma_4$, primary-obstruction vanishing, or existence of an integrable weight-minus-two direction.
