# Trivial-character quartic algebra

Date: 2026-10-27. Status: new exact intrinsic formula, pending separate mathematical review. For a selected block with trivial actual normal character, its quartic contribution is the length of the initial primitive thickening that admits a global transverse parameter. Local root extraction shows that this parameter length also determines every later global-function algebra. The quartic defect equals the full untwisted first cohomology; filtered cancellation is already accounted for by the free-pencil sequence. No actual Calabi–Yau sequence with growing parameter length is asserted.

## Result

Use an actual selected block on the smooth canonical resolution:

$$
E-R_1-\cdots-R_n,\qquad
E^2=-1,\quad p_a(E)=KE=1,\quad
R_i^2=-2,\quad KR_i=0,
\tag{1}
$$

with $n\ge1$. Put $N=n+1$, let $p=E\cap R_1$, and assume that the actual normal character is trivial:

$$
T=\mathcal O_E(-E-R_1)=K|_E(-p)\simeq\mathcal O_E.
\tag{2}
$$

The integral genus-one curve $E$ may be nodal or cuspidal; it is smooth at $p$. Let $\pi:\Sigma\to Y$ be the actual canonical contraction of the null chain. Write $A=K_Y$, and let $F_j$ be the actual pure divisorial scheme $jE$ on $Y$, for $1\le j\le N$. At the end $A_{N-1}$ point it has the model

$$
Y:\ xy=z^N,\qquad
I_{F_j/Y}=(y,z^j),\qquad
\mathcal O_{F_j}=\mathbf C[[x,z]]/(z^j).
\tag{3}
$$

Put $\mathfrak n_j=I_{E/F_j}$. Define the finite parameter length

$$
e_N=\max\left\{j\le N:
\begin{array}{l}
j=1,\text{ or there is }t_j\in H^0(F_j,\mathfrak n_j)\\
\text{whose class generates }\mathfrak n_j/\mathfrak n_j^2\simeq\mathcal O_E
\end{array}\right\}.
\tag{4}
$$

Thus $2\le e_N\le N$. A parameter in (4) is an actual function on the stated thick curve, not a function on its normalization or on an ambient neighborhood.

For $1\le s\le N$, set

$$
P_s=sE+\sum_{i=1}^n\min(s,N-i)R_i,
\qquad a_s=\min(s,e_N).
\tag{5}
$$

Then

$$
\boxed{
\dim\mathcal Q(P_s)
=h^0(P_s,\mathcal O_{P_s})
=h^1(P_s,\mathcal O_{P_s})
=a_s.
}
\tag{6}
$$

Here $\mathcal Q$ is the intrinsic doubled-canonical multiplication quotient. More precisely, restriction gives

$$
\boxed{
\mathcal Q(P_s)\simeq\mathcal Q(F_s)
\xrightarrow{\ \sim\ }\mathcal Q(F_{a_s}),
\qquad
\mathcal Q(F_{a_s})\text{ is free of rank one over }
\mathbf C[t]/(t^{a_s}).
}
\tag{7}
$$

For an actual block cycle $D=mE+\sum b_iR_i$ satisfying $DR_i\le0$, the [controlling-cycle theorem](elliptic-chain-quartic-multiplication.md#result) therefore yields

$$
\boxed{
\dim\mathcal Q(D)=h^1(D,\mathcal O_D)=\min(m,e_N).
}
\tag{8}
$$

In particular, a trivial-character block with $m\ge2$ contributes at least two dimensions. When the full fixed divisor has the stated disjoint selected-block decomposition, the [accepted exact fixed-quotient theorem](canonical-quartic-fixed-quotient.md) makes these its actual full-ring contributions.

## The actual controlling cycle descends without a correction

For $1\le s\le N$, the actual ideal in (3) pulls back to

$$
I_{F_s/Y}\mathcal O_\Sigma=\mathcal O_\Sigma(-P_s).
\tag{9}
$$

This can be checked directly in the standard resolution charts, indexed by $1\le i\le N$:

$$
x=u^iv^{i-1},\qquad
y=u^{N-i}v^{N-i+1},\qquad z=uv.
\tag{10}
$$

The ideal $(y,z^s)$ factors by

$$
u^{\min(N-i,s)}v^{\min(N-i+1,s)}.
\tag{11}
$$

After this factor is removed, one of the two generators is a unit: the integer $s$ cannot lie strictly between $N-i$ and $N-i+1$. The resulting divisor is exactly $P_s$. Away from the contracted point the assertion is the ordinary Cartier multiple of $E$.

Since $\pi_*\mathcal O_\Sigma=\mathcal O_Y$, equation (9) also gives

$$
\pi_*\mathcal O_\Sigma(-P_s)=I_{F_s/Y}.
\tag{12}
$$

For the reverse inclusion implicit here, a section of the left side vanishes to order at least $s$ along $E$. The ideal $(y,z^s)$ is $E$-primary with no embedded point and generic multiplicity $s$, so this is precisely its divisorial vanishing condition.

The divisor $-P_s$ has nonnegative degree on every contracted null component. The all-subcurve vanishing criterion therefore gives

$$
H^1(B,\mathcal O_B(-P_s))=0
\quad\text{for every effective cycle }B\text{ supported on the null chain}.
\tag{13}
$$

Apply the [theorem on formal functions, Stacks 30.20.5 and 30.20.7](https://stacks.math.columbia.edu/tag/02O7) at the contracted point. Multiples of the reduced exceptional divisor form a cofinal system of its infinitesimal neighborhoods, and (13) kills every term. Hence $R^1\pi_*\mathcal O_\Sigma(-P_s)=0$. The canonical contraction is rational, and its fibers have dimension at most one, so pushing forward the divisor sequence gives

$$
\boxed{
\pi_*\mathcal O_{P_s}=\mathcal O_{F_s},\qquad
R^1\pi_*\mathcal O_{P_s}=0.
}
\tag{14}
$$

The same formal-function theorem gives the needed vanishing in degree two from the fiber dimension. Projection formula, $K_\Sigma=\pi^*A$, and (14) identify structure-sheaf cohomology and all positive section spaces, preserving their actual multiplication. This proves the first identification in (7); it does not replace a cycle by an abstract ribbon.

## The primitive nilpotent filtration

The ideal $\mathfrak n_s$ is locally principal, and its primitive structure gives

$$
\mathfrak n_s^s=0,\qquad
\operatorname{Ann}(\mathfrak n_s^k)=\mathfrak n_s^{s-k},\qquad
\mathfrak n_s^k/\mathfrak n_s^{k+1}\simeq T^k=\mathcal O_E.
\tag{15}
$$

These identities hold at the Du Val point by (3), and elsewhere by the Cartier-multiple description. The conormal identification is the actual one in the [primitive fixed-scheme calculation](primitive-fixed-block-mixed-product.md#the-actual-primitive-fixed-scheme). The quotient by $\mathfrak n_s^j$ is $F_j$.

All layers in (15) have Euler characteristic zero, so $\chi(\mathcal O_{F_s})=0$. Put

$$
L_s=\mathcal O_{F_s}(2A),\qquad L_E=2A|_E,\qquad\deg L_E=2.
\tag{16}
$$

For every $q\ge1$, the layers of $L_s^q$ have positive degree $2q$ on the integral Gorenstein genus-one curve $E$. Consequently

$$
H^1(F_s,L_s^q)=0,\qquad h^0(F_s,L_s^q)=2qs,
\tag{17}
$$

and restriction onto any $F_j\subseteq F_s$ is onto on these section spaces. In particular restriction induces $\mathcal Q(F_s)\twoheadrightarrow\mathcal Q(F_j)$.

## A local root identifies the parameter length

Fix a trivialization of $\mathfrak n_s/\mathfrak n_s^2$. For $1\le k<s$, the following equivalence is exact:

$$
\boxed{
\begin{array}{c}
\text{There is a global nilpotent function on }F_s\text{ of order exactly }k
\end{array}
\quad\Longleftrightarrow\quad
F_{s-k+1}\text{ admits a parameter as in (4)}.
}
\tag{18}
$$

For the forward implication, let $f$ have order $k$. Its leading class is a nonzero global section of $\mathfrak n_s^k/\mathfrak n_s^{k+1}\simeq\mathcal O_E$, hence is a nonzero constant. Rescale it to one. On an open cover choose local generators $z_i$ of $\mathfrak n_s$ with the fixed leading conormal class. Locally

$$
f=z_i^k v_i,\qquad v_i\equiv1\pmod{\mathfrak n_s}.
\tag{19}
$$

The finite binomial series gives a $k$th root of the unit $v_i$, so there is a local generator $t_i$ with $t_i^k=f$ and the prescribed leading class. On an overlap, write $t_j=t_iw_{ij}$, where $w_{ij}\equiv1\pmod{\mathfrak n_s}$. Factoring the equality of the $k$th powers gives

$$
(t_i-t_j)t_i^{k-1}
\bigl(1+w_{ij}+\cdots+w_{ij}^{k-1}\bigr)=0.
\tag{20}
$$

The last factor is a unit in characteristic zero. The annihilator identity in (15) therefore gives

$$
t_i-t_j\in\mathfrak n_s^{s-k+1}.
\tag{21}
$$

Thus the local roots glue to the required parameter on $F_{s-k+1}$. Ambiguity in writing (19) changes the root only by the same ideal, so it does not affect this conclusion.

Conversely, let $t$ be a parameter on $F_{s-k+1}$ and choose local lifts $t_i$ to $F_s$. Their differences lie in $\mathfrak n_s^{s-k+1}$. The difference of their $k$th powers lies in $\mathfrak n_s^s=0$, so those powers glue to a global function of order $k$. This proves (18). The argument works on the original structure sheaves and uses no coordinate on the normalization of $E$.

Every parameter restricts to a parameter at a smaller positive thickness. Since $\mathfrak n_2\simeq\mathcal O_E$ is itself an ideal of $\mathcal O_{F_2}$, it has a global generating section; this proves $e_N\ge2$.

Now set $a=a_s$. Equation (18) says that the possible positive orders of global functions on $F_s$ are precisely

$$
s-a+1,\ s-a+2,\ldots,s-1.
\tag{22}
$$

Each order contributes at most one dimension, because its leading coefficient is a constant on $E$, and (18) supplies a function at every listed order. Including the constants gives

$$
\boxed{h^0(F_s,\mathcal O_{F_s})=h^1(F_s,\mathcal O_{F_s})=a_s.}
\tag{23}
$$

## The finite global-function algebra

Choose a parameter $t$ on $F_a$, and lift it locally to $F_s$. The powers with exponents in (22) glue, and the same local lifts show that their multiplication is ordinary truncated multiplication. Thus, with $T_s=\mathbf C[t]/(t^s)$, there is a parameter-dependent algebra isomorphism

$$
\boxed{
A_s:=H^0(F_s,\mathcal O_{F_s})
\simeq\mathbf C\oplus t^{s-a_s+1}T_s\subseteq T_s.
}
\tag{24}
$$

For $s\le e_N$, this is the full algebra $T_s$. For $s>e_N$, it is generally not a one-generator algebra. The restriction $A_s\to A_a=T_a$ is, in these compatible presentations, ordinary reduction modulo $t^a$.

This is a finite algebra attached to the actual thick curve. Its presentation does not assert that $T_s$ is a global algebra of functions on $F_s$ when $s>e_N$.

## The degree-two pencil over the parameter algebra

On $F_a$, the global parameter generates the nilpotent ideal at every point, and $A_a=\mathbf C[t]/(t^a)$. Choose lifts $u,v\in H^0(F_a,L_a)$ of a basis of $H^0(E,L_E)$. The elements

$$
t^ju,\ t^jv\qquad(0\le j<a)
\tag{25}
$$

form a basis on the associated graded filtration and hence a complex vector-space basis. Similarly, four lifted basis sections on $E$ give an $A_a$-basis in the squared degree. Therefore

$$
H^0(F_a,L_a)\simeq A_a^2,
\qquad H^0(F_a,L_a^2)\simeq A_a^4.
\tag{26}
$$

The three sections $u^2,uv,v^2$ are independent modulo $t$, because the degree-two pencil on $E$ maps onto $\mathbf P^1$. Their coefficient matrix in the second module of (26) has a unit $3\times3$ minor. Thus their $A_a$-span is a direct summand of rank three. It is exactly the image of all complex bilinear products: coefficients from $A_a$ can be absorbed into either factor. It follows that

$$
\boxed{\mathcal Q(F_a)\simeq A_a\text{ as an }A_a\text{-module}.}
\tag{27}
$$

The final isomorphism depends on a generator; freeness of rank one does not.

One may make the pencil algebra explicit. Choose a degree-two section $w$ lifting a generator of (27). The positive section spaces are free over $A_a$ of ranks $2q$ by the same filtration argument. The free-pencil sequence generates every degree $q\ge3$ from degree $q-1$, because $H^1(L_a^{q-2})=0$. Consequently the full section algebra has a presentation

$$
\boxed{
\bigoplus_{q\ge0}H^0(F_a,L_a^q)
\simeq
A_a[u,v,w]/\bigl(w^2-f_4(u,v)\bigr),
\quad \deg u=\deg v=1,\quad\deg w=2.
}
\tag{28}
$$

Here $f_4$ is a binary quartic with coefficients in $A_a$. To verify the single relation, reduce first to $E$: the degree-two genus-one pencil is a finite flat double cover, whose trace-zero algebra is $\mathcal O_{\mathbf P^1}(-2)$ and whose equation is a binary quartic. Lift its standard monomial basis. In degree four, write $w^2=p_4(u,v)+q_2(u,v)w$ and complete the square, which is allowed in characteristic zero. The resulting quotient is free over $A_a$ in every degree, with the same ranks as the section spaces; reduction modulo $t$ and Nakayama prove that the displayed surjection is an isomorphism. Thus the quartic generator of the original canonical grading is a rank-one module over the actual finite parameter algebra.

## No further quadratic correction after the parameter length

Set again $a=a_s$. Restriction and (27) give

$$
\mathcal Q(F_s)\twoheadrightarrow\mathcal Q(F_a),
\qquad\dim\mathcal Q(F_a)=a.
\tag{29}
$$

A free pencil in $H^0(F_s,L_s)$ and (17) give the opposite bound

$$
\dim\mathcal Q(F_s)\le h^1(F_s,\mathcal O_{F_s})=a.
\tag{30}
$$

Thus (29) is an isomorphism. It is $A_s$-linear, with the action on the right induced by restriction $A_s\to A_a$. In particular $\mathcal Q(F_s)$ need not be a free rank-one module over $A_s$ when $s>a$; it is the rank-one $A_a$-module in (27), with this specified restricted action. This proves (6)–(7).

The statement can also be expressed directly in the finite-pencil algebra. Let $P=\langle u,v\rangle$ be any free pencil on $F_s$. Its boundary map identifies

$$
H^0(F_s,L_s^2)/(P\,H^0(F_s,L_s))
\simeq H^1(F_s,\mathcal O_{F_s}).
\tag{31}
$$

Both this space and $\mathcal Q(F_s)$ have dimension $a$, so allowing all quadratic products creates no further quotient. Equivalently, for

$$
V_s=H^0(F_s,L_s)/(P A_s),
\qquad \dim V_s=2(s-a),
\tag{32}
$$

the multiplication followed by the boundary map

$$
\operatorname{Sym}_{A_s}^2V_s
\longrightarrow H^1(F_s,\mathcal O_{F_s})
\tag{33}
$$

is zero. The map is well defined because changing a factor by an element of $P A_s$ changes the product by a pencil product. The dimension in (32) follows by comparing the lowest nonzero nilpotent order in a relation $bu+cv=0$: the independent reduced pencil forces both leading constants to vanish, so $A_s\otimes P\to H^0(F_s,L_s)$ is injective.

The associated graded multiplication has one missing dimension at each of its $s$ layers. Equations (18)–(23) identify which filtered defects survive: the dimension increases by one up to $e_N$, then stays constant. In the cohomology notation of [the elliptic-chain calculation](elliptic-chain-cohomology-cycle.md#the-normal-character-and-the-connecting-map), this gives

$$
\operatorname{rank}\delta_k=
\begin{cases}
0,&k<e_N,\\
1,&e_N\le k\le N-1.
\end{cases}
\tag{34}
$$

Thus the loss beyond the initial parameter-bearing range is already present in the filtered free-pencil sequence. Additional products beyond that pencil do not kill further classes. This is the precise limitation of counting the one-dimensional associated graded defects separately.

Finally, for an actual block $D$ with $DR_i\le0$, put $s=\min(m,N)$. The accepted controlling-cycle results give

$$
\dim\mathcal Q(D)=\dim\mathcal Q(P_s)=a_s,
\qquad
\dim\mathcal Q(D)\le h^1(D,\mathcal O_D)
\le h^1(P_s,\mathcal O_{P_s})=a_s.
\tag{35}
$$

This proves the exact arbitrary-multiplicity formula (8).

## The remaining actual geometric input

The finite invariant $e_N$ measures how far an actual transverse parameter extends inside the controlling primitive schemes. If $e_N<N$, the first failed extension is detected by the connecting map to $H^1(E,\mathcal O_E)$, and (18) forces the subsequent plateau. If $e_N=N$, the theorem makes no assertion about extension beyond the controlling range.

A uniform contribution bound for these blocks is therefore exactly a bound on $\min(m,e_N)$. The calculation supplies no such uniform bound and constructs no actual source with this quantity unbounded. In the smooth semistable-normal scope, the established [all-thickening vanishing](elliptic-base-thickening-vanishing.md#vanishing-at-every-multiplicity) already prevents positive-twist first cohomology from detecting these finite neighborhoods. It does not extend the degree-zero nilpotent parameter to an ambient function or a moving divisor. Controlling that actual parameter length, or its ambient algebraization, is the remaining geometric task.
