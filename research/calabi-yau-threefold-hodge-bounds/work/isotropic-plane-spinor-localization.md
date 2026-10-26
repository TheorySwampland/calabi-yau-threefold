# Spinor localization over a free isotropic plane

Date: 2026-10-27. Status: new conditional theorem on an actual rank-six relation, pending separate mathematical review. In the zero-restriction branch, assume that the three surviving coordinates generate the transformed line bundle on the adjacent Hirzebruch surface. Then one spinor hull is free near the entire elliptic base curve and its general canonical Serre curve avoids that curve. The opposite hull has exactly four units of point charge there; its general canonical Serre curve has an ordinary spatial triple point, with delta invariant two. This bounds the corresponding complete curve-series genus correction by two. The freeness hypothesis is essential to the proof below.

## Actual hypothesis and conclusion

Retain the smooth elliptic, log-canonical branch of [the first-image theorem](elliptic-first-image-singularity.md). On the actual minimum-selector source, let

$$
L=H|_C,\qquad \deg L=1,\qquad
N^*_{C/X}=T^{\oplus2},\qquad
T=\mathcal O_C(p)L^{-1}\ne\mathcal O_C,\qquad T^2=\mathcal O_C.
\tag{1}
$$

The complete first-jet image has dimension two, and its evaluation vanishes exactly at the rank-zero point $p$. Use the actual filtration

$$
S=H^0(X,H),\qquad F_m=H^0(X,I_C^m(H)),\qquad
U=S/F_2,\qquad \dim U=2.
\tag{2}
$$

The two blowups along $C$ and then the fibre over $p$ have exceptional strict transforms

$$
D=C\times\mathbf P^1,\qquad G=\mathbb F_1,\qquad
A=D\cap G,\quad A^2=-1,
\tag{3}
$$

and transformed line bundle

$$
H_2|_D=\mathcal O_C\boxtimes\mathcal O_{\mathbf P^1}(1),
\qquad H_2|_G=A+2h,
\tag{4}
$$

where $h$ is a ruling fibre of $G$.

Let $q$ be an **actual** rank-six quadratic relation with six-dimensional support $W\subset S$. Assume

$$
W\twoheadrightarrow U,\qquad q|_\Lambda=0,
\qquad \operatorname{rank}(W\longrightarrow S/F_3)=3,
\tag{5}
$$

where $\Lambda$ is the span of the adjacent surface of the complete first image. Thus the actual second-jet image of $W\cap F_2$ has dimension one. The additional hypothesis of this note is

$$
\boxed{\text{The actual transformed subsystem }W|_G
\text{ generates }\mathcal O_G(A+2h)\text{ everywhere.}}
\tag{6}
$$

Let $E,F$ be the two reflexive spinor hulls, with their four canonical sections. After interchanging their names, the conclusions are

$$
\boxed{
E\text{ is locally free near }C,
\quad C_E\cap C=\varnothing\text{ for a general canonical Serre curve }C_E;
}
\tag{7}
$$

$$
\boxed{
\operatorname{Supp}\mathcal Ext^1(F,\mathcal O_X)\cap C=\{p\},
\quad \ell\mathcal Ext^1(F,\mathcal O_X)_p=4;
}
\tag{8}
$$

and a general canonical Serre curve $C_F$ avoids $C\setminus\{p\}$ and has analytic germ

$$
\boxed{
(C_F,p)\simeq
\operatorname{Spec}\mathbf C\{x_1,x_2,x_3\}/(x_1x_2,x_1x_3,x_2x_3),
\qquad \delta_p(C_F)=2.
}
\tag{9}
$$

Moreover, no $H$-null curve meets $C$. The full-ring ample contraction is therefore an isomorphism near $C$. Whenever the integral Serre-descent hypotheses of [the curve correction](du-val-spinor-restriction-correction.md#curve-base-correction) hold, the contributions over this base component satisfy

$$
\boxed{\eta_E|_C=0,\qquad 0\le\eta_F|_C\le2.}
\tag{10}
$$

Here $\eta_F$ is the genus correction for the **complete series on the Stein curve**. It is not identified with the blowup of the ambient six-coordinate ideal or of the ambient complete series.

## The actual maximal isotropic plane

The image of the vector space underlying $\Lambda$ in the nondegenerate six-dimensional quotient is a maximal isotropic subspace, by (5). A Witt splitting, respecting the filtration in (2), puts the relation in the form

$$
q=ua+vc+bd=0,
\tag{11}
$$

with

$$
\begin{gathered}
u,v\longmapsto\text{a basis of }U,\qquad
b\in F_2,\quad \theta(b)\ne0,\\
a,c,d\in F_3.
\end{gathered}
\tag{12}
$$

These are six independent actual sections of $H$. Indeed, $W\cap F_3$ has dimension three; choosing its basis and a complementary isotropic lift of $W/(W\cap F_3)$ gives (11), and modifying lifts by $F_3$ preserves the prescribed first and second jets.

The high coordinates $a,c,d$ vanish on $D\cup G$ after the two blowups. The restriction to $G$ is consequently the three-dimensional system spanned by $u,v,b$. By (6), it defines a finite morphism

$$
\varphi_G:G\longrightarrow\mathbf P^2,
\qquad \deg\varphi_G=(A+2h)^2=3.
\tag{13}
$$

Finiteness follows because $A+2h$ is ample. Its image is the maximal isotropic plane $\{a=c=d=0\}$ in the actual smooth quadric. The complementary maximal isotropic plane is $\{u=v=b=0\}$.

The subsystem is also free on $D$, since $u,v$ retain both actual first jets. Thus it is free on an open neighborhood of $D\cup G$, and further resolution of its base can be performed outside that neighborhood.

## The conic net and its exact embedded length

Choose analytic coordinates $(t,x,y)$ at $p$ with $C=(x,y)$ and $t|_C$ a parameter. Trivialize $H$. The first normal jets of $u,v$ can be written as $tx,ty$, up to higher ordinary degree and invertible changes of basis. Since $T\ne\mathcal O_C$, the unique section of $L$ is nonzero at $p$. Hence the degree-two initial forms have the shape

$$
u_2=tx+Q_u(x,y),\qquad
v_2=ty+Q_v(x,y),\qquad
b_2=Q_b(x,y)\ne0.
\tag{14}
$$

They are linearly independent. The surface $G$ is the blowup of $\mathbf P(T_pX)\simeq\mathbf P^2$ at the tangent point $o=[T_pC]$. Under this identification, $A+2h$ is the conic class through $o$, and its three sections in (13) are precisely the proper transforms of (14). This also follows directly in the first blowup chart $x=z,y=zw$: after dividing by $z$, their leading expressions along the second centre are $t+zQ_u(1,w)$, $tw+zQ_v(1,w)$ and $zQ_b(1,w)$.

Therefore (6) says that the projective common zero scheme of the three quadrics is exactly the reduced point $o$, with no remaining basepoint on its blowup. Reducedness at $o$ also follows from the independent linear terms $x,y$ in the affine chart $t=1$.

Set

$$
P=\mathbf C[t,x,y],\qquad Q=(u_2,v_2,b_2),
\qquad I_o=(x,y).
\tag{15}
$$

Thus $Q^{\mathrm{sat}}=I_o$. The height-two ideal $Q$ is generated by three quadrics. Its only positive Koszul homology is

$$
H_1(K(Q))
\simeq\operatorname{Ext}^2_P(P/Q,P)(-6)
\simeq\operatorname{Ext}^2_P(P/I_o,P)(-6)
\simeq\mathbf C[t](-4).
\tag{16}
$$

The first identification is the canonical-module description of top Koszul homology for an almost complete intersection. The second is unchanged by the finite embedded module. These two facts are stated in [Boocher–Hassanzadeh–Iyengar, Theorem 2.7 and the proof of Lemma 2.8](https://arxiv.org/pdf/1612.01558#page=5); the shifts in (16) follow from Koszul self-duality and the two linear generators of $I_o$.

Taking the Euler series of the Koszul complex gives

$$
\begin{aligned}
\operatorname{Hilb}(P/Q,z)
&=\frac{(1-z^2)^3}{(1-z)^3}+\frac{z^4}{1-z}\\
&=\frac1{1-z}+2z+2z^2.
\end{aligned}
\tag{17}
$$

In particular,

$$
\boxed{\operatorname{Hilb}(I_o/Q,z)=2z+2z^2,
\qquad \ell(I_o/Q)=4.}
\tag{18}
$$

Now use the actual analytic ideal

$$
J=(u,v,b)\subset R=\mathcal O^{\mathrm{an}}_{X,p},
\qquad I=(x,y).
\tag{19}
$$

Its initial ideal contains $Q$ and lies in $I_o$. The associated graded quotient therefore has only the single tangent line $V(I_o)$, with multiplicity one. Since the actual curve $C$ is contained in $V(J)$, its unmixed part is exactly the reduced $C$; any additional branch or generic thickening would increase this multiplicity. Consequently $I/J$ has finite length.

The strict quotient map $R/J\to R/I$ gives a finite graded kernel which is a quotient of $I_o/Q$. Its degree-one dimension is two, since $J\subset\mathfrak m_p^2$. Its degree-two dimension is also two, since the degree-two part of the initial ideal is exactly the three-dimensional span in (14), whereas $(I_o)_2$ has dimension five. These two degrees already account for all four dimensions allowed by (18). Thus

$$
\boxed{\ell_R(I/J)=4,\qquad \operatorname{in}(J)=Q.}
\tag{20}
$$

Away from $p$ on $C$, the first jets of $u,v$ are independent, so $(u,v)=I_C$ locally. It follows that on an open neighborhood $\mathcal U$ of the entire proper curve $C$, the scheme

$$
B=V(u,v,b)
\tag{21}
$$

has reduced unmixed part $C$ and only the embedded module of length four at $p$. No other curve component of $B$ meets $C$.

## The elliptic component kills the non-Koszul class

Twist the Koszul complex of $u,v,b$ by $2H$:

$$
0\longrightarrow\mathcal O_X(-H)
\longrightarrow\mathcal O_X^3
\longrightarrow\mathcal O_X(H)^3
\longrightarrow\mathcal O_X(2H).
\tag{22}
$$

Equation (11) makes $(a,c,d)$ a cycle in its degree-one term. Its homology class is a section of

$$
\mathcal H_1(K(u,v,b)(2H))
\simeq\mathcal Ext_X^2(\mathcal O_B,\mathcal O_X)(-H).
\tag{23}
$$

On $\mathcal U$, the finite embedded module in (20) has zero sheaf Ext in degrees one and two on the smooth threefold. Consequently

$$
\mathcal Ext_X^2(\mathcal O_B,\mathcal O_X)|_{\mathcal U}
\simeq\omega_C\simeq\mathcal O_C.
\tag{24}
$$

The class of $(a,c,d)$ on this entire component therefore belongs to

$$
H^0(C,\omega_C\otimes L^{-1})=H^0(C,L^{-1})=0.
\tag{25}
$$

It is locally a Koszul boundary near every point of $C$. Locally there are regular functions $\alpha,\beta,\gamma$ for which the six Plücker coordinates are the minors of

$$
\begin{pmatrix}
1&\alpha&\beta&\gamma\\
0&u&v&b
\end{pmatrix},
\qquad
\begin{cases}
d=\alpha v-\beta u,\\
-c=\alpha b-\gamma u,\\
a=\beta b-\gamma v.
\end{cases}
\tag{26}
$$

For example, the Plücker labeling is $p_{12}=u,p_{13}=v,p_{14}=b,p_{23}=d,p_{24}=-c,p_{34}=a$. The relation is exactly (11).

Because $a,c,d\in I_C^3$ and $b\in I_C^2$, comparing first normal jets in (26) away from $p$ gives

$$
\alpha|_C=\beta|_C=\gamma|_C=0.
\tag{27}
$$

These equalities extend to $p$. The reflexive hull of the image of (26) is the free rank-two target. Thus one actual spinor hull, denoted $E$, is locally free near $C$. Its first canonical section is a unit there, while the other three restrict to zero on $C$. A general constant canonical combination consequently has no zero on $C$. This proves (7).

The vanishing in (25) is the global input in this step: local freeness is not being inferred solely from the tangent conic net.

## The opposite hull has exactly four units of point charge

Locally set

$$
M=\operatorname{Syz}(u,v,b)
=\ker\bigl(R^3\longrightarrow J\bigr).
\tag{28}
$$

The kernel of the matrix in (26) is isomorphic to $M$, so the opposite spinor hull is $F\simeq M^*$. The module $M$ is reflexive of rank two and has trivial local determinant. Its alternating pairing therefore identifies $M^*\simeq M$.

The two short exact sequences defining $M$ and $J$ yield

$$
\operatorname{Ext}^1_R(F,R)
\simeq\operatorname{Ext}^1_R(M,R)
\simeq\operatorname{Ext}^2_R(J,R)
\simeq\operatorname{Ext}^3_R(R/J,R).
\tag{29}
$$

Local duality identifies the final module with the Matlis dual of the embedded module $I/J$. Its length is four by (20). Away from $p$, the ideal $J=I_C$ is a complete intersection, and $M$ is free. This proves (8).

## A general opposite section produces a spatial triple point

The four canonical sections of $F=M^*$ are the restrictions to $M$ of the three coordinate functionals $\varepsilon_1,\varepsilon_2,\varepsilon_3$ and

$$
-\alpha\varepsilon_1-\beta\varepsilon_2-\gamma\varepsilon_3.
\tag{30}
$$

By (27), a general canonical section has a general constant leading functional on $R^3$. After a local invertible change of generators, write it as the last coordinate functional, with the transformed triple denoted $g_1,g_2,g_3$. The rank-two alternating identification shows that its Serre ideal is

$$
\varepsilon_3\bigl(\operatorname{Syz}(g_1,g_2,g_3)\bigr)
=(g_1,g_2):g_3
=(g_1,g_2):I_C.
\tag{31}
$$

For the last equality, $J\subset I_C$ has finite quotient and $R/(g_1,g_2)$ is one-dimensional Cohen–Macaulay. A product annihilating $J/(g_1,g_2)$ also annihilates $I_C/(g_1,g_2)$, since its possible discrepancy would be a finite-length submodule of that Cohen–Macaulay ring. Thus (31) is the residual curve to $C$ in the complete intersection of two actual local linear combinations of $u,v,b$.

At the initial quadratic level the two combinations are general members of the conic net. The degree-three morphism (13) has, over a general point of its target, three distinct points away from $A$. Consequently the two initial conics meet transversely at $o$ and at three further distinct points

$$
o_1,o_2,o_3\in\mathbf P(T_pX).
\tag{32}
$$

The three residual points are not collinear: otherwise both conics would contain their line, contradicting their zero-dimensional intersection. In the ordinary blowup of the smooth point $p$, the strict transform of the complete-intersection curve is therefore smooth and transverse to the exceptional plane at all four points. Its branch at $o$ is $C$. The residual in (31) consists of three smooth branches whose tangent vectors are linearly independent.

Three such branches can be simultaneously straightened analytically. If their parametrizations are $\psi_i(t_i)$ with independent tangent vectors, then

$$
(t_1,t_2,t_3)\longmapsto
\psi_1(t_1)+\psi_2(t_2)+\psi_3(t_3)
\tag{33}
$$

has invertible derivative and carries the coordinate axes to the three branches. This proves the local normal form in (9). Its normalization consists of three smooth branches, and the local ring imposes exactly equality of their three constant terms. Thus the normalization quotient has length two.

Finally, a general canonical section avoids $C\setminus\{p\}$. There $u,v$ generate $I_C$ and $b$ has zero first normal jet. In the local description of $M$, the last coordinate functional is the nonzero canonical value along $C$, whereas the first two vanish. Choosing its constant coefficient nonzero gives the asserted avoidance. The same choice corresponds in (13) to a general target point outside the image line of $A$.

## The full-ring contraction adds no fibre correction

Suppose that an integral $H$-null curve $N$ met $C$. On the normalization of $N$, the degree-zero line bundle $H|_N$ has every actual section equal to zero: every such section vanishes at the point lying over $N\cap C$. Thus $N$ is contained in the complete base, hence in the base of $W$.

Since $HC=1$, the curve $N$ is different from $C$. Its proper transform after the two blowups meets the inverse image $D\cup G$ of $C$. All transformed sections of $W$ still vanish on that proper transform. This contradicts their freeness on a neighborhood of $D\cup G$, established after (13). Therefore

$$
\boxed{HN=0\quad\Longrightarrow\quad N\cap C=\varnothing.}
\tag{34}
$$

The full-ring ample contraction has connected fibres of dimension at most one, by [the minimum ample-model theorem](minimum-selector-cdv-ample-model.md#every-crepant-valuation-is-already-visible-on-the-smooth-source). Equation (34) makes each fibre through $C$ a single point. Proper birationality and normality of the target then make that contraction an isomorphism on a neighborhood of $C$.

Accordingly the local Stein curve appearing in the Serre budget agrees with the actual Serre curve near its intersection with $C$. In the $E$ chirality it has no such intersection. In the $F$ chirality its only relevant singularity is (9). Any finite birational blowup of an integral reduced curve has structure algebra between that curve and its normalization. Its local genus loss is therefore at most the normalization quotient length, namely two. This proves (10), with the complete curve series retained throughout.

## Remaining branch

The conclusion is conditional on (6). It leaves the following actual alternatives open.

* If the image of $W$ in $S/F_3$ has dimension two, the adjacent $G$ maps to a line. Its restricted system has the fixed section of the Hirzebruch-surface alternative; the conic-net argument does not apply.
* If that image has dimension three but (6) fails, $G$ still maps to a plane after resolving its restricted base. Its degree is one or two, and the restricted base cluster has total squared multiplicity $3-e$, consisting of one or two simple points, possibly infinitely near. The associated ambient base can have greater transverse order, which is not bounded by that restricted length.

No claim is made that a good rank-six relation satisfying (6) exists, or that the two remaining branches are absent. The point charge and genus correction at other complete-base components or other hull-singular points are also not bounded here. The theorem replaces the uncontrolled local correction at this particular rank-zero elliptic component by the exact charge four and the bound two when the actual free plane condition holds; it does not produce a smaller movable selector or a global Hodge bound.
