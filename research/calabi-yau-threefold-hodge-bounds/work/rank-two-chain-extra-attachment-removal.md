# Removal of an extra attachment to a rank-two chain

Date: 2026-10-25. Status: an application of the established connected-root exposure theorem, pending separate mathematical review. An additional attachment on the marked degree-six chain is an actual removal when its numerical class is independent of the chain's vertical span. Reaching a relative-nef endpoint or exposing the attaching curve separately is unnecessary.

## Setup

Let \(f:X\to Y\) be the carried semismall crepant morphism from a smooth strict projective Calabi–Yau threefold. Assume its only exceptional prime is a smooth rational divisor \(E\), equipped with its ruling over a smooth rational centre. Suppose one fibre is

$$
F=L_1+R+L_2,\qquad
L_1^2=L_2^2=-1,\quad R^2=-2,
\quad L_1R=RL_2=1,\quad L_1L_2=0,
\tag{1}
$$

and its ambient vertical curve span is

$$
V_E=\langle F,R\rangle,\qquad \dim V_E=2.
\tag{2}
$$

Adjunction gives

$$
ER=0,\qquad EL_1=EL_2=-1,\qquad EF=-2.
\tag{3}
$$

These are the marked degree-six chain models arising from the [degree-seven smooth-point attachment](degree-seven-smooth-point-attachment-chamber.md) and the [unequal dependent degree-eight repeated attachment](degree-eight-repeated-attachment-smoothing.md).

Let \(\Gamma\) be an actual smooth integral fibre curve outside \(E\), meeting the marked fibre (1), possibly at one of its two nodes. The centre is smooth and the scheme fibre (1) is reduced, so [reduced-fibre transversality](reduced-fibre-attachment-transversality.md#passage-to-the-divisor-intersection) gives a unique transverse intersection with \(E\) and \(E\Gamma=1\). No ordinary normal-bundle hypothesis on \(\Gamma\) is imposed. Assume

$$
[\Gamma]\notin V_E.
\tag{4}
$$

Then there is an actual projective small transition on a smooth flop model, with

$$
\boxed{
\Delta h^{1,1}=-2,\qquad
\Delta S\ge-1,\qquad
e_T\le e_X-1=0.
}
\tag{5}
$$

The usual carried Hilbert polynomial and actual minimum are preserved in their established scope. No hypothesis that \(\Gamma\) is globally extremal or already admits its own projective flop is needed.

## Choose the local roots

If \(\Gamma\) meets a smooth point of a component \(K\in\{L_1,R,L_2\}\) whose class is not proportional to \(F\), use the connected pair \(K,\Gamma\). Locally contract that pair while assigning positive degrees to every other fibre component. The generic ruling has a component outside the pair, so its degree is positive and this local factor is small. The restricted Dynkin path supplies the three roots

$$
[K],\qquad [\Gamma],\qquad [K]+[\Gamma].
\tag{6}
$$

In particular the choice always works when \(\Gamma\) meets \(R\), since (3) excludes \(R\) being proportional to \(F\).

At either chain node, contract just \(R\cup\Gamma\) locally and retain both end components. Complete-local independent degrees permit this factor; see [Wemyss, Section 2.1](https://eprints.gla.ac.uk/144613/7/144613.pdf). It is small because the generic ruling has positive degree on its retained ends. Its exceptional fibre is connected, and its general elephant has only \(R,\Gamma\) as retained exceptional vertices. The Dynkin path between them restricts to the three roots in (6), with \(K=R\); see [Nabijou–Wemyss, Section 2](https://arxiv.org/pdf/2109.13289). The original triple intersection is harmless: the end component through that point is a curve downstairs, not an exceptional vertex of this local factor.

There is only one remaining possibility: \(\Gamma\) meets a smooth point of an end component \(B\) whose class is proportional to \(F\). Equation (3) then forces \([B]=F/2\). The other end \(L\) satisfies

$$
[L]=F/2-[R].
\tag{7}
$$

Use the local small contraction of \(R\cup B\cup\Gamma\), retaining \(L\) and all other fibre components. It exists by independent local degrees on fibre components and relative base point freeness: a local class zero on the chosen chain and positive on \(L\) is positive on the generic ruling. This is a local factor only; global projectivity is supplied below.

The chain \(R-B-\Gamma\) supplies the restricted positive roots

$$
r=[R]+[B],\qquad
[\Gamma],\qquad
r+[\Gamma].
\tag{8}
$$

The class \(r\) is not proportional to \(F\), because \(F,R\) are independent. This root need not itself be represented by an irreducible curve on the starting model. The [connected-root exposure theorem](movable-connected-pair-removal.md) requires the three local hyperplanes, which (8) supplies.

Both end components cannot be proportional to \(F\): (3) would make each equal \(F/2\), and (1) would then give \([R]=0\), contrary to effectivity and ampleness.

## The global face and smoothing

In either case denote the selected first root by \(r\), and put

$$
U=\langle r,[\Gamma]\rangle.
\tag{9}
$$

The class \(r\) lies in \(V_E\) and is not proportional to \(F\), whereas (4) places \([\Gamma]\) outside \(V_E\). Therefore \(\dim U=2\) and \(F\notin U\).

Since \(E\) is the sole exceptional prime, the actual relative movable interior is \(\{D:DF>0\}\). A rational divisor annihilating \(U\) and positive on \(F\) consequently exists. The [movable connected-pair theorem](movable-connected-pair-removal.md) now constructs a globally projective rank-two small contraction after directed flops. Its transverse arrangement retains the three roots in (6) or (8), so it is noncommuting and has an actual projective smoothing.

Its curve space has a nonzero null-prime label: \(E\Gamma=1\). Thus the accepted rank-two Hodge bound and small-transition specialization give (5).

This argument uses an actual global divisor programme. The preliminary local contraction verifies the root configuration, rather than being treated as an automatically global face.

## Consequence for a negative-surface programme

After a degree-six rank-two chain first appears in a one-prime negative-surface programme, a further external fibre curve on the same marked fibre cannot be dismissed as merely preventing the endpoint argument. If its class lies outside \(V_E\), it immediately supplies the removal (5), including when it attaches at a chain node. No separate global contraction or flop of the attaching curve is required.

The remaining possibilities include a class lying in \(V_E\) and an attachment on another ruling fibre. Those are not settled by this note. With several exceptional primes, the same root argument applies if the relevant local factor is small and \(U^\perp\) meets the movable interior; the one-prime criterion \(F\notin U\) alone no longer guarantees these conditions.
