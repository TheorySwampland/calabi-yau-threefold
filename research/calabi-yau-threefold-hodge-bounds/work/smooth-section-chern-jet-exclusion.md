# Smooth-section Chern bound and jet-trigger exclusion

Date: 2026-10-22. Status: application of classical basepoint-freeness and surface inequalities, with a correction to the numerical frontier of the preceding batch. No novelty is claimed for the Chern bound. The effect on the new jet route is a research deduction, pending separate review.

Current strengthening, 2026-10-22: [the stable-section argument](primitive-stable-section-exceptional-surface.md) proves $c_2(X)L\le10L^3+24$ for every ample Cartier divisor, including cube one and without a freeness or Picard-rank hypothesis. The exclusions proved below remain valid; their older coefficient is no longer the strongest arbitrary-ample estimate.

## Result

Let $X$ be a target threefold and let $L$ be any ample Cartier divisor. Put

$$
d=L^3,\qquad c=c_2(X)\cdot L.
$$

Then

$$
\boxed{d\ge2\quad\Longrightarrow\quad c\le36d+12,}
\tag{1}
$$

with the improved additive constant $10$ when $d$ is odd. At $d=1$, the same method gives $c\le70$ after the Riemann–Roch congruence. The sharper existing cube-one analysis is not needed here.

Consequently, the genus-nine, genus-two and elliptic **Riemann–Roch triggers** in [the accepted jet note](accepted-semiampleness-polarization-gap.md) are all impossible. More generally, every genus-$G$ trigger recorded there with $1\le G\le46$ is impossible in its stated degree range. The underlying geometric implication from an actual high-multiplicity section remains valid; a dimension count simply cannot produce that section at these thresholds.

This corrects the preceding claim that the genus-two trigger was not excluded by available Chern bounds. It was compatible with the weaker bound $c\le640d$ used there, but (1) excludes it. No hypothetical numerical realization should be pursued along that route.

## Smooth section and exact source

[Gallego–Purnaprajna, *Very Ampleness and Higher Syzygies for Algebraic Surfaces and Calabi–Yau Threefolds*, version 3, Part 2, proof of Corollary 1.10, printed p. 38](https://arxiv.org/pdf/alg-geom/9703036v3#page=38) records that $4L$ is basepoint-free for every ample $L$, and that $3L$ is basepoint-free when $L^3>1$. The cited antecedents there are Ein–Lazarsfeld and Fujita. The smooth Calabi–Yau convention in that part is precisely trivial canonical bundle and $H^1(\mathcal O)=0$; no primitivity or simple-connectedness condition on $L$ or $X$ is added.

Whenever $mL$ is basepoint-free, a general member $S\in|mL|$ is smooth. It is connected, and its canonical bundle is ample by adjunction. The divisor sequence and Kodaira vanishing give

$$
K_S^2=m^3d,\qquad
p_g(S)=h^0(X,mL)-1
=\frac{m^3d}{6}+\frac{mc}{12}-1.
\tag{2}
$$

Apply Noether's inequality $K_S^2\ge2p_g(S)-4$ to this minimal surface of general type. Substitution gives

$$
\boxed{c\le4m^2d+\frac{36}{m}.}
\tag{3}
$$

This is also the direct argument in [Kanazawa–Wilson, *Trilinear forms and Chern classes of Calabi–Yau threefolds*, Proposition 2.1(1), printed p. 4](https://atsushi-kanazawa.github.io/TrilinCY.pdf#page=4). Their parity refinement replaces $36$ by $30$ when $(mL)^3$ is odd. The ample free system has image dimension three, so its dimension hypothesis is satisfied here.

For $d\ge2$, take $m=3$ to obtain (1). If $d=1$, take $m=4$ to obtain $c\le73$. Riemann–Roch gives $2d+c\equiv0\pmod{12}$, hence $c\le70$ in that case. Even without the smaller basepoint-free multiple, the already used very ample $8L$ would have given $c\le256d+9/2$ from (3), enough to exclude the preceding genus-two trigger.

These estimates apply to arbitrary ample Cartier classes. Rank one is needed for the jet curve-covering theorem, not for (1)–(3).

## Comparison with the exact trigger

Write $v=d^{1/3}$. The preceding jet note defines

$$
m_{\alpha,k}=\lfloor\alpha kv\rfloor+1,\qquad
T_{\alpha,k}(d)=\frac2k m_{\alpha,k}(m_{\alpha,k}+1)(m_{\alpha,k}+2)-2dk^2.
\tag{4}
$$

The inequality $c>T_{\alpha,k}(d)$ forces a section of $kL$ with normalized multiplicity greater than $\alpha v$. Since $m_{\alpha,k}>\alpha kv$,

$$
T_{\alpha,k}(d)
>2(\alpha^3-1)dk^2+6\alpha^2v^2k+4\alpha v.
\tag{5}
$$

If $\alpha^3\ge19$, then for every $k\ge1$ the right side of (5) exceeds $36d+12$: its leading term is at least $36d$, and $6\alpha^2v^2k+4\alpha v>12$ for $v\ge1$. Thus (1) excludes the trigger for every power, not merely for $k=1$.

The genus-$G$ threshold has

$$
\alpha_G=1+\frac6{G^{1/3}},\qquad d\ge G.
$$

For $1\le G\le46$, one has $\alpha_G^3>19$. An exact check at the largest value is $46<(43/12)^3$ and $(115/43)^3>19$. Hence (5) rules out every such trigger when $d\ge2$. The only remaining degree-one case in this range is $G=1$, where $\alpha_1=7$ and the trigger already exceeds $684>70$.

The separately stated genus-nine threshold $\alpha=4$, with $d>8$, is excluded as well. The conclusion does not depend on rounded asymptotics, a presumed jet-evaluation surjection or a guessed Chern ratio.

## Remaining role of the jet theorem

An actual section can have high multiplicity even when elementary dimension counting does not force one. Thus the curve-covering implications from the accepted moving-kernel lemma are not disproved or removed. The [incidence and propagation route](jet-center-incidence.md) uses that additional geometry directly.

What is closed is the proposed production mechanism using the Riemann–Roch coefficient alone at the preceding low-genus thresholds. Improving a sufficiently high-genus numerical trigger would still require geometric control of its covering family and a separate route from that control to a uniform Hodge bound. None of (1)–(5) bounds $d$ itself, and the original unrestricted proposition remains unresolved.
