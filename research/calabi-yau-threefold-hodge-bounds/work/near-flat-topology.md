# Near-flat topology under a diameter bound

Date: 2026-10-12.

Status: derived theorem, pending independent review. The local filling input is proved in [quotient-cap.md](quotient-cap.md). This closes the previously missing homology bound for caps arising in a noncollapsed sequence whose total curvature energy tends to zero. It does not supply a diameter bound for arbitrary Calabi–Yau threefolds.

Explicit limitations are now recorded in [abelian-diameter-escape.md](abelian-diameter-escape.md), [rank-one-diameter.md](rank-one-diameter.md), and [integral-collapse-example.md](integral-collapse-example.md). Normalized diameter can diverge at fixed Chern degree on a fixed simply connected threefold, or in a rank-one family with fixed primitive very ample degree. Integral polarization alone also gives no positive local energy cost for second homology in a collapsed ball. These examples violate the diameter or noncollapse hypotheses below and have fixed Hodge numbers. They leave open the possibility of selecting a uniformly controlled representative within each deformation class.

## Statement

Let $(X_i,g_i)$ be connected compact Ricci-flat Kähler threefolds with $K_{X_i}\simeq\mathcal O_{X_i}$. Suppose

$$
\operatorname{Vol}(X_i,g_i)=1,\qquad
\operatorname{diam}(X_i,g_i)\leq D,\qquad
E_i:=\int_{X_i}|\operatorname{Rm}_{g_i}|^2\,dV_{g_i}\longrightarrow0.
$$

**Theorem.** The second and third Betti numbers of the sequence are bounded. Equivalently, for every $D$ there are constants $\epsilon(D)>0$ and $B_0(D)<\infty$ such that

$$
\boxed{E_2(g)<\epsilon(D),\quad\operatorname{Vol}(g)=1,
\quad\operatorname{diam}(g)\leq D
\quad\Longrightarrow\quad b_2(X)+b_3(X)\leq B_0(D).}
$$

The canonical-bundle assumption concerns the complex manifold, not merely its numerical first Chern class. No integral Kähler-class assumption or initial Betti-number bound is needed.

## Compact limit and tangent cone

Bishop–Gromov gives a uniform noncollapse constant $\kappa(D)>0$. Passing to a subsequence gives a compact noncollapsed Gromov–Hausdorff limit $Z$. Noncollapsed Einstein regularity gives a smooth Ricci-flat regular part $Z_{\mathrm{reg}}$, with smooth convergence on compact subsets. Since $E_i\to0$, its metric is flat.

The metric inputs used here are the cone and regularity results in [Chen–Donaldson, *Volume estimates for Kähler–Einstein metrics: the three-dimensional case*, §2.1, Propositions 2–5](https://archive.ymsc.tsinghua.edu.cn/pacm_download/21/958-JDG-93-2-a1-che.pdf), together with noncollapsed volume convergence. For the latter, see [Cheeger–Colding, *On the structure of spaces with Ricci curvature bounded below. I*, Theorem 5.9](https://doi.org/10.4310/jdg/1214459974). Einstein regularity is also discussed in [Anderson, *Convergence and rigidity of manifolds under Ricci curvature bounds*](https://doi.org/10.1007/BF01233434).

Fix $p\in Z$ and any tangent cone obtained along scales $r_j\downarrow0$. For each $j$, choose $i(j)$ sufficiently far along the original convergent sequence so that the rescaled manifolds converge to this tangent cone and

$$
r_j^{-2}E_{i(j)}\longrightarrow0.
$$

The power $r_j^{-2}$ is the curvature-energy scaling in real dimension six. The diagonal choice is possible because the scale $r_j$ is fixed before choosing the corresponding original-sequence index. It does not assert monotonicity of normalized energy on an individual manifold.

Chen–Donaldson's cone argument applies to this noncollapsed diagonal sequence. A codimension-four quotient component has a definite positive energy cost and is excluded. The tangent cone is therefore

$$
C_p=\mathbb C^3/\Gamma_p,
$$

where $\Gamma_p\subset U(3)$ acts freely on $S^5$. Smooth convergence holds on its compact annuli. If $p$ is singular, $\Gamma_p$ is nontrivial: an Euclidean tangent cone makes the point regular by Einstein regularity.

Consequently the volume density at every singular point obeys

$$
\Theta(p)=\lim_{r\downarrow0}
\frac{\mathcal H^6(B_Z(p,r))}{v_6r^6}
=\frac1{|\Gamma_p|}\leq\frac12.
\tag{1}
$$

The density determines the group order even if a tangent cone was chosen without a uniqueness assertion. Noncollapse bounds these orders above by $v_6/\kappa(D)$.

## Finiteness of the singular set

The density gap in (1), combined with the punctured smoothness of every tangent cone, rules out accumulation of singular points. Here is the argument, since finiteness cannot be replaced by an unproved assumption about the limit.

Suppose distinct singular points $q_j$ converge to $p$. The regular set is open, so $p$ is singular. Put $s_j=d_Z(p,q_j)>0$ and pass to a subsequence for which $(Z,s_j^{-2}g,p)$ converges to a tangent cone $C_p$. The marked points $q_j$ converge to a point $q_\infty$ at distance one from its vertex. This point is regular because $\Gamma_p$ acts freely off the origin.

Bishop–Gromov on the limit says that the volume ratio at a singular center is at most its infinitesimal density. Thus for every $t>0$,

$$
\frac{\mathcal H^6(B_Z(q_j,t))}{v_6t^6}\leq\frac12.
\tag{2}
$$

Choose a sufficiently small fixed radius $a>0$ so that the ball $B_{C_p}(q_\infty,a)$ is an ordinary Euclidean ball. Apply noncollapsed volume convergence to the rescaled spaces at the moving centers $q_j$, taking $t=as_j$ in (2). The left side tends to one, a contradiction.

Therefore the singular set is discrete and closed. Compactness of $Z$ makes it finite; write it as $\{p_1,\ldots,p_N\}$. The proof below needs finiteness for this subsequential limit, not an a priori numerical bound on $N$.

## Exterior and cap

At each $p_a$, choose a sufficiently small fixed scale along a tangent-cone sequence. Choose the scales so that the corresponding neighborhoods are disjoint and buffered annuli in $Z_{\mathrm{reg}}$ are as close as required to flat annuli in $\mathbb C^3/\Gamma_a$. These choices are made after fixing the limit and before taking the original index $i$ large.

The parallel complex structures converge smoothly after taking a further subsequence. [Chen–Donaldson, *Volume estimates for Kähler–Einstein metrics and rigidity of complex structures*, Theorem 3](https://archive.ymsc.tsinghua.edu.cn/pacm_download/21/959-JDG-93-2-a2-chen.pdf) straightens each sufficiently small deformation of the quotient-annulus complex structure on a smaller annulus. This is a local complex-rigidity statement; the positive Einstein constant and integral polarization in that paper's different global theorem are not being assumed here.

Remove the interiors bounded by these annuli from $Z$ and denote the resulting compact smooth exterior by $K$. Smooth convergence transfers $K$, with its buffered boundary collars, to $X_i$ for all sufficiently large $i$. The complementary pieces are compact caps $W_{a,i}$, each with one boundary

$$
\partial W_{a,i}\simeq S^5/\Gamma_a.
$$

For completeness, the exhaustion assertion here uses smooth convergence on the whole compact exterior: all points of $X_i$ outside the chosen disjoint singular neighborhoods lie in this transferred exterior once $i$ is large. Hence distinct caps cannot be connected through an omitted region outside those neighborhoods. A collar has one connected link, so its inner complementary component has that one boundary. A further closed complementary component would contradict connectedness of $X_i$.

Each cap inherits a Kähler neighborhood and trivial canonical bundle from $X_i$, and its collar is exactly holomorphic to a standard quotient collar. The theorem in [quotient-cap.md](quotient-cap.md) now applies. It completes the cap to an ALE Kähler manifold by gluing an exact flat exterior, identifies the completion as a crepant resolution of the isolated quotient, and computes its rational cohomology. In particular,

$$
b_3(W_{a,i})=0,\qquad
b_2(W_{a,i})=
\#\{\text{age-one conjugacy classes in }\Gamma_a\}
\leq\frac{|\Gamma_a|-1}{2}.
\tag{3}
$$

The group lies in $SU(3)$ because the cap has a nowhere-vanishing holomorphic three-form. The Hartogs argument establishing this is included in the local theorem. No assertion that the cap was already a crepant resolution is an input.

## Cohomology

Every link $S^5/\Gamma_a$ is a rational homology five-sphere. Mayer–Vietoris therefore gives

$$
\begin{aligned}
H^2(X_i,\mathbb Q)
&\simeq H^2(K,\mathbb Q)\oplus
\bigoplus_{a=1}^N H^2(W_{a,i},\mathbb Q),\\
H^3(X_i,\mathbb Q)
&\simeq H^3(K,\mathbb Q).
\end{aligned}
$$

Thus along this subsequence,

$$
b_2(X_i)\leq b_2(K)+\frac12\sum_{a=1}^N(|\Gamma_a|-1),
\qquad b_3(X_i)=b_3(K).
$$

The right sides are finite and independent of $i$. If the original sequence had unbounded $b_2+b_3$, first take a subsequence on which this sum tends to infinity and repeat the argument; the resulting bound is a contradiction. This proves the sequential theorem.

If there were no constants $\epsilon(D),B_0(D)$ in the stated quantitative formulation, one could choose $E_2(g_i)<1/i$ and $b_2(X_i)+b_3(X_i)>i$, contradicting the sequential version. This proves the equivalent formulation. The argument is not effective in these constants.

## Fixed Chern pairing

Let $X$ now be a strict smooth projective Calabi–Yau threefold and $H$ a very ample integral divisor. Use its Ricci-flat Kähler metric in the volume-one class

$$
[\omega_H]=(6/H^3)^{1/3}H.
$$

**Corollary.** For every $C,D<\infty$, the Hodge pairs of such polarized threefolds satisfying

$$
c_2(X)\cdot H\leq C,
\qquad\operatorname{diam}(X,\omega_H)\leq D
$$

form a finite set.

Indeed, suppose their Hodge sums were unbounded and write $d_i=H_i^3$, $c_i=c_2(X_i)H_i$. If the degrees have a bounded subsequence, then the positive integers $d_i$ and nonnegative integers $c_i$ range over finite sets. Riemann–Roch gives

$$
\chi(X_i,mH_i)=\frac{d_i}{6}m^3+\frac{c_i}{12}m,
$$

so there are only finitely many Hilbert polynomials. Very ampleness and Kodaira vanishing put the embeddings in finitely many fixed projective spaces and Hilbert schemes. Their smooth loci have finitely many connected components, hence finitely many Hodge pairs.

Otherwise take a subsequence with $d_i\to\infty$. Chern–Weil gives, for a universal normalization constant $A>0$,

$$
E_2(g_i)=A c_i(6/d_i)^{1/3}\longrightarrow0.
$$

The theorem bounds $b_2+b_3$, again contradicting unbounded Hodge sums. For strict Calabi–Yau threefolds, $b_2=h^{1,1}$ and $b_3=2h^{2,1}+2$.

The same statement extends to ample integral $H$ by applying the very ample case to $8H$: the normalized metric is unchanged and the Chern pairing is multiplied by eight. The uniform very-ampleness input is [Gallego–Purnaprajna, *Very ampleness and higher syzygies for Calabi–Yau threefolds*, Part 2, Corollary 1.10](https://arxiv.org/pdf/alg-geom/9703036).

Consequently, an unbounded-Hodge sequence with a uniformly bounded positive Chern pairing must have normalized Ricci-flat diameters tending to infinity along any subsequence on which its Hodge sum tends to infinity. This statement allows fixed-topology bounded-diameter degenerations such as the Beauville and Heisenberg examples: their curvature energy can tend to zero while their Betti numbers remain fixed.

The original universal Hodge-bound problem is still open here. Neither a universal Chern-pairing bound nor a suitable diameter bound has been obtained. The theorem isolates a necessary geometric escape for the fixed-pairing route without claiming either missing bound.
