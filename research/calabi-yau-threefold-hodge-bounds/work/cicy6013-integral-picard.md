# Integral Picard basis of CICY 6013

Research date: 2026-10-14. This note resolves the integral saturation question left by the rational cohomology calculation in [schoen-three-block-flag-host.md](schoen-three-block-flag-host.md). The argument below is a new deduction, pending independent mathematical review. It uses the already established nodal bicubic contraction and exceptional-curve degrees without repeating their construction.

## Statement

Let $Y$ be a general smooth threefold in the flag-host family of that note, and retain its divisor notation $(H,V,\eta,U)$. Then

\[
\boxed{\operatorname{Pic}(Y)=H^2(Y,\mathbf Z)
=\mathbf ZH\oplus\mathbf ZV\oplus\mathbf Z\eta\oplus\mathbf ZU.}
\tag{1}
\]

The equality with cohomology means the first-Chern-class isomorphism. In particular, the displayed ambient lattice has index one and there is no torsion in $H^2(Y,\mathbf Z)$. Integral comparisons of its cubic and second-Chern pairing can therefore use this ordered basis and the full group $\mathrm{GL}_4(\mathbf Z)$.

## Integral surgery sequence

The established contraction is a projective small resolution

\[
q:Y\longrightarrow W\subset\mathbf P^2\times\mathbf P^2
\]

of a bicubic with 54 ordinary double points. Choose an embedded smoothing $X$ of $W$ to a smooth bicubic. Remove disjoint small neighborhoods of the nodes. Their complement identifies, up to diffeomorphism, with a common compact manifold with boundary $M$ in both $Y$ and $X$.

Write $R_i$ for the local small-resolution neighborhood and $F_i$ for the corresponding Milnor fiber. Their common boundary is $B_i\cong S^2\times S^3$. The local topological models are

\[
R_i\cong S^2\times D^4,\qquad F_i\cong D^3\times S^3.
\tag{2}
\]

These are the ordinary-double-point surgery models; see Rossi, *Geometric Transitions*, Proposition 2.10, together with Propositions 2.4–2.5, which describe the holomorphic small resolution and Milnor fiber. [Primary text](https://arxiv.org/html/math/0412514)

All cohomology in the following calculation has integral coefficients. In particular,

\[
H^1(B_i)=0,\qquad H^2(F_i)=0,\qquad
H^2(R_i)\xrightarrow{\sim}H^2(B_i)\cong\mathbf Z.
\tag{3}
\]

The last isomorphism identifies the integer with evaluation on the exceptional sphere $C_i\subset R_i$.

Mayer–Vietoris for $Y=M\cup\coprod_iR_i$ therefore identifies $H^2(Y,\mathbf Z)$ with $H^2(M,\mathbf Z)$: a class on $M$ uniquely determines its classes on the $R_i$ by restriction to $B_i$. Mayer–Vietoris for $X=M\cup\coprod_iF_i$ identifies $H^2(X,\mathbf Z)$ with the kernel of restriction from $H^2(M,\mathbf Z)$ to $\bigoplus_iH^2(B_i,\mathbf Z)$. Consequently there is an exact sequence

\[
0\longrightarrow H^2(X,\mathbf Z)
\xrightarrow{\iota}H^2(Y,\mathbf Z)
\xrightarrow{\delta}\mathbf Z^{54},
\qquad
\delta(D)=(D\cdot C_i)_{i=1}^{54}.
\tag{4}
\]

The map $\iota$ is defined using the chosen identification of the common complement $M$; no globally canonical comparison map is asserted. Equivalently, both groups are compared inside $H^2(M,\mathbf Z)$, where the smoothing group is the kernel of boundary restriction. There is no claim that the final arrow is surjective. The preceding argument proves exactness integrally, so it does not discard a possible finite index or torsion group.

The integral weak Lefschetz theorem for the smooth ample bicubic gives

\[
H^2(X,\mathbf Z)=\mathbf ZH\oplus\mathbf ZV.
\tag{5}
\]

One may equivalently use Grothendieck–Lefschetz for the Picard group, SGA 2, Exposé XII, Corollaire 3.6, followed by the exponential sequence; the required vanishing follows from Kodaira vanishing and $K_X=0$. [Primary edition, printed p. 121 / original p. 153](https://www.cmls.polytechnique.fr/perso/laszlo/sga2/sga2-smf.pdf)

The classes $H,V$ are restrictions of the same ambient line bundles throughout the embedded smoothing. Thus the map $\iota$ in (4) identifies the right side of (5) with the actual classes named $H,V$ on $Y$, rather than with an unspecified sublattice. In particular,

\[
\ker\delta=\mathbf ZH\oplus\mathbf ZV.
\tag{6}
\]

## Saturation from the exceptional degree

The established calculation gives $h^{1,1}(Y)=4$ and a rational basis $H,V,\eta,U$. The exceptional curves have three types, with degrees

\[
\begin{array}{c|rrrr|r}
&H&V&\eta&U&\text{count}\\
\text{first type}&0&0&0&1&15\\
\text{second type}&0&0&1&0&30\\
\text{third type}&0&0&1&1&9.
\end{array}
\tag{7}
\]

Take any integral class $D\in H^2(Y,\mathbf Z)$. Its rational image has an expression

\[
D_{\mathbf Q}=xH+yV+a\eta+bU,
\qquad x,y,a,b\in\mathbf Q.
\]

Evaluation on one second-type curve shows $a\in\mathbf Z$, and evaluation on one first-type curve shows $b\in\mathbf Z$. Formula (7) then shows that

\[
D-a\eta-bU\in\ker\delta.
\]

By (6), this is an integral combination of $H,V$. This proves integral generation by the four displayed classes. Their rational independence proves integral independence. The same argument includes any putative torsion class: it would lie in $\ker\delta$, which is the free group (6), and hence vanish.

Finally, the already established equalities $H^1(Y,\mathcal O_Y)=H^2(Y,\mathcal O_Y)=0$ make the exponential-sequence map $c_1:\operatorname{Pic}(Y)\to H^2(Y,\mathbf Z)$ an isomorphism. This proves (1).

## Consequence

The second-Chern coefficients

\[
(c_2\cdot H,c_2\cdot V,c_2\cdot\eta,c_2\cdot U)=(36,36,36,24)
\]

are coordinates on the full integral Picard group, so their gcd twelve is the actual second-Chern content. Likewise the cubic computed in this basis is the full integral cubic. No rescaling or lattice enlargement is required before comparing it with a Schoen-block lattice.

The proof establishes the integral lattice of this host. It does not decide whether its complete cubic and second-Chern data are isomorphic to those of another block partition.
