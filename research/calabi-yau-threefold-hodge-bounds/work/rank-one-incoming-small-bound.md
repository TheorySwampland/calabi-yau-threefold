# Incoming small-transition bound at rank one

Research date: 2026-10-16. Status: new scoped theorem, pending independent mathematical review. This concerns predecessors of fixed rank-one smoothing classes. The direction is different from the existing bound on successors of bounded source families. It controls an actual last transition, including isolated nonnodal cDV singularities, but does not yet bound an arbitrary chain of predecessors.

## Result

Fix finitely many smooth projective deformation classes of strict Calabi–Yau threefolds $Z$ with $\rho(Z)=1$. Let $H$ be a line bundle whose class generates the positive ray of $\operatorname{Pic}(Z)/\operatorname{torsion}$, and put

\[
d=H^3,\qquad c=c_2(Z)\cdot H,\qquad
P(n)=\frac d6n^3+\frac c{12}n.
\tag{1}
\]

Consider every actual projective small transition

\[
X\longrightarrow Y\rightsquigarrow Z,
\tag{2}
\]

where $X$ is a smooth projective strict Calabi–Yau threefold, $Y$ is normal with isolated Gorenstein terminal cDV singularities, and the smoothing belongs to one of the fixed classes. The contraction may have arbitrary relative Picard rank. No common polarization or bounded family of the initial sources $X$ is assumed.

There is a constant $B$ depending only on the finite set of pairs $(d,c)$ such that every (2) satisfies

\[
\boxed{
\sum_{p\in\operatorname{Sing}Y}\mu_p\le B,
\qquad
\sum_p n_p^2\le B,
\qquad
\rho(X)-1\le\sum_p n_p\le B.
}
\tag{3}
\]

Here $\mu_p$ is the Milnor number and $n_p$ is the number of irreducible exceptional curves over $p$. In particular, the number of nodes and their span in $H_2(X,\mathbf Q)$ are bounded. The possible Hodge pairs of all these immediate predecessors are finite.

More precisely, the central varieties $Y$ themselves form an algebraically bounded collection. Each has an ample Cartier divisor $L$ with primitive specialization to the smoothing and Hilbert polynomial (1), and

\[
\boxed{6144L\text{ is very ample}.}
\tag{4}
\]

The theorem also applies when the terminal smooth threefold varies through all rank-one classes with $(d,c)$ in a specified finite set. It does not require identifying classes merely from their Hodge pairs.

## Integral specialization

Choose disjoint Milnor neighborhoods of the isolated singularities and identify the complements in $Y$ and a nearby smooth fiber $Z_t$ by the topological trivialization away from the singular points. Denote the common complement by $U$, the links by $K_p$, and the Milnor fibers by $F_p$. The central pieces are cones on $K_p$.

An isolated hypersurface singularity of complex dimension three has a Milnor fiber homotopy equivalent to a finite bouquet of three-spheres; in particular

\[
H^1(F_p,\mathbf Z)=H^2(F_p,\mathbf Z)=0.
\tag{5}
\]

The link is simply connected. These local facts, including their integral form, are the input summarized in [Rossi, Theorem 2.5](https://arxiv.org/pdf/1001.0457#page=9). They apply to arbitrary isolated cDV hypersurfaces, not just nodes.

The two Mayer–Vietoris sequences identify $H^2(Y,\mathbf Z)$ and $H^2(Z_t,\mathbf Z)$ with the same kernel of

\[
H^2(U,\mathbf Z)\longrightarrow\bigoplus_p H^2(K_p,\mathbf Z).
\]

Consequently specialization gives an integral isomorphism

\[
\boxed{H^2(Y,\mathbf Z)\simeq H^2(Z_t,\mathbf Z).}
\tag{6}
\]

One may realize it by a collapse map $Z_t\to Y$ which is the identity on $U$. The map has degree one, so it also preserves triple products of degree-two classes. This rules out a hidden index in the primitive polarization. A merely rational cohomology identification would not suffice here.

The singularities of $Y$ are rational. For the resolution $X\to Y$, one has $R^if_*\mathcal O_X=0$ for $i>0$, and therefore

\[
H^1(Y,\mathcal O_Y)=H^2(Y,\mathcal O_Y)=0.
\tag{7}
\]

The exponential sequence and GAGA identify $\operatorname{Pic}(Y)$ with $H^2(Y,\mathbf Z)$, including torsion. The same identification holds on the smooth fiber. Thus the integral class corresponding to the primitive positive generator on $Z_t$ is represented by a genuine Cartier line bundle $L$ on $Y$.

## Ampleness and deformation of the root

Take a relatively ample line bundle $\mathcal A$ for the projective smoothing. Its restriction to $Z_t$ has class $mH$ modulo torsion, for some positive integer $m$. By (6), $\mathcal A|_Y\otimes L^{-m}$ has torsion first Chern class. Equation (7) makes it a torsion line bundle. Hence $mL$ is numerically equivalent to the ample $\mathcal A|_Y$, and $L$ is ample. This proves ampleness without assuming that a chosen primitive polarization was originally part of the degeneration data.

The line bundle $L$ extends over the smoothing after passing to a complete local base. Indeed, the obstruction to extending it across each successive infinitesimal thickening lies in $H^2(Y,\mathcal O_Y)$, which vanishes. This follows directly from the unit sequence for a square-zero thickening. The compatible formal line bundles algebraize by the projective Grothendieck existence theorem. Equivalently, one can use the relative Picard functor locally near the central point. No divisibility assertion for a non-Cartier Weil divisor is being used.

The extension restricts to a primitive line bundle on the nearby fiber, possibly with a torsion twist. Its cube is $d$ by (6). Torsion does not change the Hilbert polynomial. Flatness and smooth Calabi–Yau Riemann–Roch consequently give

\[
\chi(Y,L^n)=\chi(Z_t,H^n)=P(n)
\quad\text{for every }n\in\mathbf Z.
\tag{8}
\]

The projectivity hypothesis in this argument is substantive: it supplies a relatively ample class whose specialization detects the positive primitive ray. The proof does not replace an arbitrary nonprojective smoothing by a projective one.

## A uniform embedding

Small crepancy and $K_X\simeq\mathcal O_X$ give $K_Y\simeq\mathcal O_Y$. The pair $(Y,0)$ is klt, hence log canonical. Apply [Fujino, *Effective base point free theorem for log canonical pairs*, Theorem 1.1 and Remark 1.2](https://arxiv.org/pdf/0709.0332) with dimension three, $a=1$, and the ample Cartier divisor $L$. Its stated constant is

\[
m_0=2^{3+1}(3+1)!(1+3)=1536,
\]

so $m_0L$ is base-point-free.

Now use [Fujino, *Effective basepoint-free theorem for semi-log canonical surfaces*, Lemma 7.1](https://www.math.kyoto-u.ac.jp/~fujino/Fujita-type3.pdf#page=19). The lemma is dimension-independent despite the paper's title: for an ample base-point-free Cartier divisor $D$ with $D-K_Y$ nef and log big, it gives $(\dim Y+1)D$ very ample. With $D=1536L$, all its hypotheses hold, proving (4). This use of the later lemma also avoids the very-ampleness issue in the older argument noted immediately before that lemma.

Put $M=6144$. Kawamata–Viehweg vanishing gives

\[
h^0(Y,ML)=\chi(Y,ML)=P(M).
\]

Thus every central fiber embeds into the fixed projective space $\mathbf P^{P(M)-1}$ with the fixed Hilbert polynomial

\[
Q(k)=P(Mk).
\tag{9}
\]

The same holds for every smooth fiber $Z_t$. For each pair $(d,c)$, both types therefore occur in the universal family over one projective Hilbert scheme of finite type. This proves algebraic boundedness of the central targets.

## Milnor and node budget

A projective family of finite type has finitely many topological Euler characteristics among its complex fibers. One way to see this is to regard its algebraic maps as semialgebraic maps on finitely many charts and apply finite semialgebraic trivialization; the primary statement is [Hardt, *Semi-algebraic local-triviality in semi-algebraic mappings*](https://doi.org/10.2307/2374240). Apply this to the universal family for (9), and let $\mathscr E_Q$ be its finite set of fiber Euler characteristics.

Replacing each singular cone by its Milnor fiber changes the Euler characteristic by $-\mu_p$ in complex dimension three. Consequently

\[
\sum_p\mu_p=e(Y)-e(Z_t)
\le\max\mathscr E_Q-\min\mathscr E_Q.
\tag{10}
\]

This gives a constant depending only on $(d,c)$; take the maximum over the finite list to obtain $B$. Its existence is proved, but this argument does not provide a useful numerical evaluation of that large Hilbert-scheme bound.

The accepted local inequality in [cdv-root-milnor-bound.md](cdv-root-milnor-bound.md) gives $n_p^2\le\mu_p$. Since $n_p\ge1$, this implies both remaining inequalities of (3), using

\[
\rho(X)-\rho(Z_t)\le\sum_p n_p.
\tag{11}
\]

For the nodes, $n_p=\mu_p=1$, so their number and their exceptional span are bounded by the same $B$. The actual-transition homology formula also gives $h^{2,1}(X)\le h^{2,1}(Z_t)$; see [cdv-small-transition-loss.md](cdv-small-transition-loss.md). The smooth fibers in the fixed finite-type Hilbert family have bounded Betti numbers. Hence (3) proves finiteness of the predecessor Hodge pairs. No bounded polarization on their smooth small resolutions is asserted.

## Consequence for a longer chain

Suppose a forward chain, with arbitrary intervening smooth projective deformations and Calabi–Yau flops, terminates in one of the specified rank-one classes. Then the final small target has bounded total Milnor number, exceptional component number, and nodal span by this theorem. Thus a hypothetical unbounded cumulative nodal span cannot be concentrated in the final transition.

This combines with [cdv-terminal-nonnodal-budget.md](cdv-terminal-nonnodal-budget.md): the terminal deformation dimension bounds the number of transitions and all nonnodal contributions. Any remaining unbounded initial rank must therefore occur through an earlier transition with growing nodal span, before the now-bounded final predecessor.

The proof does not automatically iterate. At Picard rank greater than one, an arbitrary relatively ample specialization need not be a multiple of one distinguished bounded-volume primitive class. A fixed smooth deformation class, or a finite list of reached forward classes, does not itself supply a uniformly bounded ample class compatible with every singular degeneration. Controlling that choice is the precise additional input needed for this bounded-polarization argument at an earlier stage.

In particular, this theorem proves a uniform incoming bound for each finite rank-one endpoint catalogue. It does not infer a uniform bound over all rank-one Calabi–Yau threefolds from their Hodge numbers: their primitive values $(d,c)$ are the separate unresolved input. Nor does it identify rank-one classes with the same Hodge pair; for example, the ordinary quintic and the reached double-$V_5$ class with pair $(1,101)$ have different primitive cubes and enter different polynomials (1).
