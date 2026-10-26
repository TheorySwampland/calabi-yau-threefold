# Global Francia block and adjoint contraction

Date: 2026-10-27. Status: new global separation, simultaneous section lifting and actual surface contraction theorem, pending separate mathematical review. All degree-one Francia cycles in the fixed divisor have canonical minimal cores and maximal blocks. Distinct blocks are disjoint, including through the null locus. The cores contribute independent actual primitive quartic obstructions. Their adjoint system also constructs a projective surface contraction with one unit of nonrationality at each core. No invariance in the family of canonical members or ambient threefold contraction is asserted.

## Result

Use the actual nonfibred minimum-selector source with $V=H^3\ge730$. On its smooth canonical resolution, write

$$
\pi:\Sigma\longrightarrow S\in|H|,\qquad
K=K_\Sigma,\qquad K^2=V,\qquad
|K|=|M|+Z,\qquad a=KZ\le\frac{3V}{10}+6.
\tag{1}
$$

Here $K$ and $M$ are nef and big, $q(\Sigma)=0$, and $|2K|$ is free. A Francia cycle means an actual effective divisor $A\le Z$ satisfying

$$
KA=p_a(A)=1,\qquad A^2=-1.
\tag{2}
$$

Each such cycle has one positive-degree prime component, of coefficient and canonical degree one. Let $s$ be the number of distinct positive prime components that occur in at least one Francia cycle. Then the following statements hold.

* For each such prime there is a unique coefficientwise minimal Francia cycle $F_i$ and a unique coefficientwise maximal Francia cycle $\widehat F_i\le Z$. The cycle $F_i$ is minimal elliptic, with $\omega_{F_i}\simeq\mathcal O_{F_i}$. Distinct maximal blocks have disjoint support and intersection zero.
* Every $\widehat F_i$ is antinef on the full $K$-null locus. No connected component of that null locus meets two different cores. In particular, the actual lci images $C_i\subset S\subset X$ supplied by the [minimal elliptic image theorem](minimal-elliptic-cycle-image-obstruction.md#result) are pairwise disjoint closed subschemes of the complete base of $|H|$.
* Put $F=\sum_{i=1}^sF_i$. For every $q\ge2$, actual restriction is surjective:

$$
\boxed{
R_q=H^0(X,qH)\twoheadrightarrow
H^0(F,qK)=\bigoplus_{i=1}^sH^0(F_i,qK).
}
\tag{3}
$$

Consequently, for the actual primitive quartic quotient,

$$
\boxed{Q_4(R)\twoheadrightarrow\mathbf C^s,\qquad s\le q_4.}
\tag{4}
$$

* The line bundle $L=K+F$ is nef and big, with $L^2=V+s$. Its actual residue sequence gives

$$
\boxed{
H^0(\Sigma,L)\twoheadrightarrow H^0(F,\mathcal O_F)=\mathbf C^s,
\qquad h^0(\Sigma,L)=p_g(\Sigma)+s.
}
\tag{5}
$$

The system $|2L|$ is free. Its Stein factorization defines a birational projective contraction $g:\Sigma\to T$ to a normal Gorenstein surface, with

$$
\boxed{
K_\Sigma=g^*K_T-F,\qquad
R^1g_*\mathcal O_\Sigma=\bigoplus_{i=1}^s\mathbf C_{t_i}.
}
\tag{6}
$$

The points $t_i=g(F_i)$ are distinct. The other exceptional components are exactly the $K$-null curves disjoint from all cores, and they give Du Val singularities. In particular,

$$
\boxed{
K_T^2=V+s,\qquad p_g(T)=p_g(\Sigma)+s,\qquad
q(T)=0,\qquad \chi(\mathcal O_T)=\chi(\mathcal O_\Sigma)+s.
}
\tag{7}
$$

The count $s$ is therefore detected both by independent actual quartic obstructions and by actual adjoint residues. These are global statements for the chosen canonical member. They do not give an absolute bound on $s$ or lift $F$ to a divisor on the threefold.

## Separation and the lattice of equality cycles

The [fixed-subcycle equality theorem](fixed-cycle-genus-equality.md#result) gives

$$
0<B\le Z\quad\Longrightarrow\quad p_a(B)\le KB,
\qquad
KB\ge2\quad\Longrightarrow\quad p_a(B)\le KB-1.
\tag{8}
$$

Take two Francia cycles $A,B\le Z$. Let $G=\min(A,B)$, $U=\max(A,B)$, and write $A'=A-G$, $B'=B-G$. The effective divisors $A',B'$ have no common prime component, so $A'B'\ge0$. Adjunction gives the exact identity

$$
p_a(U)=p_a(A)+p_a(B)-p_a(G)+A'B'
\tag{9}
$$

when $G\ne0$.

Suppose the positive primes of $A$ and $B$ are different. Then $KG=0$ whenever $G\ne0$, so (8) gives $p_a(G)\le0$. Equation (9) would give $p_a(U)\ge2=KU$, contrary to the strict inequality in (8). Hence $G=0$. Now $A+B\le Z$ and

$$
p_a(A+B)=1+AB\le K(A+B)-1=1.
\tag{10}
$$

Therefore $AB=0$. Effective divisors without common components and with intersection zero have disjoint support. This proves separation for all such cycles, without restricting their positive prime to be elliptic.

Suppose instead that the positive prime is the same. It occurs in both cycles with coefficient one, so $KG=KU=1$. Equations (8)–(9) give

$$
1\ge p_a(U)=2-p_a(G)+A'B'\ge1+A'B'.
\tag{11}
$$

Thus $p_a(G)=p_a(U)=1$ and $A'B'=0$. Both the minimum and the maximum are again Francia cycles. There are finitely many coefficientwise subcycles of $Z$, so repeated minima and maxima give unique cycles $F_i$ and $\widehat F_i$.

Every proper nonzero subcycle $B<F_i$ has $p_a(B)\le0$. Indeed, if $p_a(B)\ge1$, then $KB\le1$ and (8) force $KB=p_a(B)=1$, making $B$ a smaller Francia cycle. The minimal elliptic image theorem therefore applies to $F_i$ and gives

$$
\omega_{F_i}\simeq\mathcal O_{F_i},\qquad
h^0(\mathcal O_{F_i})=h^1(\mathcal O_{F_i})=1,
\qquad (K+F_i)C=0
\tag{12}
$$

for every prime component $C$ of $F_i$. In particular $-F_i|_{F_i}$ is nef, of total degree one: its degree is one on the positive prime and zero on every null prime in the core.

## Maximality prevents a null connection

Let $A=\widehat F_i$, and let $R$ be any integral $K$-null curve. Such a curve is a smooth rational $(-2)$-curve. If $AR>0$, then

$$
K(A+R)=1,\qquad (A+R)^2=-3+2AR.
\tag{13}
$$

Hodge index and $V>1$ force $AR=1$, so $A+R$ has square $-1$ and genus one. Moreover,

$$
ZR=-MR\le0,\qquad (Z-A)R<0.
\tag{14}
$$

An effective divisor meeting $R$ negatively must contain $R$. Thus $A+R\le Z$, contradicting maximality. We have proved

$$
\boxed{\widehat F_iR\le0\quad\text{for every integral }K\text{-null }R.}
\tag{15}
$$

If a connected component $\Gamma$ of the full null locus meets $F_i$, every prime of $\Gamma$ lies in $\widehat F_i$. A first prime meeting $F_i$ but absent from $\widehat F_i$ would have positive intersection with that effective block, contradicting (15). The same argument propagates along every edge of the connected configuration. Consequently, no such $\Gamma$ meets two distinct cores, because their maximal blocks are disjoint.

Every fibre of $\pi$ is either a point or a connected exceptional ADE configuration. Thus two disjoint cores cannot acquire an intersection on $S$: a common image point would give an exceptional null configuration meeting both. The closed images $C_i$ from the minimal elliptic image theorem are therefore pairwise disjoint, with their scheme structures retained.

One additional nef statement holds for each maximal block separately:

$$
\boxed{K-\widehat F_i\text{ is nef and big},\qquad
(K-\widehat F_i)^2=V-3.}
\tag{16}
$$

To check it, curves outside $Z$ meet $K-\widehat F_i=M+(Z-\widehat F_i)$ nonnegatively, and null curves are covered by (15). Let $C\subset Z$ be a positive prime different from the unique positive prime in $\widehat F_i$, and put $d=KC$. If $\widehat F_iC\ge d+1$, then $\widehat F_i+C\le Z$ and $C^2\ge-d-2$ give

$$
(\widehat F_i+C)^2\ge d-1,
\qquad p_a(\widehat F_i+C)\ge d+1=K(\widehat F_i+C),
\tag{17}
$$

contrary to (8). For the unique positive prime $C$ already in the block, $KC=1$ and $C^2\ge-3$. If $\widehat F_iC\ge2$, then $(2\widehat F_i+C)^2\ge1$ while $K(2\widehat F_i+C)=3$, contrary to $V>9$. This proves (16). It does not assert nefness of $K-\sum_iF_i$.

## A minimal cohomology support has one constant

We record the support observation needed for simultaneous restriction. Let $D$ be an effective divisor on a smooth surface, and let $P$ be a line bundle on $D$. If $H^1(D,P)\ne0$, choose a coefficientwise minimal nonzero subcycle $B\le D$ for which $H^1(B,P|_B)\ne0$. Then

$$
\boxed{h^0(B,\mathcal O_B)=1.}
\tag{18}
$$

By duality, a nonzero class is a section of $\omega_B\otimes P^{-1}|_B$. Its annihilator defines a pure subcurve of $B$. Since a pure codimension-one subscheme of the smooth surface is Cartier, this is an actual subcycle. Finite duality identifies the section with a section of $\omega_{B'}\otimes P^{-1}|_{B'}$ on its annihilator quotient $B'$. Minimality forces $B'=B$. Thus every nonzero dual section is generically regular and defines an injection of $\mathcal O_B$ into the dual line bundle.

If the finite $\mathbf C$-algebra $H^0(B,\mathcal O_B)$ had dimension greater than one, it would contain a nonzero zero divisor $f$. Multiplication of a generically regular dual section by $f$ is nonzero, but has a proper annihilator quotient. This contradicts minimality. Hence (18) holds. In particular $p_a(B)=h^1(\mathcal O_B)\ge0$, and adjunction gives

$$
B^2\ge-KB-2.
\tag{19}
$$

This argument keeps nilpotents and repeated components. Connectedness of the reduced support alone would not justify (18).

## Simultaneous lifting from all cores

Assume $s>0$, since otherwise (3) is empty. The disjointness and (12) give

$$
F_iF_j=0\ (i\ne j),\qquad F_i^2=-1,\qquad KF_i=1,
\qquad L=K+F,
\tag{20}
$$

with $LF_i=0$ and $L^2=V+s$. The divisor $L$ is nef: it has zero intersection with every core component by (12), and a curve outside $F$ meets both $K$ and the effective $F$ nonnegatively. Its positive square makes it big.

For $q\ge2$, we prove

$$
\boxed{H^1(Z-F,qK-F)=0.}
\tag{21}
$$

If this group were nonzero, choose a minimal support $0<B\le Z-F$ as above and put

$$
b=KB,\quad c=B^2,\quad
x_i=BF_i,\quad n=\sum_i x_i=BF,\quad
Q=\sum_i x_i^2,\quad t=c+Q.
\tag{22}
$$

The integers $x_i$ need not be nonnegative, because $B$ can contain repeated core components. The proof uses $x_i^2\ge x_i$, valid for every integer. The generically regular dual section has nonnegative total zero length, giving

$$
c+n-(q-1)b\ge0.
\tag{23}
$$

Together with (19) and elementary inequalities this yields

$$
c\ge-b-2,\qquad c+n\ge b,\qquad
Q\ge n,\qquad n^2\le sQ,\qquad
t\ge b,\qquad Q\le t+b+2.
\tag{24}
$$

The class $B+\sum_i x_iF_i$ has square $t$ and $L$-degree $b+n$. Hodge index therefore gives

$$
\boxed{(V+s)t\le(b+n)^2.}
\tag{25}
$$

First suppose $b\ge1$. If $s\ge b$, equations (24) give

$$
\begin{aligned}
(b+n)^2
&\le b^2+(2b+s)Q\\
&\le (2b+s)t+3b^2+4b+sb+2s\\
&\le(3b+4s+6)t.
\end{aligned}
\tag{26}
$$

For the last step, the difference is at least $2(b-1)(s-b)\ge0$, using $t\ge b$. If $1\le s\le b$, weighted Cauchy–Schwarz instead gives

$$
\begin{aligned}
(b+n)^2
&\le(b+s)\left(b+\frac{n^2}{s}\right)\\
&\le(b+s)(t+2b+2),
\end{aligned}
\tag{27}
$$

so (25) and $t\ge b$ imply

$$
V\le3(b+s)+2+\frac{2s}{b}-s\le3(b+s)+3.
\tag{28}
$$

Both cases give $V\le3(b+s)+6$. Since $B+F\le Z$, we have $b+s\le a$, and hence

$$
V\le3a+6\le\frac{9V}{10}+24.
\tag{29}
$$

This would force $V\le240$, contrary to (1).

Now suppose $b=0$. The divisor $B$ is null, so negative definiteness and (18)–(19) give $c=-2$ and $p_a(B)=0$. Equation (23) gives $n\ge2$, hence $Q\ge2$ and $t=Q-2$. If $t>0$, then $Q\ge3$ and (25) gives

$$
V(Q-2)\le2s,\qquad V\le2s\le2a<V,
\tag{30}
$$

a contradiction. If $t=0$, then $Q=n=2$. The integer vector $(x_i)$ consequently has exactly two entries equal to one and every other entry zero. But $B$ has connected support by (18), and is contained in one connected null configuration. It would therefore meet two different cores, contrary to the preceding null-separation theorem. This proves (21).

The actual divisor sequence now gives

$$
H^0(Z,qK)\twoheadrightarrow H^0(F,qK)
\qquad(q\ge2).
\tag{31}
$$

Restriction from the surface onto $Z$ is also surjective, since

$$
qK-Z=K+\bigl((q-2)K+M\bigr)
\tag{32}
$$

has vanishing first cohomology by nef-big vanishing. The actual threefold-to-surface restriction and the Du Val resolution identify its section space with the corresponding quotient of $R_q$. Thus (31) proves (3). This simultaneous statement used both the global block separation and the numerical fixed-degree bound. Separate surjections onto individual cores would not suffice.

## Independent quartic contributions

On each minimal core, the [full-curve line-bundle calculation](minimal-elliptic-cycle-image-obstruction.md#the-line-bundle-calculation-with-the-full-curve-retained) gives

$$
h^0(F_i,qK)=q\qquad(q\ge1).
\tag{33}
$$

The restriction of the free system $|2K|$ is therefore a free two-dimensional space. Its square has three independent monomials, while $h^0(F_i,4K)=4$. Independence follows on the positive prime, where the resulting morphism onto $\mathbf P^1$ is nonconstant. Thus the intrinsic quadratic quotient on each core is one-dimensional.

The simultaneous restriction (3), in degrees two and four, identifies the quotient on the disjoint union as

$$
\frac{H^0(F,4K)}{\operatorname{im}\operatorname{Sym}^2H^0(F,2K)}
\simeq\bigoplus_{i=1}^s\mathbf C.
\tag{34}
$$

Every degree-one section vanishes on $F\le Z$. Hence products $R_1R_3$ vanish on it as well, and (34) is a quotient of the actual primitive quartic space. This proves (4). In particular, the contributions are linearly independent in the ambient ring; they are not merely individual nonzero restriction functionals.

The [intrinsic Francia multiplication theorem](fixed-cycle-francia-multiplication.md) identifies the presence of these cores with intrinsic failure of doubled-canonical normal generation. Equation (4) adds a simultaneous global count. It does not identify the whole primitive quotient with (34), nor remove any residual global gluing contribution by itself.

## The actual adjoint residue and contraction

Because the cores are disjoint and satisfy (12), adjunction identifies $L|_F$ with $\omega_F\simeq\mathcal O_F$. The exact sequence

$$
0\longrightarrow\mathcal O_\Sigma(K)
\longrightarrow\mathcal O_\Sigma(L)
\longrightarrow\mathcal O_F\longrightarrow0
\tag{35}
$$

has $H^1(\Sigma,K)=q(\Sigma)=0$. It proves (5), including independent residue sections on every core. For $s>0$, its next connecting map is dual to restriction of constants $\mathbf C\to\mathbf C^s$, so $h^1(\Sigma,L)=s-1$. No vanishing of $H^1(\Sigma,L)$ is being used.

To show that $|2L|$ is free, observe that outside $F$ the free system $|2K|$, multiplied by the defining section of $2F$, has no base point. On $F$, the restriction sequence has first term

$$
2L-F=2K+F=K+L.
\tag{36}
$$

Since $L$ is nef and big, Kawamata–Viehweg gives $H^1(\Sigma,K+L)=0$. Thus $H^0(2L)\to H^0(F,\mathcal O_F)$ is onto, and its sections generate at every point of the full core scheme. This proves freeness.

Let $g:\Sigma\to T$ be the Stein factorization of the morphism defined by $|2L|$. Since $L$ is big, this is a birational projective contraction to a normal projective surface. Its contracted curves are exactly those of $L$-degree zero. Formula (12) contracts every core. Outside $F$, the equality $LC=KC+FC=0$ holds exactly for a null curve disjoint from $F$. No such curve meets a core, and different cores have disjoint support. The core images $t_i$ are therefore distinct, with reduced exceptional support equal to that core's support. The remaining exceptional configurations are disjoint ADE configurations in the canonical null locus; they need not be entire connected components of that larger null locus.

The descent of $L$ at a core is actual. Equation (35) supplies a global section restricting to $1$ on that entire core. Its zero divisor misses the whole exceptional fibre over $t_i$. Properness of $g$ then supplies a neighborhood of $t_i$ on whose inverse image the section is nowhere zero, trivializing $L$. At the remaining exceptional ADE configurations, $F$ is absent and $L=K$ descends through the usual Du Val canonical contraction. Thus $L$ descends to an invertible sheaf on $T$.

On the complement of the exceptional locus, that descended sheaf is the canonical bundle, since $L=K+F$ and $F$ is exceptional. Its extension is therefore $\omega_T$. A normal surface is Cohen–Macaulay, so invertibility makes $T$ Gorenstein and proves the canonical identity in (6). This argument does not infer Cartier descent from numerical degree zero alone.

## Nonrationality length and invariant change

For a fixed core $F_i$, the line bundle $\mathcal O_{F_i}(-F_i)$ is nef of degree one. The full-curve calculation cited in (33) therefore gives

$$
H^1\bigl(F_i,\mathcal O_{F_i}(-nF_i)\bigr)=0
\qquad(n\ge1).
\tag{37}
$$

The actual thickening sequences

$$
0\longrightarrow\mathcal O_{F_i}(-nF_i)
\longrightarrow\mathcal O_{(n+1)F_i}
\longrightarrow\mathcal O_{nF_i}\longrightarrow0
\tag{38}
$$

give compatible isomorphisms

$$
H^1(nF_i,\mathcal O_{nF_i})\xrightarrow{\sim}
H^1(F_i,\mathcal O_{F_i})=\mathbf C
\qquad(n\ge1).
\tag{39}
$$

The $F_i$-adic and pulled-back maximal-ideal filtrations are cofinal because they have the same radical, namely the exceptional fibre support. The theorem on formal functions identifies (39) with the completion of $(R^1g_*\mathcal O_\Sigma)_{t_i}$. The maximal ideal acts trivially on $H^1(F_i,\mathcal O_{F_i})$: its action factors through the global function algebra $H^0(\mathcal O_{F_i})=\mathbf C$. Hence this stalk has length one and is annihilated by the maximal ideal. The other exceptional configurations are rational, proving the direct-image identity in (6).

Projection formula and $g_*\mathcal O_\Sigma=\mathcal O_T$ identify $H^0(T,K_T)$ with $H^0(\Sigma,L)$. Leray gives $q(T)=0$ and increases $\chi(\mathcal O)$ by $s$. Together with $K_T^2=L^2$, these prove (7).

The contraction is an actual projective surface construction with a Cartier canonical class and a computed first direct image. When a core is nonreduced, the discrepancy cycle in (6) retains its coefficients; no log-canonical or simple-elliptic classification is asserted for every core. Likewise, these constructions on one canonical resolution do not identify a relative family of cores as $S$ varies, and do not manufacture an ambient divisor or a crepant threefold transition.

## Global count and remaining step

The independent [actual quartic cohomology bound](canonical-quartic-cohomology-bound.md) controls the full primitive quotient, including its global gluing contribution. Combining it with (4) gives

$$
\boxed{s\le q_4\le h^1(Z,\mathcal O_Z)\le KZ.}
\tag{40}
$$

The further [actual fixed-quotient theorem](canonical-quartic-fixed-quotient.md) identifies $Q_4(R)$ with the intrinsic multiplication quotient on $Z$. Thus the global gluing issue is removed by that independent theorem, while (3)–(4) supply independent core quotients inside the resulting intrinsic description.

The canonical core count is bounded by the actual ring defect, while the adjoint residue calculation measures the same count by $p_g(T)-p_g(\Sigma)$. Neither inequality in (40) is silently replaced by equality. In particular, nonreduced fixed structure can have additional structure-sheaf cohomology, so counting distinct cores alone does not bound all of $h^1(\mathcal O_Z)$ from above. An absolute bound on this global count or an ambient operation compatible with the contraction remains a separate problem.
