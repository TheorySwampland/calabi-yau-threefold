# Expose a rank-two nef endpoint

Date: 2026-10-25. Status: new global face-production theorem, pending separate mathematical review. With one exceptional prime, a relatively nef negative divisor and a two-dimensional vertical curve space containing an internal zero-degree curve force an actual projective contraction of exactly that divisor after flops disjoint from it. No hypothesis on the local types of the outside fibres is needed. This supplies the joint target required for the degree-seven smooth-point attachment once its degree-six chain has reached the stated nef endpoint.

## Result

Let \(f:X\to Y\) be a projective crepant birational morphism from a smooth strict projective Calabi–Yau threefold, with fibres of dimension at most one. Suppose \(E\) is its only exceptional prime. Use the established finite relative chamber framework and assume [small-transition saturation](zero-label-small-transition-exhaustion.md): every primitive small contraction on every smooth projective flop model over \(Y\) is a single ordinary double point.

The stronger [weighted rank-two saturation](zero-label-rank-two-nodal-saturation.md) implies this hypothesis. In either convention, \(Y\) denotes the current carried full-ring target after the permitted transitions; the hypothesis concerns all smooth projective flop models over that same target.

Let \(F\) be a generic ruling class of \(E\), normalized so that \(EF<0\). Assume

$$
-E\text{ is nef over }Y,
\qquad
V_E:=\operatorname{span}_{\mathbf Q}
\{[\Gamma]:\Gamma\subset E,\ f(\Gamma)\text{ is a point}\}
=\langle F,[R]\rangle,
\tag{1}
$$

where \(R\subset E\) is an irreducible contracted curve with

$$
ER=0,\qquad \dim V_E=2.
\tag{2}
$$

Then a finite sequence of projective flops over \(Y\), all disjoint from \(E\), gives a model \(X'\) and an actual factor

$$
X'\xrightarrow{g}Z\longrightarrow Y
\tag{3}
$$

such that

$$
\boxed{
\operatorname{Exc}(g)=E,\qquad
N_1(X'/Z)_{\mathbf Q}=V_E,\qquad
\rho(X'/Z)=2.
}
\tag{4}
$$

The surface \(E\), its map to \(Y\), and every one of its curve classes remain unchanged. In particular, their local analytic geometry does not need to be recovered from a numerical root diagram.

The theorem is conditional on the nef endpoint (1). It does not assert that an arbitrary negative-divisor program preserves this surface category until reaching that endpoint.

## Outside curves are disjoint from the divisor

For every \(f\)-contracted integral curve \(\Gamma\not\subset E\), effectivity and relative nefness give

$$
E\Gamma\ge0,\qquad (-E)\Gamma\ge0.
\tag{5}
$$

Thus \(E\Gamma=0\). The defining section of \(E\), restricted to the normalization of \(\Gamma\), is a nonzero section of a degree-zero line bundle. It has no zero, so

$$
\Gamma\cap E=\varnothing.
\tag{6}
$$

This applies to every outside fibre component, not only to ordinary curves or isolated fibres.

## Choose the boundary class and run its program

The [one-prime movable-cone calculation](one-prime-movable-face-production.md#the-movable-cone-only-sees-generic-divisorial-fibres) gives

$$
\overline{\operatorname{Mov}}(X/Y)
=\{D:DF\ge0\}.
\tag{7}
$$

Choose a rational class \(D\in V_E^\perp\) avoiding the annihilator of every relative extremal-ray class on every smooth projective flop model, unless that class belongs to \(V_E\). There are finitely many rays to exclude. For a ray class outside \(V_E\), its annihilator is a proper hyperplane in \(V_E^\perp\), so this choice is possible. If \(V_E=N_1(X/Y)_{\mathbf Q}\), take \(D=0\); there is then nothing to exclude.

The class \(D\) lies on the boundary \(DF=0\) of (7). The finite relative chamber framework makes it nef on a smooth projective small modification. Equivalently, run its directed program over \(Y\). Every negative step is small: the only possible exceptional prime is \(E\), and \(D\) has degree zero on its generic contracted curve.

More precisely, every negative curve lies outside \(E\), since \(D\) vanishes on all of \(V_E\). By (6), the entire negative exceptional locus is disjoint from \(E\). Its flop is therefore an isomorphism on a neighbourhood of \(E\). All other outside curves remain disjoint from \(E\), and the divisor's vertical classes and degrees stay unchanged. Induction gives a finite \(D\)-directed program whose every step is disjoint from \(E\).

On its nef endpoint \(X'\), relative base point freeness gives (3). Every curve in \(E\) contracted by \(f\) is contracted by \(g\). The generic choice of \(D\) makes the class of every \(g\)-contracted extremal ray belong to \(V_E\). Hence

$$
V_E\subseteq N_1(X'/Z)_{\mathbf Q}\subseteq V_E,
\tag{8}
$$

which proves the numerical assertions in (4). This construction supplies a global projective face even though \(D\) is on the movable boundary.

## Saturation removes every unwanted zero curve

Suppose that \(g\) also contracts a curve \(\Gamma\not\subset E\). It is disjoint from \(E\), and (8) gives \([\Gamma]\in V_E\). Since \(EF<0\) and \(ER=0\),

$$
V_E\cap E^\perp=\mathbf Q[R].
\tag{9}
$$

Thus \([\Gamma]=a[R]\) for a nonzero rational number \(a\). Both curves are effective, so an ample divisor gives \(a>0\).

Their common annihilator meets the movable interior. Indeed \(F\) and \([R]\) are independent, so

$$
[R]^\perp\cap\{L:LF>0\}\ne\varnothing.
\tag{10}
$$

The curves \(R\) and \(\Gamma\) are distinct fibre components of \(f\) on \(X'\). Apply [movable multicurve exposure](movable-orthogonal-multicurve-wall.md) to their common numerical line and the open set (10). It produces a primitive projective small contraction on a further flop model over \(Y\) with at least two exceptional components. Its target cannot be a single ODP, contradicting saturation.

There is therefore no such \(\Gamma\). Since \(g\) contracts the covering ruling of \(E\), its exceptional locus is exactly \(E\), proving (4). The argument does not require that the outside fibres themselves be ordinary: only the saturated conclusion on primitive contractions is used.

## The degree-seven attachment corollary

Consider the model obtained by flopping an ordinary curve attached transversely at a smooth point of the reducible fibre of a primitive degree-seven divisor. Write its degree-six surface again as \(E\). Its special fibre is

$$
B\;--\;R\;--\;L,\qquad
B^2=L^2=-1,\quad R^2=-2,
\qquad
[B]=[R]+[L]=F/2,
\tag{11}
$$

with \(ER=0\) and \(EB=EL=-1\). Suppose this model satisfies \(-E\) nef over the carried target and \(E\) is its only exceptional prime. Then its vertical curve space is \(\langle F,R\rangle\), so (1)–(2) hold.

The theorem gives an actual contraction \(g\) with exceptional locus exactly this surface and relative rank two. Its relative cone is \(\operatorname{cone}(R,L)\), because \(B=R+L\). Flop the end curve \(L\). On the surface this blows down a \((-1)\)-curve and returns a smooth degree-seven conic divisor. The remaining line-pair components both have class \(F/2\); the new external ordinary curve meets one of them transversely at a smooth point. Thus the same \(Z\) now has precisely the actual joint presentation required by [the collided-target smoothing theorem](degree-seven-collided-target-smoothing.md).

Consequently this nef endpoint has an actual projective smoothing transition with

$$
\boxed{\Delta S\ge-1,\qquad e_T\le e_X-1.}
\tag{12}
$$

The carried Hilbert polynomial and actual minimum are preserved in the established nonfibred high-minimum scope. This is a global face-production and eligibility conclusion, not just a local compatibility statement.

If further outside curves still meet the degree-six surface, then \(-E\) is not yet nef. The theorem does not show that the remaining negative steps preserve (11). That is the precise remaining restriction on applying this corollary directly to every initial smooth-point attachment.

## Why an arbitrary boundary program needs more input

There is a genuine distinction between the preceding disjoint-flop argument and following local root hyperplanes through a general boundary program. [Wemyss, Theorem 5.12, Corollaries 5.13–5.14 and Lemma 5.22](https://eprints.gla.ac.uk/144613/7/144613.pdf), transports the entire semistable moduli scheme at the fixed marked parameter \(D\) through actual \(D\)-negative flops, including when \(D\) lies on other walls. It therefore preserves a completed local ring once the corresponding polystable point has been identified.

However, knowing that \(D\) vanishes on the three attachment components does not identify their collided contraction germ in that moduli scheme if other components of the same fibre have negative \(D\)-degree. The known local partial contraction uses a parameter zero on those three components and positive on retained components. Fixed-parameter mutation does not identify these two different wall quotients. The nef-endpoint argument avoids this additional identification: every preliminary flop misses the actual divisor neighbourhood.
