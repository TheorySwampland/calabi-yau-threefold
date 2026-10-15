# Eliminating all squared-null primes

Research date: 2026-10-16. Status: new deductions from the completed residual inputs, pending separate independent review. The surface-positivity inclusion used below is already established; the new content is restriction proportionality, a negative-definite matrix, the simultaneous nef correction, and elimination with exact Hessian-rank accounting.

## Setting and result

Keep the canonical residual of [Radical twist acyclicity](radical-twist-acyclicity.md). Thus $Y$ is a projective $\mathbf Q$-factorial canonical threefold with $K_Y\sim0$ and $q(Y)=0$, with a smooth projective crepant resolution $g:X\to Y$ from a simply connected Calabi–Yau threefold. The nef Cartier divisor $D$ satisfies

$$
\nu(D)=2,\qquad c_2(X)g^*D=0,\qquad \kappa(Y,D)=-\infty,
$$

is cohomologically $1$-ample, and is numerically nontrivial on every prime divisor. Write

$$
R=\operatorname{rad}q_D,\qquad q_D(U,V)=DUV,\qquad
W=\mathbf RD+R,\qquad r=\dim R.
$$

The accepted inputs give the following facts.

* The cubic and the smooth-source Chern functional vanish on $W$; in particular, every triple product of elements of $W$ is zero, by polarization.
* The $D^2$-null primes form a finite list $E_1,\ldots,E_s$.
* [Surface positivity, numerical dimension two](chern-null-surface-positivity.md#numerical-dimension-two) gives

    $$
    E_i=\beta_iD+M_i,\qquad M_i\in R,\qquad \beta_i>0.
    \tag{1}
    $$

Fix an ample Cartier divisor $H$. The following conclusions hold.

1. For every $B\in W$, its restriction to $E_i$ is numerically proportional to the restriction of $D$.
2. The rational symmetric matrix

    $$
    A=(HE_iE_j)_{1\le i,j\le s}
    \tag{2}
    $$

    is negative definite. Consequently $s\le r$.

3. There are unique positive rational coefficients $a_i$ such that

    $$
    P=D+\sum_i a_iE_i
    \tag{3}
    $$

    is numerically trivial on every $E_i$. This divisor is nef, has numerical dimension two, and has zero smooth-source Chern pairing. Its square is a positive multiple of $D^2$, and

    $$
    \boxed{\operatorname{rank}q_P=\operatorname{rank}q_D.}
    \tag{4}
    $$

    The coefficients in (3) are independent of the auxiliary ample divisor $H$.

4. A finite sequence of $P$-trivial projective divisorial contractions and small flops removes exactly these $s$ primes. On its terminal canonical model $\overline Y$, the descended divisor $\overline P$ satisfies

    $$
    \boxed{\overline P^2F>0\quad\text{for every prime }F\subset\overline Y,}
    \tag{5}
    $$

    and

    $$
    \rho(\overline Y)=\rho(Y)-s,\qquad
    \operatorname{rank}q_{\overline P}=\operatorname{rank}q_D,\qquad
    \dim\operatorname{rad}q_{\overline P}=r-s.
    \tag{6}
    $$

The new divisor remains nonsemiample. The terminal model again has the specified smooth crepant source structure and zero Chern pairing. Since (5) excludes every $\overline P$-trivial prime, the accepted good-model argument restores cohomological $1$-ampleness on $\overline Y$.

If $s=0$, take $P=D$ and the empty birational sequence. The proof below treats $s>0$.

## Proportional restrictions

Let $f_i:S_i\to E_i\subset Y$ be a projective resolution of the normalization, with $S_i$ smooth. Put

$$
d_i=f_i^*D,\qquad b_i=f_i^*B.
$$

Here and below pullbacks of rational Cartier divisors are understood after clearing denominators. The divisor $d_i$ is nef and numerically nonzero, because $D$ is nontrivial on $E_i$. Moreover,

$$
d_i^2=D^2E_i=0.
$$

For $B\in W$, the vanishing of the cubic on $W$ gives

$$
d_ib_i=DE_iB=0,\qquad b_i^2=E_iB^2=0.
$$

On a smooth projective surface, the intersection form on the orthogonal complement of a nonzero nef isotropic class is negative semidefinite with kernel that class. Therefore

$$
\boxed{f_i^*B\equiv\lambda_i(B)f_i^*D.}
\tag{7}
$$

Numerical proportionality descends to all curves on $E_i$: a curve downstairs is dominated by a curve on $S_i$, after an ample cut in its inverse image when necessary. Thus (7) also expresses numerical proportionality on the possibly nonnormal prime itself. Its coefficient is

$$
\lambda_i(B)=\frac{HE_iB}{HDE_i}.
\tag{8}
$$

The denominator is positive. Although (8) uses $H$, the coefficient in (7) is intrinsic, so it is independent of $H$. In particular, as numerical curve classes on $Y$,

$$
E_iB\equiv\lambda_i(B)DE_i
=\lambda_i(B)\beta_iD^2
\qquad(B\in W).
\tag{9}
$$

This applies to every pair of null primes, not only to their self-intersections.

## Negative definiteness

If $\lambda_i(E_i)\ge0$, then $E_i$ is nef. Indeed, its intersection with a curve contained in $E_i$ is nonnegative by (7), and its intersection with any other curve is nonnegative by effectivity. A nonzero effective rational nef divisor on this klt $K$-trivial threefold is semiample by threefold log abundance. It would therefore have a moving Cartier multiple, contradicting the accepted rigidity of all $D^2$-null effective divisors. Hence

$$
\lambda_i(E_i)<0,\qquad HE_i^2<0.
\tag{10}
$$

For $i\ne j$, proper intersection of distinct effective rational Cartier primes gives

$$
HE_iE_j\ge0.
\tag{11}
$$

Suppose a connected block of the matrix $A$ has a nonnegative largest eigenvalue. Adding a sufficiently large scalar multiple of the identity and applying Perron–Frobenius gives a vector with strictly positive entries on that block whose image under $A$ is entrywise nonnegative. This vector can be chosen rational for the purpose at hand: if the eigenvalue is positive, use a sufficiently close positive rational vector; if it is zero, use a positive rational vector in the rational kernel. Extend the vector by zero on the other blocks, and write it as $v=(v_i)$.

The nonzero effective rational divisor

$$
B=\sum_i v_iE_i
$$

then satisfies $HBE_i\ge0$ for each prime in its support. Equations (7)–(8) imply that $B|_{E_i}$ is a nonnegative multiple of $D|_{E_i}$ on each such prime. Curves outside its support also have nonnegative $B$-degree. Thus $B$ is nef, giving the same contradiction to rigidity. Every connected block consequently has negative largest eigenvalue, proving that $A$ is negative definite.

The form $q_H(U,V)=HUV$ is nondegenerate Lorentzian. The vector $D$ has positive square $HD^2$, and $R$ is orthogonal to $D$ for $q_H$. Thus

$$
q_H|_W\text{ has signature }(1,r).
$$

The negative-definite span of the $E_i$ has dimension $s$, so $s\le r$. Negative definiteness also proves their numerical independence directly.

## Simultaneous nef correction

Set

$$
u_i=HDE_i>0,\qquad u=(u_i).
$$

The matrix $-A$ is positive definite with nonpositive off-diagonal entries. Its inverse has nonnegative entries. For example, writing $-A=tI-N$ with $N\ge0$ and $t>\rho(N)$ gives this from the convergent series for $(tI-N)^{-1}$. Its diagonal entries are strictly positive, so

$$
a=-A^{-1}u
\tag{12}
$$

has strictly positive rational entries. Define $P$ by (3). Equation (12) gives $HPE_i=0$, so (7) gives

$$
P|_{E_i}\equiv0
\qquad(1\le i\le s).
\tag{13}
$$

Every curve contained in the support of $\sum_i a_iE_i$ therefore has zero $P$-degree. Every other curve has nonnegative degree against both $D$ and the effective correction. Thus $P$ is nef.

Writing $A_{\mathrm{eff}}=\sum_i a_iE_i$, equation (13) gives $PA_{\mathrm{eff}}\equiv0$ as a numerical curve class. Therefore, by (1),

$$
\boxed{P^2\equiv PD\equiv cD^2,
\qquad c=1+\sum_i a_i\beta_i>0.}
\tag{14}
$$

Consequently $P^3=0$ and $P^2H>0$, so $\nu(P)=2$. The Chern pairing vanishes because $P\in W$. Formula (14) shows that the $P^2$-null primes are precisely the original $E_i$. Together with (13), it shows that the $P$-trivial primes and the $P^2$-null primes coincide.

For uniqueness and independence of $H$, divide row $i$ of $Aa=-u$ by $u_i$. The resulting system is

$$
1+\sum_j a_j\lambda_i(E_j)=0
\qquad(1\le i\le s).
\tag{15}
$$

Its coefficients are the intrinsic restriction coefficients from (7), and its matrix is invertible because $A$ is. Thus (3) is the unique divisor in $D+\operatorname{span}_{\mathbf R}\{E_i\}$ that is trivial on every $E_i$, independently of the chosen ample divisor.

The class $P$ cannot be semiample. Otherwise, after pulling back to $X$, its numerical-dimension-two morphism has a compact two-dimensional family of general curve fibres. Their $g^*D$-degree is zero by $DP^2=0$. The accepted covering-null-curve criterion used in [Radical twist acyclicity](radical-twist-acyclicity.md#moving-null-divisor) then makes $D$ semiample, contrary to the setting. If a positive multiple of $P$ were effective, effective-nef log abundance would make it semiample. Hence $\kappa(Y,P)=-\infty$ as well.

## Exact Hessian rank

Put

$$
K=\ker(D^2:N^1(Y)_{\mathbf R}\to\mathbf R).
$$

By (14), this is also the orthogonal complement of $P$ for $q_P$. For $U\in K$, equation (1) gives on $S_i$

$$
(f_i^*D)(f_i^*U)=DE_iU=\beta_iD^2U=0.
$$

The surface Hodge index theorem therefore gives

$$
E_iU^2\le0.
\tag{16}
$$

The form $q_D$ is negative semidefinite on $K$ with kernel $W$. Consequently

$$
q_P(U,U)=q_D(U,U)+\sum_i a_iE_iU^2\le0,
\qquad U\in K.
\tag{17}
$$

Equality in (17) forces $q_D(U,U)=0$, hence $U\in W$. Conversely, every term in (17) vanishes on $W$, by cubic vanishing there. Thus the kernel of $q_P|_K$ is exactly $W$.

The nef divisor $P$ has numerical dimension two, so its image in the nondegenerate Lorentzian quotient of $q_P$ is nonzero and isotropic. The kernel of the restriction to its orthogonal complement is therefore

$$
\mathbf RP+\operatorname{rad}q_P=W.
\tag{18}
$$

Since $P\notin\operatorname{rad}q_P$, equation (18) gives

$$
\dim\operatorname{rad}q_P=\dim W-1=r,
$$

proving (4) in every rank. More explicitly, (9) shows that $q_P(B,-)$ is a multiple of $D^2$ for $B\in W$, and evaluation on $H$ gives

$$
\operatorname{rad}q_P
=\{B\in W:HPB=0\}.
\tag{19}
$$

Thus the radical changes its position inside the fixed Lorentzian space $W$ without changing dimension. All $E_i$ lie in this new radical by (13).

There is an explicit identification of the radical directions that will be removed. With $c$ as in (14), the map

$$
T:R\longrightarrow\operatorname{rad}q_P,
\qquad
T(M)=M-\frac{HA_{\mathrm{eff}}M}{cD^2H}D
\tag{20}
$$

is an isomorphism: it is the projection to the hyperplane (19) along $D$, and $HPD=cD^2H>0$. Equation (13) gives

$$
T(M_i)=E_i\qquad\text{for }M_i=E_i-\beta_iD.
\tag{21}
$$

Thus the classes $M_i$ are independent in $R$.

## Removing the whole support

Apply the completed [Minimal model program for a nef-null support](null-support-mmp-dichotomy.md) to the nef class $P$ and the selected primes $E_1,\ldots,E_s$. It supplies a finite sequence of projective divisorial contractions and small flops through $\mathbf Q$-factorial canonical models with compatible smooth projective crepant resolutions. The class $P$ descends, its numerical dimension remains two, and every surviving selected prime remains numerically trivial for it. The unweighted surviving divisor

$$
E_N=\sum_{E_i\text{ surviving}}E_{i,N}
$$

is nef at the endpoint.

In this numerical-dimension-two situation, the nonzero endpoint alternative is impossible by Hodge index alone. If $E_N\ne0$, choose an ample divisor $H_N$ on the endpoint. Numerical triviality on every component gives

$$
P_NE_NH_N=0,\qquad P_N^2H_N>0.
$$

The Lorentzian form $q_{H_N}$ is negative definite on the orthogonal complement of $P_N$. A nonzero effective divisor has nonzero numerical class, so this forces $E_N^2H_N<0$. It contradicts nefness of $E_N$. Hence $E_N=0$, and precisely $s$ divisorial steps occur.

Every prime on the terminal model is the transform or image of a prime $F$ on $Y$ outside the selected list. Intersections with the square of the descended class are preserved through the sequence. For divisorial steps this is the projection formula; for small steps it follows from the common pullback and the vanishing of the correction over the small centre. Therefore (14) gives

$$
\overline P^2\overline F=P^2F=cD^2F>0.
$$

This proves (5). The same accepted MMP theorem preserves Hessian rank and the smooth-source Chern pairing, and removes exactly one radical direction at each divisorial step. Combining it with (4) proves (6). It also supplies the required smooth crepant source on the terminal model. Semiampleness and sections of the descended line bundle are preserved by the $P$-trivial birational operations, so $\overline P$ remains nonsemiample with Kodaira dimension $-\infty$.

Finally, the absence of $\overline P$-trivial primes and the retained crepant source put the endpoint in the good-model setting of [Euler cone, application to the reduced model](canonical-radical-euler-cone.md#application-to-the-reduced-model). That accepted argument supplies cohomological $1$-ampleness again.

The divisor-space quotient through the sequence identifies the new radical with the old radical modulo the explicit directions in (21):

$$
\boxed{\operatorname{rad}q_{\overline P}
\simeq R/\operatorname{span}_{\mathbf R}\{E_i-\beta_iD:1\le i\le s\}.}
\tag{22}
$$

This identification uses the adjustment $T$ before pushing forward. Directly pushing forward a class of $R$ need not put it in the new radical: the class $M_i$ pushes forward to $-\beta_i\overline P$.

## Endpoint null curves

Equation (5) has a further consequence for actual curves. On a resolution of the normalization of any prime surface $F\subset\overline Y$, the pullback of $\overline P|_F$ is nef and big. By Kodaira's lemma, write this surface class as an ample rational class plus an effective rational divisor. Every curve of zero degree against the nef class must be a component of that effective divisor. Descending to $F$ shows that

$$
\boxed{\text{each prime surface contains only finitely many integral }
\overline P\text{-null curves}.}
\tag{23}
$$

In particular, no positive-dimensional algebraic family of distinct integral $\overline P$-null curves can exist. A one-parameter subfamily would sweep out a prime surface, contradicting (23). This statement concerns distinct reduced curves, not infinitesimal deformations or nonreduced structure on a parameter space.

Fix an ample Cartier divisor on $\overline Y$. For each degree, the Chow variety of effective one-cycles has finite type. The locus of integral cycles is open, and the $\overline P$-degree is constant on connected families. Hence infinitely many integral null curves of the same ample degree would give a positive-dimensional family of them. There are therefore only finitely many null curves of each ample degree.

It follows that the full set of actual null curves is at most countable. If it is infinite, their union is Zariski dense and their ample degrees are unbounded. Indeed, a proper closed subset has finitely many surface and curve components, and (23) makes each such component contain only finitely many null curves. This does not exclude infinitely many isolated curves with dense union.

## A finite total of twisted differential sections

Write the endpoint as $g':X'\to Y'=\overline Y$, put $D'=\overline P$ and $L'=g'^*D'$, and set

$$
\Gamma'=\{B\in\operatorname{Pic}(Y'):(D')^2B=0\}.
$$

The sums below run over line-bundle isomorphism classes in $\Gamma'$, not over representatives as Cartier divisors. The smooth source $X'$ remains simply connected: the retained smooth sources change only by the smooth flops supplied by the accepted lifting theorem.

For every effective cotangent tensor representation $E$ on $X'$, the completed [null-twist module theorem](uniform-radical-acyclicity-lead.md#all-twists-in-one-determinant) gives

$$
\boxed{\sum_{B\in\Gamma'}h^0\bigl(X',E\otimes\mathcal O_{X'}(g'^*B)\bigr)
\le\operatorname{rank}E.}
\tag{24}
$$

Indeed, every $(L')^2$-null prime $T_j$ upstairs is $g'$-exceptional: a prime dominating $F\subset Y'$ has square degree $(D')^2F>0$. The exceptional-prime lattice meets $g'^*\operatorname{Pic}(Y')$ only in zero. To see this at the level needed here, a linear equivalence $g'^*B\sim\sum_j n_jT_j$ pushes forward to $B\sim0$; independence of the exceptional prime classes then forces all $n_j=0$. Consequently each shift of the null-prime polynomial ring in the module embedding contributes at most one one-dimensional graded piece on the pulled-back lattice. This proves (24).

For the generic-rank equality, repeat the determinant construction using only sections with pulled-back degrees $g'^*B$, $B\in\Gamma'$. Let their generic span have dimension $r_E$, choose a homogeneous generic basis of degrees $g'^*B_1,\ldots,g'^*B_{r_E}$, and denote its full wedge divisor by $A_0$. Semipositivity makes $A_0$ square-null, hence exceptional. The $i$-th omitted-basis wedge coordinate of a section of degree $g'^*B$ lies in

$$
H^0\bigl(X',\mathcal O_{X'}(A_0+g'^*(B-B_i))\bigr).
$$

If this coordinate is nonzero, its effective divisor is square-null and exceptional. Independence of the pullback and exceptional divisor spaces therefore gives $B=B_i$; numerical equivalence suffices here because $\operatorname{Pic}(Y')$ injects into the torsion-free Picard group of $X'$. For $B=B_i$, null-divisor rigidity makes the coordinate space one-dimensional. Thus the entire direct sum over pulled-back degrees injects into $\mathbf C^{r_E}$. Its total dimension is at most $r_E$, while the dimension of its generic span is at most that total dimension. Hence the total is exactly $r_E$.

For differential forms define

$$
n_p=\sum_{B\in\Gamma'}
h^0\bigl(X',\Omega_{X'}^p\otimes\mathcal O_{X'}(g'^*B)\bigr),
\qquad p=1,2.
$$

Then

$$
\boxed{n_1\le2,\qquad n_2\le2,\qquad n_1+n_2\le3.}
\tag{25}
$$

For the individual bounds, suppose $n_p=3$. The preceding generic-rank equality supplies three generically independent homogeneous sections with twists $B_1,B_2,B_3\in\Gamma'$. Since $\det\Omega_{X'}^p\simeq\mathcal O_{X'}$, their full wedge is a nonzero section of $\mathcal O_{X'}(g'^*(B_1+B_2+B_3))$. Its effective divisor is $(L')^2$-null, hence exceptional. By $g'_*\mathcal O_{X'}=\mathcal O_{Y'}$, the wedge descends to a scalar section downstairs. Its divisor must be zero because $Y'$ has no squared-null prime. The descended section, and hence its pullback, is nowhere zero. Therefore

$$
\Omega_{X'}^p\simeq
\bigoplus_{i=1}^3\mathcal O_{X'}(-g'^*B_i).
\tag{26}
$$

This is impossible. A simply connected smooth Calabi–Yau threefold has irreducible $\mathrm{SU}(3)$ holonomy; the cotangent bundle is stable, and $\Omega_{X'}^2\simeq(\Omega_{X'}^1)^*$ is stable as well. The holonomy decomposition is recalled in [Beauville, §2](https://math.univ-cotedazur.fr/u/beauvill/pubs/rhag.pdf#page=5), and cotangent stability is recorded explicitly in [Anella–Höring, Remark 3.3](https://www.numdam.org/item/10.5802/jep.175.pdf#page=12). A stable bundle has no nontrivial direct-sum decomposition. This excludes (26).

Finally, a twisted one-form of degree $B$ and a twisted two-form of degree $C$ cannot have nonzero wedge. Such a wedge would be a nonzero scalar section with null degree $B+C$, so it would be nowhere zero and $B+C\sim0$. Under the volume-form identification $\Omega_{X'}^2\simeq(\Omega_{X'}^1)^*$, the two sections would then give maps

$$
\mathcal O_{X'}(-g'^*B)\longrightarrow\Omega_{X'}^1
\longrightarrow\mathcal O_{X'}(-g'^*B)
$$

whose composite is a nonzero constant. This splits off a line bundle, again contradicting stability. Thus the generic spans of all the twisted one-forms and two-forms annihilate each other under the perfect pairing $\Omega_{X',\eta}^1\times\Omega_{X',\eta}^2\to K_{X',\eta}$. Their dimensions are $n_1,n_2$, so $n_1+n_2\le3$, proving (25).

## Scope

The residual can therefore be normalized further: after changing the nef divisor and performing the specified birational operations, there are no prime divisors with zero square pairing. The exact cost is one canonical-model Picard direction and one Hessian-radical direction for each removed prime; Hessian rank is unchanged throughout the entire construction.

This does not bound the remaining radical. The finite actual null-prime cone has been removed, and actual null curves have the restrictions above, but the closed pseudoeffective face may still contain limits of divisors of positive square degree. Likewise, the argument does not identify the whole closed null face of the curve cone with the cone generated by actual null curves. These limiting questions remain distinct from the elimination proved here.
