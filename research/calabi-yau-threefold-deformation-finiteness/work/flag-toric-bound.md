# Exclusion of the product-fan anticanonical construction

## Result

The [flag sphere](low-chern-flag.md) has a natural realization as the underlying simplicial complex of a smooth complete toric fourfold: start with the product of smooth complete toric surfaces whose fans have eight and twenty-three rays, and implement each edge subdivision by the corresponding blowup of a torus-invariant codimension-two stratum. No fourfold obtained this way has an integral anticanonical divisor. In particular, this construction cannot produce a smooth connected Calabi–Yau hypersurface.

This excludes one global toric realization. It does not exclude arbitrary projective smoothings of the Stanley–Reisner schemes, the local affine tube construction, or the compatible-pair problem in [flag-pair.md](flag-pair.md).

## Fixed component on the second surface

Let \(S_m\) be any smooth complete toric surface with \(m\) rays. It is rational, so \(\chi(\mathcal O_{S_m})=1\). Its torus-orbit decomposition gives
\[
e(S_m)=m:
\]
the positive-dimensional torus orbits have Euler characteristic zero, and there is one fixed point for each of the \(m\) maximal cones. Noether's formula therefore gives
\[
K_{S_m}^2=12-m.
\tag{1}
\]
The toric boundary \(D_1+\cdots+D_m\) represents \(-K_{S_m}\). This also follows directly by taking the divisor of a torus-invariant logarithmic volume form, which has a simple pole on each boundary component. These are the standard toric conventions of [Cox–Little–Schenck, Chapter 8](https://doi.org/10.1090/gsm/124).

For \(m=23\), equation (1) gives
\[
(-K_{S_{23}})^2=-11
=\sum_{i=1}^{23}(-K_{S_{23}})\cdot D_i.
\]
At least one invariant curve \(C=D_i\) thus satisfies
\[
(-K_{S_{23}})\cdot C<0.
\tag{2}
\]
Every effective divisor in \(|-K_{S_{23}}|\) contains \(C\): otherwise its intersection with the distinct irreducible curve \(C\) would be nonnegative. This proves a fixed component, rather than merely failure of nefness.

## The product has no integral anticanonical member

Put \(V_0=S_8\times S_{23}\), with projections \(p_1,p_2\), and let \(F=S_8\times C\). The anticanonical line bundle is
\[
\mathcal O_{V_0}(-K_{V_0})
=p_1^*\mathcal O_{S_8}(-K_{S_8})
\otimes p_2^*\mathcal O_{S_{23}}(-K_{S_{23}}).
\]
Künneth identifies its space of sections with the tensor product of the two anticanonical section spaces. Since every section of the second factor vanishes on \(C\), every anticanonical divisor \(G\) on \(V_0\) contains \(F\).

There is also a nonzero residual divisor. Choose a general point \(y\in S_{23}\setminus C\) such that the restriction of the section defining \(G\) to \(S_8\times\{y\}\) is nonzero. Such \(y\) exists because the original section is nonzero. This restriction is a section of \(-K_{S_8}\), a nontrivial line bundle because its square is \(12-8=4\). Its zero divisor is therefore nonempty. As the slice misses \(F\), these zeros belong to \(G-F\). In particular \(G\) cannot equal a multiple of \(F\).

Thus every member of \(|-K_{V_0}|\) has at least two distinct prime components. The anticanonical system is nonempty, since it contains the toric boundary.

## Persistence under the subdivision blowup

Let \(\pi:V\to V_0\) be any finite composition of the indicated smooth toric blowups. Every center has codimension two. At a single step \(f:\widetilde V\to V'\), with exceptional divisor \(E\),
\[
K_{\widetilde V}=f^*K_{V'}+E.
\tag{3}
\]
Consequently an effective anticanonical divisor upstairs pushes forward to an effective anticanonical divisor downstairs. Equivalently,
\[
H^0(\widetilde V,-K_{\widetilde V})
\cong H^0(V',\mathcal O_{V'}(-K_{V'})\otimes I_{\text{center}})
\subset H^0(V',-K_{V'}).
\]
Iterating gives an anticanonical pushforward on \(V_0\).

Now suppose \(G\in|-K_V|\) were integral. If it were exceptional for \(\pi\), its pushforward would vanish, contradicting the nonzero divisor class \(-K_{V_0}\). Otherwise its pushforward is a prime divisor, since \(\pi\) is birational and an isomorphism at the generic point of every nonexceptional divisor. This contradicts the preceding result that every anticanonical divisor on \(V_0\) has two distinct components.

One can also see persistence directly: both the fixed product component and a residual component of the pushforward have nonempty strict transforms. A blowup in codimension two cannot eliminate the generic point of either divisor. Thus the argument does not presume that the chosen centers miss the fixed component.

## Scope

The proof works for any choices of the two smooth complete surface fans, and for every length of the specified subdivision sequence. More generally, the same product argument applies whenever the second surface has more than twelve rays and the first has nontrivial anticanonical bundle.

This is a statement about anticanonical hypersurfaces in these product-fan blowups. It supplies no theorem that a smoothing of the flag Stanley–Reisner threefold must arise in such an ambient space. No computation or check of previously established face data was needed.
