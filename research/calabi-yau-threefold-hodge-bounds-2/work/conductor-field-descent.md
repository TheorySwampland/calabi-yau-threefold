# Contact at the orbit divisor and the field-descent gate

Date: 2026-10-28. Status: new global contact lemma, a bounded ordinary-point sector, and production of a rational curve in the remaining general-type branch, with complete derivations below; pending separate mathematical review. This continues the unit at commit 876fc24. The argument does not assume that the orbit divisor is normal, has rational singularities, or carries a descended double-plane involution.

## Result

Let $X$ be a strict smooth projective Calabi–Yau threefold, let $F=\mathbf C(X)$, and let $K\subset F$ be a non-Galois cubic subfield with a rationally connected projective model. Let $L/K$ be its $S_3$ normal closure. Write

$$
q:Z=\operatorname{Norm}_{L}(X)\longrightarrow X,
\qquad
q_*\mathcal O_Z=\mathcal O_X\oplus N^{-1},
\qquad B\in|2N|
\tag{1}
$$

for the normal double cover of the source and its reduced branch.

Assume $B$ is smooth away from a **nonempty finite set of ordinary non-klt points** $p_i$. Their tangent plane curves are smooth. Let

$$
r_i=\lfloor m_i/2\rfloor,\qquad
a_i=r_i-2>0,\qquad
\pi:W=\operatorname{Bl}_{\{p_i\}}X\longrightarrow X,
\qquad
A=\pi^*N-\sum_i a_iE_i,
\tag{2}
$$

where $m_i$ is the branch multiplicity and $E_i\simeq\mathbf P^2$.

**Theorem A.** Suppose $A$ is nef and at least one of the following conditions holds.

* At least one $m_i$ is even.
* The half-branch line bundle $N$ is ample.

Then

$$
\boxed{1\le\kappa(L)\le2.}
\tag{3}
$$

A smooth projective Calabi–Yau flop model of $X$ therefore admits a fibration, and these sources have a uniform Hodge bound.

The first alternative includes every ordinary even non-klt multiplicity $m_i\ge6$, without an ampleness or Picard-number assumption on $X$. The second includes all parities. In particular, on a Picard-one source the corrected adjoint $A$ must be non-nef: $N$ is ample, while a smooth Calabi–Yau flop model of Picard number one cannot be fibred.

**Theorem B.** In the same ordinary-point setup, suppose $N$ is ample and $\kappa(L)=3$. There is an actual integral rational curve $C\subset B$ through at least one $p_i$ such that

$$
\boxed{
0<
\sum_i a_i\operatorname{mult}_{p_i}C-N\cdot C
\le6.
}
\tag{4}
$$

Its strict transform spans a negative extremal ray for the projective klt half-branch pair on $W$. This gives a first projective minimal-model operation. It does not yet identify that operation with a smooth source flop or a new rationally connected subfield.

The new step is a global contact identity along the produced orbit divisor. It rules out the putative nonnormal or nonrational escape under the hypotheses of Theorem A, without bounding the conductor correction and without extending the surface involution.

## A contact lemma that does not require normality

Choose conjugate source volume forms $\Omega_1,\Omega_2,\Omega_3$ on a smooth model of $L$, normalized so that

$$
\Omega_1+\Omega_2+\Omega_3=0.
\tag{5}
$$

The stabilizer $H=\operatorname{Gal}(L/F)$ fixes $\Omega_1$ and exchanges the other two forms. Let $\eta=\Omega_2-\Omega_3$. A canonical form on a resolution pushes to the dualizing sheaf of normal Gorenstein $Z$. The anti-invariant summand of $q_*\omega_Z$ is $N$. Hence there is an actual global section

$$
s\in H^0(X,N)
$$

such that, in local square-root coordinates $y^2=b$ for the branch section,

$$
\eta=s\,\frac{\Omega_1}{y},
\qquad
t=\frac{\eta}{\Omega_1}=\frac{s}{y}.
\tag{6}
$$

No global jet-generation or branch-perturbation assumption is involved.

Suppose a pair of $H$-exchanged unramified primes above a source prime divisor $D\subset X$ has the following volume-form orders: $\Omega_1$ has order zero at both, and $\Omega_2$ has order $c\ge2$ at one of them. Equation (5) makes $\Omega_3$ a unit there. At the conjugate prime their roles are exchanged.

The identity

$$
\boxed{
b-s^2
=
4b\,\frac{\Omega_2\Omega_3}{\Omega_1^2}
}
\tag{7}
$$

then gives

$$
\operatorname{ord}_D(b-s^2)=c.
\tag{8}
$$

The branch section $b$ is a unit at the generic point of $D$, because these primes are unramified and exchanged. Thus $s|_D$ is nonzero. Since $X$ is smooth, $D$ is Cartier; if $d_D$ is its defining section, (8) is the global factorization

$$
b=s^2+d_D^{\,c}u,
\qquad
u\in H^0\!\left(X,N^2(-cD)\right).
\tag{9}
$$

This factorization remains valid when $D$ is nonnormal or has nonrational singularities.

At a point with $s=d_D=0$, differentiating (9) gives $db=0$, because $c\ge2$. Consequently

$$
D\cap(s=0)\subseteq\operatorname{Sing}(B).
\tag{10}
$$

If $\operatorname{Sing}(B)$ is finite, the nonzero section $s|_D$ has no zero at all. Indeed, a nonzero section of a line bundle on an integral surface has either empty zero set or a Cartier zero divisor with a curve in its support. Equation (10) excludes the latter. We have proved

$$
\boxed{N|_D\simeq\mathcal O_D.}
\tag{11}
$$

This is stronger than saying that $b|_D$ is a square on the normalization. It is forced by a globally defined canonical section and an order at least two in the ambient smooth source.

If $N$ is ample, (11) is already impossible for a projective prime divisor. If $N$ is nef and big, it gives the different contradiction described next whenever $D$ is not uniruled.

## A nef-and-big half-branch cannot contract a non-uniruled orbit divisor

Suppose $N$ is nef and big. Semiampleness gives its connected contraction

$$
f_N:X\longrightarrow V=\operatorname{Proj}R(X,N).
\tag{12}
$$

The map is projective and birational. Every prime of $V$ is represented on $X$, so the nowhere-zero source form has zero canonical divisor on $V$. Its pullback to a common resolution shows

$$
K_V=0\text{ is Cartier},\qquad V\text{ is canonical}.
\tag{13}
$$

If (11) holds, a sufficiently divisible generated multiple of $N$ maps $D$ to a point. Thus $D$ is an irreducible component of a fibre of (12).

Fibres of a birational morphism over a klt target are rationally chain connected; apply [Hacon–McKernan, *On Shokurov's rational connectedness conjecture*, Corollary 1.6](https://arxiv.org/pdf/math/0504330) to (13). A rational chain through a general point of the two-dimensional component $D$ must start with a rational curve contained in $D$, since that point lies on no other fibre component. It follows that $D$ is uniruled.

Therefore

$$
\boxed{
N\text{ nef and big},\quad
\operatorname{Sing}(B)\text{ finite}
\quad\Longrightarrow\quad
\text{a contact divisor as in (8) cannot be non-uniruled}.
}
\tag{14}
$$

No smoothness or normality of $D$ enters. In particular (14) excludes both a K3 function field and a general-type double-plane function field.

## Producing the contact divisor on the canonical model

Assume, towards the general-type branch of Theorem A, that $A$ is nef and big. Let $q_1:Y_1\to W$ be the normalized double cover. Its branch is

$$
B_1+\sum_{m_i\text{ odd}}E_i,
$$

a simple-normal-crossing divisor with coefficients one and at most two components through a point. The cover is canonical, with transverse $A_1$ singularities at the odd crossings, and

$$
K_{Y_1}=q_1^*A.
\tag{15}
$$

The canonical contraction

$$
c:Y_1\longrightarrow Y_{\mathrm{can}}
$$

is projective. Its target carries the regular $S_3$ action on the canonical ring of $L$. Every exceptional prime $P_i$ above a point-blowup plane survives as a divisor on the canonical model, because

$$
A|_{E_i}=a_i\mathcal O_{\mathbf P^2}(1),\qquad a_i>0.
\tag{16}
$$

All primes on $Y_{\mathrm{can}}$ have strict transforms on $Y_1$. Every prime of $Y_1$ exceptional over the original $X$ is one of these $P_i$, and all the $P_i$ are individually $H$-stable.

### Even points, including multiplicity six

Let $m_i=2r\ge6$. The exceptional $P=P_i$ is a smooth double plane with polarization $J$ and

$$
K_P=(r-3)J,\qquad K_{Y_1}|_P=(r-2)J.
\tag{17}
$$

The restriction $c|_P$ is finite and birational onto its image, so $P$ is the normalization of that image.

The valuation stabilizer is $H$, not all of $S_3$. For $r\ge4$, the canonical map of $P$ is its double-plane map followed by a Veronese embedding. Its canonical involution is central in its automorphism group. A full $S_3$ stabilizer would act faithfully on $P$, since tame inertia is central and the centre of $S_3$ is trivial, contradicting this centrality.

For $r=3$, $P$ is K3. A full stabilizer would act regularly on the normalization $P$ and preserve the pullback of a Cartier multiple of $K_{Y_{\mathrm{can}}}$, which is a positive multiple of $J$ by (17). The Picard group of a K3 surface is torsion-free, so it preserves $J$. The complete system $|J|$ is the double-plane map, whose deck subgroup would then be normal in the faithful $S_3$ action. This is again impossible.

Thus the valuation has an orbit of length three. The other two canonical-model primes are exchanged by $H$. Their strict transforms cannot be any of the source-exceptional $P_i$, since the latter are individually $H$-stable. They are therefore represented by a source prime divisor $D\subset X$ and are unramified.

The residue field of $D$ is the field of $P$. It is non-uniruled: K3 when $r=3$, and general type when $r\ge4$. At the chosen point valuation, the source form $\Omega_1$ has order two, because the cover is unramified above the point-blowup valuation of log discrepancy three. Conjugation gives order two for one of $\Omega_2,\Omega_3$ at each represented mate. Thus the contact lemma applies with

$$
c=2.
\tag{18}
$$

This produces the actual divisor used in (14), rather than assuming that a prescribed double plane embeds smoothly in $X$.

### Odd points

Let $m_i=2r+1\ge7$. The exceptional reduced prime is $\mathbf P^2$, and $H$ fixes it pointwise. Its inertia group contains $H$ and is cyclic, hence equals $H$; the decomposition group is also $H$, since a transposition is self-normalizing in $S_3$.

Its orbit has length three. As above, the other two canonical-model primes are $H$-exchanged and cannot be exceptional over $X$. They produce a represented source divisor $D$.

At the point valuation the source form has order

$$
2\cdot3-1=5,
$$

because the cover is ramified of degree two above that valuation. The contact lemma therefore applies with

$$
c=5.
\tag{19}
$$

Here the residue divisor is birational to $\mathbf P^2$, so uniruledness alone gives no contradiction. Amplitude of $N$, however, contradicts (11) directly.

## Completion of the bounded-sector theorem

If $A$ is nef and big, then $N$ is nef and big. For any curve on $X$, its strict transform satisfies

$$
N\cdot C
=
A\cdot\widetilde C+\sum_i a_iE_i\cdot\widetilde C
\ge0.
$$

Also $\pi^*N=A+\sum_i a_iE_i$ is big. Thus the nef-and-big argument (14) applies automatically in the even-point case. Equations (18) and (14) exclude $\kappa(L)=3$ whenever an even point is present. If $N$ is ample, equations (18)–(19) exclude it for every parity.

It remains to justify the lower bound in (3). The three conjugate volume forms span a two-dimensional standard representation, so two of them have nonconstant ratio. Their symmetric products already give a canonical subsystem of Iitaka dimension at least one. Hence

$$
\kappa(L)\ge1.
$$

By (15), a nef $A$ with $\kappa(L)=3$ would be big. The preceding contradictions therefore prove (3). The [positive nonmaximal normal-closure theorem](non-general-type-normal-closure.md#positive-nonmaximal-kodaira-dimension) now gives a fibred smooth projective Calabi–Yau flop model of $X$, and the established fibred boundedness theorem bounds its Hodge sum uniformly.

If $\rho(X)=1$, the nonzero effective branch makes $N$ ample numerically. A smooth Calabi–Yau flop model has the same Picard number, whereas a genuine positive-dimensional fibration has a nonzero nef nonbig pullback class and hence cannot have Picard number one. This proves the Picard-one corollary.

This argument resolves the conductor gate in the stated nef corrected-adjoint sector by excluding the offending divisor. It neither assumes nor proves that its double-plane involution preserves a conductor or extends to $F$.

## A rational branch curve in the remaining general-type case

Suppose $N$ is ample and $\kappa(L)=3$. Equation (15) makes $A$ big. Theorem A shows that it is not nef.

On the smooth projective blowup $W$, put

$$
\Delta=\frac12\left(B_1+\sum_{m_i\text{ odd}}E_i\right).
$$

This is a simple-normal-crossing klt boundary, and

$$
K_W+\Delta\sim_{\mathbf Q}A.
\tag{20}
$$

The cone and contraction theorem supplies a rational curve $\widetilde C$ on an $A$-negative extremal ray, with

$$
0<-A\cdot\widetilde C\le6.
\tag{21}
$$

The dimension-three length bound is the usual $2\dim W$ bound; see [Chen–Di Cerbo–Han–Jiang–Svaldi, Theorem 2.2](https://arxiv.org/pdf/1804.09127), quoting Kawamata.

Equation (16) rules out containment in an exceptional plane. Its image $C=\pi(\widetilde C)$ is an integral rational curve on $X$. Since $\widetilde C$ is its strict transform,

$$
-A\cdot\widetilde C
=
\sum_i a_i\operatorname{mult}_{p_i}C-N\cdot C.
\tag{22}
$$

If $C$ were not contained in $B$, local intersection multiplicities would give

$$
2N\cdot C=B\cdot C
\ge\sum_i m_i\operatorname{mult}_{p_i}C,
$$

which contradicts (22), because $m_i/2>a_i$. Thus $C\subset B$. Since $N$ is ample, the strict inequality in (22) also forces $C$ to pass through at least one bad point. Equations (21)–(22) prove Theorem B.

The contraction is an actual projective operation for the resolved half-branch pair. Its effect on the original smooth Calabi–Yau model is not yet identified: it may contract or flip geometry that is not a crepant source flop. No decrease of the rationally connected covering degree or proof of canonical normalization is inferred merely from the existence of this ray.

## Remaining gate

The global contact identity removes the possibility that nonnormality or nonrational singularities of the orbit divisor alone evade the nef corrected-adjoint argument. It yields a bounded fibred sector and, in the ample general-type remainder, an actual rational curve and negative extremal operation.

What remains is to show that the operation in (20)–(22) leads to an eligible source or lower field with controlled defect, or to bound the Hodge contribution without completing that operation. Nonordinary branch singularities may also prevent the canonical ordinary-point model used here from existing. Neither issue is settled in this note, and the unrestricted Hodge-bound proposition remains unresolved.
