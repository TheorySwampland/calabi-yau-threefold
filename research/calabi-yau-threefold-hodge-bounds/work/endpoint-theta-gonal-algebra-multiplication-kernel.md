# Endpoint theta gonal algebra multiplication kernel

Date: 2026-10-25. Status: new conditional saturation theorem for the actual gonal algebra, pending separate mathematical review. When $h^0(2E)=3$, the multiplication relevant to the boundary defect is surjective as a sheaf on the gonal base, including over ramified fibres. Its global cokernel is exactly the first cohomology of an explicitly defined multiplication kernel. The theorem extends to the fixed residual divisor under $h^0(2E+F)=3$. No upper bound on this remaining cohomology is established.

## Result

Use the endpoint curve and gonality pencil from [the boundary multiplication theorem](endpoint-theta-boundary-multiplication-defect.md). Write

$$
K_C=2A,\quad d=\deg A=3b+6,\quad g(C)=3b+7,
\quad f:C\longrightarrow\mathbf P^1,\quad E=f^*\mathcal O(1),\quad \deg f=k.
\tag{1}
$$

First suppose that $M=A-E$ is basepoint-free and birational, and that

$$
h^0(C,2E)=3.
\tag{2}
$$

For a bundle $U$ on $\mathbf P^1$, write $U_{\mathrm{gg}}$ for the image of its complete global evaluation map. By splitting on $\mathbf P^1$, this is the direct sum of its nonnegative summands and is a subbundle. Put

$$
P=(f_*M)_{\mathrm{gg}},\qquad
V=(f_*(K_C-E))_{\mathrm{gg}},\qquad
Z=f_*(K_C+M-E).
\tag{3}
$$

Then actual multiplication of sections on the finite cover induces an everywhere surjective bundle map

$$
0\longrightarrow\mathcal L\longrightarrow P\otimes V
\xrightarrow{\ m\ }Z\longrightarrow0.
\tag{4}
$$

In particular,

$$
\boxed{\operatorname{coker}\mu_E\simeq H^1(\mathbf P^1,\mathcal L),}
\qquad
\mu_E:H^0(M)\otimes H^0(K_C-E)\longrightarrow H^0(K_C+M-E).
\tag{5}
$$

The significance of (4) is the absence of a torsion or other sheaf cokernel, including at ramification. It uses the finite algebra $f_*\mathcal O_C$ and its invertible modules; a symmetric pairing on an unrelated split bundle would not prove it.

## The finite algebra and its trace annihilator

Let $B=f_*\mathcal O_C$. The curve is connected and $E$ is a complete gonality pencil, so

$$
B=\mathcal O\oplus\bigoplus_{i=1}^{k-1}\mathcal O(-a_i),\qquad a_i\ge2.
\tag{6}
$$

The first summand is the scalar unit line. Condition (2) is equivalent to $a_i\ge3$ for every $i$. Finite duality identifies the relative dualizing module with the base-module dual of the finite algebra; see [Stacks Project, Section 49.5](https://stacks.math.columbia.edu/tag/0FKW). It gives

$$
f_*K_C\simeq B^*\otimes\mathcal O(-2),\qquad
V=\bigoplus_{i=1}^{k-1}\mathcal O(a_i-3)
\subset B^*\otimes\mathcal O(-3).
\tag{7}
$$

Consequently the annihilator of $V_y$ in the fibre algebra $B_y$, under the finite-duality pairing, is precisely the scalar unit line $\kappa(y)1$. This holds on a ramified fibre as well: finite duality pairs the full finite algebra with its dualizing module, not just the values at reduced support points.

Write $q=\operatorname{rank}P$. Basepoint-freeness of $M$ implies that, on every fibre, $P_y$ contains a generator of the invertible $B_y$-module $(f_*M)_y$. Indeed, choose a global section of $M$ nonzero at every point of the finite support of that fibre. It is then a unit after a local trivialization of $M$ over the finite scheme, including at its nonreduced points.

Moreover $q\ge2$. If $q=1$, the surjective evaluation $f^*P\to M$ would be an isomorphism of line bundles. All complete sections of $M$ come from $H^0(P)$, so its morphism would factor through $f$, contrary to the established residual birationality.

Suppose the multiplication in (4) were not surjective on a fibre. A nonzero functional on its cokernel, expressed using finite duality and a trivialization of the invertible $B_y$-module $M_y$, would give an element $\alpha$ with

$$
\alpha P_y\subseteq\kappa(y)1.
\tag{8}
$$

Choose a unit $u\in P_y$. Since $\alpha\ne0$, the element $\alpha u$ is a nonzero scalar, hence a unit. Thus $\alpha$ is a unit and multiplication by it is injective on $P_y$. Equation (8) would force $q\le1$, a contradiction. This proves (4) on every fibre and therefore globally.

Both $P$ and $V$ split into nonnegative line bundles. Ordinary polynomial multiplication on $\mathbf P^1$ consequently makes $H^0(P)\otimes H^0(V)\to H^0(P\otimes V)$ surjective, and $H^1(P\otimes V)=0$. Since the generated parts have the same complete global sections as the original bundles, the cohomology sequence of (4) proves (5).

## The fixed divisor extension

Now allow the residual fixed divisor $F$, and set

$$
\nu=\deg F\le3,\qquad M=A-E-F,\qquad
N=K_C-E-F,\qquad B_F=f_*\mathcal O_C(F).
\tag{9}
$$

Assume $\nu<k$, $M$ is basepoint-free, and

$$
h^0(2E+F)=3,\qquad
q:=\operatorname{rank}(f_*M)_{\mathrm{gg}}\ge\nu+2.
\tag{10}
$$

Then (4) and (5) hold with

$$
P=(f_*M)_{\mathrm{gg}},\quad V=(f_*N)_{\mathrm{gg}},\quad
Z=f_*(K_C+M-E-F),\quad \mu_E\text{ replaced by }\mu_F.
\tag{11}
$$

Here $B_F$ is an invertible module over the actual algebra $B$, although it need not itself be an algebra. Since $\nu<k$, gonality gives $h^0(F)=1$. The natural section $\sigma_F$ spans that space. Condition (10) forces

$$
B_F\simeq\mathcal O\oplus\bigoplus_{i=1}^{k-1}\mathcal O(-a_i'),\qquad a_i'\ge3,
\qquad f_*N\simeq B_F^*\otimes\mathcal O(-3).
\tag{12}
$$

The annihilator of $V_y$ is now the line $\kappa(y)\sigma_F$ in $(B_F)_y$. Unlike the scalar unit in (8), $\sigma_F$ can be a zero divisor as a $B_y$-module element. Its multiplication kernel nevertheless has dimension at most $\nu$. Locally, if a branch has ramification index $e$ and $F$ has multiplicity $m$ there, the map induced by $\sigma_F$ on the fibre is multiplication by $z^m$ in $\kappa[z]/(z^e)$. Its kernel has dimension $\min(m,e)$; summing over the fibre gives the asserted bound.

The same dual-annihilator argument would now give $\alpha P_y\subseteq\kappa(y)\sigma_F$. For a unit $u\in P_y$, one has $\alpha u=c\sigma_F$ with $c\ne0$. Hence multiplication by $\alpha$ on $P_y$ has rank at least $q-\nu\ge2$, contradicting its image being contained in a line. This proves the fixed-divisor version of (4).

In the nonfibred rank-eight endpoint branch, the rank condition in (10) is automatic. Write $n=h^0(M)$. The accepted finite-lci pencil inequality gives $d\le(k+1)^2$, so $b\ge242$ implies $k\ge27$. Also $n\ge(b-2)/2$. Every nonnegative summand $\mathcal O(c)$ of $f_*M$ gives a nonzero section of $M-cE$, and hence $ck\le d-k-\nu$. Therefore

$$
n\le q\frac{d-\nu}{k},\qquad
q\ge\frac{27(b-2)}{6b+12}>4.
\tag{13}
$$

Thus $q\ge5\ge\nu+2$. This deduction assumes a rank-eight member and the nonfibred source hypothesis; it assumes no global absence of isolated rank-six members.

Condition $h^0(2E+F)=3$ also implies $h^0(E+F)=2$: the pencil trick gives a multiplication image of dimension $2h^0(E+F)-h^0(F)=2h^0(E+F)-1$ in the three-dimensional space $H^0(2E+F)$.

## The remaining obstruction

The extra hypothesis in (2) is substantive. For $F=0$, the basepoint-free pencil trick and Riemann–Roch give

$$
\dim\operatorname{coker}\bigl[H^0(E)\otimes H^0(K_C-E)\longrightarrow H^0(K_C)\bigr]
=h^0(2E)-3.
\tag{14}
$$

For general $F$ with $h^0(F)=1$ and $h^0(E+F)=2$, the analogous multiplication into $H^0(K_C-F)$ has cokernel dimension $h^0(2E+F)-3$. Thus (10) includes an actual canonical pencil-multiplication condition. Neither residual birationality nor the accepted $\nu+\varepsilon\le3$ proves it.

When (10) holds, the only remaining obstruction in (5) is the global cohomology of the actual bundle $\mathcal L$. If $\mathcal L=\bigoplus_j\mathcal O(\ell_j)$, the desired bound becomes exactly

$$
\dim\operatorname{coker}\mu_F
=\sum_j\max\{-\ell_j-1,0\}\le1.
\tag{15}
$$

No bound on these negative summands has been obtained. In particular, sheaf surjectivity on $\mathbf P^1$ does not imply surjectivity on complete global sections.

For orientation, finite duality makes $f_*A(1)$ orthogonal. Its splitting pairs opposite degrees, and the existing theta defect $\varepsilon$ counts its zero-degree summands. This constrains the theta module, whereas (15) concerns the kernel of its actual multiplication with a different finite-algebra module. The present argument does not turn the bound $\varepsilon\le3$ into an estimate for $H^1(\mathcal L)$.

Accordingly, the new conclusion is a saturation theorem and an exact localization of the remaining global obstruction. It proves neither $\dim\operatorname{coker}\mu_F\le1$ nor unconditional elimination of the rank-eight branch, and it does not establish a uniform Hodge-number bound.
