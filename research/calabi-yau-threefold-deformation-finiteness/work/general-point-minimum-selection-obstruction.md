# A model with no regular minimizing presentation

Date: 2026-10-25. Status: a new stability construction isolating point sheaves as the unique absolute mass minima, and an actual smooth-projective example with no regular minimizing presentation on the original model. The deductions await independent review and retain the external 2026 stability inputs. This disproves the proposed universal regular-minimizer selection step, not deformation finiteness.

The [preceding flop obstruction](general-optimized-mass-regularity-obstruction.md) allowed the possibility that another minimizing equivalence from the same original model might have a regular classifying map. The construction below removes that possibility for an explicit nonisomorphic projective flop pair.

Continuation: [whole-family mass](general-whole-family-mass-bound.md) replaces one-point minimization by the largest mass in an entire Fourier–Mukai point family. Under its stated numerical stability inputs, the resulting model height is finite and attained, with finitely many actual isomorphism classes in each sublevel, without stability of the point images, a regular stable-object moduli map, or a Picard-rank assumption. The remaining premise is a uniform upper bound for the whole point family after choosing one equivalence for each partner; a bound at one or a generic point is insufficient.

## Point recognition at the absolute minimum

**Theorem.** For every smooth connected projective complex threefold \(X\) with \(\omega_X\simeq\mathcal O_X\), the external stability construction supplies a numerical stability condition \(\tau\), with mass–Hom and full numerical support, and a number \(\eta>0\) such that

\[
m_\tau(E)=1
\quad\Longleftrightarrow\quad
E\simeq\mathcal O_x[j]
\quad\text{for some }x\in X,\ j\in\mathbf Z,
\tag{1}
\]

and every other nonzero object satisfies

\[
m_\tau(E)\ge1+\eta.
\tag{2}
\]

All point sheaves are \(\tau\)-stable of phase one. The classification in (1) concerns all nonzero objects, with no prescribed numerical class or cohomological amplitude.

## Starting condition and exact input

Choose a very ample \(H\) and the geometric Gaussian-charge stability condition from the preceding note, with its parameter \(a\) large enough to satisfy both Theorem 6.2 and its strict inequality (6.3) for \(m=1\). Stretch the imaginary axis by a further factor two. The resulting condition \(\sigma_0=(Z_0,\mathcal P_0)\) satisfies

\[
Z_0(K_{\mathrm{num}}(X))\subset\mathbf Z+2i\mathbf Z,
\qquad
Z_0(p)=-1,
\qquad p=[\mathcal O_x].
\tag{3}
\]

It retains the strict Bayer property

\[
\mathcal P_0\prec
\mathcal P_0\otimes\mathcal O_X(-H)[1].
\tag{4}
\]

The positive real-linear action preserves this inequality because its phase reparametrization is increasing and commutes with integral shifts.

The exact recognition input is [Li–Liu–Liu–Macrì–Perry–Stellari–Zhao, Proposition 11.4](https://arxiv.org/pdf/2607.28411v1#page=64). Its hypotheses are: \(X\) smooth and connected; \(\mathcal O_X(H)\) very ample; (4); and preservation of the numerical lattice by tensoring with \(\mathcal O_X(H)\). The final requirement holds for \(K_{\mathrm{num}}(X)\). Consequently every \(\sigma_0\)-stable object of class \(\pm p\) is a shifted point sheaf. The existence, mass–Hom and full-support inputs remain those explicitly stated in the preceding note; none of the unit's accepted paper hypotheses is changed.

The lattice in (3) has no nonzero vector of norm strictly between one and two. Therefore every nonzero object has

\[
m_0(E)=1\quad\text{or}\quad m_0(E)\ge2,
\tag{5}
\]

where \(m_0=m_{\sigma_0}\). As before, an object of mass one is stable: two HN factors or two stable Jordan–Hölder constituents would already contribute mass at least two. Such an object has \(Z_0(E)=\pm1\).

## A finite-class perturbation

Let \(\Lambda=K_{\mathrm{num}}(X)\) be the finite-rank numerical lattice, and choose a norm on \(\Lambda_{\mathbf R}\). The full support property supplies \(c>0\) such that

\[
|Z_0(v)|\ge c\|v\|
\quad\text{for every nonzero semistable class }v.
\tag{6}
\]

Thus the set \(S\) of numerical classes of mass-one objects is contained in the finite lattice ball

\[
S\subset\{v\in\Lambda:\|v\|\le1/c\}.
\tag{7}
\]

Choose a real linear functional \(\ell\) such that

\[
\ell(p)=0,
\qquad
\ell(v)\ne0\quad\text{for every }v\in S\setminus\mathbf Rp.
\tag{8}
\]

This is possible: in the vector space of functionals annihilating \(p\), each excluded condition is one proper hyperplane, and there are only finitely many of them. A class \(v\in S\cap\mathbf Rp\) is necessarily \(p\) or \(-p\), because \(Z_0(v)=\pm1\).

For a sufficiently small nonzero real \(t\), deform the central charge to

\[
Z_t=Z_0+it\ell.
\tag{9}
\]

The support estimate gives \(|t\ell(v)|\le |t|\|\ell\|\,|Z_0(v)|/c\) on semistable classes. Hence [Bridgeland's deformation theorem, Theorem 7.1](https://arxiv.org/pdf/math/0212237#page=20), applies. By the compatible mass metric in Proposition 8.1, choose the deformation \(\sigma_t\) with

\[
d(\sigma_t,\sigma_0)<\epsilon
<\min\{\log2,1/4\}.
\tag{10}
\]

In particular, for every nonzero object,

\[
e^{-\epsilon}m_0(E)
\le m_t(E)
\le e^{\epsilon}m_0(E).
\tag{11}
\]

If \(m_0(E)\ge2\), this gives \(m_t(E)\ge2e^{-\epsilon}>1\). If \(m_0(E)=1\) and \([E]\notin\mathbf Rp\), then

\[
m_t(E)\ge |Z_t(E)|
=\sqrt{1+t^2\ell([E])^2}>1.
\tag{12}
\]

The remaining old mass-one objects have class \(\pm p\), so the recognition input makes them point shifts. Their new charge still has modulus one, and hence their new mass is at least one. These three cases establish \(m_t(F)\ge1\) for every nonzero \(F\), before making any assertion about preservation of point stability.

For a point shift, (11) gives new mass less than two. A nontrivial new HN or Jordan–Hölder filtration would have at least two nonzero factors, each of new mass at least one. This is impossible. Point shifts therefore remain stable, with new mass exactly one. The phase-distance bound and their fixed charge make the unshifted point phase equal to one.

Taking \(\tau=\sigma_t\) proves (1). If \(S\setminus\mathbf Rp\ne\varnothing\), one may take

\[
\eta=
\min\left\{
2e^{-\epsilon}-1,
\min_{v\in S\setminus\mathbf Rp}
\left(\sqrt{1+t^2\ell(v)^2}-1\right)
\right\}>0.
\tag{13}
\]

If that set is empty, the first entry alone suffices and the deformation may be omitted. This proves (2).

The mass–Hom bound persists: \(\dim\operatorname{Hom}(G,E)\le C_Gm_0(E)\le C_Ge^\epsilon m_t(E)\). The full support property can again be supplied by [Cheng, Theorem 2.1](https://arxiv.org/html/2608.14540v1). The new condition need not retain (4); recognition was used only for the old mass-one objects.

## Height on the fixed original model

For a smooth projective Fourier–Mukai partner \(Y\) of \(X\), define

\[
h_\tau(Y)=
\inf_{\Phi,\,y\in Y}
m_\tau\bigl(\Phi(\mathcal O_y)\bigr),
\qquad
\Phi:D^b(Y)\xrightarrow{\sim}D^b(X).
\tag{14}
\]

The model \(Y\) is fixed in this infimum. There is no replacement of \(Y\) by a flop or a blowup in its definition.

**Corollary.** For smooth projective Calabi–Yau threefold partners,

\[
h_\tau(Y)=1
\quad\Longleftrightarrow\quad
Y\text{ is birational to }X.
\tag{15}
\]

If the varieties are birational, a composition of flop equivalences sends points on their common open set to point sheaves, giving height one. Conversely, if the infimum is one, (2) gives a pair \((\Phi,y)\) with mass one: choose any value below \(1+\eta\). Equation (1) makes its image a point shift. The [one-point recognition lemma](general-geometric-partner-selection.md#recognition-of-a-point-object) then makes \(Y\) birational to \(X\). In particular every nonbirational partner has height at least \(1+\eta\).

More is true about every minimizing presentation when \(Y\) is birational to \(X\). For any \(\Phi\) attaining (14), some point maps to \(\mathcal O_x[j]\). Shift the whole equivalence by \(-j\). Openness of the flat length-one sheaf locus gives a nonempty, hence dense, open subset of the connected \(Y\) on which all images are ordinary point sheaves. Full faithfulness makes their classifying map injective with isomorphic Kodaira–Spencer map, so it gives a birational map

\[
Y\dashrightarrow X.
\tag{16}
\]

This also explains the constant shift and phase: they are fixed on this dense open subset, rather than chosen independently at different parameters.

Every \(\tau\)-semistable object of class \(p\) and phase one has mass one, so by (1) it is a point sheaf. Its semistable good-moduli space is therefore exactly \(X\). If the classifying map (16) extended on the original \(Y\), it would give a projective birational morphism \(f:Y\to X\).

Such a morphism between smooth connected projective varieties with trivial canonical bundle must be an isomorphism. Pulling back a volume form from \(X\) gives a nonzero global section of \(\omega_Y\), hence a nowhere zero section. Its Jacobian is everywhere nonzero, so \(f\) is étale. A proper birational étale morphism is an isomorphism.

Consequently, among the smooth projective models birational to \(X\),

\[
\boxed{
\text{a regular minimizing presentation on }Y\text{ exists}
\quad\Longleftrightarrow\quad Y\simeq X.
}
\tag{17}
\]

This quantifies over every equivalence and every witnessing point on the fixed original model.

## An explicit nonisomorphic pair

Let

\[
X=(1,1)\cap(1,4)\subset\mathbf P^1\times\mathbf P^4
\tag{18}
\]

be a general smooth complete intersection, and let \(A,B\) denote the two ambient hyperplane classes. Adjunction gives \(K_X=0\), and Lefschetz gives \(\operatorname{Pic}(X)=\mathbf ZA\oplus\mathbf ZB\) and \(H^1(X,\mathcal O_X)=H^2(X,\mathcal O_X)=0\).

Write its equations as \(s\ell_0+t\ell_1=sq_0+tq_1=0\), with \(\ell_i\) linear and \(q_i\) quartic on \(\mathbf P^4\). Projection is a small resolution of the quintic \(\ell_0q_1-\ell_1q_0=0\), containing the plane \(\ell_0=\ell_1=0\). Its sixteen nodes occur where all four coefficients vanish. Each exceptional curve \(C_i\) is an ordinary \((-1,-1)\)-curve with \(A C_i=1\), \(B C_i=0\). This is the projective plane-quintic construction also described in [Banagl–Maxim, Example 7.2](https://www.mathi.uni-heidelberg.de/~banagl/pdfdocs/BanaglMaxim.pdf#page=32).

Flop the contracted ray to obtain a smooth projective strict Calabi–Yau threefold \(Y\). The intersection numbers on \(X\) are \(A^2B=A^3=0\), \(AB^2=4\), \(B^3=5\). Hence

\[
F_X(x,y)=(xA+yB)^3=12xy^2+5y^3.
\tag{19}
\]

For one ordinary flop, if \(d=D C_i\), the common blowup has \(q^*D'=p^*D+dE\), with \((p^*D)^2E=0\), \(p^*D E^2=-d\), and \(E^3=2\). Expanding gives \((D')^3=D^3-d^3\). Summing over the sixteen disjoint curves therefore gives, under the codimension-one identification,

\[
F_Y(x,y)=-16x^3+12xy^2+5y^3.
\tag{20}
\]

The binary cubic \(F_X\) has a repeated factor, so its discriminant is zero; that of \(F_Y\) is \(-62208\). Vanishing of the discriminant is invariant under an invertible linear change of variables. An isomorphism of varieties would identify these cubic forms on their Picard lattices, so \(X\not\simeq Y\).

The flop supplies the Fourier–Mukai equivalence by [Bridgeland's flop theorem](https://arxiv.org/pdf/math/0009053). With \(\tau\) constructed on this \(X\), the fixed original model \(Y\) has height one but has no regular minimizing presentation by (17).

## Consequence for the research strategy

The obstruction now concerns existence of any regular minimizer, rather than a poor choice among minimizers. Thus the regularity hypothesis in the semistable coverage theorem cannot be supplied universally by choosing a different equivalence while preserving the minimum point mass.

The construction remains at the stable minimum: no nonzero generic HN tail can occur at mass one, since every nonzero factor has mass at least one. It leaves open mechanisms for proper HN heads at higher optimized mass, and it does not exclude a regular presentation of \(Y\) with larger mass.

No infinite family of models or deformation classes has been produced. A proof through regular stable-object moduli would now need to allow a controlled increase in mass, or use a different model-sensitive quantity. Ordinary model finiteness and a uniform upper bound for such a revised selection remain unresolved.
