# Normalized positivity and the metric Hodge-bound gap

Date: 2026-10-28. Starting state: `7e68658`. Status: the normalized local positivity does not imply uniform diameter or noncollapse of the associated Ricci-flat metric. A degeneration-family obstruction and a precise conditional metric-to-Hodge bridge are given below. New deductions await separate mathematical review. The inherited selector inequalities and the supplied existence theorems are used without an independent audit.

## Normalization

Let $X$ be a smooth strict projective Calabi–Yau threefold, and let $H$ be an actual nef-big minimum positive integral movable-volume selector outside the fibred smooth flop class. Write

$$
V=H^3,\qquad c=c_2(X)H,\qquad \alpha=V^{-1/3}c_1(H).
$$

The inherited [minimum-selector positivity theorem](selector-volume-deficit.md#the-minimum-selector-one-point-positivity-bound) gives, in its stated range,

$$
\alpha^3=1,\qquad \epsilon(\alpha;x)\ge\frac13
\quad\text{at very general }x.
\tag{1}
$$

First suppose $H$ is ample. Let $\omega$ be the Ricci-flat Kähler form in $\alpha$, with Riemannian metric $g$. With the convention $d\mathrm{vol}_g=\omega^3/3!$, its volume is $1/6$. This fixed factorial is irrelevant to all volume-ratio arguments below.

If $H$ is only nef and big, there need not be a smooth Ricci-flat metric in $\alpha$. One must instead use the normalized Kähler classes

$$
\alpha_\delta=\frac{c_1(H)+\delta c_1(A)}{((H+\delta A)^3)^{1/3}},\qquad \delta>0,
\tag{2}
$$

for an ample $A$, or work on a possibly singular contraction. The one-point lower bound tends to that in (1) as $\delta\to0$. Any use of smooth metric compactness would require estimates uniform in this approximation; the selector theorem does not assert them.

## What the packing statement supplies

The Kähler-packing interpretation of Seshadri constants allows the Kähler representative to vary within the fixed cohomology class; see [Fleming, *Kähler packings of projective complex manifolds*, Theorem 1.4 in the published version](https://link.springer.com/article/10.1007/s40879-021-00491-8). Thus (1) supplies a symplectic ball of every capacity $a<1/3$ in $(X,\omega)$. Its volume fraction is $a^3$, approaching $1/27$.

This assertion follows by constructing the Kähler packing for a representative $\omega'$ and then applying Moser's theorem along the path between $\omega'$ and $\omega$. The resulting symplectomorphism has no supplied Lipschitz bound with respect to the Ricci-flat metric. A holomorphic and symplectic Euclidean ball for a fixed Kähler metric would make that metric flat on the image; the packing theorem does not assert this for the Ricci-flat representative.

The inherited multipoint estimate is stronger as a volume-packing statement. For $N$ very general points, after normalization it gives capacities arbitrarily close to

$$
a_N=\min\left\{\frac13,\frac{(N-1)^{2/3}}N\right\}.
$$

For $N\ge27$, the corresponding $N$ disjoint balls occupy a fraction arbitrarily close to

$$
Na_N^3=\left(1-\frac1N\right)^2.
\tag{3}
$$

This controls symplectic volume. The disjoint ball images are not a cover by contractible metric balls with controlled intersections, and no bound for the topology of their complement follows from its small volume.

## A precise missing metric bridge

**Lemma.** Let $(M^n,g)$ be closed and connected with $\operatorname{Ric}(g)\ge0$. If, for some $p\in M$, $r>0$, and $\eta>0$,

$$
\operatorname{Vol}_g(B_r(p))\ge\eta\operatorname{Vol}_g(M),
$$

then

$$
\boxed{\operatorname{diam}_g(M)\le\frac{4nr}{\eta}.}
\tag{4}
$$

**Proof.** Put $R=\max_q d_g(p,q)$, so $\operatorname{diam}(M)\le2R$. If $R\le r$, the claim follows. Otherwise choose $q$ with $d_g(p,q)=R$. The ball $B_r(p)$ lies in the annulus $B_{R+r}(q)\setminus B_{R-r}(q)$, up to its measure-zero boundary. Bishop–Gromov comparison gives

$$
\begin{aligned}
\operatorname{Vol}(B_r(p))
&\le\left[1-\left(\frac{R-r}{R+r}\right)^n\right]\operatorname{Vol}(B_{R+r}(q))\\
&\le\frac{2nr}{R+r}\operatorname{Vol}(M).
\end{aligned}
$$

Hence $R+r\le2nr/\eta$, which implies (4). $\square$

For the Ricci-flat threefold, $n=6$, so one geodesic ball with radius at most $r_0$ carrying a volume fraction at least $\eta_0$ would give diameter at most $24r_0/\eta_0$. Conversely, a diameter bound and fixed total volume give the usual uniform lower bound for all metric-ball volume ratios by Bishop–Gromov. Thus a single ball of controlled **metric radius** carrying definite mass is an exact sufficient replacement for the missing noncollapse statement.

The packing theorem supplies definite mass but not the controlled metric radius. In fact this distinction cannot be removed using (1) alone, even within the strict Calabi–Yau threefold class.

## Degeneration obstruction inside the target class

**Proposition.** There is a smooth polarized strict Calabi–Yau threefold family over a punctured disk, with each polarization an actual minimum selector, such that

$$
\alpha_t^3=1,\qquad \epsilon(\alpha_t;x)>\frac13
\quad\text{for every }x\in X_t,
$$

while its Ricci-flat metrics satisfy $\operatorname{diam}(X_t,g_t)\to\infty$. Consequently, for every fixed $r>0$,

$$
\sup_{p\in X_t}\frac{\operatorname{Vol}_{g_t}(B_r(p))}{\operatorname{Vol}_{g_t}(X_t)}\longrightarrow0.
\tag{5}
$$

**Derivation.** Use the standard maximally unipotent degeneration of smooth quintic hypersurfaces, for example the Dwork family near its coordinate-hyperplane limit. Its smooth fibers are strict Calabi–Yau threefolds. The hyperplane class $H_t$ is very ample, $H_t^3=5$, and $\operatorname{Pic}(X_t)=\mathbf Z H_t$ by the Lefschetz theorem. Hence $H_t$ is the minimum positive integral movable class. Picard rank one and ampleness also leave no nontrivial flop chamber or algebraic fibration.

Very ampleness gives $\epsilon(H_t;x)\ge1$ at every point: a hyperplane through $x$ not containing a chosen curve has intersection multiplicity at least that of the curve at $x$. Therefore

$$
\epsilon(5^{-1/3}H_t;x)\ge5^{-1/3}>\frac13.
$$

The required length-four unipotent Jordan block in middle cohomology is a special case of [Katz, *Another look at the Dwork family*, Lemma 8.8, with $n=d=5$ and $W=(1,1,1,1,1)$](https://web.math.princeton.edu/~nmk/dworkfam63.pdf#page=31). Thus its essential skeleton has positive dimension. [Li–Tosatti, *Diameter bounds for degenerating Calabi–Yau metrics*, arXiv:2006.13068v2, Theorem 1.1](https://arxiv.org/pdf/2006.13068) bounds above and below the diameter of the Ricci-flat metric in $|\log|t||^{-1}c_1(H_t)$. Scaling to $\alpha_t=5^{-1/3}c_1(H_t)$ gives

$$
\operatorname{diam}(X_t,g_t)\asymp |\log|t||^{1/2}\longrightarrow\infty.
\tag{6}
$$

Formula (5) follows directly from (4), uniformly in the center $p$. This uses a known degeneration family to refute a proposed general implication; it constructs no new isolated threefold and asserts no unbounded Hodge sequence.

The same argument quantifies the distortion of any packing transfer. If a symplectic ball image $U\subset X_t$ has volume fraction $\eta$, then $U$ is contained in a metric ball of radius arbitrarily close to $\operatorname{diam}_{g_t}(U)$. Thus

$$
\operatorname{diam}_{g_t}(U)\ge\frac{\eta}{24}\operatorname{diam}_{g_t}(X_t).
\tag{7}
$$

A fixed-capacity packing ball is therefore stretched to unbounded metric diameter along this family. There can be no uniform Lipschitz bound for the symplectic transfer to the Ricci-flat metric.

**Scope.** This refutes a diameter/noncollapse theorem based solely on the normalized numerical conditions, even supplemented by minimum selection and all-point positivity. It does not exclude a theorem using further high-volume selector geometry, or a method that first chooses a controlled deformation representative. The Hodge numbers stay constant in the displayed family, so passing to a favorable deformation representative remains logically possible; no uniform choice across all deformation classes is supplied here.

## The Chern feedback has the wrong scale for bounded energy

For a smooth Ricci-flat Kähler metric in a class $\beta$, the Chern–Weil formula gives

$$
\int_X|\operatorname{Rm}|^2\,d\operatorname{vol}
=C_{\rm CW}\,c_2(X)\beta
\tag{8}
$$

for a positive dimensional constant depending only on curvature conventions. This is the $c_1=0$ specialization of the classical Chern-form identities; see [Chen–Ogiue, *Some characterizations of complex space forms in terms of Chern classes*](https://doi.org/10.1093/qmath/26.1.459).

Putting $\beta=\alpha$ yields the precise normalization

$$
\boxed{E_2(g):=\int_X|\operatorname{Rm}(g)|^2\,d\operatorname{vol}_g
=C_{\rm CW}\frac c{V^{1/3}}.}
\tag{9}
$$

Thus the current batch's full-kernel selector feedback $c\le120V^{3/4}-36$, under its stated nonfibred, high-volume, nonbounded-alternative hypotheses, gives only $E_2(g)=O(V^{5/12})$. The statement $c/V\to0$ concerns average squared curvature in the unnormalized metric of volume proportional to $V$; it is not small curvature after fixing volume.

An estimate $c=O(V^{1/3})$ would bound this normalized $L^2$ energy, but it would still supply neither a diameter bound nor the higher-curvature hypothesis in the metric Betti theorems below. In real dimension six, the scale-invariant full-curvature integral is $\int|\operatorname{Rm}|^3$. An $L^2$ bound does not give an upper $L^3$ bound by Hölder. The degeneration above also has fixed $c_2H$ and fixed $V$, hence bounded normalized $L^2$ energy, while its diameter diverges.

## A conditional direct Hodge theorem

There is a metric route that avoids integral polarization volume, but it requires two additional uniform inputs. Suppose every source admits a Ricci-flat metric $g$ with a point $p$, and fixed positive constants $r,\eta,s$ independent of $X$, such that

$$
\operatorname{Vol}_g(B_r(p))\ge\eta\operatorname{Vol}_g(X),
\qquad \operatorname{conjrad}_g(X)\ge sr.
\tag{10}
$$

Rescale by $r^{-2}$. Formula (4) gives diameter at most $24/\eta$, the Ricci lower bound is zero, and the conjugate radius is at least $s$. [Wei, *Ricci curvature and Betti numbers*, Theorem 1.2](https://arxiv.org/pdf/dg-ga/9411003) therefore gives a uniform bound for the total Betti number. Since a strict Calabi–Yau threefold satisfies

$$
\sum_{i=0}^6 b_i(X)=4+2\bigl(h^{1,1}(X)+h^{2,1}(X)\bigr),
$$

(10) implies the desired Hodge bound. A uniform lower sectional-curvature bound together with a diameter bound is another sufficient input, by Gromov's theorem. Ricci flatness alone supplies neither the sectional-curvature nor the conjugate-radius control required there.

The present Seshadri and jet estimates do not produce either condition in (10). They give class-level positivity at selected points, whereas (10) asks for the mass distribution and conjugate geometry of a metric. The first gap is demonstrably real by (5)–(6); the second is an additional requirement of the cited Betti theorem, not a claim that every possible metric-to-Hodge theorem must take this form.

## Polarized metric compactness does not remove the index

[Donaldson–Sun, *Gromov–Hausdorff limits of Kähler manifolds and algebraic geometry*, Theorems 1.1–1.2](https://arxiv.org/html/1206.2609v1), use a Hermitian line bundle whose curvature is the metric Kähler form, fixed volume, Ricci bounds, and metric noncollapse. The normalized class $V^{-1/3}c_1(H)$ need not be integral or even rational. Using $H$ instead restores an integral line bundle but restores the unbounded volume $V$. A bounded denominator or a new integral polarization cannot be inferred from (1).

Accordingly, the established normalized positivity supplies a strong symplectic packing statement, but not an unconditional topology or Hodge bound. A useful next analytic input would have to control actual Ricci-flat mass and conjugate geometry, or select a uniformly controlled deformation representative; the existing numerical bounds do not do so.
