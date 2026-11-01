# A Salem orbit and the negative-Chern alternative

Date: 2026-11-01. Status: new deduction from the accepted input and the inherited orbit argument, with a proof below; pending independent mathematical review. The unrestricted Hodge bound remains unresolved.

## Result

Let $X$ be a smooth connected complex projective threefold with $K_X\simeq\mathcal O_X$ and $H^1(X,\mathcal O_X)=H^2(X,\mathcal O_X)=0$. Let $g\in\operatorname{Aut}(X)$ be biregular, and put $T=g^*|_{N^1(X)_{\mathbf Q}}$. Assume its characteristic polynomial has precisely one noncyclotomic irreducible factor $p$, that $p$ occurs once, and that $p$ is a Salem polynomial of degree greater than two. Thus $p$ has roots $\lambda>1$, $\lambda^{-1}$, and conjugates of modulus one; every complementary eigenvalue of $T$ is a root of unity. Jordan blocks in that complementary space are allowed.

Choose nef eigenvectors $u,v$ with

$$
Tu=\lambda u,\qquad Tv=\lambda^{-1}v,
\qquad \gamma=uv.
$$

If $c_2(X)\ne0$, then at least one of the following holds:

* There is an actual effective prime divisor $E$ on $X$ with $c_2(X)E<0$.
* The invariant curve ray $\mathbf R_{>0}\gamma$ is the ray $\mathbf R_{>0}c_2(X)$.

The second alternative has a stronger rational algebraic description. Set $W=\ker p(T)$ and $d=\deg p$. There is a rational nondegenerate symmetric bilinear form $Q$ on $W$ of signature $(1,d-1)$ such that

$$
\boxed{ab=Q(a,b)c_2(X)\quad(a,b\in W),\qquad c_2(X)W=0.}
\tag{1}
$$

The action $T|_W$ is an isometry of $Q$. The positive cone of $Q$ contains the nef vector $u+v$; its whole positive component has not been shown nef.

The first alternative feeds the inherited negative-prime program, which reaches its specified primitive divisorial endpoint after at most two smooth negative flops. That program retains its nonnormal and nonsmoothable endpoint qualifications. Neither the number of possible subsequent operations nor their total Hodge change is bounded here.

The case $c_2(X)=0$ belongs to the already bounded quotient sector. The theorem is a new equal-dynamical-degree alternative inside the indicated spectral class. It does not supply an automorphism for an arbitrary threefold, cover arbitrary noncyclotomic spectra, or bound the Picard-one finite-automorphism remainder.

## Input and provenance

The [input authority](../input/README.md) accepts the October 3 numerical-semiampleness theorem and its companion inputs in their stated scope. Its actual-semiampleness consequence for this strict class is already recorded in the inherited [nef reduction](../../calabi-yau-threefold-hodge-bounds-2/work/nef-reduction.md). No new audit of those inputs is used.

The inherited [arithmetic selection theorem](../../calabi-yau-threefold-hodge-bounds-2/work/nef-arithmetic-selection.md) supplies

$$
u^2=v^2=0,\qquad Huv>0
\tag{2}
$$

for every ample $H$, as well as the absence of nonzero rational points in $\mathbf Ru+\mathbf Rv$ when $\deg p>2$. Its proof uses the divisor Hodge index theorem and equivariance of the actual cup product. The same reciprocal-eigenvalue phenomenon appears in [Oguiso–Truong, version 2, Proposition 1(2)](https://arxiv.org/pdf/1309.4851v2).

The inherited [unequal-degree Chern escape](../../calabi-yau-threefold-hodge-bounds-2/work/dynamic-chern-escape.md) supplies the exact orbit-volume identity, surface restriction estimate, and the negative-prime endpoint statement used below. That note required unequal first and second dynamical degrees for its general prime-production argument. Here their values coincide. Comparing two different ample directions recovers a strict section-counting inequality unless $\gamma$ and $c_2(X)$ are proportional.

## Vanishing on the Salem block

Write

$$
N^1(X)_{\mathbf Q}=W\oplus U,
$$

where $U$ is the sum of the cyclotomic generalized eigenspaces. The decomposition is rational because the factors of the characteristic polynomial are coprime. The multiplicity-one assumption makes $T|_W$ semisimple.

No product of three roots of $p$, repetitions allowed, equals one. Indeed, Galois-conjugate one factor to $\lambda$. The other two roots would have product $\lambda^{-1}$. Their absolute values lie in $\{\lambda,\lambda^{-1},1\}$, so one must be $\lambda^{-1}$ and the other of modulus one. The latter would have to equal one, which is not a root of the irreducible Salem polynomial. Preservation of the cubic consequently gives

$$
W^3=0.
\tag{3}
$$

Similarly,

$$
WU^2=0,
\tag{4}
$$

because a non-root-of-unity Salem root cannot cancel a product of two roots of unity. This reasoning also applies to generalized eigenspaces: an invariant linear functional on a tensor-product generalized eigenspace with eigenvalue different from one vanishes.

The Chern functional is $T$-invariant. Since $T-I$ is invertible on $W$, it follows that $c_2(X)W=0$.

## The leading orbit coefficient

Choose an integral ample class $H$ and write its real spectral decomposition as

$$
H=\alpha u+\beta v+z+e,
\tag{5}
$$

where $z$ belongs to the remaining Salem eigenspaces and $e\in U_{\mathbf R}$. The limits $\lambda^{-n}T^nH=\alpha u+o(1)$ and $\lambda^{-n}T^{-n}H=\beta v+o(1)$ show $\alpha,\beta>0$. For strict positivity, take $\epsilon>0$ with $H-\epsilon u$ ample and apply $T^n/\lambda^n$; the resulting nef limit forces $\alpha\ge\epsilon$. Apply the same argument to $v$ and $T^{-1}$.

Equations (2)–(4), together with spectral invariance of the cubic, give

$$
H^2u=2\beta\gamma H,\qquad H^2v=2\alpha\gamma H.
\tag{6}
$$

For example, a term $uze$ has eigenvalue of modulus $\lambda$ and vanishes, while the only surviving contribution in $uH^2$ is $2\beta uve$. Equation (3) identifies $\gamma e=\gamma H$.

Set

$$
D_n=T^nH+T^{-n}H.
$$

Every $D_n$ is integral and ample. The exact identity from the inherited orbit argument is

$$
D_n^3=2H^3+3H^2(T^{2n}+T^{-2n})H.
$$

All complementary eigenvalues have modulus one, with polynomial growth allowed by Jordan blocks. Thus for some fixed integer $k$,

$$
D_n^3=12\alpha\beta(\gamma H)\lambda^{2n}+O(n^k).
\tag{7}
$$

For any fixed divisor $S$, the same decomposition gives

$$
\begin{aligned}
D_n^2S&=2\alpha\beta(\gamma S)\lambda^{2n}+O(n^k\lambda^n),\\
D_nS^2&=O(n^k\lambda^n).
\end{aligned}
\tag{8}
$$

The potential leading individual squares vanish because $u^2=v^2=0$. Equivalently, $(T^nH)^2S=H^2T^{-n}S$ grows at most as $O(n^k\lambda^n)$.

## A separating pair of ample directions

Assume $c_2(X)\ne0$ and that $\gamma$ and $c_2(X)$ are not proportional. Both are strictly positive on the ample cone: this follows from (2) for $\gamma$ and from nef nonnegativity and nonvanishing for $c_2(X)$. Their ratio therefore varies on that open cone. Choose rational ample classes $A,H$ with

$$
\frac{c_2(X)A}{\gamma A}>\frac{c_2(X)H}{\gamma H}.
$$

There is a positive rational $t$ satisfying

$$
\frac{2c_2(X)H}{c_2(X)A}<t<\frac{2\gamma H}{\gamma A}.
$$

After simultaneous sufficiently divisible scaling, $H$ is integral ample and $S=tA$ is represented by a smooth very ample divisor, with

$$
\gamma S<2\gamma H,
\qquad c_2(X)S>2c_2(X)H.
\tag{9}
$$

Kodaira vanishing and threefold Riemann–Roch give

$$
h^0(X,D_n)=2\alpha\beta(\gamma H)\lambda^{2n}+o(\lambda^{2n}),
\tag{10}
$$

since $c_2(X)D_n=2c_2(X)H$ is constant. On the smooth surface $S$, adjunction gives $K_S=S|_S$. Multiplication by a nonzero section of $2K_S$, followed by Kodaira vanishing and surface Riemann–Roch, yields

$$
h^0(S,D_n|_S)
\le\frac12D_n^2S+\frac32D_nS^2+S^3+\chi(\mathcal O_S)
=\alpha\beta(\gamma S)\lambda^{2n}+o(\lambda^{2n}).
\tag{11}
$$

The first strict inequality in (9) makes (10) larger than (11) for $n\gg0$. Hence $D_n-S$ has an effective representative. The second inequality gives

$$
c_2(X)(D_n-S)=2c_2(X)H-c_2(X)S<0.
$$

At least one prime component has negative Chern degree. This proves the first alternative.

## Rational structure in the proportional remainder

Assume now $\gamma\in\mathbf R_{>0}c_2(X)$. Choose algebraic eigenvectors $u,v$ on the two real nef rays. Their product is an algebraic multiple of the rational vector $c_2(X)$. Every Galois-conjugate reciprocal pair of Salem eigendirections consequently also has product in the same rational curve line.

There are no other nonzero products between Salem eigendirections. A product of two Salem roots cannot equal the inverse of a Salem root by the three-root argument above. If their product is a root of unity, Galois-conjugate the first root to $\lambda$. The second must then be $\lambda^{-1}$, and that conjugate of the root of unity equals one. Thus the original pair was reciprocal. The spectrum on numerical curves is the inverse divisor spectrum, so equivariance makes every nonreciprocal product vanish.

It follows that $W\cdot W\subset\mathbf Qc_2(X)$. This defines the rational bilinear form in (1). For an ample $H$,

$$
H(ab)=c_2(X)H\,Q(a,b).
$$

The restriction of the ample Hodge-index form to $W_{\mathbf R}$ contains the positive vector $u+v$. Its orthogonal complement to that vector is negative definite, so the restriction is nondegenerate Lorentzian. Since $c_2(X)H>0$, $Q$ has signature $(1,d-1)$. Cup-product invariance and $T$-invariance of $c_2(X)$ prove that $T|_W$ preserves $Q$.

This rational structure is stronger than rationality of the single curve ray. For $d\ge6$, Meyer's theorem would supply a nonzero rational isotropic vector of $Q$, whose square is then zero as a curve class. However, no argument here makes that vector nef or effective. The rational positive cone has not been identified with the nef cone on $W$. Using rational isotropy alone as a fibration criterion would therefore leave a genuine gap. The degree-four case additionally permits rational anisotropy.

## Remaining geometric step

In the nonproportional sector there is now an actual negative-Chern source prime, rather than only an irrational nef eigenclass. Its contraction cost and subsequent endpoint still need uniform control. In the proportional sector the remaining problem is to put a rational point of the explicit Lorentz space $W$ inside the nef or movable cone, or to extract a different bounded geometric structure from (1).

The inherited dynamic-plane obstruction remains relevant: $\mathbf Ru+\mathbf Rv$ itself has no nonzero rational point. Rationalizing its square does not rationalize that plane. No uniform ample-volume, middle-Hodge, or unrestricted Hodge-sum bound follows from this batch.
