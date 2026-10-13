# A uniform direction bound for projective faces of the rigid quotient

Date: 2026-10-14. Status: new geometric deduction, pending independent review. The bound concerns the infinite family of rational curves obtained from invariant elliptic curves, with an arbitrary projective small contraction on the original quotient resolution. It is not a classification of all rational curves or all flopped models.

## Result

Put $\mathcal O=\mathbf Z[\zeta]$, $\pi=1-\zeta$, $A=(\mathbf C/\mathcal O)^3$, and let $Z$ be the smooth crepant resolution of $A/\langle\zeta\rangle$. An elliptic direction is a primitive vector $v\in\mathcal O^3$ modulo the six units of $\mathcal O$. Each direction gives nine $\zeta$-invariant elliptic translates on $A$ and hence nine rational curves on $Z$.

**Proposition.** Let $H$ be a big nef Cartier divisor defining a projective small contraction of $Z$. For each reduction direction in $\mathbf P^2(\mathbf F_3)$, at most twenty-one elliptic directions can contribute an $H$-trivial rational curve. Consequently the exceptional locus contains at most

$$
13\cdot21=273
$$

such directions and at most

$$
\boxed{9\cdot13\cdot21=2457}
\tag{1}
$$

of these elliptic-derived rational curves. The bounds are independent of $H$ and of the integral size of the direction vectors. No sharpness assertion is made.

The proof gives an injection of the contracted directions of any one reduction type into $\mathbf P^2(\mathbf F_4)$. This controls an infinite geometric curve family, rather than just enumerating the twenty-seven coordinate curves.

## Geometric input

Write $P=A[\pi]\simeq\mathbf F_3^3$, $\beta:\widetilde A=\operatorname{Bl}_P A\to A$, and $q:\widetilde A\to Z$ for the quotient map. Its exceptional planes $E_p$ map isomorphically to the exceptional planes $B_p\subset Z$.

The quotient construction, coordinate curves, and their normal bundles are given in [Filippini–Garbagnati, *A rigid Calabi–Yau 3-fold*, §1 and §4](https://arxiv.org/pdf/1102.1854). Every primitive vector $v\in\mathcal O^3$ extends to an $\mathcal O$-basis, so an element of $\operatorname{GL}_3(\mathcal O)$ carries its elliptic subtorus $E_v$ to a coordinate subtorus. These automorphisms and translations by $P$ lift to $Z$.

A translate of $E_v$ is $\zeta$-invariant precisely when its image in $A/E_v$ is fixed by $\zeta$. There are $3^2=9$ such translates. Each contains exactly three points of $P$, forming an affine line

$$
\ell\subset\mathbf F_3^3
$$

in the direction of the nonzero reduction $\bar v\in\mathbf F_3^3$. Here primitiveness ensures $v\notin\pi\mathcal O^3$. The assertion that these translates contain fixed points also follows directly from the exact sequence of $\pi$-torsion for $E_v\subset A$: multiplication by $\pi$ is surjective on $E_v$.

The quotient of each invariant translate is a rational curve. Its strict transform $C_{v,\ell}\subset Z$ is a smooth $(-1,-1)$ curve by the lifted automorphisms just described. Different directions may yield curves that intersect; no simultaneous contraction is assumed in listing them.

## Polarization inequality

Since the contraction defined by $H$ is small, its restriction to each $B_p\simeq\mathbf P^2$ has positive degree, say $b_p>0$. The Picard decomposition of the blowup gives a line bundle $L$ on $A$ with

$$
q^*H=\beta^*L-\sum_{p\in P}b_pE_p.
\tag{2}
$$

The line bundle $L$ is ample. Indeed, translating any curve on $A$ away from the finite set $P$ shows that $L$ is nef. Equation (2) shows that $\beta^*L$ is the sum of the big divisor $q^*H$ and an effective divisor, so $L$ is also big. A big nef line bundle on an abelian variety is ample; equivalently, its semipositive Hermitian form has positive determinant and is positive definite.

Let

$$
Q(v)=\deg(L|_{E_v})
$$

for a primitive vector, and extend this expression to all $v\in\mathcal O^3$ using the positive definite Hermitian form of $L$. Thus $Q(av)=|a|^2Q(v)$ for $a\in\mathcal O$. The Hermitian description in this particular threefold is also made explicit in §2 of Filippini–Garbagnati.

The strict transform of an invariant elliptic translate maps with degree three to $C_{v,\ell}$ and meets each of the three relevant exceptional planes once. Therefore (2) gives

$$
3H\cdot C_{v,\ell}=Q(v)-\sum_{p\in\ell}b_p.
\tag{3}
$$

Fix an affine line $\ell$, write $b(\ell)=\sum_{p\in\ell}b_p$, and suppose $C_{v,\ell}$ is contracted. Nefness and (3) imply

$$
Q(v)=b(\ell)\le Q(u)
\tag{4}
$$

for every primitive $u$ whose reduction spans the direction of $\ell$.

In fact (4) holds for every vector $w$ in the nonzero coset $v+\pi\mathcal O^3$. Write $w=au$ with $u$ primitive. Since $w$ has nonzero reduction, $a$ is prime to $\pi$; its residue is $1$ or $-1$. The reduction of $u$ therefore spans the same direction, and

$$
Q(w)=|a|^2Q(u)\ge Q(u)\ge b(\ell).
$$

Thus every contracted vector is a shortest vector in its prescribed nonzero $\pi$-coset. Moreover every shortest vector in that coset is primitive: otherwise its primitive part, multiplied by a sign to restore the chosen residue, would have strictly smaller norm.

## Finite-field injection

Fix a nonzero $\bar v\in\mathbf F_3^3$. Let $\mathcal M$ be the set of shortest vectors in the coset $v+\pi\mathcal O^3$. It is stable under multiplication by $\zeta$ because $\zeta\equiv1\pmod\pi$. Each elliptic direction with this projective reduction has exactly three representatives in this coset, differing by powers of $\zeta$.

Since every vector in $\mathcal M$ is primitive, its image in

$$
(\mathcal O/2\mathcal O)^3\simeq\mathbf F_4^3
$$

is nonzero. The three units $1,\zeta,\zeta^2$ reduce to $\mathbf F_4^\times$. Reduction therefore gives a map

$$
\mathcal M/\langle\zeta\rangle\longrightarrow\mathbf P^2(\mathbf F_4).
\tag{5}
$$

This map is injective. If two vectors have the same projective reduction, multiply one by a power of $\zeta$ to arrange $v\equiv w\pmod{2\mathcal O^3}$. Both still belong to the same $\pi$-coset. Since $2$ and $\pi$ are relatively prime,

$$
v-w\in2\pi\mathcal O^3,
$$

and the midpoint $(v+w)/2$ lies in that same $\pi$-coset. Unless $v=w$, positive definiteness gives

$$
Q\!\left(\frac{v+w}{2}\right)
=\frac{Q(v)+Q(w)}2-\frac{Q(v-w)}4
<Q(v),
$$

contradicting minimality. Hence (5) is injective, giving $\#(\mathcal M/\langle\zeta\rangle)\le\#\mathbf P^2(\mathbf F_4)=21$.

There are thirteen projective reduction directions in $\mathbf F_3^3$ and nine invariant translates per elliptic direction. This proves (1).

## Isogeny base change

Equivariant isogenies do not create new scalar-quotient Calabi–Yau sources. If $A'=\mathbf C^3/\Lambda$ admits scalar multiplication by $\zeta$, then $\Lambda$ is a torsion-free rank-three module over the Eisenstein PID $\mathcal O$, hence is free. An $\mathcal O$-basis is complex-linearly independent because $\Lambda$ spans $\mathbf C^3$ over $\mathbf R$. Thus

$$
(A',\zeta)\simeq(E_\zeta^3,\zeta).
$$

There are always $|\Lambda/\pi\Lambda|=27$ fixed points. An affine scalar action is conjugate to this action by a translation because $1-\zeta$ is an isogeny. Dividing first by a finite translation subgroup merely changes the Eisenstein lattice and gives the same conclusion.

There is a more precise obstruction to pulling back a fixed resolution along an isogeny. Let $\psi:A'\to A$ be a $\zeta$-equivariant isogeny of degree $d$, and let $Y'=A'/\langle\zeta\rangle\to Y=A/\langle\zeta\rangle$ be its quotient map. Among the $27d$ preimages on $A'$ of the fixed-point set of $A$, exactly twenty-seven are fixed points of $\zeta$. The remaining points form

$$
9(d-1)
$$

free orbits, hence give smooth points of $Y'$ lying over quotient singularities of $Y$.

At each source quotient singularity, the map to the target quotient is locally an isomorphism. At each of these additional smooth points, its local form is $\mathbf C^3\to\mathbf C^3/\mu_3$. The resolution of the latter quotient is the contraction of the zero section in $\operatorname{Tot}\mathcal O_{\mathbf P^2}(-3)$. The normalization of the dominant component of its pullback to $\mathbf C^3$ is

$$
\operatorname{Tot}\mathcal O_{\mathbf P^2}(-1)
=\operatorname{Bl}_0\mathbf C^3.
$$

Indeed, the map on line-bundle fibers is $t\mapsto t^3$, and away from the zero section it is the required base change. It is finite over that component and has a normal source, giving the normalization.

Consequently the normalized dominant pullback of $Z\to Y$ is the crepant resolution $Z'$ of $Y'$ blown up at exactly $9(d-1)$ smooth points. Its Picard number is $36+9(d-1)$, but its canonical divisor is

$$
K=2\sum_{a=1}^{9(d-1)}E_a,
\tag{6}
$$

where $E_a$ are the new blowup planes. The apparent unbounded Picard growth is therefore outside the Calabi–Yau category. Contracting those planes returns the same rigid quotient resolution with Hodge pair $(36,0)$.

## Circuit scope

The source $Z$ is rigid, since $h^{2,1}(Z)=0$, and is simply connected by [Oguiso–Sakurai, Theorem 3.4(2-0)](https://arxiv.org/pdf/math/9909175#page=26). Thus it has neither nontrivial small deformations nor nontrivial connected finite étale covers. This is distinct from the quotient isogeny base change in (6), which introduces noncrepant blowups.

The source $Z$ and all its smooth projective flop models have Picard number thirty-six. A projective small contraction from any such model has exceptional rank $r\le35$, since its projective target has a nonzero ample class. If all its $N$ nodes smooth, the full-support relation criterion gives $N\ge r+1$. Thus

$$
2r-N\le34,
\qquad
N\le36\quad\text{for a minimal relation circuit}.
$$

These rank bounds apply to all exceptional curves on those models. The stronger geometric count (1) instead applies only to the elliptic-derived family on the original $Z$; curves whose inverse images on $A$ have higher genus and curves on arbitrary flop models have not been counted. None of these statements gives a uniform circuit bound for arbitrary Calabi–Yau threefolds.

For an actual larger projective circuit in the original coordinate configuration, see [rigid-quotient-eighteen-node-circuit.md](rigid-quotient-eighteen-node-circuit.md). The noneffective Chern-null branch is independently excluded on the original quotient and along divisor-trivial flop chains by [chern-null-nef-effectivity-on-abelian-model.md](chern-null-nef-effectivity-on-abelian-model.md).
