# Connected pencil residual lifting

Date: 2026-10-25. Status: new residual-section lifting theorem and minimum-specific consequence, pending separate mathematical review. An ambient lift of a connected effective surface class need not have its own sections, but its canonical residual lifts completely under a stated positivity condition. The statement requires an actual line bundle on the actual Du Val section; Noether–Lefschetz class generation on a resolution does not automatically supply that hypothesis.

## Result

Let $X$ be the smooth strict Calabi–Yau threefold of the actual nonfibred minimum-selector setup. Write $H$ for the integral nef-big selector, and put

\[
V=H^3,\qquad c=c_2(X)H,\qquad
r=h^0(X,H)=\frac{2V+c}{12}.
\tag{1}
\]

The accepted full-ring contraction has fibres of dimension at most one. Let $S\in|H|$ be an actual normal Du Val section, with

\[
P=K_S=H|_S,\qquad P^2=V,\qquad
h^1(S,\mathcal O_S)=0,\qquad\chi(\mathcal O_S)=r.
\tag{2}
\]

Take an actual line bundle $B$ on $X$ and set $L=B|_S$. Assume that $L$ is effective, $e=PL>0$, and $P+L$ is nef and big. This positivity holds, in particular, when $L$ is nef. For an effective Cartier member $C\in|L|$, define

\[
\delta=h^0(C,\mathcal O_C)-1.
\tag{3}
\]

The definition retains possible nilpotent sections of a nonreduced $C$. Then

\[
\boxed{
h^1(X,-B)=h^2(X,B)\le\delta,\qquad
\dim\operatorname{coker}\bigl(H^0(X,H-B)\to H^0(S,P-L)\bigr)\le\delta.
}
\tag{4}
\]

In particular, if $C$ is connected and reduced, then $\delta=0$ and

\[
\boxed{H^0(X,H-B)\simeq H^0(S,P-L).}
\tag{5}
\]

No nefness of $P-L$ or $H-B$ is required. The line bundle $B$ itself need not have a global section. A single actual section $S$ suffices; persistence over all general sections is unnecessary.

## The cohomological bridge

Apply the [canonical-section cohomology bridge](canonical-section-riemann-roch-competitor.md) to $B+H$. Its restriction is $L+P$, which is nef and big by hypothesis, so that theorem gives

\[
H^2(X,B+H)=0,
\qquad H^1(X,-B-H)=0
\tag{6}
\]

by Calabi–Yau Serre duality. This is the only ambient vanishing input. The bridge uses surface Kawamata–Viehweg vanishing and the eventual degree-two vanishing supplied by the contraction with fibres of dimension at most one.

Since $PL=e>0$ and $P$ is nef, $H^0(S,-L)=0$. The divisor sequence

\[
0\longrightarrow\mathcal O_S(-L)\longrightarrow\mathcal O_S
\longrightarrow\mathcal O_C\longrightarrow0
\tag{7}
\]

and $H^1(S,\mathcal O_S)=0$ give the exact equality

\[
h^1(S,-L)=h^0(C,\mathcal O_C)-1=\delta.
\tag{8}
\]

The restriction sequence for $-B$, together with (6), injects $H^1(X,-B)$ into $H^1(S,-L)$. This proves the first part of (4), including its dual formulation.

Also $H^0(X,-B)=0$, since $H^2B=e>0$ and $H$ is nef. Consequently

\[
0\longrightarrow\mathcal O_X(-B)\longrightarrow\mathcal O_X(H-B)
\longrightarrow\mathcal O_S(P-L)\longrightarrow0
\tag{9}
\]

makes restriction on global sections injective and embeds its cokernel in $H^1(X,-B)$. This proves (4) and (5).

The obstruction in (9) is $H^1(X,-B)$. This is different from the kernel of multiplication on $H^1(X,B-H)$ that obstructs lifting the sections of $L$ itself. Passing to the residual uses a cohomology group controlled by the connected member $C$.

## An actual competing series

Assume now $0<e<V$. The minimum-selector mixed-intersection theorem says that every nonzero integral movable class $M$ has $H^2M\ge V$. Therefore

\[
h^0(X,H-B)\le1.
\tag{10}
\]

Indeed, two sections would give a nonzero movable part $M$ with

\[
H^2M\le H^2(H-B)=V-e<V,
\]

contradicting that theorem. This constructs the competing class from actual ambient sections; it does not apply the minimum to the surface class alone.

Du Val Riemann–Roch and Serre duality give

\[
h^0(S,P-L)
=r+\frac{L^2-e}{2}-h^0(S,L)+h^1(S,L).
\tag{11}
\]

Combining (4), (10) and (11) yields

\[
\boxed{
e-L^2\ge
2r-2h^0(S,L)-2\delta-2+2h^1(S,L).
}
\tag{12}
\]

For a connected reduced member, the $\delta$ term disappears. In particular a complete pencil with such a member satisfies

\[
\boxed{PL-L^2\ge2r-6+2h^1(S,L).}
\tag{13}
\]

This includes a nef pencil with isolated base points and $L^2>0$, provided the line bundle and the connected member exist on the actual $S$.

## A fibre and its multiple

Suppose $f:S\to\mathbf P^1$ has connected fibres and $F=f^*\mathcal O_{\mathbf P^1}(1)$. Let $B|_S=mF$ for an integer $m\ge1$, and put $a=PF$, so $e=ma$ and $L^2=0$. A general member of $|mF|$ is a disjoint union of $m$ reduced connected fibres. Thus

\[
h^0(S,mF)=m+1,\qquad \delta=m-1.
\tag{14}
\]

For $ma<V$, formula (12) becomes

\[
\boxed{ma\ge2r-4m-2+2h^1(S,mF).}
\tag{15}
\]

For $m=1$ the residual restriction is an isomorphism, and

\[
\boxed{a\ge2r-6+2h^1(S,F)\ge\frac{2V+c}{6}-6.}
\tag{16}
\]

Consequently, an actual ambient lift of a connected fibre with $a<V/2$ forces $c<V+36$. This is conditional on that lift and on the exact free fibre class on $S$; it is not an unconditional new Chern bound.

## Remaining source issue

The accepted moving Noether–Lefschetz theorem generates divisor classes on a resolution using ambient classes and exceptional contributions. It does not ensure that the chosen surface pencil equals $B|_S$ as an invertible sheaf on the actual Du Val section, or that a corrected restriction satisfies the positivity and connectedness hypotheses above. Those are the remaining geometric inputs for applying (12) to a pencil produced on a resolution.

Once they hold, effectivity of $B$ and vanishing of the original pencil-section obstruction are unnecessary: the canonical residual supplies the ambient competing series directly.
