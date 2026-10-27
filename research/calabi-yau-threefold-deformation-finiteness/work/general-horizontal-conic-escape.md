# Horizontal conic escape and normalization growth

Date: 2026-10-27. Status: a quantitative constraint on horizontal escape from an actual normal Du Val conic-bundle divisor, valid for general smooth rank-one flops; a sharp restriction on returning to the classical type-III sector after positive incidence; and explicit local obstructions to ordering changing targets or fixing the normalization. The deductions await independent mathematical review. Finite birational group has not been shown to exclude the required degeneration of marked ruling classes or the subsequent nonnormal tail. General attainment and deformation finiteness remain unresolved.

## Result

Use the actual divergent-wall setup with zero Chern infimum from [the logarithmic budget theorem](general-positive-slope-wall-selection.md). Let \(E\) be one of the fixed prime divisors in the exposed face. On a current smooth marked model, suppose that \(E\) is normal Du Val and admits an actual primitive type-III contraction whose restriction is a conic bundle over a smooth curve. Let \(F\) be a general conic fiber. If a component \(C\subset E\) of the next strictly \(D\)-negative flop is horizontal for this contraction, put

\[
p=DF,\qquad A=-DE^2,\qquad B=c_2(X)D.
\tag{HC1}
\]

The current model, its divisor transforms, and its remaining actual wall history are understood in this notation. Then

\[
\boxed{0<p\le 6A+2B.}
\tag{HC2}
\]

Here type III means a primitive divisorial contraction of the current smooth model, and the normal Du Val conic-bundle condition is explicit. The [direct normal-case proof](general-type-iii-singularity-correction.md#the-normal-case-survives) shows that every normal exceptional divisor of an actual primitive type-III contraction has these properties. A prime component of a larger simultaneous contraction is covered only when it also has this primitive contraction. This is the relative Picard-number-one hypothesis used in the conic restriction formula. The same correction note explains why the older unrestricted conic and semismooth classification cannot be invoked for nonnormal type-III divisors.

Both \(A\) and \(B\) tend to zero along the selected infinite history. Consequently, any cofinal succession of these actual normal-conic horizontal escapes must have

\[
DF\longrightarrow0.
\tag{HC3}
\]

Their marked integral fiber classes leave every fixed finite subset of the curve lattice. This conclusion does not require full rational rank of \(D\).

There is more information when \(e=EC>0\). Write \(m=FC\), the degree of the horizontal curve over the rational base. Then

\[
\boxed{m\in\{1,2\},\qquad p\le6A,}
\tag{HC4}
\]

and \(p\le4A\) in the bisection case. On the minimal resolution \(S\to E\), every such bisection has one of the necessary numerical classes

\[
C'\equiv-K_S-F
\quad\text{or}\quad
C'\equiv-K_S-L,
\tag{HC5}
\]

where \(L\) is an effective vertical divisor specified below. These are restrictions on an actual escape, rather than existence statements for those curves.

A positive-incidence contained flop cannot have a normal Du Val transform, hence cannot preserve an actual normal primitive type-III contraction. If the transform belongs to the classical nonnormal conic sector whose rational normalization gives cube \(7\) and Chern intersection \(-2\), the only possible transition has source \(\mathbb F_3\) and its negative section as center. Positive source Chern intersection excludes a return to this classical sector. Preservation of an arbitrary nonnormal type-III contraction is not excluded. The restricted necessity allows arbitrary smooth rank-one flop centers and spectra; its exceptional transition is forced to be ordinary by its numerical data.

There is a monotone object which survives a change of target: the restrictions of \(D\) form decreasing real Cartier b-divisors on the fixed surface function field, and the \(D\)-degrees of a transported covering curve family decrease. Their coefficients have no proved positive lower bound. An explicit contained ordinary flop below introduces arbitrarily many new normalization blowups while keeping the original smooth normalization fixed across the examples. A second local example gives incomparable contraction targets with the same unique crepant exceptional valuation.

## The remaining actual budget

For the fixed face prime, the radical identity and the Chern equality give

\[
A_j=-D_jE_j^2
=\sum_{\ell\ge j}W_\ell a_\ell e_\ell^2\ge0,
\qquad
B_j=c_2(X_j)D_j
=2\sum_{\ell\ge j}w_\ell a_\ell\ge0,
\tag{HC6}
\]

where

\[
a_\ell=-D\beta_\ell>0,
\qquad e_\ell=E\beta_\ell.
\]

These are tails of convergent series. Thus \(A_j,B_j\to0\). Formula (HC6) is attached to the one actual history. A newly chosen relative-nef preparation is a finite seed change, but repeatedly replacing the history does not automatically preserve a common tail parameter or common numerical bounds.

We will use the contribution of an actual irreducible component, including when it is not primitive in the global curve lattice. If \([C]=q\beta_j\), put

\[
a=-DC=q a_j,\qquad e=EC=q e_j.
\]

Then

\[
\boxed{A_j\ge ae^2,\qquad B_j\ge2a.}
\tag{HC7}
\]

Here is why the arbitrary-center statement is justified. At one contraction point, the exceptional components give the simple restricted roots of the local ADE description. [Nabijou–Wemyss, *GV and GW invariants via the enhanced movable cone*, Theorem 1.2 and Corollary 3.1](https://www.maths.gla.ac.uk/~mwemyss/GVGW171123.pdf#page=14) show that each such local class has a positive integral GV count. Hence the deformation spectrum contains at least one curve in the class of each actual component. Passing to the global rank-one class gives

\[
W_j\ge q^3,\qquad w_j\ge q.
\]

Substitution in (HC6) proves (HC7). Other components and other local positive roots add nonnegative contributions. This is the only extra local input needed to pass from an ordinary center to a general smooth flop in the estimate below.

## The conic restriction

A horizontal rational curve forces the contraction image curve to be \(\mathbb P^1\). By the explicit normal Du Val conic-bundle hypothesis, the minimal resolution \(S\to E\) is a rational ruled surface with vertical blowups.

Let

\[
d=E^3=K_S^2\le8.
\]

The image of the ambient divisor space in \(N^1(S)\) is spanned by \(K_S\) and the fiber \(F\). Thus

\[
D|_S\equiv-\frac p2K_S+bF,
\qquad
A=\frac{pd}{2}+2b,
\qquad
D^2E=pA-\frac{dp^2}{4}.
\tag{HC8}
\]

The first description follows from relative Picard number one: an ambient class of fiber degree zero descends through the contraction, and its restriction to \(E\) comes from the base curve. The other equalities use \(K_SF=-2\) and \(F^2=0\). This recovers the exact conic identity from [the preceding threshold note](general-finite-birational-conductor.md#the-rational-center-obstruction).

Closed movability gives \(p\ge0\), since the fibers cover \(E\). If \(p=0\), equation (HC8) gives \(b=A/2\ge0\), and every horizontal curve has nonnegative \(D\)-degree. Hence a horizontal negative curve has \(p>0\).

For a smooth rational horizontal \(C\), write

\[
m=FC\ge1,\qquad e=EC\in\mathbb Z,\qquad a=-DC>0,
\qquad k=2e+md\in\mathbb Z.
\]

Equation (HC8) yields

\[
\boxed{
a=\frac p4k-\frac m2A,
\qquad k>0.
}
\tag{HC9}
\]

Every irreducible exceptional component of a smooth threefold flop is a smooth rational curve, so this applies to the component under consideration.

## An integral surface identity

Choose a sequence of vertical point blowups from a Hirzebruch surface to \(S\), and denote the total transforms of the exceptional classes by \(Z_1,\ldots,Z_N\). Here

\[
N=8-d,
\qquad
Z_i^2=-1,\quad Z_iZ_h=0\ (i\ne h),\quad K_SZ_i=-1,
\quad FZ_i=0.
\tag{HC10}
\]

This description allows infinitely near centers. Both \(Z_i\) and \(F-Z_i\) are effective vertical divisors. At the creation of \(Z_i\), the fiber through the blowup center contains the new exceptional curve with multiplicity at least one, so subtracting it leaves an effective divisor; later total pullback preserves this assertion.

The strict lift \(C'\subset S\) maps isomorphically to \(C\). Indeed, it maps properly, birationally and quasi-finitely to the smooth curve \(C\), hence finitely and isomorphically. Crepancy and adjunction give

\[
K_SC'=e,\qquad (C')^2=-e-2.
\tag{HC11}
\]

Set \(r_i=C'Z_i\). Effectivity of the two vertical divisors in question gives

\[
0\le r_i\le m,\qquad r_i\in\mathbb Z.
\]

The vectors \(2Z_i-F\) are pairwise orthogonal, have square \(-4\), and span the orthogonal complement of \(\operatorname{span}\{K_S,F\}\). Decomposing \(C'\) in this basis and using (HC11) gives the exact identity

\[
\boxed{
4e(m-1)+dm^2+\sum_{i=1}^{N}(2r_i-m)^2=8.
}
\tag{HC12}
\]

Thus the computation includes the exceptional chains resolving the Du Val singularities; it does not treat every resolved fiber as a single line pair.

Suppose now that \(e>0\). If \(m=2l\), equation (HC12) becomes

\[
e(2l-1)+dl^2+\sum_i(r_i-l)^2=2.
\]

But \(k>0\) implies \(e+ld\ge1\), so its left side is at least

\[
l(e+ld)+(l-1)e\ge2l-1.
\]

Consequently \(l=1\). If instead \(m=2l+1\ge3\), each square in (HC12) is at least one. Since \(N=8-d\), we obtain

\[
2e+(l+1)d\le0.
\]

This is impossible when \(d\ge0\). When \(d<0\), it also contradicts

\[
0<k=2e+(2l+1)d
=\bigl(2e+(l+1)d\bigr)+ld.
\]

This proves \(m\in\{1,2\}\).

When \(m=2\), the identity reduces further to

\[
e+d+\sum_i(r_i-1)^2=2,
\qquad e+d\ge1.
\tag{HC13}
\]

If \(e+d=2\), every \(r_i=1\), and \(C'\equiv-K_S-F\). If \(e+d=1\), exactly one \(r_i\) equals zero or two, and all others equal one. The class is \(-K_S-L\), where \(L\) is respectively \(F-Z_i\) or \(Z_i\). This proves (HC5).

## A quantitative escape bound

For \(e>0\), put \(x=A/p\). From (HC7) and (HC9),

\[
x\ge e^2\frac{k-2mx}{4},
\qquad
x\ge\frac{e^2k}{4+2me^2}.
\tag{HC14}
\]

For \(m=1\), the positive integers \(e,k\) give \(x\ge1/6\). For \(m=2\), equation (HC13) gives \(k=2(e+d)\ge2\), and therefore \(x\ge1/4\). In the class \(C'\equiv-K_S-F\), one has \(k=4\), improving this to \(x\ge1/2\). Thus

\[
p\le6A;\qquad
p\le4A\text{ for a bisection};\qquad
p\le2A\text{ if }C'\equiv-K_S-F.
\tag{HC15}
\]

The actual square contribution in (HC7) is essential. The conic restriction identity alone has no such lower bound for \(A/p\).

For completeness, the remaining incidence signs give the bound in (HC2). If \(e=0\), (HC9) forces \(d\ge1\), and

\[
p=\frac{4a}{md}+\frac{2A}{d}
\le4a+2A\le2B+2A.
\tag{HC16}
\]

If \(e<0\), the flop is negative for the plt boundary \((X,E)\), so its transform is again normal Du Val and rational. Both surfaces have holomorphic Euler characteristic one. The general flop formula then gives, in the primitive wall notation,

\[
W_je_j^3-w_je_j=0,
\qquad e_j<0,
\]

and hence \(e_j=-1\) and \(W_j=w_j\). Positivity of the actual-component GV count used in (HC7) shows that every component has primitive global class; otherwise a contribution of degree greater than one would make \(W_j>w_j\). Thus \(e=-1\) for the chosen actual component.

Now \(k=md-2>0\), so \(d\ge1\) and \(m/k\le3\). Using (HC9) and (HC7) again,

\[
p=\frac{4a+2mA}{k}
\le4a+6A\le2B+6A.
\tag{HC17}
\]

Equations (HC15)–(HC17) prove (HC2). They also show that a nonpositive-incidence horizontal escape requires \(E^3>0\).

Along any cofinal collection of such stages in the original selected history, (HC6) now proves (HC3). A finite set of integral fiber classes has only finitely many positive pairings with \(D\), separated from zero; its zero pairings cannot give a horizontal escape by (HC8). This proves the stated escape from every fixed finite set of marked fiber classes. There is no assertion that the corresponding rational rulings on a fixed surface function field are distinct.

## Restriction on return to the classical type-III sector

Suppose \(E\) is normal Du Val and rational, and a rank-one flop has positive \(E\)-degree and at least one old exceptional component contained in \(E\). If its transform \(E^+\) were normal Du Val, run the inverse flop, which is \(E^+\)-negative.

The surface argument used in [the negative-step proof](general-finite-birational-conductor.md#the-negative-step) only needs Du Val singularities and negative canonical degree on the contracted curves at this point. On a crepant resolution, the contracted configuration consists of \((-1)\)- and \((-2)\)-curves. Contracting the former leaves a Du Val image \(T_E\). The outgoing normal boundary cannot have a curve with positive canonical degree over this canonical surface, by exceptional negativity. It therefore equals \(T_E\). Applied to the inverse flop, this says that \(E\to T_E\) is finite, contradicting the old contained exceptional component. Thus \(E^+\) cannot be normal Du Val.

Assume now that the target lies in the classical nonnormal conic sector: its normalization is a \(\mathbb P^1\)-bundle over a double cover of the smooth image curve, with the semismooth conductor used in Uehara's calculation. Its birational rationality makes both curves rational. [Uehara, the proof of Proposition 2.4 and Remark 2.5](https://arxiv.org/pdf/math/0312498#page=11), then give

\[
(E^+)^3=7,\qquad c_2(X^+)E^+=-2.
\tag{HC18}
\]

The original normal conic divisor has \(c_2(X)E=12-2d\) and \(d\le8\). The positive flop gives

\[
-2=12-2d+2w_je_j,\qquad
d=7+w_je_j.
\]

Since \(w_j,e_j\) are positive integers, this forces

\[
d=8,\qquad w_j=e_j=W_j=1.
\tag{HC19}
\]

There is exactly one exceptional component, and the flop is ordinary: a smooth single-curve flop with this spectrum has length and width one, as in [Toda, *Non-commutative width and Gopakumar–Vafa invariants*, Example 1.2 and Remark 1.4](https://arxiv.org/pdf/1411.1505#page=2). The resolved conic surface has no vertical blowup, so \(E\) is a Hirzebruch surface. The center is a section with \(C^2=-3\), forcing \(E\simeq\mathbb F_3\) and \(C\) its negative section.

Thus (HC19) is the only possible positive transition back to the stated classical type-III sector. In particular, a source with \(c_2(X)E>0\) cannot return to that sector under a contained positive-incidence flop. This does not exclude arbitrary nonnormal type-III targets: the [length-three example](general-type-iii-singularity-correction.md) does not have the semismooth local structure required above. The numerical necessity does not supply a new contraction morphism in a compact example.

For an ordinary positive-incidence flop with \(E\) smooth along its center, the loss can be seen directly. On the common blowup, the old surface is unchanged, and its finite map to the new surface has

\[
\nu^*K_{E^+}=K_E+eC,\qquad
\deg(C\to C^+)=e+1.
\tag{HC20}
\]

The conductor divisor upstairs is \(eC\). For \(e\ge2\), its coefficient exceeds one, so the new boundary is not log canonical. Formula (HC20) concerns this ordinary local model; it is not being substituted for the general-center proof above.

## A transported ruling gives a real budget

Choose a covering family of complete curves on one \(E_0\), for example its conic fibers, and transport its general member through the successive birational surface maps. Let \(\gamma_j\) be its marked integral numerical class on \(X_j\). The family continues to cover \(E_j\), so closed movability gives

\[
p_j=D_j\gamma_j\ge0.
\]

For a directed step, common-resolution negativity gives

\[
p_X^*D_j-q_X^*D_{j+1}\ge0.
\]

A general member of the covering family is not contained in this exceptional divisor. Intersecting with its strict transform shows \(p_{j+1}\le p_j\). Classes which descend to the common flop contraction have equal pairing with the two curves. Consequently, with the primitive integral wall-functional convention,

\[
\gamma_{j+1}=\gamma_j+u_j\beta_j,\qquad
u_j\in\mathbb Z_{\ge0},\qquad
p_j-p_{j+1}=u_ja_j.
\tag{HC21}
\]

Hence

\[
\boxed{\sum_j u_ja_j\le p_0.}
\tag{HC22}
\]

At an ordinary first escape from a normal conic surface, a general fiber meets the center at \(m\) smooth transverse points, counted with multiplicity. Using the actual curve class, the drop is \(ma\). In particular, two-sided closed movability gives

\[
0<a\le\frac p m.
\tag{HC23}
\]

This budget continues to make sense after the divisor has lost its contraction. The transported family need not be the ruling of a later type-III contraction. If it is that ruling at cofinally many stages, (HC2) makes its limiting degree zero, so equality holds in (HC22).

More generally, restriction of the common-resolution inequality to a common resolution of the boundary normalizations gives

\[
p_S^*(\nu_j^*D_j)-q_S^*(\nu_{j+1}^*D_{j+1})\ge0.
\tag{HC24}
\]

After a compatible generic trivialization, this is a decreasing sequence of real Cartier b-divisors on the fixed function field of the prime. It is an actual monotonicity statement across changing targets. Its real coefficients \(a_j\) may tend to zero, and new surface valuations may enter its support. Neither (HC22) nor (HC24) is a discrete descending invariant.

## A fixed normalization can acquire arbitrarily many blowups

The following construction isolates the missing nonnormal datum. It is local, varies the prime, and does not satisfy the compact finite-birational-group hypotheses of the global tail.

Let

\[
X=\operatorname{Tot}_{\mathbb P^1}\bigl(\mathcal O(-1)^{\oplus2}\bigr),\qquad
S=\operatorname{Tot}_{\mathbb P^1}\mathcal O(-2),
\]

with zero sections \(C\subset X\) and \(\gamma\subset S\). The curve \(C\) has the ordinary flop. For \(n\ge2\), put

\[
a=s,\quad c=t,\quad b=s^{2n-1},\quad d_0=t^{2n-1},\quad
\Delta=ad_0-bc
\]

in homogeneous base coordinates \([s:t]\), and define

\[
\nu_n:S\longrightarrow X,\qquad
x=az+bz^n,\qquad y=cz+d_0z^n.
\tag{HC25}
\]

The coefficient degrees make these global bundle expressions. The map is finite: locally one of \(b,d_0\) is a unit, so a monic degree-\(n\) equation makes \(z\) integral over the image algebra. It is generically birational because

\[
z=\frac{d_0x-by}{\Delta}.
\]

Its image is the prime Cartier divisor

\[
E_n:\quad
(d_0x-by)^n+\Delta^{n-1}(cx-ay)=0.
\tag{HC26}
\]

The equation has no vertical factor and is a section of \(\pi^*\mathcal O(M)\), where

\[
M=2n(n-1),\qquad E_nC=M.
\tag{HC27}
\]

Thus every \(E_n\) has the same smooth normalization \(S\), and the same lifted zero section of square \(-2\), while its incidence tends to infinity.

The pullback of the flop ideal is

\[
I_C\mathcal O_S
=z\bigl(a+bz^{n-1},\ c+d_0z^{n-1}\bigr).
\tag{HC28}
\]

Its invertible factor is the zero section. The residual ideal has exactly \(M\) distinct reduced base points away from that section. Indeed,

\[
\Delta=st\bigl(t^{2n-2}-s^{2n-2}\bigr)
\]

has \(2n\) simple zeros, each giving \(n-1\) distinct nonzero solutions of the two residual equations; their Jacobian has full rank because the zero of \(\Delta\) is simple.

The normalized common surface graph is therefore \(S'=\operatorname{Bl}_{M\text{ points}}S\). The strict zero section maps isomorphically to \(C^+\) by \([a:c]=[s:t]\). Every new exceptional curve also maps isomorphically to \(C^+\), since its base ideal is a reduced maximal ideal. All other fibers are finite. Thus \(S'\to E_n^+\) is proper, birational and quasi-finite, hence finite, proving

\[
\boxed{
\operatorname{Norm}(E_n^+)
=\operatorname{Bl}_{2n(n-1)\text{ points}}S.
}
\tag{HC29}
\]

Both flop centers are contained in the corresponding prime, so the complements of those primes are isomorphic. Containment and a fixed initial normalization do not prevent new normalization valuations.

For an ordinary flop in general, write on a smooth normalization

\[
I_C\mathcal O_S=\mathcal O_S(-B_0)\mathcal J,
\]

with \(\mathcal J\) supported at finitely many points. The normalized surface graph is the normalized blowup of \(\mathcal J\): this follows from the Rees algebra after removing the invertible factor and taking the component dominating the surface. The algebraic base-change description is [Stacks Project, Lemma 10.70.3](https://stacks.math.columbia.edu/tag/052P). Thus control of the residual base ideals is extra information beyond the finite list of ambient crepant prime valuations.

The conductor also prevents a reduction to bounded negativity on a fixed normalization. For a Gorenstein prime and smooth normalization, [Reid, *Nonnormal del Pezzo surfaces*, Proposition 2.3](https://arxiv.org/pdf/alg-geom/9404002#page=8), gives

\[
\nu^*K_E=K_S+B_{\mathrm{cond}}.
\]

If a smooth rational \(\gamma\) maps isomorphically to \(C\), then

\[
EC=-2-\gamma^2+B_{\mathrm{cond}}\gamma.
\tag{HC30}
\]

In (HC25), the conductor is

\[
B_{\mathrm{cond}}=(n-1)\sum_{\Delta(q)=0}S_q.
\]

The normalization is an isomorphism away from these fibers; at their generic points the surface has an ordinary \(n\)-branch transverse singularity after separable residue-field extension. Hence the displayed coefficient is \(n-1\). Formula (HC30) recovers \(E_nC=2n(n-1)\) with \(\gamma^2=-2\). The growing term is the conductor intersection.

## The same crepant valuation can give incomparable targets

There is a separate local obstruction to a target order by morphism domination. Take height-one lattice rays

\[
w_0=(0,0,1),\quad w_1=(1,0,1),\quad w_2=(0,1,1),\quad
w_3=(-1,1,1),\quad w_4=(0,-1,1).
\tag{HC31}
\]

The smooth star subdivision has cones \((012),(023),(034),(041)\), and its compact divisor is \(E\simeq\mathbb F_1\). Flopping the edge \((02)\), its negative section, replaces the first two cones by \((123),(013)\) and gives \(E^+\simeq\mathbb P^2\). This is the familiar local surface flop in [Diaconescu–Hua–Soibelman, Section 4.3](https://archive.intlpress.com/site/pub/files/_fulltext/journals/cntp/2012/0006/0003/CNTP-2012-0006-0003-a001.pdf#page=56).

Contracting \(w_0\) on the two sides gives the canonical Q-factorial fans

\[
T:\ (124),(234),\qquad
T^+:\ (123),(134).
\tag{HC32}
\]

In \(T\), the equality \(2w_0=w_2+w_4\) locates the exceptional valuation over the transverse \(A_1\) curve. In \(T^+\), the equality \(3w_0=w_1+w_3+w_4\) locates it over the scalar \(\mu_3\) point. The displayed smooth resolutions extract only \(w_0\); every further divisor over their smooth sources has positive discrepancy. Thus the exceptional discrepancy-zero valuation is the same unique valuation on both sides.

The opposite diagonals in (HC32) prevent either marked fan from refining the other. Hence neither marked target admits a morphism to the other. The example is projective over a common affine coarsening, so it leaves a common-coarsening strategy available. It shows that the fixed crepant valuation alone does not supply the required target order.

## Remaining global mechanism

The actual normal-conic stage is now more constrained: any contained horizontal escape consumes a square or Chern budget relative to its positive fiber degree, and repeated stages force that degree to zero. Positive contained incidence loses normal type-III contractibility. A return to the classical nonnormal conic sector requires the numerical geometry in (HC19); other nonnormal type-III targets remain outside that argument.

Finite birational group provides the fixed finite prime support, but has not bounded the marked ruling classes whose positive \(D\)-degrees approach zero. Once nonnormality appears, neither the normalization function field, the self-intersection of a lifted rational curve, nor the list of crepant ambient prime valuations controls conductor intersections or the residual base ideals in (HC28).

The decreasing b-divisor and transported-family budget are genuine mechanisms across a change of target. Their remaining defect is precise: they permit new surface valuations with arbitrarily small positive real coefficients. A discrete bound on this valuation growth, a lower bound for the relevant positive ruling degree, or a compatible common contraction structure would strengthen them to termination. None has been deduced from finite \(\operatorname{Bir}(X)\) and the Chern-negligible sparse-wall estimates alone.
