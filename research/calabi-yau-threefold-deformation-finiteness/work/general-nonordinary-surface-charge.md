# Surface charge for a pagoda flop and its pullback correction

Date: 2026-10-27. Status: normalized-discriminant compensation for every reflexive sheaf across the explicit width-\(n\) pagoda flop, with an exact local charge and a lower bound multiplied by \(n\). A separate formula identifies the torsion correction for a general singular surface slice. Its sign is now proved by the subsequent [general reflexive theorem](general-reflexive-flop-compensation.md). The deductions await independent mathematical review; unrestricted deformation finiteness remains unresolved.

## Result

Consider the two smooth small resolutions of

\[
Y_n=\{xy=z(z+t^n)\}\subset\mathbf A^4,
\qquad n\ge1.
\tag{NS1}
\]

Their birational transformation is the width-\(n\) pagoda flop. The case \(n=1\) is ordinary; for \(n\ge2\), the exceptional curve has normal bundle \(\mathcal O\oplus\mathcal O(-2)\). The surrounding pagoda geometry is standard; see [Bondal–Orlov, *Semiorthogonal decompositions for algebraic varieties*, §3](https://homepage.mi-ras.ru/~orlov/papers/pq1.pdf). The surface and sheaf calculations below are given explicitly.

Let \(\mathcal F\) and \(\mathcal F^+\) be corresponding rank-\(r\) reflexive sheaves, identified off the two exceptional curves. Write

\[
\mathfrak d_r(\mathcal F)
=c_2(\mathcal F)-\frac{r-1}{2r}c_1(\mathcal F)^2
=\frac{c_1(\mathcal F)^2}{2r}-\operatorname{ch}_2(\mathcal F),
\qquad k=c_1(\mathcal F)C.
\tag{NS2}
\]

Use a generic smooth target surface \(S^+\) transverse to \(C^+\) at one point, and let \(S\) be its reduced strict transform. Its local degree is \(SC=-1\). Define the relative local cost by

\[
\mathcal K_n(\mathcal F)
=\mathfrak d_r(\mathcal F)S-
\mathfrak d_r(\mathcal F^+)S^+.
\tag{NS3}
\]

All differences are taken using the common identification off the exceptional set, so they are supported on proper exceptional curves. Then there are nonnegative integers \(w,h\), specified below, such that

\[
\boxed{
\mathcal K_n(\mathcal F)
=w+h+n\frac{d(r-d)}{2r}\ge0,
\qquad 0\le d<r,\qquad d\equiv-k\pmod r.
}
\tag{NS4}
\]

For the logarithmic reflexive sheaf

\[
\mathcal F_E=
\left(\Omega_X^1+\mathcal O_X\frac{df}{f}\right)^{**},
\qquad
\mathfrak d_3(\mathcal F_E)
=\Theta_E=c_2(X)+\frac23E^2-Z_E,
\tag{NS5}
\]

one obtains compensation for every reduced divisor across this nonordinary class, with no restriction on its residue contact or its normal cone. In particular,

\[
\boxed{\mathcal K_n(\mathcal F_E)\ge\frac n3
\quad\text{if }3\nmid EC.}
\tag{NS6}
\]

For a corresponding divisor class \(P\) with \(PC=-\delta<0\), locality and relative numerical rank one give

\[
\Theta_EP-\Theta_{E^+}P^+
=\delta\,\mathcal K_n(\mathcal F_E)\ge0.
\tag{NS7}
\]

The assertion concerns any flop analytically isomorphic near its exceptional curve to (NS1). A classification of all nonordinary flops by this model is not being assumed.

## The old slice is singular

On one old small-resolution chart use coordinates \((x,s,t)\), with

\[
z=sx,\qquad y=s(sx+t^n).
\tag{NS8}
\]

On its other chart use \((y,s',t)\), with

\[
z=s'y-t^n,\qquad x=s'(s'y-t^n),\qquad s'=s^{-1}.
\tag{NS9}
\]

Both charts are smooth. Along their exceptional curve \(x=t=0\), the normal transition is \(y=s^2x+st^n\). For \(n\ge2\), its linear part gives \(\mathcal O(-2)\oplus\mathcal O\).

The opposite resolution has a chart \((x,\sigma,t)\), where

\[
z=\sigma x-t^n,\qquad
y=\sigma(\sigma x-t^n).
\tag{NS10}
\]

The smooth surface \(S^+_\lambda=(\sigma=\lambda)\) is transverse to the new curve, with coordinates \((x,t)\). Its old strict transform has equation

\[
(s-\lambda)x+t^n=0.
\tag{NS11}
\]

The other chart completes this surface to

\[
S_\lambda\simeq
\operatorname{Bl}_{(x,t^n)}\mathbf A^2_{x,t}.
\tag{NS12}
\]

For example, at \(\lambda=0\), the two blow-up charts are \(sx+t^n=0\) and \(x=-s't^n\), exactly (NS8)–(NS9) restricted to the surface. Shifting \(s\) gives the same description for every finite \(\lambda\).

For \(n\ge2\), the surface has precisely one \(A_{n-1}\) singular point, at \((s,x,t)=(\lambda,0,0)\). The point moves with \(\lambda\) along the old exceptional curve. Thus the old slice is not smooth; its singularity cannot be omitted from the argument. What matters is that its location can be chosen away from any prescribed finite set.

Let

\[
\rho:T\longrightarrow S_\lambda,
\qquad
\pi:T\longrightarrow S^+_\lambda
\tag{NS13}
\]

be the minimal resolution and the composite map. The latter is a sequence of \(n\) point blow-ups. Indeed, after the first blow-up of \((x,t)\), the nonprincipal transform of \((x,t^n)\) has the form \((x_1,t^{n-1})\); repeating principalizes the ideal after exactly \(n\) blow-ups. The exceptional chain on \(T\) is

\[
E_1^2=\cdots=E_{n-1}^2=-2,\qquad
E_n^2=-1,
\tag{NS14}
\]

with consecutive intersections one and all other intersections zero. The map \(\rho\) contracts \(E_1,\ldots,E_{n-1}\), while \(E_n\) maps isomorphically to \(C\).

Put \(K=K_{T/S^+_\lambda}\). The usual canonical formula for each point blow-up gives

\[
K=\sum_{i=1}^n iE_i,
\qquad K^2=-n,
\qquad KE_i=0\ (i<n),
\qquad KE_n=-1.
\tag{NS15}
\]

One can also obtain \(K^2=-n\) from the orthogonal total-transform basis: the relative canonical class is the sum of the \(n\) basis elements, each of square \(-1\).

The resolution is crepant over the \(A_{n-1}\) point. On the singular surface,

\[
K_{S_\lambda/S^+_\lambda}=nC,
\qquad C^2_{S_\lambda}=-\frac1n,
\qquad K_{S_\lambda}C=-1.
\tag{NS16}
\]

Here \(C\) is a Weil divisor and its square is the rational intersection number computed by numerical pullback. Adjunction in the smooth Calabi–Yau threefold gives \(\mathcal O_{S_\lambda}(S_\lambda)=\omega_{S_\lambda}\), hence \(S_\lambda C=-1\). In particular, substituting the smooth-surface value \(C^2=-1\) before resolving would lose the factor \(n\).

## Pullback retains the old sheaf contribution

A reflexive sheaf on a smooth threefold has only isolated nonfree points. Choose \(\lambda\) so that

* the target point \(S^+_\lambda\cap C^+\) avoids the nonfree locus of \(\mathcal F^+\);
* the singular point of \(S_\lambda\) avoids the nonfree locus of \(\mathcal F\).

The two excluded sets of parameters are finite. After shrinking the neighborhoods, put

\[
B=\mathcal F|_{S_\lambda},\qquad
\widehat B=\rho^*B,\qquad
V=\mathcal F^+|_{S^+_\lambda}.
\tag{NS17}
\]

Then \(V\) is a vector bundle. The sheaf \(B\) is torsion-free: away from finitely many points it is locally free, and restriction across a Cartier equation lowers the depth of \(\mathcal F\) by one, leaving depth at least one at those points. Thus no finite-length torsion occurs. The same nonzerodivisor argument gives \(\operatorname{Tor}_1^{\mathcal O_X}(\mathcal F,\mathcal O_{S_\lambda})=0\).

At the singular point of \(S_\lambda\), \(B\) is locally free by choice of \(\lambda\). Elsewhere \(\rho\) is an isomorphism. It follows that \(\widehat B\) is torsion-free and that ordinary pullback agrees with derived pullback. Operational Chern-class projection therefore gives

\[
\mathfrak d_r(\widehat B)
=\mathfrak d_r(\mathcal F)S_\lambda
\tag{NS18}
\]

as a relative Chern number. The isolated nonfree points of \(\mathcal F\) elsewhere on \(C\) are still present as possible finite singularities of the torsion-free sheaf \(\widehat B\); they have not been removed by taking its double dual.

This justifies the singular-surface passage directly. No singular-surface Euler characteristic or unproved cancellation of its correction term is used.

## The determinant lies on the canonical ray

The sheaves \(\widehat B\) and \(\pi^*V\) are identified off the exceptional chain. Hence their determinant difference is an exceptional integral divisor

\[
A=c_1(\widehat B)-\pi^*c_1(V).
\tag{NS19}
\]

Since \(\widehat B\) is pulled back from a sheaf locally free at the singular point of \(S_\lambda\), one has \(AE_i=0\) for \(i<n\). On \(E_n\), the degree is \(AE_n=k\). The chain intersection matrix is negative definite, so these degrees determine \(A\) uniquely. Comparing with (NS15) gives

\[
\boxed{A=-kK.}
\tag{NS20}
\]

Choose an integer \(q\) such that \(d=-k+rq\) lies in \(\{0,\ldots,r-1\}\), and set

\[
\widehat B_q=\widehat B\otimes\mathcal O_T(qK).
\tag{NS21}
\]

Its determinant difference is \(dK\). Tensoring by a line bundle preserves the normalized discriminant, and \(\mathcal O_T(qK)\) is trivial off the exceptional set. Therefore \((\pi_*\widehat B_q)^{**}=V\). Define

\[
w=\ell\bigl(V/\pi_*\widehat B_q\bigr),
\qquad
h=\ell\bigl(R^1\pi_*\widehat B_q\bigr).
\tag{NS22}
\]

Both are finite nonnegative lengths at the origin of \(S^+_\lambda\). The first inclusion uses torsion-freeness of the pushforward; the higher direct image is supported at the origin because \(\pi\) is an isomorphism elsewhere.

## Relative Riemann–Roch

The relative class \([\widehat B_q]-[\pi^*V]\) is supported on the exceptional chain. Its derived pushforward has Euler length \(-w-h\). Surface Riemann–Roch for a supported rank-zero class gives

\[
-w-h
=\operatorname{ch}_2(\widehat B_q)-\operatorname{ch}_2(\pi^*V)
-\frac12(dK)K_T.
\tag{NS23}
\]

Since \(K\) is exceptional, it has zero intersection with pullbacks from the target. Thus \((dK)K_T=-nd\), and

\[
\operatorname{ch}_2(\widehat B_q)-\operatorname{ch}_2(\pi^*V)
=-w-h-\frac{nd}{2}.
\tag{NS24}
\]

Similarly the relative first-Chern square is \(-nd^2\). Substituting both values into (NS2), and then using (NS18), proves

\[
\mathcal K_n(\mathcal F)
=w+h+\frac{nd}{2}-\frac{nd^2}{2r},
\]

which is (NS4). The Riemann–Roch calculation is local: one may represent the framed relative class by differences of coherent sheaves supported on the proper exceptional chain, as in [the ordinary surface-charge proof](general-reflexive-flop-discriminant.md#the-surface-discriminant-lemma). No subtraction of infinite Euler characteristics is involved.

The factor \(n\) is thus the negative square of the relative canonical class of the resolved slice. It is not obtained by assuming that the threefold sheaf deforms to sheaves on \(n\) ordinary flops.

## Equality

Equation (NS4) shows that zero cost requires \(r\mid k\), \(d=0\) and \(w=h=0\). In that case adjunction gives

\[
\pi^*V\longrightarrow\widehat B_q.
\]

It is an isomorphism off the exceptional chain and has zero determinant divisor. Composing with the inclusion into the locally free double dual makes its determinant a unit, hence gives an isomorphism onto that double dual. Its image already lies in \(\widehat B_q\), so

\[
\widehat B_q=\pi^*V.
\tag{NS25}
\]

The line bundle \(\mathcal O_T(K)\) descends to the Gorenstein surface \(S_\lambda\), by (NS16). Since \(B\) is locally free where \(\rho\) is exceptional and \(\rho\) is an isomorphism elsewhere, pushing (NS25) down gives a locally free normalized restriction on all of \(S_\lambda\). Lifting a basis across its Cartier equation and using the absence of \(\operatorname{Tor}_1\) shows that \(\mathcal F\) itself is locally free along \(C\).

Finally \(KE_n=-1\) and \(q=k/r\). Restriction of (NS25) therefore yields

\[
\boxed{
\mathcal K_n(\mathcal F)=0
\ \Longrightarrow\
\mathcal F\text{ is locally free along }C,
\qquad
\mathcal F|_C\simeq\mathcal O_C(k/r)^{\oplus r}.
}
\tag{NS26}
\]

The reverse pagoda has the same width. Applying the same argument in reverse gives the corresponding local freeness and splitting \(\mathcal O_{C^+}(-k/r)^{\oplus r}\) on the other side. These are necessary equality conditions; no assertion that the splitting on the reduced curve alone suffices is made.

## The exact correction for a general singular slice

The [general locally free theorem](general-locally-free-flop-compensation.md) handles arbitrary smooth-threefold flops when the old sheaf is locally free along the exceptional locus. A singular or nonnormal old slice is allowed there: operational Chern projection, rather than singular-surface Riemann–Roch, is the relevant comparison.

For an arbitrary reflexive sheaf, the remaining correction can be isolated as follows. Choose a reduced integral target transverse surface whose restriction of \(\mathcal F^+\) is locally free. Let \(S\) be its old strict transform, and let a smooth graph resolution give

\[
\gamma:T\longrightarrow S\subset X,
\qquad \pi:T\longrightarrow S^+.
\tag{NS27}
\]

Here \(\pi\) is a proper birational morphism between smooth surfaces and hence factors into point blow-ups. Put

\[
G=\gamma^*\mathcal F,\qquad
\mathcal T=\operatorname{tors}(G),\qquad
B=G/\mathcal T,
\qquad t=c_1(\mathcal T).
\tag{NS28}
\]

There is no hidden derived term in (NS28). Locally, a reflexive sheaf on a smooth threefold has a locally free resolution of length at most one. Pulling its first map to the integral surface \(T\) leaves it generically injective, because the generic point maps to the locally free locus of \(\mathcal F\). A generically injective map from a vector bundle on an integral scheme is injective. Consequently \(L\gamma^*\mathcal F=G\), and \(G\) has projective dimension at most one on \(T\).

The torsion \(\mathcal T\) is supported over the isolated nonfree points of \(\mathcal F\). It has no zero-dimensional subsheaf: the projective-dimension bound gives depth at least one at every closed point of the smooth surface. Hence its nonzero support consists of curves contracted by \(\gamma\) to those points. In particular,

\[
c_1(G)t=0.
\tag{NS29}
\]

Additivity of the Chern character in \(0\to\mathcal T\to G\to B\to0\), together with \(c_1(B)=c_1(G)-t\), gives the exact identity

\[
\begin{aligned}
\mathfrak d_r(G)-\mathfrak d_r(B)
&=\frac{c_1(B)t}{r}+\frac{t^2}{2r}
-\operatorname{ch}_2(\mathcal T)\\
&=\boxed{-\frac{t^2}{2r}-\operatorname{ch}_2(\mathcal T)}
=:\varepsilon(\mathcal F,\gamma).
\end{aligned}
\tag{NS30}
\]

These are compactly supported numerical terms. Operational projection and the [surface-chain charge theorem](general-reflexive-flop-discriminant.md#a-chain-of-surface-blow-ups) now give

\[
\boxed{
\mathfrak d_r(\mathcal F)S-
\mathfrak d_r(\mathcal F^+)S^+
=\underbrace{\bigl(\mathfrak d_r(B)-\mathfrak d_r(V)\bigr)}_{\ge0}
\; +\;\varepsilon(\mathcal F,\gamma).
}
\tag{NS31}
\]

No sign for \(\varepsilon\) follows merely from the effectivity of \(t\). The term \(-t^2/(2r)\) is nonnegative by the negative definite exceptional intersection form, but \(\operatorname{ch}_2(\mathcal T)\) also depends on the sheaf on those curves. Any extension to all reflexive sheaves must retain this term or prove a bound for it.

There is, however, a useful sufficient geometric condition:

\[
\boxed{
\gamma\text{ has finite fibers over }
\operatorname{Sing}(\mathcal F)\cap S
\quad\Longrightarrow\quad
\mathcal T=0,\quad\varepsilon=0.
}
\tag{NS32}
\]

Indeed, in that situation the support of possible torsion is finite, and the depth argument excludes it. Thus a nonnormal slice is not by itself an obstruction: its normalization can be finite over the sheaf's nonfree points and already smooth there. The relevant question is whether resolving the normalized slice introduces curves over those particular points. In the pagoda proof the only such curve fiber lies over the moving \(A_{n-1}\) point, which was chosen away from them.

For higher-length flops, the [Laufer slice calculation](general-locally-free-flop-compensation.md#a-nonnormal-slice-in-length-two) shows that a general old slice can be singular along the entire old exceptional curve. It rules out a blanket isolated-singularity argument, but does not itself determine the sign in (NS30) or rule out (NS32) after normalization.

The subsequent [general reflexive theorem](general-reflexive-flop-compensation.md#the-torsion-correction) proves that the correction in (NS30) is always nonnegative in this flop construction. For each old nonfree point, the kernel of a free presentation onto the torsion-free surface quotient is a framed vector bundle. Its surface discriminant controls the torsion's second Chern character; the remaining term is a positive multiple of the negative exceptional square. This closes the arbitrary-reflexive local extension. The pagoda formula (NS4) retains its stronger explicit width factor and congruence bound.
