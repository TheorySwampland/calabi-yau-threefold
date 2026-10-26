# Non-clean defect of a minimal elliptic base cycle

Date: 2026-10-27. Status: new first-jet theorem for the full elliptic cycle, a conditional bound for its total finite excess, and a limitation of further ideal-power vanishing, pending separate mathematical review. Generic equality of the actual base with the full cycle forces first-jet cokernel length exactly two. In the isolated Cartier branch the total finite excess is bounded by the canonical moving defect minus three. These bounds are not uniform in the unresolved negative-Chern range. A smooth elliptic curve with semistable normal bundle satisfies every higher ideal-power vanishing automatically, so that branch needs an additional global argument.

## Result

Let $X$ be a smooth strict projective Calabi–Yau threefold, let $H$ be integral nef and big, and assume

$$
r=h^0(X,H)\ge16,\qquad
h^0(X,H-D)\le1\quad(D>0\text{ effective}).
\tag{1}
$$

Let $B$ be its complete base and let $C\subset B$ be an actual lci curve satisfying

$$
\omega_C\simeq\mathcal O_C,\qquad
h^0(C,\mathcal O_C)=1,\qquad
L=H|_C\text{ nef},\qquad \deg L=1.
\tag{2}
$$

The [minimal Francia-cycle descent theorem](minimal-elliptic-cycle-image-obstruction.md#result) constructs such a $C$ with its full reducible, nonreduced and null structure. Suppose that at every generic point $\eta$ of that structure,

$$
(I_B)_\eta=(I_C)_\eta.
\tag{3}
$$

This is equality of ideals at the actual generic Artin algebras; it is stronger than equality of reduced supports. Put

$$
E=N^*_{C/X}\otimes L,\qquad
W=\operatorname{im}\bigl[H^0(X,H)\to H^0(C,E)\bigr],\qquad
T=\operatorname{coker}(W\otimes\mathcal O_C\to E).
\tag{4}
$$

Then

$$
\boxed{\dim W=2,\qquad \operatorname{length}T=2.}
\tag{5}
$$

Writing $C^{(n)}=V(I_C^n)$, the first actual neighborhood also satisfies

$$
\boxed{
h^0(C^{(2)},H)=3,\quad H^1(C^{(2)},H)=0,\quad
\dim\operatorname{coker}\bigl[H^0(X,H)\to H^0(C^{(2)},H)\bigr]=1.
}
\tag{6}
$$

There are two further conclusions with separate hypotheses.

* If $C$ is smooth, then $N^*_{C/X}$ is either $L\oplus L^{-1}$ or semistable of degree zero. In the semistable case, for every $n\ge1$,

    $$
    \boxed{H^1(C^{(n)},H)=0,\qquad h^0(C^{(n)},H)=\frac{n(n+1)}2.}
    \tag{7}
    $$

    Moreover, every intrinsic section on $C^{(n)}$ extends to $C^{(n+1)}$. This produces compatible formal sections, without proving their algebraization to $X$.

* In the actual minimum-selector source, assume a general normal Du Val $S\in|H|$ is smooth near $C$, and $\mathcal D=I_C/I_B$ is supported on finitely many points there. If $\beta$ is its established canonical moving defect, then

    $$
    \boxed{\operatorname{length}\mathcal D\le\beta-3\le7+t,\qquad
    t=\max\left\{0,\frac{2H^3-c_2(X)H}{4}\right\}.}
    \tag{8}
    $$

    The finite-excess condition excludes other base curves meeting $C$ in that neighborhood and excludes higher generic base multiplicity. The curve itself may remain nonreduced.

Equation (5) does not bound $\operatorname{length}\mathcal D$ by two. It only bounds its first conormal quotient. Equations (7)–(8) identify two reasons that the preceding clean-base exclusion cannot be promoted directly to a uniform total-length bound.

## A free degree-two pencil on the full curve

We first supplement the [full-curve line-bundle calculation](minimal-elliptic-cycle-image-obstruction.md#the-line-bundle-calculation-with-the-full-curve-retained). It proves

$$
p_a(C')\le0\quad(0<C'\subsetneq C\text{ pure Cohen–Macaulay}),\qquad
h^0(C,L^m)=m,\quad H^1(C,L^m)=0\quad(m\ge1).
\tag{9}
$$

The unique nonzero section of $L$, up to scalar, is a nonzerodivisor. Indeed, if its annihilator quotient were a proper subcurve $C'$, finite duality would give a generically generating section of $\omega_{C'}\otimes L|_{C'}$. The finite zero cokernel would require

$$
2p_a(C')-2+\deg(L|_{C'})\ge0.
\tag{10}
$$

But (9), nefness, and total degree one make the left side at most $-1$. Thus its zero scheme is an effective Cartier divisor of length one. Such a divisor is one smooth point $p$ of $C$, and

$$
\boxed{L\simeq\mathcal O_C(p),\qquad p\in C_{\mathrm{sm}}.}
\tag{11}
$$

This does not require the rest of $C$ to be reduced or smooth.

In fact $L^m$ is globally generated for every $m\ge2$. Fix any closed point $x$ and write

$$
\mathcal P_x=\mathcal Hom_C(I_x,\mathcal O_C).
\tag{12}
$$

The local Gorenstein property in dimension one gives

$$
0\longrightarrow\mathcal O_C\longrightarrow\mathcal P_x
\longrightarrow k(x)\longrightarrow0.
\tag{13}
$$

Suppose $H^1(C,I_xL^m)\ne0$. Duality supplies a nonzero section of $\mathcal P_x\otimes L^{-m}$. Let $C'$ be its annihilator quotient. It is pure Cohen–Macaulay, because $\mathcal P_x$ is torsion-free. Applying $\mathcal Hom_C(\mathcal O_{C'},-)$ to (13), and using finite duality, gives

$$
0\longrightarrow\omega_{C'}\otimes L^{-m}|_{C'}
\longrightarrow\mathcal Hom_C(\mathcal O_{C'},\mathcal P_x\otimes L^{-m})
\longrightarrow T'\longrightarrow0,
\qquad \operatorname{length}T'\le1.
\tag{14}
$$

The section generically generates the middle sheaf. Comparison of Euler characteristics with its injected copy of $\mathcal O_{C'}$ consequently forces

$$
2p_a(C')-2-m\deg(L|_{C'})+\operatorname{length}T'\ge0.
\tag{15}
$$

If $C'$ is proper, (9) makes this expression at most $-1$. If $C'=C$, it is at most $1-m<0$. Both are impossible. Therefore $H^1(C,I_xL^m)=0$, and evaluation at $x$ is surjective. Nakayama gives generation on the full scheme. In particular,

$$
\boxed{L^2\text{ is globally generated},\qquad h^0(C,L^2)=2.}
\tag{16}
$$

The length-one allowance in (14) is the part that permits singular and nonreduced points; no assertion about normalization basepoints is needed.

## Exact first-jet length

Adjunction gives $\det E=L^2$ and $\deg E=2$. Condition (3) makes the actual jets generate $E$ at every generic point of the full curve. Choose two actual jets $u,v$ whose determinant is a unit at all those generic Artin algebras. The resulting map is injective because $C$ is pure, and it gives

$$
0\longrightarrow\mathcal O_C^2\xrightarrow{(u,v)}E
\longrightarrow Q\longrightarrow0,
\qquad\operatorname{length}Q
=\chi(E)-2\chi(\mathcal O_C)=2.
\tag{17}
$$

The full cokernel $T$ is a quotient of $Q$, so it initially has length at most two. If $T=0$, then $I_C=I_B+I_C^2$ at every point of $C$. Nakayama applied to $I_C/I_B$ would give $I_C=I_B$ on a neighborhood of the whole support. This contradicts the [full elliptic clean-base obstruction](minimal-elliptic-cycle-image-obstruction.md#a-clean-base-would-split-the-conormal-bundle). Thus $T\ne0$.

All determinant minors of $W$ lie in $H^0(C,L^2)$. If they span its full two-dimensional space, (16) makes some minor nonzero on each residue fibre. Then $W$ generates $E$ everywhere, again giving $T=0$. Consequently the determinant image has dimension one. Write $u\wedge v=\delta$. For any $w\in W$, the two wedges $u\wedge w$ and $v\wedge w$ are constant scalar multiples of $\delta$. On the locus where $\delta$ is invertible, this expresses $w$ as a constant linear combination of $u,v$. Equality at the generic Artin algebras extends to equality everywhere because $E$ is pure. Hence $W$ has dimension two, $T=Q$, and (17) proves (5).

The actual first-neighborhood sequence is

$$
0\longrightarrow E\longrightarrow\mathcal O_{C^{(2)}}(H)
\longrightarrow L\longrightarrow0.
\tag{18}
$$

Its ambient restriction rank is two, while $\chi(C^{(2)},H)=\deg E+\deg L=3$. The [atomic scheme theorem](section-atomic-serre-cohomology.md#result) forces $H^1(C^{(2)},H)=0$, proving (6). It also gives $2\le h^0(C,E)\le3$.

The exact quotient measured in (5) is

$$
\boxed{T\simeq\bigl(I_C/(I_B+I_C^2)\bigr)\otimes L.}
\tag{19}
$$

When $\mathcal D=I_C/I_B$ is finite, this is $\mathcal D/I_C\mathcal D$ up to the invertible twist. Its further $I_C$-adic layers remain separate data.

## The normal-bundle alternative on a smooth elliptic curve

Assume now that $C$ is smooth, and put $N^*=N^*_{C/X}$. It has rank two and trivial determinant. If it is not semistable, take a saturated positive-degree line subbundle $A$, of degree $d\ge1$. Its quotient is $A^{-1}$, and

$$
\operatorname{Ext}^1(A^{-1},A)=H^1(C,A^2)=0.
\tag{20}
$$

Hence $N^*=A\oplus A^{-1}$. Actual sections generically generate $E=N^*\otimes L$, so both summands $AL$ and $A^{-1}L$ have a nonzero section. Since $\deg(A^{-1}L)=1-d\le0$, this is possible only when $d=1$ and $A=L$. Therefore

$$
\boxed{N^*\simeq L\oplus L^{-1}\quad\text{or}\quad
N^*\text{ is semistable of degree zero}.}
\tag{21}
$$

In the semistable case, the rank-two form of [Atiyah, Theorem 5, printed p. 432](https://math.berkeley.edu/~nadler/atiyah.classification.pdf#page=19), gives a filtration with degree-zero line-bundle quotients. More concretely, it is either $P\oplus P^{-1}$ for a degree-zero line bundle $P$, or an indecomposable extension of $P$ by $P$ with $P^2\simeq\mathcal O_C$.

Every $\operatorname{Sym}^jN^*\otimes L$ consequently has a filtration by $j+1$ degree-one line bundles. Each quotient has one section and zero first cohomology, so

$$
h^0\bigl(C,\operatorname{Sym}^jN^*\otimes L\bigr)=j+1,
\qquad
H^1\bigl(C,\operatorname{Sym}^jN^*\otimes L\bigr)=0.
\tag{22}
$$

The actual ideal-power sequence

$$
0\longrightarrow\operatorname{Sym}^jN^*\otimes L
\longrightarrow\mathcal O_{C^{(j+1)}}(H)
\longrightarrow\mathcal O_{C^{(j)}}(H)\longrightarrow0
\tag{23}
$$

then proves (7) inductively and makes its restriction map on sections surjective. The conclusion holds for every actual embedding having this normal bundle, independently of its higher neighborhood extension classes.

In particular, the unique section of $L$ extends compatibly to all the actual $C^{(n)}$. The original complete system still vanishes on $C$. This is a precise formal-versus-global gap: the compatible sections have not been shown to algebraize to a global section of $H$ on $X$. Applying atomic $H^1$ vanishing to more ideal powers supplies no contradiction in this branch.

## Total finite excess in the isolated Cartier branch

Return to the actual minimum-selector source and retain a general normal Du Val surface $S\in|H|$. Assume it is smooth near the entire $C$ and that $\mathcal D=I_C/I_B$ is finite in that neighborhood. Purity makes $C$ Cartier on this smooth part of $S$. The finite-excess hypothesis makes it the full divisorial part of the canonical base there, including its coefficients.

At a point of the excess, let $s$ define $S$, and let $c$ define $C$ on $S$. Surjectivity of the ambient restriction onto the complete canonical system gives the exact local form

$$
I_C=(s,c),\qquad I_B=(s,cJ),
\tag{24}
$$

where $J$ is the primary ideal of the residual moving canonical base in the regular local surface ring. Multiplication by the nonzerodivisor $c$ identifies

$$
(I_C/I_B)_x\simeq\mathcal O_{S,x}/J_x.
\tag{25}
$$

A parameter reduction of $J_x$ in the regular Cohen–Macaulay surface ring gives

$$
\operatorname{length}(\mathcal O_{S,x}/J_x)\le e(J_x).
\tag{26}
$$

Resolving its actual point base, including infinitely near points, identifies $e(J_x)$ with the local sum of squared moving multiplicities. This is the same two-dimensional multiplicity calculation used in the [isolated base-scheme theorem](isolated-base-scheme-length-bound.md#the-local-canonical-cluster); here it applies to the residual ideal after the full curve factor has been removed.

For the global canonical moving system on the minimal resolution, write

$$
\beta=a+b+Q,\qquad
a=KZ,\qquad b=MZ,\qquad Q=\sum_i m_i^2.
\tag{27}
$$

The source has $a\ge1$ because $C$ has positive degree, and $b\ge2$ because the nonzero canonical fixed part has positive even moving intersection. The local ideals in (25) account for only some of the point-base clusters in $Q$. Therefore

$$
\operatorname{length}\mathcal D
\le\sum_xe(J_x)\le Q\le\beta-3.
\tag{28}
$$

The [all-Chern moving-defect estimate](low-chern-quartic-ring-interface.md#result) is $\beta\le10+t$, proving (8). Thus a large total excess in this branch forces a comparably large negative Chern gap: $t\ge\operatorname{length}\mathcal D-7$. This is a numerical consequence, not a construction of a new movable divisor or a transition to a fibred source.

## Why the first quotient cannot bound all layers

The distinction in (19) already occurs with a smooth containing surface. In the completed regular local threefold ring $R=\mathbf C[[s,z,y]]$, put

$$
I_C=(s,y),\qquad I_{B_n}=(s,z^2y,y^n),\qquad n\ge2.
\tag{29}
$$

The curve is smooth, the base agrees generically with it, and the surface $s=0$ is smooth. For every $n$,

$$
\operatorname{length}\frac{I_C}{I_{B_n}+I_C^2}=2,
\qquad
\operatorname{length}\frac{I_C}{I_{B_n}}=2(n-1).
\tag{30}
$$

Indeed the second quotient has basis $y^j,zy^j$ for $1\le j\le n-1$. The residual ideal on $s=0$ is $J_n=(z^2,y^{n-1})$, a parameter ideal of multiplicity and colength $2(n-1)$. Thus the first-jet length stays fixed while the total excess and its surface moving-defect cost grow together.

This is a local witness to the insufficiency of the first-jet data, not a sequence of actual Calabi–Yau minimum selectors and not a counterexample to uniform boundedness. The global source may impose further constraints on $J_n$.

The unresolved cases still include higher generic base multiplicity, other base curves meeting the minimal elliptic cycle, a non-Cartier image on its Du Val section, and the growth of $t$ in (8). Even in the smooth semistable-normal branch, all intrinsic ideal-power sections may exist formally while ambient algebraization remains unavailable. A uniform total defect or a controlled global transition has not been obtained.
