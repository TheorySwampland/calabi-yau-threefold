# Simultaneous reduction of Chern-zero prime divisors

Date: 2026-10-27. Status: derived finite-support, simultaneous projection, and contraction theorem in the proportional-square branch with no initially fully null prime. The new deductions await independent mathematical review. The theorem does not produce a Chern-zero prime or a moving curve in the Chern ray. The prime-free smooth residual and unrestricted deformation finiteness remain unresolved.

## Result

Let \(X\) be a smooth strict projective Calabi–Yau threefold, and let \(\alpha\) be nef of numerical dimension two. Assume

\[
\alpha^2=\kappa c_2(X),\qquad \kappa>0,\qquad c_2(X)\ne0,
\tag{SP1}
\]

and assume that no prime divisor is fully \(\alpha\)-null. Here fully null means that the restricted class is numerically zero, equivalently that its pullback to a resolution of the normalization is numerically zero. Fix an ample integral class \(H\).

Either there is a nonzero rational nef Chern-zero class, or the following assertions hold simultaneously.

* There are finitely many prime divisors \(E_1,\ldots,E_r\) with \(c_2(X)E_i=0\), and \(r\le\rho(X)-1\). Their classes are linearly independent.
* The rational symmetric matrix and positive vector

    \[
    M_{ij}=HE_iE_j,\qquad b_i=H\alpha E_i>0
    \tag{SP2}
    \]

    satisfy \(M<0\), and \(u=-M^{-1}b\) has strictly positive coordinates.
* The class

    \[
    \beta=\alpha+\sum_{i=1}^r u_iE_i
    \tag{SP3}
    \]

    is nef, has numerical dimension two and Chern degree zero, and its fully null prime divisors are exactly \(E_1,\ldots,E_r\).
* If \(W(a)\) denotes the minimal rational linear envelope of a real class \(a\), then

    \[
    W(\beta)=T\bigl(W(\alpha)\bigr),
    \qquad
    T(x)=x-\sum_{i,j=1}^r E_i(M^{-1})_{ij}\,HxE_j.
    \tag{SP4}
    \]

    Thus \(T\) is a rational linear projection with kernel \(\operatorname{span}_{\mathbb R}\{E_1,\ldots,E_r\}\) and image its \(q_H\)-orthogonal complement, where \(q_H(x,y)=Hxy\). It need not be injective on \(W(\alpha)\).
* Every original \(\alpha\)-null curve on \(X\) remains \(\beta\)-null. In fact, every zero prime \(E_i\) has degree zero on every such curve. All those rational curve equations consequently vanish on \(W(\beta)\).

For \(r=0\), the conventions are \(\beta=\alpha\) and \(T=\mathrm{id}\).

The [full-null contraction theorem](general-full-null-contraction.md#result) then gives

\[
X\dashrightarrow Z\overset{g}{\longrightarrow}Y,
\qquad \beta_Z=g^*\gamma,
\tag{SP5}
\]

where the first map consists of finitely many smooth \(\beta\)-null flops, \(g\) is a projective smooth crepant resolution of a \(\mathbb Q\)-factorial canonical Gorenstein target, and its exceptional prime divisors are exactly the transforms of the \(E_i\). In particular, \(\rho(Y)=\rho(X)-r\).

There is a nonzero rational numerical curve functional \(\ell_Y\), obtained by transporting the original \(c_2(X)\), such that

\[
\gamma^2=\lambda\ell_Y\quad\text{for some }\lambda>0,
\qquad
\ell_Y(P)>0\quad\text{for every prime divisor }P\subset Y.
\tag{SP6}
\]

This is strict positivity of the transported square functional. It does **not** identify \(\ell_Y\) with the intrinsic target functional \(D\mapsto c_2(Z)g^*D\), or with an orbifold Chern class.

The contraction transports \(W(\beta)\), its nef cone, and its Chern functional exactly as in the cited theorem. The shift preserves every original \(\alpha\)-null curve equation on \(X\), by combining surface duality with the complete zero-prime support. This does not assert preservation of every arbitrary rational linear equation vanishing on \(\alpha\), or of a transported history functional that has not been identified with such an actual curve equation. The result leaves an already prime-free residual unchanged.

## Restriction to a zero prime

Assume from now on that no nonzero rational nef Chern-zero class exists. Equation (SP1) implies \(c_2(X)\alpha=0\) because \(\alpha^3=0\), and it implies nonnegative Chern degree for every effective prime because \(\alpha\) is nef.

Let \(E\) be any Chern-zero prime. Its restriction \(\alpha|_E\) is nonzero by hypothesis. The [arbitrary-prime selector](general-singular-null-prime-selection.md#result), including its normalization and conductor analysis, says that either \(E\) itself is nef or

\[
E|_E\equiv-c_E\alpha|_E,
\qquad c_E>0,
\qquad
\alpha+\frac1{c_E}E\in\operatorname{Nef}(X)\cap c_2(X)^\perp.
\tag{SP7}
\]

The first alternative is excluded. Therefore every zero-prime class belongs to

\[
U=\operatorname{span}_{\mathbb R}
\bigl(\operatorname{Nef}(X)\cap c_2(X)^\perp\bigr).
\tag{SP8}
\]

The [full-face product theorem](general-full-chern-face-selection.md#the-full-face-product-structure) applies, since (SP1) excludes negative-Chern primes. It gives

\[
uv=\frac{Huv}{c_2(X)H}\,c_2(X)\quad(u,v\in U),
\qquad U^3=0.
\tag{SP9}
\]

In particular, \(E_i^2\) is a multiple of \(c_2(X)\), and (SP7) gives

\[
HE_i^2=-c_{E_i}H\alpha E_i<0.
\tag{SP10}
\]

Consider two distinct zero primes \(E_i,E_j\). On a resolution \(\mu_i:S_i\to E_i\) of the normalization, put

\[
a_i=\mu_i^*(\alpha|_{E_i}),
\qquad A_{ij}=\mu_i^*(E_j|_{E_i}).
\]

The class \(a_i\) is nonzero and nef, with square zero. The divisor \(A_{ij}\) is effective: it is the pullback of the restriction of the effective Cartier divisor \(E_j\), which does not contain \(E_i\). Equations (SP1) and (SP9) give

\[
a_iA_{ij}=\alpha E_iE_j=0,
\qquad A_{ij}^2=E_iE_j^2=0.
\tag{SP11}
\]

Surface Hodge index says that the intersection form on \(a_i^\perp\) is negative semidefinite with radical \(\mathbb Ra_i\). Hence \(A_{ij}\) is a multiple of \(a_i\). Its effective sign, evaluated against \(\mu_i^*(H|_{E_i})\), determines that multiple. Together with (SP7), this proves the uniform restriction identity

\[
\boxed{
\mu_i^*(E_j|_{E_i})
=\frac{M_{ij}}{b_i}\,a_i
\quad\text{for every }i,j,
}
\tag{SP12}
\]

where \(M_{ij}=HE_iE_j\) and \(b_i=H\alpha E_i>0\). The diagonal entries are negative and the off-diagonal entries are nonnegative. No smoothness or normality of the original primes is required.

## A matrix alternative and finite support

Take any finite collection of distinct zero primes, with matrix \(M\). Suppose it were not negative definite. Decompose it into connected blocks using its positive off-diagonal entries. Some block has largest eigenvalue \(\lambda_{\max}\ge0\). Adding a sufficiently large scalar multiple of the identity makes that block nonnegative and irreducible. The elementary Perron–Frobenius theorem gives a strictly positive eigenvector for its largest eigenvalue. Extending by zero to the other blocks yields

\[
v\ge0,\qquad v\ne0,\qquad Mv\ge0.
\tag{SP13}
\]

Since \(M\) is rational, the feasible polyhedron

\[
\{v\ge0:Mv\ge0,\ \textstyle\sum_i v_i=1\}
\]

is rational. A nonempty rational polyhedron contains a rational point, so \(v\) in (SP13) can be chosen rational.

Set \(D=\sum_i v_iE_i\). For every prime in its support, (SP12) gives

\[
\mu_i^*(D|_{E_i})=\frac{(Mv)_i}{b_i}\,a_i,
\tag{SP14}
\]

which is nef. For every curve outside its support, the effective rational divisor \(D\) has nonnegative degree. Lifting curves contained in a support prime to its normalization resolution therefore proves that \(D\) is nef on \(X\). It is nonzero because \(H^2D>0\), rational, and Chern-zero. This contradicts the standing exclusion.

Thus the matrix of every finite collection of zero primes is negative definite. Each such collection is numerically independent, since a dependence would give a nonzero vector in the matrix kernel. The ample Hodge form \(q_H\) has signature \((1,\rho(X)-1)\), so a negative definite subspace has dimension at most \(\rho(X)-1\). No collection can exceed that size. This proves finiteness of the entire zero-prime set, its linear independence, and the bound on \(r\).

This argument does not require numerical equivalence to be converted into linear equivalence, or a pencil to be constructed from a divisor relation.

## The simultaneous shift

Use all zero primes in (SP2). The matrix \(-M\) is positive definite with nonpositive off-diagonal entries. Its inverse has nonnegative entries. One direct proof is to write \(-M=sI-N\), where \(N\) is entrywise nonnegative and \(s\) is sufficiently large; positive definiteness implies that the spectral radius of \(N/s\) is less than one, so

\[
(-M)^{-1}=\frac1s\sum_{k\ge0}(N/s)^k\ge0.
\tag{SP15}
\]

The identity term makes its diagonal strictly positive. Since every \(b_i>0\), the vector \(u=-M^{-1}b\) is strictly positive.

Equation (SP12) gives

\[
\mu_i^*(\beta|_{E_i})
=\left(1+\frac{(Mu)_i}{b_i}\right)a_i=0.
\tag{SP16}
\]

For a curve outside the union of all \(E_i\), the sum added in (SP3) has nonnegative degree, so \(\beta\) is nef everywhere. Its Chern degree is zero. It belongs to \(U\), so (SP9) gives \(\beta^3=0\), while

\[
H\beta^2
=H\alpha^2+2b^{\mathsf T}u+u^{\mathsf T}Mu
=H\alpha^2+b^{\mathsf T}u>0.
\tag{SP17}
\]

Consequently \(\nu(\beta)=2\), and again by (SP9),

\[
\beta^2=\lambda c_2(X),
\qquad
\lambda=\frac{H\beta^2}{Hc_2(X)}>0.
\tag{SP18}
\]

Every \(E_i\) is fully \(\beta\)-null by (SP16). Conversely, a fully \(\beta\)-null prime \(P\) satisfies \(\beta^2P=0\); equation (SP18) gives \(c_2(X)P=0\), so \(P\) is one of the \(E_i\). The fully null set is therefore exactly the complete zero-prime set.

The formula (SP4) follows by applying the same orthogonal projection to an arbitrary class. Its coefficients are rational because the classes \(E_i,H\) and the matrix \(M\) are rational. For any rational linear map \(T\) and real vector \(a\), one has

\[
W(Ta)=T(W(a)).
\tag{SP19}
\]

Indeed, the right-hand side is a rational subspace containing \(Ta\), which proves one inclusion. Every rational functional vanishing on \(Ta\) pulls back to a rational functional vanishing on \(a\), hence on \(W(a)\), which proves the opposite inclusion. Taking \(a=\alpha\) proves the claimed envelope identity.

## The transported square on the target

Apply the full-null contraction theorem to \(\beta\), whose fully null set has just been identified. It gives (SP5) and an exact rational isomorphism between \(W(\beta)\) and \(W(\gamma)\), preserving nefness and the Chern pairing.

Let \(\theta:N^1(X)_{\mathbb R}\to N^1(Z)_{\mathbb R}\) be the rational strict-transform isomorphism supplied by the smooth flop sequence, and define

\[
\ell_Z=c_2(X)\circ\theta^{-1},
\qquad
\ell_Y(D)=\ell_Z(g^*D).
\tag{SP20}
\]

These are rational functionals. Intersections with two factors of \(\beta\) are preserved under every \(\beta\)-null flop: the cubic correction has a factor \((\beta C)^2=0\) for each flopping curve. Equivalently, the two nef factors descend to the common contraction and the projection formula applies to the remaining divisor. Equation (SP18) therefore gives

\[
\beta_Z^2=\lambda\ell_Z,
\qquad
\gamma^2=\lambda\ell_Y.
\tag{SP21}
\]

Let \(P\subset Y\) be any prime. Because \(Y\) is \(\mathbb Q\)-factorial, its pullback has the form

\[
g^*P=P_Z+\sum_i a_iE_{i,Z},
\tag{SP22}
\]

with \(P_Z\) its strict transform and \(a_i\in\mathbb Q\). The prime \(P_X=\theta^{-1}P_Z\) on \(X\) is not among the contracted \(E_i\). By completeness of their list,

\[
\ell_Y(P)
=c_2(X)P_X+\sum_i a_i c_2(X)E_i
=c_2(X)P_X>0.
\tag{SP23}
\]

This proves (SP6). In particular, \(\ell_Y\) is nonzero and nonnegative on the pseudoeffective divisor cone by continuity. A Chern-zero assertion about the target is not used in this argument: \(\ell_Y\) is explicitly the old Chern functional transported through strict transform and pullback.

The intrinsic smooth-source functional

\[
c_Y(D)=c_2(Z)g^*D
\]

can differ from \(\ell_Y\) because the preceding smooth flops change the Chern pairing on classes outside the transported rational envelope. What the full-null theorem does ensure is

\[
c_Y|_{W(\gamma)}=0,
\]

and exact return of a rational nef selector in \(W(\gamma)\) to a rational nef Chern-zero class in \(W(\beta)\subset N^1(X)_{\mathbb R}\).

## Preservation of the original null curves

Every zero prime in fact annihilates every original \(\alpha\)-null curve. Fix \(E_i\). Because \(E_i\in U\) and \(H\alpha^2>0\), for sufficiently small \(t>0\) the class

\[
a_t=\alpha-tE_i\in U
\quad\text{satisfies}\quad
Ha_t^2>0,\qquad H\alpha a_t>0.
\tag{SP24}
\]

The [surface-duality lemma](general-smooth-euler-zero-selector.md#a-cone-from-one-dimensional-products) applies on the real subspace \(U\) using (SP9); rationality of \(U\) is not required for that lemma. It makes \(a_t\) pseudoeffective. Write its divisorial Zariski decomposition as

\[
a_t=P_\sigma(a_t)+N_\sigma(a_t).
\tag{SP25}
\]

Both terms are pseudoeffective and \(c_2(X)a_t=0\). Since the Chern functional is nonnegative on the pseudoeffective cone, both terms have Chern degree zero. Every prime in the finite effective divisor \(N_\sigma(a_t)\) is therefore one of the \(E_j\). The class \(P_\sigma(a_t)\) belongs to the closed movable cone and has Chern degree zero, so it is nef by the [real movable Chern-zero theorem](general-chern-null-boundary.md#a-movable-chern-zero-class-is-nef).

Let \(C\subset X\) be an integral curve with \(\alpha C=0\). If \(C\) is contained in a zero prime \(E_j\), formula (SP12), after lifting the curve to the normalization resolution, gives

\[
E_iC=\frac{M_{ji}}{b_j}\,\alpha C=0.
\tag{SP26}
\]

If \(C\) is contained in no zero prime, every component of \(N_\sigma(a_t)\) has nonnegative degree on \(C\), as does its nef positive part. Thus (SP25) gives

\[
0\le a_tC=-tE_iC.
\]

Effectivity of \(E_i\), together with \(C\not\subset E_i\), gives \(E_iC\ge0\). Hence \(E_iC=0\) in this case as well. We have proved

\[
\boxed{
\alpha C=0\ \Longrightarrow\ E_iC=0\text{ for every }i
\ \Longrightarrow\ \beta C=0.
}
\tag{SP27}
\]

The functional \(x\mapsto xC\) is rational. Its vanishing at \(\beta\) implies vanishing on \(W(\beta)\), and the subsequent full-null contraction preserves the resulting equation exactly. A rational nef selector in the target envelope therefore returns to a selector annihilating every original \(\alpha\)-null curve on \(X\).

This is stronger than the one-prime shift alone. The additional input is pseudoeffectivity of \(\alpha-tE_i\), which supplies the opposite sign on a curve outside the entire zero-prime union. It does not make \(W(\beta)=W(\alpha)\) or preserve arbitrary rational functionals not covered by the curve argument. In particular, a history constraint transported from another model still needs an actual current null-curve realization, or a separate verification that it vanishes on every \(E_i\).

The companion [full-face null-preservation theorem](general-smooth-euler-zero-selector.md#actual-null-curves-throughout-the-full-face) strengthens (SP27) to every \(u\in U\), and does not require exclusion of a rational selector. It applies the same argument to both \(\alpha+tu\) and \(\alpha-tu\), using surface Hodge index for their restrictions to every zero prime.

## A finite-wall description inside the real face span

Under the no-rational-selector alternative of the theorem, put

\[
F=\operatorname{Nef}(X)\cap c_2(X)^\perp,
\qquad
\overline{\mathcal P}_U
=\{u\in U:Hu^2\ge0,\ H\alpha u\ge0\}.
\tag{SP28}
\]

The restriction of \(q_H\) to \(U\) is Lorentzian by the full-face theorem, so \(\overline{\mathcal P}_U\) is its closed positive cone oriented by \(\alpha\). Then

\[
\boxed{
F=\overline{\mathcal P}_U
\cap\bigcap_{i=1}^r\{u:HuE_i\ge0\}.
}
\tag{SP29}
\]

In particular, \(\alpha\) belongs to the relative interior of \(F\) in \(U\). Set

\[
U'=U\cap\operatorname{span}_{\mathbb R}\{E_1,\ldots,E_r\}^{\perp_{q_H}}.
\tag{SP30}
\]

The simultaneous equality face is the entire closed positive Lorentz cone in \(U'\):

\[
F\cap U'=\overline{\mathcal P}_U\cap U'.
\tag{SP31}
\]

Its positive direction is \(\beta\). The rational projection \(T\) restricts to the orthogonal projection \(U\to U'\), but neither \(U\) nor \(U'\) is asserted to be rational.

**Proof.** A nef class belongs to the right-hand side of (SP29), by nonnegative nef intersections and nonnegative restriction degree against each effective prime. Conversely, take \(u\in U\) with \(Hu^2>0\), \(H\alpha u>0\), and \(HuE_i\ge0\) for every \(i\). Surface duality makes \(u\) pseudoeffective. As in (SP25), its positive part is nef and its negative part is supported on the \(E_i\). Therefore \(u\) has nonnegative degree on every curve outside their union.

For a curve contained in \(E_i\), apply (SP9) on the normalization resolution. The restricted class of \(u\) has square zero and is orthogonal to the nonzero nef isotropic class \(a_i\). Surface Hodge index gives

\[
\mu_i^*(u|_{E_i})
=\frac{HuE_i}{b_i}\,a_i,
\tag{SP32}
\]

which is nef by the assumed sign. Hence \(u\) is nef everywhere. For any boundary class on the right-hand side of (SP29), add \(\epsilon\alpha\). The resulting class has positive square, the positive orientation, and all the required nonnegative restriction degrees. The preceding argument makes it nef, and closure as \(\epsilon\downarrow0\) proves the boundary case.

At \(\alpha\), the square is positive and every inequality in (SP29) is strict, so a relative neighborhood in \(U\) lies in \(F\). Finally, intersect (SP29) with \(U'\). All its halfspace conditions become equalities, leaving exactly the cone in (SP31). The span of the \(E_i\) is negative definite, while \(\beta\in U'\) has positive square, so the induced form on \(U'\) is again Lorentzian. \(\square\)

This is a finite-wall description inside a possibly irrational real subspace. It supplies no rational positive direction in that subspace by itself.

## Boundary

The theorem removes all zero primes in one explicitly described shift followed by one finite null program. It does not force the restricted cubic on \(W(\beta)\) to vanish, and the shift is the identity when the original residual already has no Chern-zero prime. Nor does strict positivity in (SP6) turn the rational ray \(\mathbb R_{\ge0}\gamma^2\) into an attained moving algebraic curve family. Those remain additional geometric requirements.
