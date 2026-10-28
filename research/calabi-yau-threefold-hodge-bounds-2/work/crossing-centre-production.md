# Cohomology of a crossing curve in a final nef pair

Date: 2026-10-28. Assigned baseline: `b151f8f`. Status: a new source-curve degree theorem and its exclusion of weighted crossing centres in arbitrary overlapping blowup chains, with proofs below; pending separate mathematical review. No admissible smaller-gap construction or absolute bound for the adjoint minimum is obtained.

## Result

Let $X$ be a smooth strict projective Calabi–Yau threefold, let $H$ be the actual nef-big minimum movable-volume selector in the nonfibred branch, and put $V=H^3$. Retain the first point packing

$$
a:T_1\longrightarrow X,
\qquad
L_1=a^*H-(m-2)\sum_iE_i,
\qquad
A_1=L_1-K_{T_1}=a^*H-m\sum_iE_i.
\tag{1}
$$

The packed points $q_i$ are chosen in the common open set of the inherited source-surface bound:

$$
\boxed{q_i\in S,\ S\subset X\text{ prime}\quad\Longrightarrow\quad H^2S\ge V.}
\tag{2}
$$

This is exactly the input already used in [minimum-degree-production.md, equation (16)](minimum-degree-production.md#producing-the-nef-comparison-class), and hence can be imposed together with the very-general conditions defining (1). The theorem below separates this inherited input from the new deductions. It applies to any nef-big $H$ and selected points satisfying (2), without a Picard-number assumption.

Consider any finite chain of smooth point and curve blowups

$$
T_r\xrightarrow{\pi_r}\cdots\xrightarrow{\pi_2}T_1,
\qquad g:T_r\longrightarrow X,
\tag{3}
$$

and an integral Cartier divisor $L_r$ whose trace on $T_1$ is $L_1$. Suppose only at the final stage that

$$
L_r\text{ and }A_r=L_r-K_{T_r}\text{ are nef and big}.
\tag{4}
$$

Write $L_j$ for the successive traces and $A_j=L_j-K_{T_j}$. At a curve step with centre $C_j$ and exceptional divisor $F_j$, define the integer $b_j$ by

$$
L_j=\pi_j^*L_{j-1}-b_jF_j,
\qquad
A_j=\pi_j^*A_{j-1}-(b_j+1)F_j.
\tag{5}
$$

No sign is imposed on $b_j$, and no intermediate nefness is assumed. Suppose the reduced source image $C_0\subset X$ of this centre is a curve meeting one of the original points. A later centre may dominate $C_0$ with arbitrary positive mapping degree.

**Theorem.** If

$$
H^1(C_0,\mathcal O_{C_0}(H))\ne0,
\tag{6}
$$

then every curve step in (3) dominating this same $C_0$ has $b_j=0$. Moreover, the final divisor $L_r-g^*H$ has coefficient zero on every exceptional prime dominating $C_0$.

Consequently every nonzero-weight crossing step, in particular every usual positive extraction $b_j\ge1$, has

$$
\boxed{H^1(C_0,\mathcal O_{C_0}(H))=0.}
\tag{7}
$$

The source image is merely integral. It need not be smooth, locally complete intersection, subcanonical, or normalized by the original point blowup. Arbitrary overlap, containment, number and depth of centres are allowed. Mapping degrees remain in the proof.

There is also a determinant consequence, including torsion twists. Suppose $C_0$ is integral and locally complete intersection and

$$
\omega_{C_0}\simeq M|_{C_0},
\qquad M\equiv pH,
\qquad p\in\mathbf Z_{\ge1}.
\tag{8}
$$

If $p=1$, every step dominating $C_0$ again has weight zero. If $p\ge2$, no curve step of (3) can dominate $C_0$, regardless of its integral weight. Thus the same-polarization subcanonical construction cannot produce a crossing extraction in the surviving fixed-trace branch.

## A special source curve has degree at least one quarter of the volume

We first prove a statement on $X$ alone.

**Degree lemma.** Let $C\subset X$ be an integral curve through a point satisfying (2). Then

$$
H^1(C,\mathcal O_C(H))\ne0
\quad\Longrightarrow\quad
\boxed{HC\ge V/4.}
\tag{9}
$$

An integral curve is Cohen–Macaulay. Serre duality therefore identifies the nonzero group in (9) with the dual of

$$
H^0(C,\omega_C\otimes\mathcal O_C(-H)).
$$

Choose a nonzero section $\sigma$ in this latter space. Since $C$ is integral, its dualizing sheaf is torsion free of rank one, and $\sigma$ generates it generically. The reflexive Hartshorne–Serre construction gives

$$
0\longrightarrow\mathcal O_X
\longrightarrow\mathcal E
\longrightarrow I_C(H)\longrightarrow0,
\qquad
\det\mathcal E\simeq\mathcal O_X(H),
\qquad c_2(\mathcal E)=[C],
\tag{10}
$$

where $\mathcal E$ is rank-two reflexive. The precise correspondence is [Vermeire, *Stable reflexive sheaves on smooth projective 3-folds*, Theorem 1, printed pp. 391–392](https://msp.org/pjm/2005/219-2/pjm-v219-n2-p12-p.pdf#page=1), recalling Hartshorne's Theorem 4.1. Its vanishing hypotheses hold: nef-big vanishing and $K_X\simeq\mathcal O_X$ give $H^1(X,\mathcal O_X(-H))=H^2(X,\mathcal O_X(-H))=0$ by Serre duality.

For clarity, local freeness is not being inferred at the zeroes of $\sigma$. The local-to-global extension sequence uses

$$
\mathcal H om(I_C(H),\mathcal O_X)=\mathcal O_X(-H),
\qquad
\mathcal E xt^1(I_C(H),\mathcal O_X)=\omega_C(-H).
$$

The vanishing of $H^2(X,\mathcal O_X(-H))$ lifts $\sigma$ to (10). Both outer sheaves in (10) are torsion free, so the middle sheaf is torsion free. At a closed point of $C$, Cohen–Macaulayness gives $\operatorname{depth}I_C=2$, and the depth lemma gives $\operatorname{depth}\mathcal E\ge2$. At the generic point of $C$, the curve is smooth and $\sigma$ is a generator, so the extension is locally free there. Away from $C$ it is locally free as well. Thus $\mathcal E$ is torsion free and satisfies $S_2$, proving reflexivity without an lci assumption on the singular points of $C$.

The source-surface bound makes this actual sheaf slope stable for the nef multipolarization $(H,H)$. Indeed, suppose a rank-one subsheaf has slope at least $V/2$. Saturate it and take its reflexive hull, obtaining a line bundle $D$ with an injection into $\mathcal E$ and

$$
H^2D\ge V/2>0.
\tag{11}
$$

The injection extends across codimension two because $\mathcal E$ is reflexive. There is no nonzero homomorphism $D\to\mathcal O_X$: such a map would make $-D$ effective, contrary to (11) and nefness of $H$. Its composition with the quotient in (10) is therefore nonzero. It supplies an effective divisor

$$
S\in|H-D|\quad\text{containing }C,
\qquad
H^2S=V-H^2D\le V/2.
\tag{12}
$$

At least one prime component of $S$ contains the integral curve $C$ and therefore its selected point. That component has $H^2$-degree at least $V$ by (2); every other effective component has nonnegative degree. This contradicts (12). Hence $\mathcal E$ is slope-$(H,H)$-stable.

The required Bogomolov inequality genuinely permits the nef polarization: [Langer, *On boundedness of semistable sheaves*, Theorem 3.13, printed p. 11](https://ems.press/content/serial-article-files/26645#page=11), applies to any numerically nonzero product of nef divisors in characteristic zero. Here $H^3=V>0$, so its hypotheses hold, and it gives

$$
0\le H\bigl(4c_2(\mathcal E)-c_1(\mathcal E)^2\bigr)
=4HC-V.
\tag{13}
$$

This proves (9). The conclusion is a degree bound for an actual source curve and actual reflexive extension. It does not assume a numerical Chern tuple is realized by a semistable sheaf.

## A stronger bound for an actual subcanonical determinant

Let $C$ satisfy (8) and meet a selected point. Because $M\equiv pH$ is nef-big, the same vanishing and the everywhere-generating adjunction section give a locally free extension

$$
0\longrightarrow\mathcal O_X\longrightarrow\mathcal B
\longrightarrow I_C\otimes M\longrightarrow0,
\qquad c_1(\mathcal B)\equiv pH,
\qquad c_2(\mathcal B)=[C].
\tag{14}
$$

This is the locally free case of the correspondence above; alternatively see [Arrondo, *A home-made Hartshorne–Serre correspondence*, Theorem 1](https://arxiv.org/pdf/math/0610015#page=3). Put $h=HC$.

If $\mathcal B$ is slope-$(H,H)$-semistable, Langer's inequality gives

$$
h\ge\frac{p^2}{4}V.
\tag{15}
$$

If it is unstable, its saturated rank-one destabilizer is a line bundle $D$, and the torsion-free rank-one quotient has the form $I_Z\otimes(M-D)$. Here $Z$ has codimension at least two and its codimension-two cycle is effective. Set

$$
x=\frac{H^2D}{V}>\frac p2.
$$

As in (12), the map $D\to I_C\otimes M$ is nonzero and supplies an effective divisor of class $M-D$ containing $C$. The surface bound therefore gives

$$
(p-x)V=H^2(M-D)\ge V,
\qquad \frac p2<x\le p-1.
\tag{16}
$$

This interval is empty for $p=1$ or $p=2$. In the remaining case, the Chern identity and the nef Hodge index inequality give

$$
\begin{aligned}
h
&=HD(M-D)+H[Z]_1\\
&\ge pH^2D-HD^2\\
&\ge (px-x^2)V\\
&\ge(p-1)V.
\end{aligned}
\tag{17}
$$

The penultimate inequality is $HD^2\le(H^2D)^2/V$, valid by approximating the nef-big $H$ with ample classes. On the interval (16), $x(p-x)$ decreases to its value $p-1$ at the right endpoint. Since $p^2/4\ge p-1$, equations (15)–(17) prove the uniform source bound

$$
\boxed{
HC\ge
\begin{cases}
V/4,&p=1,\\
(p-1)V,&p\ge2.
\end{cases}}
\tag{18}
$$

No generic generation of $\mathcal B$ is required. The effective divisor through the selected point replaces that hypothesis in the unstable case. Numerical equivalence of $M$ to $pH$ suffices, so torsion twists have not been discarded.

## Both final nef conditions retain the source capacity

Let $g_j:T_j\to X$ be the composite. At a curve step put

$$
\beta_j=(g_{j-1})_*[C_j]\in N_1(X),
\qquad h_j=H\beta_j\ge0.
\tag{19}
$$

If the source image is a curve $C_0$, then $\beta_j=e_j[C_0]$, where $e_j\ge1$ is its mapping degree. If the source image is a point, $\beta_j=0$.

The fixed-model pushed-square identity from [overlapping-centre-production.md](overlapping-centre-production.md#a-fixed-model-degree-budget-survives-overlap) gives

$$
\boxed{
\begin{aligned}
g^*H\,L_r^2&=V-\sum_{j\,\mathrm{curve}}b_j^2h_j,\\
g^*H\,A_r^2&=V-\sum_{j\,\mathrm{curve}}(b_j+1)^2h_j.
\end{aligned}}
\tag{20}
$$

The initial mixed intersections both equal $V$, since the exceptional divisors of the original point blowup have zero mixed intersection with $a^*H$. Point steps in (3) contribute zero to these pushed curve cycles. At a curve step, the identity is simply

$$
\pi_*\bigl(\pi^*D-uF\bigr)^2=D^2-u^2[C_j],
$$

so it remains valid with negative incremental weights and non-nef intermediate traces. All overlap is retained in the composite pushforward.

Each left side of (20) is strictly positive: $g^*H$ and the relevant final divisor are nef-big, and the mixed Khovanskii–Teissier inequality gives, for example,

$$
g^*H\,A_r^2\ge V^{1/3}(A_r^3)^{2/3}>0.
$$

Every summand on the right is nonnegative. Consequently

$$
\boxed{
\sum_jb_j^2h_j<V,
\qquad
\sum_j(b_j+1)^2h_j<V.
}
\tag{21}
$$

Suppose $C_0$ satisfies (6). By (9), every step dominating it has $h_j=e_jHC_0\ge V/4$. Its individual summands in (21) imply

$$
b_j^2<4,\qquad(b_j+1)^2<4,
\qquad\boxed{b_j\in\{-1,0\}}.
\tag{22}
$$

Thus a single positive-weight step is already impossible, with no estimate on the number of other centres. If (8) holds with $p\ge2$, (18) instead gives $h_j\ge V$; (21) would require simultaneously $b_j^2<1$ and $(b_j+1)^2<1$, which no integer satisfies. This proves that part of the determinant consequence.

## Relative negativity removes the remaining negative weight

We now use the fact that all the intermediate models in (3) dominate the same smooth $X$. Write the final class, up to the pullback of a numerically trivial source class if necessary, as

$$
L_r\equiv g^*H-\sum_Ea_EE,
\tag{23}
$$

where the sum is over the $g$-exceptional prime divisors. The divisor $L_r-g^*H$ is $g$-nef and exceptional. The negativity lemma gives

$$
a_E\ge0\quad\text{for every such prime }E.
\tag{24}
$$

The exact version is [Kollár, *Families of varieties of general type*, Lemma 11.60, printed p. 436](https://web.math.princeton.edu/~kollar/FromMyHomePage/modbook-final.pdf#page=436), recording Kollár–Mori, Lemma 3.39. An exceptional divisor that is relatively nef is nonpositive. The statement applies to the actual divisor representative of the exceptional numerical class in (23).

Fix a source curve $C_0$ for which the source degree bound $HC_0\ge V/4$ holds. At the first step dominating $C_0$, no earlier exceptional prime contains the generic point of its centre: every earlier exceptional prime maps either to a point or to a different source curve. Its coefficient in (23) is therefore exactly $a_{F_j}=b_j$. Equations (22) and (24) make both zero.

Proceed inductively through all later steps dominating $C_0$. At the creation of $F_j$, its total source coefficient is

$$
a_{F_j}=b_j+
\sum_{E\supset C_j}
\operatorname{mult}_{C_j}(E)\,a_E.
\tag{25}
$$

Only earlier exceptional primes containing the generic centre occur in this sum. Such a prime must itself dominate $C_0$: a point image or a different curve image cannot contain the generic point of $C_0$. Their coefficients are zero by induction. Thus again $a_{F_j}=b_j$, and (22), (24) force $b_j=a_{F_j}=0$. Later blowups preserve the coefficient on the strict transform of every old prime, so the induction uses precisely the final coefficients in (23).

This proves the theorem and the $p=1$ determinant consequence. It also proves the useful general statement

$$
\boxed{
HC_0\ge V/4
\quad\Longrightarrow\quad
\text{every step dominating }C_0\text{ has }b_j=0,
}
\tag{26}
$$

whenever (21) is compatible with the presence of such a step. For $HC_0\ge V$, compatibility already fails. Formula (26) does not require the source curve to meet a selected point; that condition was used only to establish its degree bound through (2).

## Remaining production problem

The old [overlap theorem](overlapping-centre-production.md) requires a curve image meeting the original exceptional planes positively before the gap can decrease. The present result constrains the genuinely weighted source image of such a step: it must have degree strictly below $V/4$ and must satisfy (7). This conclusion is unchanged by additional overlapping centres, covering degrees, intermediate failures of nefness, or arbitrary singularities of the integral source image.

Zero-weight curve steps can still change the canonical divisor and the adjoint even though they leave the current $L_j$ equal to the pullback of its trace. The theorem does not remove them from an entire birational operation or prove that they cannot assist a later nonspecial centre. It also does not prove that every crossing curve has nonzero $H^1(C_0,\mathcal O_{C_0}(H))$.

The surviving construction therefore needs actual low-degree nonspecial crossing curves, a changed source trace, or a model change that does not dominate the packed model. Both final nef-big conditions and a smaller objective still have to be produced. No such construction, universal canonical-gap bound, or unrestricted Hodge bound follows from this note.
