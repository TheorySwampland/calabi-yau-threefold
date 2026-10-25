# Cubic freeness from an slc section

Date: 2026-10-25. Status: independent pluricanonical and graded-algebra interface, pending separate mathematical review. An integral Gorenstein slc degree-one section on the ample model already makes the original triple polarization free. No normality of that section, comparison with its normalization, or lower bound on the second-Chern pairing is needed. The actual full ring is generated in degrees at most six and admits a weighted presentation with relation degrees at most sixteen.

## Result

Let $X$ be a smooth strict projective Calabi–Yau threefold, and let $H$ be an integral nef-big divisor with no fixed prime and birational complete system. Write

$$
f:X\longrightarrow Y,\qquad H=f^*A,
\qquad V=H^3=A^3>1,
\qquad r=h^0(X,H),
\tag{1}
$$

where $Y$ is the full-ring Gorenstein canonical model, $K_Y\sim0$, and $A$ is ample Cartier. Assume that a general $D\in|A|$ is integral Gorenstein slc and has $K_D=A|_D$. These are the established pre-normality hypotheses of [the minimum-selector section theorem](minimum-volume-castelnuovo-descent.md#the-singular-ample-model-and-its-general-section). In particular they apply to the actual lower-Chern source, independently of the sign of

$$
J=\frac{c_2(X)H-2V}{4}.
$$

Then

$$
\boxed{|nH|\text{ and }|nA|\text{ are base point free for every }n\ge3.}
\tag{2}
$$

For the actual full section ring

$$
R=\bigoplus_{n\ge0}H^0(X,nH)
=\bigoplus_{n\ge0}H^0(Y,nA),
\tag{3}
$$

one has

$$
\boxed{R\text{ is generated in weights at most six, and has a}
\text{ weighted presentation with relation weights at most sixteen}.}
\tag{4}
$$

Consequently its absolute first cotangent cohomology satisfies the coarse cutoff

$$
\boxed{T^1_R(-m)=0\qquad(m>16).}
\tag{5}
$$

The presentation and cutoff concern the actual full ring. No lifting from an Artin quotient is inferred. Stronger conclusions available from a normal Du Val section are compatible with this independent slc argument; section normality is not a prerequisite here.

## The precise stable-surface input

[Fujino, Theorem 5.1, printed p. 357](https://ems.press/content/serial-article-files/41296?nt=1#page=9), proves the following. For a projective slc surface $(S,\Delta)$ and a Cartier divisor $B$, put $N=B-(K_S+\Delta)$. If $N^2>4$ on every irreducible surface component and $N\cdot C\ge2$ for every integral curve, then $|B|$ is free.

Apply this to the integral stable surface $D$, with empty boundary, $B=nK_D$ and $N=(n-1)K_D$. Cartier ampleness gives

$$
N^2=(n-1)^2V>4,\qquad
N\cdot C=(n-1)K_D\cdot C\ge n-1\ge2
\tag{6}
$$

for $n\ge3$. Therefore $|nK_D|$ is free. The componentwise volume condition is important: it is automatic here because $D$ is integral and $V>1$. The theorem imposes no nodal-conductor or normalization-smoothness condition.

On $Y$, the restriction sequence is

$$
0\longrightarrow\mathcal O_Y((n-1)A)
\longrightarrow\mathcal O_Y(nA)
\longrightarrow\mathcal O_D(nK_D)\longrightarrow0.
\tag{7}
$$

Its first term has vanishing $H^1$ for $n\ge2$, since $Y$ is canonical and $A$ is ample. Hence every section of $nK_D$ lifts. This proves freeness along $D$. Outside $D$, the $n$th power of its defining section is nonzero, proving global freeness of $|nA|$. Pullback proves (2) on the original smooth model.

The argument applies on the ample model, rather than applying an ample stable-surface theorem directly to a merely nef canonical section on $X$. It uses neither $p_g$ of a resolution nor a bound on the conductor degree.

## Cohen–Macaulayness and the actual hyperplane quotient

For every integer $n$,

$$
H^1(X,nH)=H^2(X,nH)=0.
\tag{8}
$$

For $n>0$ this is nef-big vanishing, for $n<0$ it follows by Serre duality, and for $n=0$ it is the strict Calabi–Yau hypothesis. These vanishings and the full-section-ring property make $R$ Cohen–Macaulay of dimension four. The canonical-module formula gives

$$
\omega_R\simeq R,
\tag{9}
$$

so $R$ is graded Gorenstein with $a$-invariant zero. These are properties of the original threefold and remain valid when $D$ is nonnormal.

If $x$ defines $D$, the same vanishings in (7), including $n=0,1$, give an actual graded-ring isomorphism

$$
\boxed{R/(x)\simeq\bigoplus_{n\ge0}H^0(D,nK_D).}
\tag{10}
$$

Thus the canonical ring of this possibly nonnormal stable surface is itself Cohen–Macaulay and Gorenstein, with canonical module shifted by one. The quotient in (10) is not replaced by the canonical ring of the normalization.

## A regular sequence of weights one, one, three, three

Choose general $x,y\in R_1$. Since the complete degree-one system has no fixed prime, their common zero locus on $Y$ has dimension at most one. The free cubic system supplies $q_1,q_2\in R_3$ with no common zero on that locus. Hence

$$
x,y,q_1,q_2
\tag{11}
$$

is a homogeneous system of parameters and, by Cohen–Macaulayness, a regular sequence. Put

$$
P=\mathbf C[x,y,q_1,q_2],\qquad
\mathcal A=R/(x,y,q_1,q_2).
\tag{12}
$$

The Artin quotient is Gorenstein with socle degree eight. Its multiplication pairings

$$
\mathcal A_i\times\mathcal A_{8-i}\longrightarrow\mathcal A_8\simeq\mathbf C
\tag{13}
$$

are perfect.

Riemann–Roch on $X$ gives, for $n>0$,

$$
\dim R_n=\frac V6(n^3-n)+rn.
$$

Multiplying the Hilbert series by $(1-t)^2(1-t^3)^2$ gives the exact vector

$$
\boxed{\dim\mathcal A_i:
\ (1,\ r-2,\ V+1,\ 2V-2,\ 3V-2r+4,\ 2V-2,\ V+1,\ r-2,\ 1).}
\tag{14}
$$

In particular $\operatorname{length}\mathcal A=9V$. Homogeneous lifts of an Artin basis form a free $P$-module basis of $R$:

$$
\boxed{R\simeq\bigoplus_{i=0}^{8}P(-i)^{\dim\mathcal A_i}.}
\tag{15}
$$

Indeed graded Nakayama gives a surjection from the displayed free module, and the regular-sequence Hilbert identity makes it an isomorphism. This is a finite free parameter algebra of rank $9V$, with every basis weight at most eight.

## Removing generator weights seven and eight

Resolve the degree-one base ideal. Its free moving system has three-dimensional birational image. The intersection $\Gamma$ of two general moving members corresponding to $x,y$ is integral, and it is not contained in the fixed divisor of the resolved system. The standard two restriction sequences give an injection

$$
R_1/\langle x,y\rangle
\hookrightarrow H^0(\Gamma,H|_\Gamma),
\tag{16}
$$

where the notation on the right denotes the pulled-back line bundle. For completeness, the first sequence has kernel $\mathbf Cx$, and the second has kernel $\mathbf Cy$ on the integral projective first moving surface. Multiplication by the fixed section is injective on $\Gamma$.

Suppose $a\in\mathcal A_1$ annihilates $\mathcal A_1$. Its lift satisfies

$$
a^2\in xR_1+yR_1,
\tag{17}
$$

because the parameters $q_1,q_2$ have degree three and do not enter degree two. Restriction to the integral moving curve makes $a|_\Gamma$ square to zero. It therefore vanishes, and (16) implies $a=0$ in $\mathcal A_1$. Thus

$$
\operatorname{Ann}_{\mathcal A}(\mathcal A_1)\cap\mathcal A_1=0.
\tag{18}
$$

Under (13), the annihilator of $\mathcal A_1\mathcal A_6\subset\mathcal A_7$ is precisely the space in (18). Consequently

$$
\mathcal A_7=\mathcal A_1\mathcal A_6.
$$

Since $\mathcal A_1\ne0$, perfect pairing also gives

$$
\mathcal A_8=\mathcal A_1\mathcal A_7.
\tag{19}
$$

Hence $\mathcal A$ is generated in degrees at most six. Lifting these generators and the parameters proves the generator assertion in (4). This argument does not assume that the full complete intersection of $x$ and $y$ is integral; base curves may remain as extra components there.

The exact remaining primitive spaces in degrees five and six can also be read from (13). If $Q_j(R)$ denotes the quotient by all products of positive degrees summing to $j$, then

$$
\begin{aligned}
Q_5(R)^*&\simeq
\{b\in\mathcal A_3:b\mathcal A_1=b\mathcal A_2=0\},\\
Q_6(R)^*&\simeq
\{a\in\mathcal A_2:a\mathcal A_1=a\mathcal A_2=a\mathcal A_3=0\}.
\end{aligned}
\tag{20}
$$

Parameters of degrees one and three do not change indecomposables of degrees five or six. Formula (20) records actual multiplication conditions; their vanishing is not inferred from (14).

## A bounded relation weight and tangent cutoff

Choose the homogeneous $P$-basis in (15) to contain $1$, and introduce one variable $z_i$ for every other basis element $b_i$. Initially every such variable has weight at most eight. Multiplication in the actual ring has a table

$$
b_ib_j=\sum_k p_{ijk}b_k,\qquad p_{ijk}\in P,
\tag{21}
$$

with homogeneous coefficients and with $b_0=1$. The relations

$$
z_iz_j-\sum_k p_{ijk}z_k
\tag{22}
$$

present $R$ over $P$, interpreting $z_0=1$. They reduce every polynomial to a $P$-linear combination of the basis variables, and independence of the basis proves that the resulting quotient is exactly $R$. Each relation has weight at most sixteen.

The generation result permits every basis variable of weight seven or eight to be expressed as a homogeneous polynomial in the parameters and variables of weights at most six. Add those identities, which are already consequences of (22), and eliminate the corresponding variables. Homogeneous substitution does not raise any relation weight. This yields the presentation in (4), with variable weights at most six and defining relation weights at most sixteen.

For this weighted polynomial presentation $R=S/I$, the module $I/I^2$ is generated in weights at most sixteen. A homomorphism of weight $-m$, with $m>16$, must send every such generator to a negative-degree part of $R$, hence is zero. The usual first-order presentation sequence

$$
\operatorname{Der}_{\mathbf C}(S,R)
\longrightarrow\operatorname{Hom}_R(I/I^2,R)
\longrightarrow T^1_R\longrightarrow0
\tag{23}
$$

therefore proves (5). No bound for $T^2_R$, no nonzero negative tangent, and no integration assertion is included.

## Scope

This interface applies to the original polarization and its full ring before any normalization argument for the degree-one surface. It gives a free triple, a regular sequence with fixed weights, exact Gorenstein pairings, bounded generator and relation weights, and a finite negative-weight search range for first-order cone deformations. It does not bound the number of generators, the volume $V$, or the negative tangent dimensions. A stronger Du Val-section theorem can improve these constants, but is logically separate from the slc proof above.
