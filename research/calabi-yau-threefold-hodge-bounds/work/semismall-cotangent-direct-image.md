# Cotangent direct image of a semismall threefold resolution

Date: 2026-10-23. Status: a deduction from semismall decomposition and the Kebekus–Schnell support theorem, pending independent mathematical review. The statement includes monodromy, singular curve centres, nonnormal exceptional divisors, ramification, and special fibres. It identifies the full curve quotient of both first cotangent direct images, without a conductor correction.

## Result

Let $f:X\to Y$ be a projective birational morphism from a smooth projective threefold to a normal projective threefold with canonical singularities. Assume that $f$ is an isomorphism over $Y_{\mathrm{reg}}$ and that every fibre has dimension at most one. Thus $f$ is semismall.

List its exceptional prime divisors as $E_1,\ldots,E_s$. Each maps onto a curve. Choose a smooth projective resolution $\widetilde E_i\to E_i$, and write its Stein factorization over the image as

$$
\widetilde E_i\xrightarrow{p_i}C_i\xrightarrow{\nu_i}Y.
\tag{1}
$$

Here $C_i$ is a smooth projective curve, $p_i$ has connected fibres, and $\nu_i$ is finite onto its image. There are coherent sheaves $P_1,P_2$, supported at finitely many points, and coherent-sheaf decompositions

$$
\boxed{
\begin{aligned}
R^1f_*\Omega_X^1
&\simeq\bigoplus_{i=1}^s(\nu_i)_*\mathcal O_{C_i}\oplus P_1,\\
R^1f_*\Omega_X^2
&\simeq\bigoplus_{i=1}^s(\nu_i)_*\omega_{C_i}\oplus P_2.
\end{aligned}
}
\tag{2}
$$

The finite sheaves are not asserted to vanish or to have uniformly bounded length. They are exactly the maximal zero-dimensional subsheaves of the respective direct images. Consequently the quotients by zero-dimensional torsion are the displayed finite pushforwards, with no further modification at the special points of the image curves. The direct-sum formulas may be used after choosing decomposition isomorphisms; the maximal zero-dimensional subsheaves and their quotients are intrinsic and require no choice of splitting.

The curves in (1) satisfy

$$
g(C_i)=q(\widetilde E_i).
\tag{3}
$$

They need not be the normalizations of the image curves: nontrivial diagram monodromy can produce a finite cover of that normalization. Formula (3), rather than the genus of the possibly singular image curve, is the relevant genus statement.

If $K_X\simeq\mathcal O_X$, contraction with a volume form identifies $T_X\simeq\Omega_X^2$. For every ample line bundle $A$ on $Y$ and every integer $m>0$ satisfying

$$
m\deg(\nu_i^*A)>2g(C_i)-2
\qquad\text{for every }i,
\tag{4}
$$

the curve quotient of $R^1f_*T_X\otimes A^{-m}$ has no nonzero global section. If all $q(\widetilde E_i)\le1$, condition (4) holds for every $m\ge1$.

## The finite cover of the exceptional curve

At a general point of a singular curve of $Y$, a transverse slice has a Du Val surface singularity. Its resolution has a finite set of irreducible exceptional rational curves. The monodromy of this set is a permutation representation. The global exceptional primes correspond to its orbits.

For the orbit associated with $E_i$, the finite étale cover over the smooth open stratum that labels those components extends uniquely to the finite morphism $\nu_i:C_i\to Y$ in (1). Indeed the geometric generic fibre of $\widetilde E_i\to C_i$ is a projective line. This identifies the component-label cover with the Stein factor. Normality makes $C_i$ smooth.

The smooth surface $\widetilde E_i$ is birational over $C_i$ to a projective-line bundle. Resolve that birational map by smooth surface blowups. Such blowups do not change the higher direct images of the structure sheaf, so

$$
(p_i)_*\mathcal O_{\widetilde E_i}=\mathcal O_{C_i},
\qquad
R^1(p_i)_*\mathcal O_{\widetilde E_i}=0.
\tag{5}
$$

Leray proves (3). This argument permits nonnormal $E_i$, because the calculation takes place on its smooth resolution. It also shows that the genus remains the same for every choice of that resolution.

## Semismall decomposition

We use the convention that $\mathbb Q_Z^H[\dim Z]$ is the constant polarizable Hodge module on a smooth variety $Z$, and $\operatorname{IC}_Y^H$ is the intersection Hodge module of $Y$. The semismall decomposition theorem identifies

$$
Rf_*\mathbb Q_X^H[3]
\simeq\operatorname{IC}_Y^H
\oplus\bigoplus_{i=1}^s(\nu_i)_*\mathbb Q_{C_i}^H[1](-1).
\tag{6}
$$

For the relevant-stratum description and the permutation local systems, see [de Cataldo–Migliorini, *The Decomposition Theorem, perverse sheaves and the topology of algebraic maps*, §2.2.1 and Theorem 2.23](https://www.math.stonybrook.edu/~mde/papers/bams.pdf#page=23). The Hodge-module direct-image decomposition and its relation to forms are recorded in [Kebekus–Schnell, *Extending holomorphic forms from the regular locus of a complex space to a resolution of singularities*, §8.3–8.4](https://www.math.stonybrook.edu/~cschnell/pdf/papers/ratlExt.pdf#page=26).

Only strata satisfying $2\dim f^{-1}(y)+\dim S=3$ occur. Apart from the open stratum, these are curve strata with one-dimensional fibres. A point with a one-dimensional fibre is not relevant, since $2<3$. There are therefore no point-supported Hodge-module summands in (6). This does not mean that the coherent sheaves $P_1,P_2$ in (2) vanish: they arise from graded pieces of the intersection Hodge module, not from point-supported summands of (6).

The finite-cover expression in (6) includes the whole permutation representation; no trace-zero restriction is imposed. A finite morphism from a smooth curve is small, so its direct image of the constant Hodge module is the intermediate extension of the local system on the étale locus. Thus (6) extends over every ramification or singular point of the image curve. Replacing $(\nu_i)_*\mathcal O_{C_i}$ by the structure sheaf of the image curve would lose precisely this control.

## The two graded pieces

For a smooth $d$-fold $Z$, the filtered de Rham convention gives

$$
\operatorname{gr}_{-p}^F\operatorname{DR}(\mathbb Q_Z^H[d])
\simeq\Omega_Z^p[d-p].
\tag{7}
$$

Proper direct image commutes with this graded de Rham functor. This is [Kebekus–Schnell, equation (8.0.2) and the resulting decomposition (8.0.3)](https://www.math.stonybrook.edu/~cschnell/pdf/papers/ratlExt.pdf#page=26). A Tate twist $(-1)$ replaces the graded index $-p$ by $1-p$. Consequently, if

$$
\mathcal K_p:=\operatorname{gr}_{-p}^F\operatorname{DR}(\operatorname{IC}_Y^H),
\tag{8}
$$

then (6) gives

$$
\begin{aligned}
Rf_*\Omega_X^1[2]
&\simeq\mathcal K_1
\oplus\bigoplus_i(\nu_i)_*\mathcal O_{C_i}[1],\\
Rf_*\Omega_X^2[1]
&\simeq\mathcal K_2
\oplus\bigoplus_i(\nu_i)_*\omega_{C_i}.
\end{aligned}
\tag{9}
$$

Taking cohomology sheaves in degrees $-1$ and $0$, respectively, proves (2) with

$$
P_1=\mathcal H^{-1}(\mathcal K_1),
\qquad
P_2=\mathcal H^0(\mathcal K_2).
\tag{10}
$$

The assertion that these are zero-dimensional uses [Kebekus–Schnell, Proposition 8.4](https://www.math.stonybrook.edu/~cschnell/pdf/papers/ratlExt.pdf#page=27). Since top-degree forms extend over a resolution of a canonical threefold, that proposition gives

$$
\dim\operatorname{Supp}\mathcal H^j
\operatorname{gr}_{a}^F\operatorname{DR}(\operatorname{IC}_Y^H)
\le-(j+a+2)
\quad\text{when }a+j\ge-2.
\tag{11}
$$

Use $(a,j)=(-1,-1)$ for $P_1$ and $(a,j)=(-2,0)$ for $P_2$. Both right-hand sides equal zero. Although the cited paper introduces the estimate using a log resolution, its conclusion concerns the intrinsic intersection Hodge module of $Y$. Apply it using any log resolution, then use that same intersection Hodge module in the semismall decomposition of the original $f$. No logarithmic exceptional-divisor hypothesis is imposed on $X$.

The sheaves $(\nu_i)_*\mathcal O_{C_i}$ and $(\nu_i)_*\omega_{C_i}$ have no nonzero zero-dimensional subsheaf: they are finite pushforwards of line bundles on integral smooth curves. Thus their direct-sum complements in (2) are precisely the maximal zero-dimensional subsheaves, proving the quotient assertion.

## Twisted cohomology

Put $L_i=\nu_i^*A$. Since $\nu_i$ is finite onto a curve and $A$ is ample, $\deg L_i>0$. Formula (2), finite pushforward, and the projection formula give

$$
H^1\bigl(Y,R^1f_*\Omega_X^1\otimes A^m\bigr)
\simeq\bigoplus_iH^1(C_i,L_i^m).
\tag{12}
$$

The point term $P_1$ contributes no $H^1$. Likewise, after dividing out the maximal zero-dimensional subsheaf,

$$
H^0\left(Y,
\frac{R^1f_*T_X}{P_2}\otimes A^{-m}\right)
\simeq\bigoplus_iH^0(C_i,\omega_{C_i}\otimes L_i^{-m})
\qquad(K_X\simeq\mathcal O_X).
\tag{13}
$$

Serre duality on each $C_i$ identifies the right sides of (12) and (13) as dual vector spaces. The degree of $\omega_{C_i}\otimes L_i^{-m}$ is $2g(C_i)-2-m\deg L_i$, which proves (4). Under $q(\widetilde E_i)\le1$, both spaces vanish for every positive $m$.

This does not alone eliminate a class in $H^1(X,T_X(-mH))$ whose Leray image lies in $P_2$. For an effective whole-group cutoff, one still needs an argument showing that each nonzero class in the relevant weight range has a Leray image generically nonzero along some exceptional image curve. If that property is supplied, (13) and $q(\widetilde E_i)\le1$ eliminate the class immediately. No bound on the lengths of $P_1,P_2$, the number of special points, the conductor of the image curve, or the ramification divisor is needed for this implication.
