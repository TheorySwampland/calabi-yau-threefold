# Small transition from a bounded source

Research date: 2026-10-12. This follows [primitive-transition.md](primitive-transition.md). The question is whether a bounded source class, particularly the bounded fibered class, can have primitive small contractions with unbounded local complexity and hence smoothings with unbounded $h^{2,1}$.

All threefolds below are smooth connected projective complex threefolds with trivial canonical bundle and $H^1(\mathcal O)=H^2(\mathcal O)=0$, unless a singular contraction target is specified. Write $S=h^{1,1}+h^{2,1}$. “Bounded family” means an algebraically bounded class, not merely a class with bounded Hodge numbers.

## Result

Two unconditional restrictions emerge.

* From finitely many smooth projective source families with Picard rank two, primitive small contraction–smoothings produce a bounded class of rank-one targets, hence finitely many smooth deformation classes. The numerical argument here gives at most two target Hodge pairs in a connected marked family; [bounded-small-target.md](bounded-small-target.md) strengthens this to bounded families by descending a uniform multiple of each primitive nef wall class and extending the resulting ample polarization over every smoothing component.
* A small contraction vertical for a genus-one fibration carries a rational nef divisor of numerical dimension two to a very general smoothing. For simply connected targets, the previous numerical-dimension-two alternative bounds their Hodge sum by $\max\{B_{\mathrm{fib}},2\rho(X)-2\}$. A contraction vertical for a K3 fibration gives a fibered smoothing, using the preserved positive $c_2$ pairing.

In arbitrary rank, the first result extends under finiteness of automorphism orbits of small-contraction faces on a very general source. The nef cone conjecture supplies this hypothesis. Deformation invariance of the relevant Gromov–Witten numbers makes the bound uniform across a source family; a separate uniform cone conjecture for the whole family is unnecessary for this numerical conclusion.

No unconditional bound for all small contractions from arbitrary bounded source families is proved here. The surviving geometric case includes contractions horizontal for every useful genus-one or K3 fibration and the numerical-dimension-one, zero-$c_2$ case of abelian-surface fibrations.

## Transition complexity

Let

\[
X\xrightarrow{\pi}Z\rightsquigarrow Y
\]

be a primitive small transition. For each singular point $p$ of $Z$, let $r_p$ be the number of irreducible exceptional curves above it and $\mu_p$ its Milnor number. Put

\[
\kappa(\pi)=\sum_p(r_p+\mu_p).
\]

The target singularities are isolated cDV hypersurface singularities, and the exceptional fibers are rational-curve trees. The small-transition formula is

\[
e(X)-e(Y)=\kappa(\pi),\qquad
h^{1,1}(Y)=h^{1,1}(X)-1,
\]

\[
h^{2,1}(Y)=h^{2,1}(X)+\frac{\kappa(\pi)}2-1.
\tag{1}
\]

See [Rossi, *Homological Type of Geometric Transitions*, Theorems 4.1 and 4.3](https://arxiv.org/pdf/1001.0457). Thus bounded source Hodge numbers reduce this one-step question exactly to bounding $\kappa$.

## Gromov–Witten description

Let $\eta$ be the primitive generator of the contracted numerical ray in $H_2(X,\mathbf Z)/\mathrm{Tors}$. Locally deform the exceptional locus into disjoint $(-1,-1)$-curves, and let $n_j\geq0$ count those in numerical class $j\eta$. The sequence has finite support. Put

\[
\delta(\eta)=\sum_{j\geq1}n_j.
\]

Local Euler conservation gives

\[
\boxed{\kappa(\pi)=2\delta(\eta).}
\tag{2}
\]

Indeed, the local resolution-to-smoothing Euler difference is initially $\sum_p(r_p+\mu_p)$. A simultaneous local deformation of the smooth resolved neighborhood preserves this difference, whereas each resulting ordinary double point contributes two. This uses a fixed outer neighborhood, as in the relative surgery argument in [primitive-transition.md](primitive-transition.md); the smaller exceptional neighborhoods themselves need not have constant topology.

For a divisor $D$ with $D\cdot\eta\ne0$, Wilson's multiple-cover formula reads

\[
a_m:=\frac{\Phi_{m\eta}(D,D,D)}{(D\cdot\eta)^3}
=\sum_{j\mid m}j^3n_j.
\tag{3}
\]

If the homology has torsion, the numerator denotes the sum over the finitely many torsion lifts of $m\eta$. Möbius inversion gives

\[
n_m=\frac1{m^3}\sum_{j\mid m}\mu_{\mathrm{Mob}}(m/j)a_j.
\]

Thus the entire finite sequence $(n_j)$, and in particular $\delta$ and $\kappa$, is determined by the source's genus-zero Gromov–Witten invariants along the marked ray. It is invariant under smooth projective deformation and under automorphisms transporting the ray. The local deformation and formula are [Wilson, *Flops, Type III Contractions and Gromov–Witten Invariants on Calabi–Yau Threefolds*, Proposition 2.1 and its proof, §2](https://arxiv.org/pdf/alg-geom/9707008).

There are no other effective curves in these numerical classes outside the exceptional locus: a supporting nef divisor has intersection zero precisely on contracted curves. In particular at least one invariant in (3) is nonzero. Under deformation, this nonvanishing forces an effective stable-map cycle in a positive multiple of $\eta$.

## Rank-two source theorem

**Proposition.** Let $\mathcal X\to T$ be a connected smooth projective family of strict Calabi–Yau threefolds with $\rho=2$, where $T$ is an irreducible complex variety of finite type. The set of Hodge pairs of smoothings of primitive small contractions from its fibers has cardinality at most two. Consequently, finitely many such source families give a uniform bound on $\kappa$ and on the smoothing Hodge numbers.

This is a deduction from the preceding Gromov–Witten description and the following family argument, rather than a quoted theorem with this precise statement.

**Marking.** Fix a relative ample class $H$. Monodromy on the free part of $H^2$ fixes $H$ and preserves

\[
q_H(D_1,D_2)=H\cdot D_1\cdot D_2.
\]

Since every second-cohomology class is of type $(1,1)$, the Hodge index theorem gives signature $(1,\rho-1)$ for this form. The orthogonal complement of the positive vector $H$ is negative definite. Its integral isometry group is finite, so the monodromy image is finite. After a finite étale base change, the free cohomology lattice and its dual can be marked throughout the family. Summing over torsion lifts in (3) avoids any additional torsion marking issue.

**A common very general cone.** Choose a very general fiber $X_*$ avoiding the proper images of every component of every relative Hilbert scheme. There are countably many such components. A curve on $X_*$ then belongs to a Hilbert component dominating $T$. Properness specializes it to an effective one-cycle of the same marked numerical class on every fiber. Therefore

\[
\overline{\mathrm{NE}}(X_*)
\subseteq\overline{\mathrm{NE}}(X_t)
\quad\text{for every }t\in T.
\tag{4}
\]

The same argument applies to effective divisor classes.

Take any small extremal ray $R=\mathbf R_{\geq0}\eta$ occurring on a fiber $X_t$. By (3) and deformation invariance, a positive multiple of $\eta$ is represented by an effective stable-map cycle on $X_*$. Thus $\eta\in\overline{\mathrm{NE}}(X_*)$. Since $R$ is extremal in the larger cone in (4), it is extremal in the smaller cone too.

The supporting big nef integral divisor $L$ of the original contraction is nef on $X_*$ by (4), and its cube is unchanged and positive. The base-point-free theorem therefore defines a birational contraction on $X_*$, whose numerical null face is exactly $R$. This contraction is small. Otherwise an exceptional effective divisor on $X_*$ would specialize to a nonzero effective divisor $F$ on $X_t$ with $L^2F=0$. But for the original small contraction $\pi_t$ and an ample $A$ on its target,

\[
L^2F=(\pi_t^*A)^2F=A^2\cdot\pi_{t*}F>0,
\]

because a small contraction does not contract divisors. This is a contradiction.

Thus every special-fiber small ray occurs as a small ray of the one very general fiber, with exactly the same sequence $(n_j)$ and value $\delta$. The extension of birational contractions is also described directly by cohomology and base change in [Lutz, *The Morrison Cone Conjecture under Deformation*, §3.2](https://arxiv.org/html/2410.05949v3#S3.SS2). Wilson's general-cone invariance supplies a compatible formulation in terms of symplectic deformation classes. [Wilson, *Symplectic Deformations of Calabi–Yau Threefolds*, Theorem 2](https://arxiv.org/pdf/alg-geom/9707007).

**Two rays.** A full-dimensional pointed closed cone in a two-dimensional vector space has only two extremal rays. Consequently the values of $\delta$ arising anywhere in the family belong to a set $\{\delta_1,\delta_2\}$ of size at most two. The source Hodge numbers are constant, so (1)–(2) give at most the two target pairs

\[
\boxed{\bigl(1,h^{2,1}(X_*)+\delta_i-1\bigr).}
\tag{5}
\]

Only rays with smoothable targets contribute actual pairs. This completes the proof.

If some fiber of the family admits a fibration, its pullback polarization is a nonzero nef class with cube zero. By (4) it is nef on $X_*$ too. It occupies one boundary ray of the rank-two nef cone, and that boundary ray cannot define a small birational contraction because it is not big. Thus in this fibered-source situation there is in fact at most **one** smoothing Hodge pair per connected family. Any small ray is necessarily horizontal for that fibration.

For an algebraically bounded class of smooth sources, finite stratification gives finitely many smooth projective families as used here. The primitive nef wall class in each rank-two source family also has fixed cube and $c_2$ pairing. Descending a universal base-point-free multiple and extending it to every smoothing gives finitely many ample Hilbert polynomials; see [bounded-small-target.md](bounded-small-target.md). Thus the known boundedness of fibered Calabi–Yau threefolds implies the stronger consequence: **all rank-one smoothings obtained by one primitive small transition from rank-two fibered sources form a bounded class and belong to finitely many smooth deformation classes**. The geometric boundedness input is [Engel–Filipazzi–Greer–Mauri–Svaldi, Corollary 1.2/8.3](https://arxiv.org/html/2507.00973v1).

## Conditional extension in higher rank

The same proof works in any rank if a very general source $X_*$ has finitely many $\operatorname{Aut}(X_*)$-orbits of primitive small-contraction rays. Automorphisms preserve the Gromov–Witten sequence, so they preserve $\delta$. Hence finitely many ray orbits give finitely many values of $\kappa$ on the whole family.

The nef cone conjecture implies the required orbit finiteness. Applying it to one very general source in each of finitely many source families is sufficient for a uniform numerical bound across those families. [Lutz, Theorem 1.1](https://arxiv.org/html/2410.05949v3) proves deformation invariance of the cone conjecture; it does not prove the conjecture for every fibered Calabi–Yau threefold.

Equivalently, if a bounded source class did produce unbounded Hodge numbers through primitive small transitions, then some very general member of a source family would have infinitely many automorphism orbits of small rays with unbounded $\sum_jn_j$. Such an example would contradict this finiteness consequence of the nef cone conjecture on that particular source.

Relative cone theorems over a specified fibration base control contractions over that base. They do not automatically control contractions of horizontal curves, so they cannot be substituted for the absolute orbit hypothesis without an additional argument.

The original higher-rank conclusion here was a one-step numerical statement. [small-smoothing-class.md](small-smoothing-class.md) now strengthens it to finitely many smooth projective successor deformation classes under the same generic orbit hypothesis, and also treats nonprimitive small faces. The additional input is a connected family of terminal contraction targets and Namikawa's unobstructedness theorem, which makes their smoothing class unique. This still does not show algebraic boundedness of all higher-rank successors or automatically permit iteration over every member of their deformation classes. Rank-two sources are stronger: [bounded-small-target.md](bounded-small-target.md) proves boundedness of their rank-one successors. Those successors have no further nontrivial birational contraction, so the strengthened conclusion completes this final rank drop without resolving iteration through higher ranks.

## A movable-divisor certificate

There is also a numerical way to control an individual small ray. Let $D$ be a big movable integral divisor on $X$ with $D\cdot\eta<0$. Its strict transform $D'$ on the flop $X'$ remains movable. Wilson's flop formula is

\[
c_2(X')\cdot D'
=c_2(X)\cdot D+2(D\cdot\eta)\sum_{j\geq1}j n_j.
\]

The left side is nonnegative because $c_2$ is nonnegative on the movable cone of a smooth Calabi–Yau threefold. Thus

\[
\boxed{\kappa(\pi)=2\sum_jn_j
\leq\frac{c_2(X)\cdot D}{-D\cdot\eta}.}
\tag{6}
\]

The inputs are [Wilson, *Boundedness Questions for Calabi–Yau Threefolds*, equation (1) and Remark 1.2](https://arxiv.org/html/1706.01268v8#S1).

For each small ray such a movable divisor exists by taking the strict transform of an ample divisor on the flopped model. Uniformly bounded choices of these divisors, or a finite set of choices modulo automorphisms, would give the desired uniform bound. A bounded ample polarization on the original source does not itself do this: it has positive intersection with every contracted curve.

## Vertical contraction

Suppose $f:X\to B$ is a fibration, $A$ is ample on $B$, and $D=f^*A$. Let $\pi:X\to Z$ be primitive small with

\[
D\cdot\eta=0.
\tag{7}
\]

Then $f$ is constant on each connected exceptional fiber of $\pi$, so it factors as $f=g\circ\pi$. Here is a direct descent argument. The image of $(\pi,f):X\to Z\times B$ is a graph whose projection to $Z$ is proper with one-point fibers, hence finite and birational. Normality of $Z$ makes this projection an isomorphism. Thus

\[
L=g^*A\in\operatorname{Pic}(Z),\qquad \pi^*L=D.
\tag{8}
\]

This gives actual Cartier descent, not merely numerical descent.

Rational singularities imply $H^1(Z,\mathcal O_Z)=H^2(Z,\mathcal O_Z)=0$, so $L$ extends over a small disk in any smoothing component, by the relative Picard argument in [primitive-transition.md](primitive-transition.md). Its restriction $L_t$ is nef on a very general smooth fiber: relative Hilbert components of negative-degree curves have proper closed images excluding the central point. Avoid their countable union. An ample line bundle on $Z$ also extends and remains ample after shrinking. Intersection constancy against it shows

\[
\nu(L_t)=\dim B.
\tag{9}
\]

For example, if $\dim B=2$, then $L_t^3=0$ and $L_t^2H_t>0$; if $\dim B=1$, then $L_t^2H_t=0$ and $L_tH_t^2>0$. These positive intersections can be checked on $X$ against the pullback of an ample divisor of $Z$, since the general fiber of $f$ is not contained in the finitely many exceptional curves.

Furthermore rationality of $\pi$ and flatness of the smoothing give

\[
\chi(X,\mathcal O_X(mD))
=\chi(Z,\mathcal O_Z(mL))
=\chi(Y,\mathcal O_Y(mL_t)).
\]

Comparing the Calabi–Yau Riemann–Roch polynomials yields

\[
c_2(Y)\cdot L_t=c_2(X)\cdot D.
\tag{10}
\]

If the source is simply connected, so is the smoothing: the isolated hypersurface links are simply connected, exceptional trees are simply connected, and Milnor fibers are bouquets of three-spheres; apply van Kampen to the common exterior and the local replacements.

**Genus-one fibration.** If $\dim B=2$ and the smoothing is simply connected, (9) and the derived alternative in [exceptional-surface.md](exceptional-surface.md) give

\[
Y\in\mathcal F^*
\quad\text{or}\quad
h^{2,1}(Y)\leq\rho(Y)=\rho(X)-1.
\]

Hence

\[
\boxed{S(Y)\leq
\max\{B_{\mathrm{fib}},2\rho(X)-2\}.}
\tag{11}
\]

This bound needs only a bound on source rank. It does not require a separate bound on the Milnor numbers. Since all smooth fibers on a smoothing branch have the same Hodge numbers, choosing a very general fiber for nefness loses no Hodge-number information.

**K3 fibration.** If $\dim B=1$ and the general fiber is K3, then $c_2(X)\cdot D=24\deg A>0$. By (10), the resulting nef divisor of numerical dimension one has positive $c_2$ pairing. The standard threefold semiampleness criterion used in [geometric-reduction.md](geometric-reduction.md) makes it semiample. Thus a very general smoothing is fibered, and the whole smoothing branch has Hodge sum at most $B_{\mathrm{fib}}$.

**Abelian-surface fibration.** Here the preserved pairing is zero. The preceding argument supplies a nef divisor of numerical dimension one, but the current semiampleness argument does not close this case. It is precisely the numerical-dimension-one, zero-$c_2$ obstruction already isolated in the geometric route.

Since a fibration divisor is nef, failure of (7) means positive intersection. Therefore an unbounded sequence of simply connected smoothings from bounded fibered sources would have to use rays positive on every available genus-one and K3 fibration divisor, unless only abelian-surface fibrations are available. This states the residual horizontal case explicitly.

## Why local primitivity does not bound complexity

The isolated hypersurface germs

\[
Z_q=\{xy=z^2-t^{2q}\}\subset\mathbf C^4
\]

have smooth small crepant resolutions with one exceptional $\mathbf P^1$. They are Reid pagodas; see [Donovan–Wemyss, *Noncommutative Deformations and Flops*, Example 3.10](https://www.pure.ed.ac.uk/ws/portalfiles/portal/21508421/Noncomm_defs_and_flops.pdf).

The Jacobian algebra is

\[
\frac{\mathbf C[x,y,z,t]}{(y,x,2z,2q t^{2q-1})}
\simeq\frac{\mathbf C[t]}{(t^{2q-1})},
\]

so $\mu=2q-1$ and

\[
r+\mu=2q,\qquad \delta=q.
\]

For $q\geq2$, the exceptional curve has the same normal-bundle type $\mathcal O\oplus\mathcal O(-2)$ while the width and Milnor number grow. Thus the number of exceptional components, relative Picard rank, and normal-bundle type cannot by themselves bound (1). If these germs were realized as primitive smoothable contractions in a bounded compact source class, their successors would have $h^{2,1}$ gain $q-1$; the result above excludes this in the rank-two source case.

These local germs do not construct the required bounded compact source family. No counterexample to the global Hodge bound has been obtained from them.

## Remaining question

The unrestricted source question has been narrowed to a concrete invariant on small rays of a very general source:

\[
\sup_{R\text{ small}}\sum_{j\geq1}n_j(R).
\]

Finite automorphism-orbit control, or the uniformly bounded movable-divisor certificate (6), would make this finite. Rank two supplies finite ray control directly. Vertical genus-one and K3 contractions supply an independent geometric bound. Arbitrary higher-rank horizontal contractions remain open here.

None of these conclusions proves that every rank-one Calabi–Yau arises as a smoothing from a bounded rank-two fibered source. Such a coverage theorem would be an additional substantial input; the rank-two result shows that this particular construction route could not produce an unbounded sequence if the sources really are bounded.
