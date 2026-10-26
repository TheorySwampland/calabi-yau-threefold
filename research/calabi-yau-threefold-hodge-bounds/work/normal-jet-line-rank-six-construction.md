# Rank-six relation with a prescribed normal-jet line in its vertex

Date: 2026-10-27. Status: new construction on the actual minimum-selector source, and a separate higher-order constraint for a relation retaining one normal jet, pending separate mathematical review. The same determinantal argument that produces rank-six relations also produces a large family whose vertices contain the whole actual normal-jet line. Thus abundance alone does not select the relation needed by the simple-defect theorem. This does not exclude the existence of another family with the required vertex avoidance.

## Actual construction

Let $X,H$ be the actual nonfibred minimum-selector source. Put

$$
S=H^0(X,H),\qquad r=\dim S,\qquad
A=\operatorname{im}\bigl(\operatorname{Sym}^2S\to H^0(X,2H)\bigr),
\qquad a=\dim A,
$$

$$
\mathcal K=\ker\bigl(\operatorname{Sym}^2S\to H^0(X,2H)\bigr),
\qquad e_6=6r-16-a.
\tag{1}
$$

Let $C$ be an integral lci one-section component of the complete base, with generic base multiplicity one, in the range of the [actual normal-jet theorem](one-section-base-curve-obstruction.md#exact-normal-jet-cokernel). Thus

$$
HC=p_a(C)=1,\qquad
U_C=\operatorname{im}\bigl[S\to H^0(C,N^*_{C/X}\otimes H|_C)\bigr],
\qquad \dim U_C=2.
\tag{2}
$$

For $m\ge1$, use the actual ambient ideal powers

$$
F_m=H^0(X,I_C^m\otimes H).
\tag{3}
$$

Every first section vanishes on $C$, so $F_1=S$. Equation (2) gives

$$
\boxed{F_2=\ker(S\to U_C),\qquad \dim F_2=r-2.}
\tag{4}
$$

Let

$$
A_{22}=\operatorname{im}\bigl(\operatorname{Sym}^2F_2\to H^0(X,2H)\bigr),
\qquad
\mathcal K_{22}=\mathcal K\cap\operatorname{Sym}^2F_2.
$$

The actual degree-two normal symbol gives a quotient map

$$
A\longrightarrow
H^0\bigl(C,\operatorname{Sym}^2N^*_{C/X}\otimes H|_C^{\otimes2}\bigr).
\tag{5}
$$

Its image has dimension exactly three: every product symbol is a product of two elements of $U_C$, and the three products of a basis of $U_C$ are independent at the generic point of $C$. The latter follows because those two actual normal jets form a basis of the rank-two conormal space there. Products of two sections in $F_2$ vanish in $I_C^4(2H)$ and lie in the kernel of (5). Therefore

$$
\boxed{\dim A_{22}\le a-3.}
\tag{6}
$$

Set $n=r-2$ and

$$
w_n=s_2(n-3)+s_2(n-2)+s_2(n-1)-5,
$$

with $s_2$ the binary digit sum. The minimum selector has no nonzero quadratic relation of rank at most four, so the same is true of $\mathcal K_{22}$. Its rank-six expected dimension satisfies

$$
e_{22}=6n-16-\dim A_{22}\ge e_6-9.
\tag{7}
$$

Applying the accepted [degree-divisibility theorem](rank-six-relation-degree-divisibility.md#result) to the actual multiplication on $F_2$ proves

$$
\boxed{
r\ge8,\qquad e_6-9>w_{r-2}
\quad\Longrightarrow\quad
\mathcal K_{22}\text{ contains an actual rank-six family of dimension at least }e_6-9.
}
\tag{8}
$$

No new threefold, generic multiplication tensor, or unrelated local algebra is introduced here. The relation family lies in the quadratic relation space of the same $X,H$.

Let

$$
\ell_C=\mathbf P(U_C^*)=\mathbf P(F_2^\perp)
\subset\mathbf P(S^*).
$$

For every relation produced in (8), its actual support $W$ is contained in $F_2$. Thus

$$
\boxed{\ell_C\subset\operatorname{Vert}(q),\qquad
J_q\subset I_C^2.}
\tag{9}
$$

In particular every coordinate first jet vanishes along the smooth locus of $C$. This family lies entirely outside the support-preservation open required by [the simple-defect theorem](spinor-simple-normal-jet-defect.md#actual-support-condition).

The curve in this construction may be singular: only its integral lci structure, the actual two-dimensional normal-jet image, and generic independence are used. Smoothness is needed for the separate local Serre smoothness theorem, not for (8).

## Lower-Chern range

Write

$$
V=H^3,\qquad c=c_2(X)H,\qquad
\eta=\dim\operatorname{coker}\bigl[\operatorname{Sym}^2S\to H^0(X,2H)\bigr].
$$

The established Riemann–Roch calculation gives

$$
r=\frac{2V+c}{12},\qquad
e_6=\frac{c-V}{3}+\eta-16.
$$

Consequently a sufficient condition for the actual line-contained family is

$$
\boxed{\frac{c-V}{3}+\eta-25>w_{r-2}.}
\tag{10}
$$

For each fixed $\varepsilon>0$, this holds eventually in the range $c\ge(1+\varepsilon)V$: the left side grows linearly, whereas the binary digit sum grows logarithmically. It is therefore not enough to invoke the large dimension of the available rank-six relation locus and then treat its support as a general six-dimensional subspace of $S$.

Equation (8) does not say that the constructed subfamily is an entire component of the full rank-six locus. Nor does it say that every full component is bad. A selection theorem could still prove that a larger component contains relations whose vertices avoid $\ell_C$; that is the unresolved step.

## One surviving jet forces a third-order section

There is a different actual constraint when a rank-six relation has support mapping to a one-dimensional subspace of $U_C$.

Choose a nonzero first-jet coordinate $u\in W$. Since the quadratic relation has zero degree-two normal symbol, its $u^2$ coefficient is zero. Its pairing between $u$ and $W\cap F_2$ is nonzero, since otherwise its rank would be at most five. Witt decomposition over $\mathbf C$ therefore gives six independent actual sections with

$$
q=u a+bc+de,
\qquad a,b,c,d,e\in F_2,
\qquad u\notin F_2.
\tag{11}
$$

The coordinate changes only add elements of $F_2$ to $u$ and change a basis inside $W\cap F_2$, so they preserve the stated filtration.

The equality of products on $X$ gives a degree-three normal identity

$$
\sigma_1(u)\,\sigma_2(a)=0,
\tag{12}
$$

because $bc$ and $de$ vanish in $I_C^4(2H)$. The symmetric conormal algebra is a domain at the generic point of the integral curve, and $\sigma_1(u)\ne0$ there. Thus $\sigma_2(a)$ vanishes generically. It is a section of a vector bundle on the integral curve, so it vanishes everywhere. Hence

$$
\boxed{a\in F_3=H^0(X,I_C^3\otimes H).}
\tag{13}
$$

This is a condition on an actual global section and the actual third ideal power. It is stronger than the linear statement that the support loses one normal direction.

Thus, if every rank-six relation has a vertex point on $\ell_C$, each such relation has one of two precise forms:

* Its entire support lies in $F_2$, as in the actual family (8).
* Its support has one first-order direction and admits (11), with its paired coordinate vanishing to third order by (13).

Neither alternative is presently excluded by section atomicity. The first is positively realized by (8) under the stated numerical condition.

## A surface consequence in the one-jet case

Assume additionally that $C$ is smooth and the normal jet of the coordinate $u$ in (11) is nowhere zero on $C$. Then the actual divisor $S_u=(u=0)$ is smooth near $C$, and $C$ is Cartier there. Adjunction gives

$$
\mathcal O_C(C)=L^{-1},\qquad L=H|_C,
\qquad \deg L=1.
\tag{14}
$$

Suppose $S_u$ is integral. On this actual surface the four independent restricted sections $b,c,d,e$ satisfy

$$
bc+de=0
$$

and all vanish at least twice along $C$. They define the two ruling pencils of the rank-four quadric after resolving their base ideal. Let $m\ge2$ be their common generic vanishing order along $C$ on $S_u$.

If $m=2$, their first nonzero restrictions after division by $2C$ are sections of

$$
H|_C\otimes\mathcal O_C(-2C)=L^3,
\tag{15}
$$

whose degree is three. Remove their common zero divisor on $C$. The induced map from $C$ to the quadric surface pulls back its $\mathcal O(1,1)$ to a line bundle of degree at most three. Both ruling maps cannot be nonconstant: each nonconstant map from a smooth genus-one curve to $\mathbf P^1$ has degree at least two. Therefore

$$
\boxed{
m=2\quad\Longrightarrow\quad
C\text{ is vertical for at least one actual ruling pencil on a resolution of }S_u.
}
\tag{16}
$$

If $m\ge3$, then $a\in I_C^3(H)$ by (13), and all four other coordinates vanish to order at least three after restriction to $S_u$. Thus, at the generic point of $C$,

$$
\boxed{J_q\subset (u,I_C^3).}
\tag{17}
$$

Equations (16)–(17) give a further geometric alternative in this explicit smooth-containing-surface case: the failed selection yields a ruling with the elliptic curve in a fibre, or a coordinate base containing the third transverse thickening. No assertion that this ruling extends to a fibration of $X$ is made. The normal-jet and integrality hypotheses on $S_u$ are retained; replacing this coordinate member by a general member of the complete system would destroy the rank-four restriction used in the argument.

The conclusion is a construction obstruction and forced higher-order geometry, not an absolute source bound. Selecting a relation whose vertex avoids the actual line still needs information beyond the existing rank-six existence and dimension estimates.
