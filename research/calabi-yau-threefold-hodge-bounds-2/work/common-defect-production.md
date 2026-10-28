# Bounding the common defect from an actual finite projection

Date: 2026-10-28. Starting state: b151f8f. Status: new inherited-volume bound and a bounded-defect sector, with complete arguments below, pending separate mathematical review. The common quartic field and degree-independent transfer are frozen inputs from [common-quotient-production.md](common-quotient-production.md). No extra symmetry is assumed, and the original Cartier class is retained throughout the minimum comparison.

## Result

Use the actual common-frame construction. Thus $X$ is the stated smooth strict Picard-one Calabi–Yau source with finite ordinary fundamental group, $H$ is its minimum positive integral movable-volume selector, and

$$
q:X\longrightarrow T=T_P=Y/\Gamma_P
$$

is the produced finite quasi-étale common quotient of its smooth universal cover. The original four-frame $P$ descends to the ample globally generated Cartier divisor $A=A_P$ on $T$, with

$$
H=q^*A,\qquad d=\deg q,\qquad
V=H^3=d w,\qquad w=A^3,
\qquad r=h^0(T,A)=g_P+4.
\tag{1}
$$

The group $\Gamma_P$ is the full polarized symplectic stabilizer of this frame. It may equal the original étale deck group, in which case $T=X$; no extra symmetry is assumed on such a source.

**Theorem.** Fix an integer $k\ge0$. Suppose an actual subspace

$$
P\subseteq E\subseteq H^0(T,A),\qquad
\operatorname{codim}E\le k,
\tag{2}
$$

has a nonbirational image. Then $w$, the original normalization defect $g_P$, and the original source Hodge numbers are uniformly bounded in terms of $k$ alone. The original covering degree $d$ is not an input bound.

The image map in (2) is automatically a finite morphism, since $E$ contains the base-point-free frame and $A$ is ample. No normality assumption is imposed on its raw projective image. Normalize that image, obtaining

$$
f:T\longrightarrow S,\qquad e=\deg f>1.
$$

The theorem has the following more precise form:

* Always $e\le6(k+4)$.
* If $S$ is nonuniruled, then $r\le2(k+1)$ and $w\le12(k+1)$.
* If $S$ is uniruled, it is rationally connected in the present finite-fundamental-group scope. The finite canonical RC norm-pair mechanism and the **original source minimum** give $w\le C(6(k+4))$, for an absolute function $C$ defined below.

In particular the nonuniruled case is impossible for codimension zero or one. Therefore a nonbirational complete $|A|$ image, or an actual nonbirational projection omitting one section while retaining the frame, gives an actual finite RC target and bounds the original source.

The completed criterion is geometric: it applies to an actual finite projection of bounded codimension. It does not assert that every high-defect common quotient admits such a nonbirational projection.

## The finite projection and its degree

Let $a=\operatorname{codim}E\le k$. The frame makes $E$ base-point-free. A positive-dimensional fibre of its map would contain a curve on which the ample $A$ has degree zero, so the map is finite. Its factorization through the normalization $S$ is finite as well.

If $A_S$ is the pullback of the image hyperplane bundle to $S$, then $A_S$ is ample Cartier, $f^*A_S=A$, and all sections in $E$ descend. The projective image is a nondegenerate threefold in $\mathbf P^{r-a-1}$. Hence

$$
w=e\deg(\operatorname{im}E)\ge e(r-a-3).
\tag{3}
$$

The inherited Riemann–Roch and second-Chern comparison on the produced crepant model gives $w\le6r$. Since $r\ge a+4$, (3) yields

$$
\boxed{e\le\frac{6r}{r-a-3}\le6(a+4)\le6(k+4).}
\tag{4}
$$

In particular the complete system has degree at most twenty-four. This estimate uses its actual complete-section dimension and its inherited Cartier cube; it does not replace $A$ by a new minimum on a different field.

## The original minimum cancels the preceding covering degree

Here is the new quantitative use of the existing finite canonical RC endpoint argument. Suppose, more generally, that the actual $T$ in (1) has a finite morphism $f:T\to S$ of degree $e\le M$ to a rationally connected normal projective threefold.

The source $T$ is canonical with Cartier trivial canonical divisor. Its finite canonical norm pair, recorded in [cubic-residual-bound.md](cubic-residual-bound.md#the-effective-rationally-connected-norm-pair), has

$$
e(K_S+\Delta)\sim0,\qquad A_{S,\Delta}(u)\ge1/e,
$$

and every positive coefficient of $\Delta$ is at least $1/e$. Explicitly, the coefficient at a represented target prime is $1-e^{-1}\sum_i f_i$, where $f_i$ are the residue degrees. For an arbitrary divisorial valuation, its log discrepancy is the norm average $e^{-1}\sum_i f_iA_T(v_i)$, which is at least $1/e$ by canonicality of $T$.

The established bounded-pair theorem, including its bounded-index zero-boundary case, supplies a bounded model $S'$ isomorphic to $S$ in codimension one, with a very ample Cartier divisor $B$ and

$$
B^3\le v(M).
\tag{5}
$$

Normalize $S'$ in $\mathbf C(T)$, obtaining $T'\to S'$. Finite preimages of the common codimension-one open sets show that $T'$ and $T$ are isomorphic in codimension one. The actual ample Cartier divisor

$$
C=(T'\to S')^*B
$$

satisfies $C^3=eB^3\le Mv(M)$.

Now normalize $T'$ in the **original** field $\mathbf C(X)$, obtaining $q':X'\to T'$ of degree $d$. Since $q:X\to T$ is finite and $T'\dashrightarrow T$ is an isomorphism in codimension one, the same is true of $X'\dashrightarrow X$. Transfer the ample Cartier divisor $(q')^*C$ to its strict divisor $D_X$ on smooth $X$. The represented prime valuations agree, so the normal prime-divisor section test gives equality of graded section rings and

$$
\operatorname{vol}_X(D_X)
=\bigl((q')^*C\bigr)^3
=dC^3\le dMv(M).
\tag{6}
$$

The divisor $D_X$ is integral, big and movable: sufficiently divisible multiples of the ample divisor on $X'$ have no fixed prime, and codimension-one transport preserves this property. Thus the minimum of the original source applies to this actual class:

$$
V=d w\le\operatorname{vol}_X(D_X)\le dMv(M).
$$

Cancelling the positive integer $d$ proves

$$
\boxed{w\le C(M):=Mv(M).}
\tag{7}
$$

No minimum property was assigned to $T$, its crepant resolution, or a replacement polarization. The cancellation is why the original finite-cover degree can remain uncontrolled until the subsequent degree-independent theorem is applied.

For the projection (2), uniruledness of $S$ implies rational connectedness by the inherited Kollár–Larsen argument: the original finite map $X\to T\to S$ has the strict finite-fundamental-group source. Equations (4) and (7) therefore bound $w$ in this branch.

## The nonuniruled target is the canonical cyclic quotient

Suppose instead that the normalized projection image $S$ is nonuniruled. The finite original-source map $X\to S$ has an effective canonical norm boundary. [Kollár–Larsen, *Quotients of Calabi–Yau varieties*, Theorem 11](https://math.nyu.edu/~tschinke/.manin/submitted/kollar.pdf) makes that boundary zero and makes $S$ canonical. Thus $X\to S$ is quasi-étale and $K_S$ is torsion. No general index-one assertion is being made.

The finite universal cover $Y\to X$ is consequently a regular Galois cover of $S$, by the actual finite quasi-étale universal-cover argument in [common-quotient-production.md](common-quotient-production.md#exact-topology-of-an-actual-finite-quasi-%C3%A9tale-map). Let $G_1$ be this group, and let

$$
\chi:G_1\longrightarrow\mathbf C^*
$$

be its action on the source volume form. All elements preserve $L$ and fix the original frame, because $H$ is pulled back from $A_S$ and $P\subseteq E$.

The common group $\Gamma_P$ is contained in $G_1$ and in $\ker\chi$. Conversely, an element of $\ker\chi$ preserves the polarization, fixes the frame, and preserves the volume form; by the exact definition of the common frame stabilizer it belongs to $\Gamma_P$. Hence

$$
\boxed{\Gamma_P=\ker\chi.}
\tag{8}
$$

It follows that $f:T=Y/\Gamma_P\to S=Y/G_1$ is cyclic of degree $m=e>1$ and is the canonical-torsion cover. Its volume character has faithful order $m$. To check the order, a trivialization of $\ell K_S$ pulls back to a scalar multiple of $\Omega_Y^\ell$, so it is invariant exactly when $\chi^\ell=1$; conversely that invariance descends the corresponding trivialization.

## Étale surfaces retain the full residue representation

Canonical threefolds are Du Val in codimension two, hence Gorenstein outside a finite set; see [Reid, *Young person's guide to canonical singularities*, §3.4(A)](https://webhomes.maths.ed.ac.uk/cheltsov/quotient/pdf/reid3.pdf#page=9). The cyclic canonical cover is étale over the Gorenstein locus: locally it is the root of a unit. Choose a general descended $E$-section whose surface $S_1\subset S$ avoids the finite non-Gorenstein locus.

Both $S_1$ and its pullback $S_0\subset T$ are normal Du Val surfaces. One may see this by applying Bertini on a log resolution to the pulled-back free system and restricting the nonnegative canonical discrepancies by adjunction. Normality follows from Cohen–Macaulayness and smoothness in codimension one. The general section avoids the finitely many exceptional point centres and contains none of the exceptional curve centres.

After minimal resolutions, the étale base change remains smooth and crepant. We obtain a connected étale cyclic cover

$$
\rho:\widetilde S\longrightarrow\Sigma
\qquad\text{of degree }m.
\tag{9}
$$

Vanishing for the ample Cartier $A$, together with strictness of $T$ and Serre duality, gives $H^1(T,\mathcal O_T(-A))=H^2(T,\mathcal O_T(-A))=0$. The restriction sequence therefore makes $S_0$ connected and gives

$$
q(\widetilde S)=0.
$$

Equivariant adjunction and $H^1(T,\omega_T)=0$ identify its full canonical space with the quotient of $H^0(T,\omega_T(A))$ by the defining section. In particular,

$$
p_g(\widetilde S)=r-1,\qquad
\chi(\mathcal O_{\widetilde S})=r.
\tag{10}
$$

Use the pullback linearization $A=f^*A_S$. Every section of $E$ is invariant. Multiplication by the source volume form and residue consequently place at least $r-a-1$ independent canonical forms in the nontrivial $\chi$-eigenspace:

$$
\dim H^0(K_{\widetilde S})_\chi\ge r-a-1.
\tag{11}
$$

This keeps the whole complete adjoint space, even though the chosen projection can be incomplete.

## The cyclic eigensheaf count bounds the defect

Write the étale covering algebra in (9) as

$$
\rho_*\mathcal O_{\widetilde S}
=\bigoplus_{i=0}^{m-1}\mathcal L^{-i},
$$

where $\mathcal L$ has exact torsion order $m$. Since $q(\widetilde S)=0$, every $H^1(\Sigma,\mathcal L^{-i})$ vanishes. For $i\ne0$, a section of the nontrivial torsion bundle $\mathcal L^{-i}$ would give a nonzero effective numerically trivial divisor, so its $H^0$ vanishes as well.

Surface Riemann–Roch and Serre duality now give

$$
h^0(K_\Sigma\otimes\mathcal L^i)
=\chi(\mathcal O_\Sigma)
=\frac rm
\qquad(1\le i\le m-1).
\tag{12}
$$

Thus every nontrivial canonical character has multiplicity exactly $r/m$. Combining this with (11), and using $m\ge2$, gives

$$
r-a-1\le\frac rm,\qquad
\boxed{r\le\frac{m}{m-1}(a+1)\le2(a+1).}
\tag{13}
$$

Therefore

$$
\boxed{w\le6r\le12(k+1).}
\tag{14}
$$

For $a=0$ or $1$, this contradicts $r\ge a+4$. Hence every nonbirational complete first image, and every actual nonbirational codimension-one projection retaining the frame, is uniruled. This exclusion uses frame maximality, actual finiteness, and the complete residue representation; it assumes no new automorphism of an asymmetric source.

## The source bound and the surviving geometry

Set

$$
W(k)=\max\{C(6(k+4)),\,12(k+1)\}.
$$

Equations (7) and (14) give $w\le W(k)$ in every case of the theorem. The inherited comparison $g_P+1\le w$ gives a bound for the actual degree-one normalization defect. The [degree-independent transfer theorem](common-quotient-production.md#bounded-target-volume-bounds-the-degree-as-well) then bounds the original covering degree, source volume, and Hodge numbers from this same actual Cartier quotient.

For the complete first image, $k=0$, the nonuniruled case is absent, so $w\le C(24)$. Omitting one section while retaining the frame gives $w\le C(30)$. These constants are absolute but not asserted effective.

In the surviving high-defect class, the complete $|A|$ image is birational and no nonbirational frame-retaining projection of bounded codimension has been produced. Its normalization is then just $T$ itself: a finite birational map between normal models is an isomorphism. Replacing that image by its normalization therefore preserves the field, the Cartier polarization, and $g_P$; it is not a defect-reducing step.

The existence of a useful nonbirational projection, or another mechanism controlling the birational complete image, remains the substantive production question. The theorem bounds the sector where such an actual projection is present. It neither forces extra symmetry nor proves the unrestricted Hodge bound.
