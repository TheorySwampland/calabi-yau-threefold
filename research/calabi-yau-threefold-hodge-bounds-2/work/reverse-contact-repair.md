# Projective repair of reverse cubic contact

Date: 2026-10-28. Starting state: `bd9e8da`. Status: new global ordinary-curve exclusion and an actual model produced by quadruple contact, with proofs below; pending separate mathematical review. The earlier parity and coprime-jet theorems are used as established. No arbitrary local realization is substituted for the projective source geometry.

## Setting and result

Keep the non-Galois cubic inclusion $R\subset F=\mathbf C(X)$ over a rationally connected field, where $X$ is a strict smooth projective Calabi–Yau threefold. Let $L/R$ be its $S_3$ normal closure, and write the original double normalization as

$$
q:Z=\operatorname{Norm}_L(X)\to X,
\qquad q_*\mathcal O_Z=\mathcal O_X\oplus N^{-1},
\qquad b\in H^0(X,N^2),\quad B=(b=0)\text{ reduced}.
$$

The actual standard anti-invariant form gives $s\in H^0(X,N)$ as in [reverse-branch-production.md](reverse-branch-production.md). That note identifies reverse type B with source curves satisfying

$$
\operatorname{ord}_C b=2\operatorname{ord}_C s+3,
\tag{1}
$$

and supplies a represented ruled prime $D\subset X$ with

$$
\boxed{b-s^2=d_D^3h,\qquad s|_D\ne0,\qquad h|_D\ne0.}
\tag{2}
$$

The exponent at $D$ is exactly three. The following two results address different global configurations.

**Theorem A.** Suppose $N$ is ample, $B$ is irreducible, and its singularities have the following global ordinary-curve resolution. There are disjoint smooth connected projective curves $C_i$, with multiplicities $m_i\ge2$, such that $B$ is smooth away from them and, after their simultaneous blowup,

$$
\pi:W=\operatorname{Bl}_{\coprod C_i}X\to X,
\qquad \pi^*B=S+\sum_i m_iE_i,
$$

the strict transform $S$ is smooth, meets each exceptional surface transversely, and

$$
\Gamma_i=S\cap E_i\longrightarrow C_i
\tag{3}
$$

is finite étale of degree $m_i$. Then reverse type B is absent. No bound for the multiplicities, genera, or number of ordinary double curves is assumed.

More precisely, there is at most one curve with $m_i\ge3$, and its entire direction cover (3) is connected. The actual normalized cover over $W$ has nef and big Cartier canonical divisor. Every odd $m_i\ge5$ is impossible. Thus a noncanonical original normalization in this class can retain only one even-multiplicity curve of multiplicity at least four, besides ordinary double curves.

If that even high curve is absent, the original $Z$ is canonical and the usual finite cubic quotient theorem bounds the source. In the remaining even case, the absence of reverse type B gives the Hodge and normal-closure-volume bound once an effective residual model is supplied, for example in the proved sector of [cubic-effectivity-production.md](cubic-effectivity-production.md). General effectivity is not asserted.

**Theorem B.** Suppose $N$ is ample and an actual companion $D$ in (2) has a smooth connected projective contact curve

$$
C\subset D\cap(s=0)
$$

along which $B$ has an ordinary quadruple transverse singularity at every point: its degree-four projective normal cone is a finite étale cover of $C$ with four distinct geometric directions. No condition is imposed on branch singularities away from $C$. Then $D$ is normal and

$$
\boxed{
N|_D\simeq\mathcal O_D(2C),\qquad
\operatorname{div}(h|_D)=C,\qquad
3K_D\sim3C.
}
\tag{4}
$$

In particular $D$ is an integral nef and big divisor on the original smooth $X$. Its section ring produces an actual projective crepant contraction

$$
\boxed{f:X\longrightarrow X_D}
\tag{5}
$$

which is an isomorphism near $D$ and whose exceptional image is a finite set of points. The target is canonical with Cartier $K_{X_D}=0$, and $D=f^*D_0$ for an ample Cartier divisor $D_0$ on $X_D$.

There is an effective integral exceptional divisor $E$ supported on that point inventory such that

$$
\boxed{3N\sim6D-E.}
\tag{6}
$$

The exact intersection and volume comparisons are

$$
\boxed{
D^3=g(C)-1,\qquad
ND^2=2(g(C)-1),\qquad
N^2D=4(g(C)-1),\qquad
6D^3<N^3\le8D^3.
}
\tag{7}
$$

Thus this contact produces a strictly smaller integral nef-big class and a canonical polarized point contraction. The genus and the contracted inventory are not bounded here, so (5)–(7) are model production rather than an absolute Hodge bound. In particular the argument does not identify an arbitrary half-branch class with a minimum polarization.

## The projective direction cover of an ordinary curve

First work under Theorem A. Fix an index with $m=m_i\ge3$ and put $C=C_i$, $g=g(C)$. Take a finite étale cover $C'\to C$ which labels all $m$ points of the direction cover. Three of the resulting disjoint sections trivialize the projective-line bundle $E_i\times_C C'$. Every remaining section is constant in this trivialization: a nonconstant morphism from the projective curve $C'$ to $\mathbf P^1$ would meet the three fixed values.

Consequently, for a line bundle $M$ on $C'$,

$$
N_{C/X}|_{C'}\simeq M\oplus M,
\qquad M^2\simeq K_{C'},
\qquad
E_i\times_C C'\simeq C'\times\mathbf P^1.
\tag{8}
$$

Here adjunction on $X$ gives $\det N_{C/X}=K_C$. With the convention $\mathcal O_E(E)=\mathcal O_E(-1)$, its pullback to the product is $M\boxtimes\mathcal O_{\mathbf P^1}(-1)$.

The divisor $\Gamma_i$ becomes a union of constant sections. Restricting $S=\pi^*B-mE_i$ to $E_i$ therefore gives

$$
B|_{C'}\simeq M^m,
\qquad
\boxed{B\cdot C=m(g-1).}
\tag{9}
$$

Since $B\sim2N$ and $N$ is ample, $g>1$. If $m$ is odd, the integrality of $N\cdot C=m(g-1)/2$ additionally makes $g$ odd.

Let $\Gamma_{ij}$ be a connected component of $\Gamma_i$, of degree $e_{ij}$ over $C_i$. Its components after étale labelling are constant sections, so

$$
E_i\cdot\Gamma_{ij}=e_{ij}(g(C_i)-1).
$$

All components of the $\Gamma_i$ are disjoint on the smooth surface $S$. Thus

$$
\boxed{\Gamma_{ij}^2\big|_S=e_{ij}(g(C_i)-1)>0
\qquad(m_i\ge3).}
\tag{10}
$$

Irreducibility of $B$ makes $S$ a connected smooth surface. Two disjoint positive-square curves on such a surface contradict the Hodge index theorem. There can therefore be at most one component in (10), over all indices with $m_i\ge3$. This proves both uniqueness of the high curve and connectedness of its whole degree-$m_i$ direction cover.

The argument deliberately does not assert positivity of every component over an ordinary double curve. Two labelled directions do not trivialize a projective-line bundle, and ordinary double curves remain allowed.

## Global monodromy removes the shared-tangent escape

Suppose reverse type B exists. By the accepted classification, its extracted centre is a curve $C$ with odd multiplicity $m\ge3$ and section order $a=(m-3)/2$. It is the unique high curve found above.

The ample contact argument applied to its represented companion $D$ gives a curve component of $D\cap(s=0)$ in $\operatorname{Sing}(B)$. An ordinary double curve cannot carry cubic contact, by [the small-multiplicity contact obstruction](reverse-branch-production.md#the-small-ordinary-multiplicity-obstruction). Thus the forced contact curve is again $C$.

The direction cover $\Gamma\to C$ is connected and finite étale of degree $m$. Its generic tangent form $b_m$ is therefore irreducible over $\mathbf C(C)$. Since the nonzero actual jet $s_a$ has degree $a<m$, these two initial forms are coprime. The [differentiated-contact theorem](reverse-branch-production.md#a-normal-jet-obstruction-at-arbitrary-odd-multiplicity), applied to the actual gap $m-2a=3$, excludes $D$ containing $C$.

Equivalently, if $e=\operatorname{ord}_C d_D$, that theorem places every tangent direction of $d_D$ in the connected cover $\Gamma$. Galois invariance over $\mathbf C(C)$ then forces $e\ge m$. But the leading cancellation in (2) gives $3e\le m-3$. This is impossible.

This proves the Type-B assertion of Theorem A. The coprimality is produced by the global connected direction cover; it is not imposed as an additional local-jet hypothesis. The same Hodge-index argument prevents a second ordinary quadruple curve from serving as an alternative contact location.

## The ordinary-curve model has nef and big canonical class

Write $m_i=2r_i+\epsilon_i$, with $\epsilon_i\in\{0,1\}$, and set

$$
A=\pi^*N-\sum_i(r_i-1)E_i.
\tag{11}
$$

For $m_i=2$, its restriction to $E_i$ is the pullback of the ample $N|_{C_i}$. For $m_i\ge3$, the étale product description (8) makes $A|_{E_i}$ an exterior tensor product with fibre degree $r_i-1$ and base degree

$$
\left(1+\frac{\epsilon_i}{2}\right)(g(C')-1)>0.
$$

Thus $A|_{E_i}$ is nef, and is ample whenever $r_i\ge2$.

On $S$, put $P=A|_S$. Adjunction gives

$$
\boxed{2P\sim K_S+\sum_i(1+\epsilon_i)\Gamma_i.}
\tag{12}
$$

Every boundary component has positive $P$-degree by the preceding restriction calculation. If there is no high curve, then $A=\pi^*N$ and nefness is immediate. Otherwise let $\Gamma$ be the unique high direction curve. It has positive square, and étale adjunction gives

$$
K_S\cdot\Gamma=\Gamma^2>0.
\tag{13}
$$

A hypothetical $P$-negative extremal ray cannot have negative intersection with the effective boundary in (12), because such a ray would be a boundary component. It is therefore $K_S$-negative. For its ordinary surface contraction:

* A birational ray is a $(-1)$-curve, and (12) gives a negative even integer at least $-1$, which is impossible.
* For a ruling ray, the positive-square $\Gamma$ is horizontal. The boundary has positive integral degree on a general rational fibre. Equation (12) again makes a negative even integer at least $-1$, which is impossible.
* A contraction to a point has Picard number one, inconsistent with a $K_S$-negative ray and the positive pairing (13).

Thus $P$ is nef. Curves in the exceptional surfaces were already treated. Every remaining curve has nonnegative intersection with

$$
A\sim_{\mathbf Q}\frac12S+
\sum_i\left(1+\frac{\epsilon_i}{2}\right)E_i,
\tag{14}
$$

so $A$ is nef globally. If every $r_i=1$, it equals $\pi^*N$ and is big. Otherwise the ample restriction to a high $E_i$ makes $A^2E_i>0$; (14) then gives $A^3>0$. Hence $A$ is always big.

The normalization $Y\to W$ in $L$ has reduced branch $S+\sum_{\epsilon_i=1}E_i$, with only normal-crossing double intersections. It is Gorenstein canonical and

$$
K_Y=q^*A.
\tag{15}
$$

This constructs its nef-big canonical model. If an odd $m_i\ge5$ occurred, the reduced prime above $E_i$ would be fixed pointwise by $H$, and (11) would make its canonical restriction ample. It survives on the canonical model, whose field action is regular. Its stabilizer is exactly $H$, because inertia contains that transposition and is self-normalizing. The other two orbit primes are exchanged by $H$ and cannot be among the individually $H$-stable source-exceptional primes. They are represented on the original $X$.

The source form has order three at the chosen odd curve prime and order zero at the represented orbit mates. This is reverse type B, already excluded. Therefore no odd multiplicity at least five occurs.

When all multiplicities are two or three, blowing up the curves gives crepant half-branch exceptional coefficients $m_i/2-1\le1/2$. The resulting normal-crossing pair is klt. Thus the original double normalization is canonical; its ample canonical bundle makes it the canonical model, with regular $S_3$ action and the actual finite cubic source quotient. This is the stated unconditional bounded subcase. For a remaining even high curve, use the effective-model and Type-A absorption theorem in its established scope.

## The global geometry of an ordinary quadruple contact

Now use only Theorem B's hypotheses. The ordinary quartic condition and (2) force the normal orders along $C$ to be

$$
\operatorname{ord}_C s=2,
\qquad \operatorname{ord}_C d_D=1,
\qquad \operatorname{ord}_C h=1.
\tag{16}
$$

At every point, the quadratic leading term of $s$ is nonzero on the tangent line of $D$ in the normal plane. Otherwise the quartic tangent form would have a repeated factor. Thus $D$ is smooth along all of $C$, and $s|_D$ has divisor exactly $2C$ on a neighborhood of $C$.

Write

$$
M=N_{C/D},\qquad Q=N_{D/X}|_C,\qquad V=N_{C/X},
\qquad M\otimes Q=K_C.
$$

Restriction of the quadratic term to $M$ is nowhere zero, giving $N|_C\simeq M^2$. Polarizing that quadratic form gives a retraction $V\to M$, so $V\simeq M\oplus Q$. Put $R=M\otimes Q^{-1}$. Completing the square in the actual quadratic normal form writes the quartic as

$$
(z^2+\beta x^2)^2+x^3(\gamma z+\delta x),
\qquad
\beta\in H^0(C,R^2),\quad
\gamma\in H^0(C,R^3),\quad
\delta\in H^0(C,R^4).
\tag{17}
$$

The quartic discriminant is a nowhere-zero section of $R^{12}$. Hence $\deg R=0$, and

$$
\deg M=\deg Q=g(C)-1,
\qquad N\cdot C=2g(C)-2.
\tag{18}
$$

Ampleness makes $g(C)>1$.

Take a resolution $\nu:\widetilde D\to D$ which is an isomorphism near $C$. The pullback of the zero divisor of $s|_D$ has the form $2C+F$ with $F\ge0$ disjoint from $C$. Its line bundle is the nef-big pullback of $N|_D$. Since $N\cdot C=2C^2>0$, the curve $C$ has positive square on $\widetilde D$. If $F\ne0$, then

$$
0\le\nu^*N\cdot F=F^2,
\qquad C\cdot F=0,
$$

contradicting the negative definiteness of the Hodge-index form on $C^\perp$. Thus $F=0$, and $N|_D\simeq\mathcal O_D(2C)$. The curve $C$ is Cartier and ample on $D$. A singular curve of $D$ would meet $C$, where $D$ is smooth. Therefore $D$ has only isolated singularities; as an integral hypersurface in smooth $X$, it is Cohen–Macaulay and hence normal.

Adjunction gives $K_D=D|_D$. Equations (18) imply

$$
(2N-3D)\cdot C=g(C)-1=C^2.
\tag{19}
$$

If $\gamma$ in (17) were zero, $h|_D$ would vanish to order at least two along $C$, contradicting (19), because its remaining effective zero divisor has nonnegative intersection with $C$. Hence $\gamma\ne0$; its degree-zero line bundle is trivial, so $R^3\simeq\mathcal O_C$. The restriction $h|_D$ vanishes exactly once along $C$ everywhere. Its other zero components are disjoint from $C$ and cannot exist because $C$ is ample. Thus $\operatorname{div}(h|_D)=C$.

Combining this with $N|_D=2C$ gives $3K_D\sim3C$. In particular $K_D$ is ample. This proves (4), and also gives an étale cover of degree at most three on which the normal bundle becomes $M\oplus M$ with $M^2=K_C$. The quartic normal double cover then has constant elliptic fibre. This is a normal-cone statement, not an asserted fibration of the whole source.

## The actual point contraction and smaller integral class

For a curve contained in $D$, the degree of $D$ is positive because $D|_D=K_D$ is ample. For every other curve, effectivity gives nonnegative $D$-degree. Thus $D$ is nef, and

$$
D^3=K_D^2=C^2=g(C)-1>0.
$$

It is big. The ordinary basepoint-free theorem produces (5). Every contracted curve has $D$-degree zero and is disjoint from $D$, so the contraction is an isomorphism near $D$.

Let $D_0$ be its image. Away from the finite-contraction issue, a generated multiple of $D$ already makes $D_0$ ample rational Cartier. Its support avoids every exceptional image point. A positive-dimensional exceptional image would meet this ample support, contradicting the isomorphism near $D$. Thus the exceptional image is finite. The divisor $D_0$ is Cartier near its support by that isomorphism, and is locally zero near the remaining image points. Consequently it is ample Cartier globally and $D=f^*D_0$.

Every target prime is represented on smooth $X$. The source volume form has zero divisor on $X_D$, giving Cartier $K_{X_D}=0$; its pullback to a resolution proves canonical singularities. Hence $f$ is crepant.

The restrictions in (4) give $ND^2=2D^3$ and $N^2D=4D^3$. The ample Hodge-index inequality for $N$ yields

$$
(N^2D)^2\ge N^3(ND^2),
\qquad N^3\le8D^3.
$$

The nonzero effective divisor $(h=0)\sim2N-3D$ has positive $N^2$-degree. It follows that $2N^3-12D^3>0$, proving the strict lower inequality in (7). No equality-case proportionality for the degenerate form defined by nef $D$ is assumed.

## The remaining line-class discrepancy is exceptional

Let $N_0=f_*N$ denote the pushed Weil divisor class on $X_D$. It is Cartier near $D_0$. By (4),

$$
3(N_0-2D_0)|_{D_0}\simeq\mathcal O_{D_0}.
\tag{20}
$$

This trivialization extends to the formal neighborhood. Indeed, for $n\ge1$, the divisor sequence on smooth $X$ and Kawamata–Viehweg vanishing for positive multiples of nef-big $D$ give

$$
H^1(D,(n+1)K_D)=0.
$$

Serre duality on the normal Gorenstein surface then gives $H^1(D,\mathcal O_D(-nK_D))=0$. These are the successive groups controlling extension of a trivialization across the thickenings of $D_0$, whose normal bundle is $K_D$. Induction therefore extends (20) formally.

The ample Cartier $D_0$ is G3 in the projective threefold $X_D$: choose a very ample multiple, use the hyperplane section with support $D_0$, and apply [Bonacini–Del Padrone–Nesci, *On a theorem of Faltings on formal functions*, Theorem 1, printed page 96](https://lematematiche.dmi.unict.it/index.php/lematematiche/article/download/17/16/80). Formal completion is unchanged by thickening the support. Dividing the formal trivialization by a rational frame therefore gives a rational function on $X_D$.

The resulting rational section of $3(N_0-2D_0)$ has zero divisor near $D_0$. Every Weil prime of the projective threefold meets the ample divisor $D_0$, so its divisor is zero globally. Hence

$$
3N_0\sim6D_0.
\tag{21}
$$

Pull back (21). The divisor $3N-6D$ is exceptional and relatively ample for $f$. The negativity lemma makes its negative effective, proving (6). If the contraction is nontrivial, this exceptional support contains every contracted curve: a contracted curve outside it would have nonnegative intersection with the effective $E$, whereas $E\cdot\ell=-3N\cdot\ell<0$.

If $E=0$, then $N$ is numerically $2D$, so ampleness of $N$ makes $D$ ample and $f$ is an isomorphism. In that case $N-2D$ is three-torsion. The theorem does not discard this torsion or infer $N\simeq2D$ without a further argument.

## An actual pencil on the contact blowup

There is also a generated pencil which retains the exceptional correction in (6). Put $H_h=(h=0)$. Its restriction to $D$ is the reduced smooth curve $C$, so $D\cap H_h=C$ scheme-theoretically and the two divisors are transverse along $C$. The exceptional $E$ in (6) is disjoint from $D$. Since $H_h\sim2N-3D$, equation (6) gives

$$
\boxed{3H_h+2E\sim3D.}
\tag{22}
$$

Blow up $C$ in $X$, and write $F_C$ for its exceptional divisor and $D',H_h',E'$ for the strict transforms. The two effective divisors

$$
3D',\qquad 3H_h'+2E'
$$

are disjoint and linearly equivalent to $3(\pi^*D-F_C)$. Their defining sections therefore give an actual base-point-free pencil. In particular

$$
\boxed{\pi^*D-F_C\text{ is nef},\qquad
(\pi^*D-F_C)^3=0.}
\tag{23}
$$

For the cube, use $D\cdot C=D^3=g(C)-1$ and $\deg N_{C/X}=2g(C)-2$ in the curve-blowup formula. The resulting morphism has one member $3D'$ and another member retaining the full correction $2E'$.

This is a fibration on the nonminimal blowup, whose canonical divisor is $F_C$. It does not descend to $X$ by assertion and does not invoke the boundedness theorem for fibred smooth Calabi–Yau models. The horizontal exceptional canonical contribution must still be controlled for that further conclusion.

## Scope of the repair

Theorem A uses the entire global ordinary-curve configuration and irreducibility of the branch. Tangent collisions, a disconnected strict transform, intersecting centres, or additional isolated defects can invalidate the single-surface Hodge-index production. Its proof does not replace these by generic local realizability.

Theorem B requires the quadruple normal directions to remain distinct along the whole projective contact curve. It turns that contact into a normal divisor with ample dualizing sheaf, a smaller integral class, and a canonical polarized point contraction. Because this divisor is birationally ruled, its isolated surface singularities cannot all be rational: a rational Gorenstein surface singularity is canonical, which would make its resolution of general type. Those isolated surface defects remain on the unchanged neighborhood of $D$, while $E$ records a separate ambient point inventory away from it.

Neither $g(C)$ nor that inventory is bounded by the present argument. The three-torsion class on the point endpoint and the possible positive exceptional correction in (6) are retained. No unrecorded elliptic fibration, new rationally connected field, canonical normalization of $L$ over the original $X$, or unrestricted Hodge bound is concluded from the quadruple repair alone.
