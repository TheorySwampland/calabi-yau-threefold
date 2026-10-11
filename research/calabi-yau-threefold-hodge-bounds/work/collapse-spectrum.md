# Global spectrum under integral collapse

Date: 2026-10-12.

Status: derived spectral obstruction and magnetic comparison, with arguments below, pending independent review. The global magnetic gap is a standard deduction from Bochner–Kodaira–Nakano, not a claim of a new vanishing theorem. This note takes the geometric construction in [integral-collapse-example.md](integral-collapse-example.md) as established and does not repeat its verification. No Hodge bound follows from an $L^2$ curvature bound alone.

## Result

Scalar Weitzenböck comparison cannot give a bound depending only on $c_2H$ across the full strict Calabi–Yau class. In a family with fixed primitive very ample numerical data, fixed volume, and the same entire distribution of curvature norms, the negative spectrum of the scalar comparison operator grows without bound. This remains true for the sharp pointwise scalar potential, not just a coarse multiple of $|\operatorname{Rm}|$.

The example also separates two global quantities: finite-time Kato norms and resolvent norms of the curvature potential are unchanged by the collapse, whereas the negative-eigenvalue count and the optimized scalar heat trace diverge. Heat averaging of a potential and counting all low-frequency modes are different operations.

There is a positive replacement at the operator level. The connection on the integral polarization has a uniform magnetic Dolbeault gap on every Ricci-flat Calabi–Yau manifold. In a thin elliptic factor it gives exact Landau levels whose multiplicities are independent of the aspect ratio. The remaining obstacle is passing from this twisted spectrum to untwisted Hodge numbers: the twisted ground-state multiplicity contains the unbounded degree $H^3$, and the immediate index cancellation controls a Hodge difference.

## A precise global heat bound

Let $(M,g)$ be a closed Riemannian manifold of dimension $m$, let $p_g(t,x,y)$ be its scalar heat kernel for the nonnegative Laplacian $\Delta$, and write

$$
\Delta_k=\nabla^*\nabla+\mathcal R_k
$$

for the Hodge Laplacian on real $k$-forms. Put $r_k=\binom{m}{k}$. Let $V\ge0$ be any bounded function for which $\mathcal R_k\ge-V\operatorname{Id}$ pointwise. Define

$$
\mathfrak H_g(V)
=\inf_{t>0}\int_M p_g(t,x,x)e^{tV(x)}\,dV_g(x).
$$

Then

$$
\boxed{b_k(M)\le r_k\mathfrak H_g(V).}
$$

Indeed, min–max and the Golden–Thompson inequality give

$$
\begin{aligned}
b_k(M)
&\le\operatorname{Tr}e^{-t\Delta_k}\\
&\le\operatorname{Tr}e^{-t(\nabla^*\nabla-V)}\\
&\le\operatorname{Tr}\bigl(e^{-t\nabla^*\nabla}e^{tV}\bigr)\\
&\le r_k\int_M p_g(t,x,x)e^{tV(x)}\,dV_g(x).
\end{aligned}
$$

The last step is heat-semigroup domination for a metric connection. This is the standard scalar comparison framework; see the discussion of domination and spectral estimates in [Hansmann–Rose–Stollmann, *Bounds on the First Betti Number*, §2–3](https://arxiv.org/abs/1810.12205). Their matrix-valued semigroup-difference estimate also displays a perturbed scalar heat norm as a separate factor; it does not bound that factor by curvature energy alone.

The displayed functional is scale invariant: under $g\mapsto a g$, $V\mapsto a^{-1}V$, and $t\mapsto at$, the heat kernel acquires the factor $a^{-m/2}$ and volume the inverse factor. In real dimension six, taking $V=C|\operatorname{Rm}|$ for one sufficiently large dimensional constant gives the valid conditional estimate

$$
b_2(M)+b_3(M)\le35\mathfrak H_g(C|\operatorname{Rm}|).
$$

This identifies an actual global quantity that would suffice. The next calculation proves that it cannot be bounded by $c_2H$ in the full class.

## Scalar spectral obstruction

Use the notation of the preceding geometric note. Fix an Enriques double cover $S\to B$, an ample divisor $L$ on $B$, and its invariant Ricci-flat K3 metric $g_S$. Fix integers $n,b\ge1$ and put

$$
E_\varepsilon
=\mathbb C/(\varepsilon\mathbb Z+i(b/\varepsilon)\mathbb Z),
\qquad
X_\varepsilon=(S\times E_\varepsilon)/\langle(\iota,-1)\rangle.
$$

The metric on the covering product is $ng_S+dx^2+dy^2$. Its quotient Kähler class is the integral polarization $H_{n,b}$, with

$$
c_2H_{n,b}=12b,\qquad H_{n,b}^3=3bn^2L^2.
$$

Taking $b=3$ and a sufficiently large fixed $n$ coprime to three makes every $H_{n,b}$ primitive and very ample. All these threefolds have Hodge pair $(11,11)$.

For every finite $p>0$,

$$
\int_{X_\varepsilon}|\operatorname{Rm}|^p\,dV
=\frac b2\,n^{2-p}\int_S|\operatorname{Rm}_{g_S}|^p\,dV_{g_S},
$$

and $\|\operatorname{Rm}\|_\infty=n^{-1}\|\operatorname{Rm}_{g_S}\|_\infty$. More strongly, the function

$$
t\longmapsto\operatorname{Vol}\{x:|\operatorname{Rm}(x)|>t\}
$$

is independent of $\varepsilon$.

Let $v\ge0$ be a nonzero $\iota$-invariant bounded function on $(S,ng_S)$ and regard it as a function on $X_\varepsilon$. The ground-state eigenvalue of

$$
A_S=\Delta_{ng_S}-v
$$

is negative, say $-\kappa<0$: the Rayleigh quotient of the constant function is the negative mean of $v$. Its normalized positive ground state $\phi$ is unique and is $\iota$-invariant. For each integer $j\ge0$,

$$
\phi(s)\cos\left(\frac{2\pi j\varepsilon y}{b}\right)
$$

is invariant under $(\iota,-1)$ and thus descends to $X_\varepsilon$. It is an eigenfunction of

$$
A_\varepsilon=\Delta_{X_\varepsilon}-v
$$

with eigenvalue

$$
-\kappa+\left(\frac{2\pi j\varepsilon}{b}\right)^2.
$$

Consequently,

$$
\boxed{
N_-(A_\varepsilon)
\ge\#\left\{j\in\mathbb Z_{\ge0}:j<\frac{b\sqrt\kappa}{2\pi\varepsilon}\right\}
\ge\frac{b\sqrt\kappa}{2\pi\varepsilon}.
}
$$

Here $N_-$ counts strictly negative eigenvalues with multiplicity; the cardinality is the ceiling of the displayed positive real number. This proves divergence without invoking an upper-bound theorem or a Sobolev estimate.

In particular, set $v=a|\operatorname{Rm}_{ng_S}|$ for any fixed $a>0$. No bound for the negative-eigenvalue count of this scalar operator can depend only on $c_2H$, volume, or even the full unweighted distribution of curvature norms. These data are all fixed in the example. The example has infinite fundamental group and does not refute a theorem restricted to simply connected or finite-fundamental-group threefolds; a method using that restriction could exclude this mechanism.

### Sharp Weitzenböck potential

The same obstruction holds when one keeps the best scalar lower bound for the curvature endomorphism. On a Ricci-flat four-manifold, the endomorphism $\mathcal R_2$ is, up to the conventional nonzero scalar factor and sign, the curvature operator on two-forms. It is trace free and is nonzero wherever the Riemann tensor is nonzero. Thus its least eigenvalue $\rho_S$ satisfies

$$
\rho_S\le0\text{ everywhere},\qquad \rho_S<0\text{ somewhere}.
$$

For the product $S\times E$, the curvature term on two-forms consists of the $\mathcal R_2(S)$ block and zero blocks. On three-forms the decomposition is

$$
\Lambda^3T^*(S\times E)
=\Lambda^3T^*S
\oplus\bigl(\Lambda^2T^*S\otimes\Lambda^1T^*E\bigr)
\oplus\bigl(\Lambda^1T^*S\otimes\Lambda^2T^*E\bigr).
$$

The first and third curvature blocks vanish by Ricci-flatness and four-dimensional Hodge duality; the middle block is $\mathcal R_2(S)\otimes\operatorname{Id}$. Therefore the least curvature eigenvalues for both $k=2$ and $k=3$ on the threefold are precisely $\rho_S$. They descend through the free quotient.

Apply the preceding argument with $v=-\rho_S$. The scalar operators $\Delta+\rho_2$ and $\Delta+\rho_3$ each have unbounded negative-eigenvalue count. Thus replacing $C|\operatorname{Rm}|$ by the sharp scalar potential does not repair the method. The loss occurs when the connection and matrix curvature action are replaced by a scalar operator.

### Optimization over heat time

The same eigenfunctions give, for every $t>0$,

$$
\begin{aligned}
\operatorname{Tr}e^{-tA_\varepsilon}
&\ge e^{\kappa t}\sum_{j\ge0}
\exp\left[-t\left(\frac{2\pi j\varepsilon}{b}\right)^2\right]\\
&\ge\frac{b}{4\sqrt\pi\,\varepsilon}\frac{e^{\kappa t}}{\sqrt t}.
\end{aligned}
$$

The second inequality compares the decreasing Gaussian sum with its integral on $[0,\infty)$. The minimum of $e^{\kappa t}/\sqrt t$ occurs at $t=(2\kappa)^{-1}$, so

$$
\boxed{
\inf_{t>0}\operatorname{Tr}e^{-tA_\varepsilon}
\ge\frac{b\sqrt{2e\kappa}}{4\sqrt\pi\,\varepsilon}.
}
$$

Scalar Golden–Thompson gives

$$
\operatorname{Tr}e^{-t(\Delta-v)}
\le\int_{X_\varepsilon}p(t,x,x)e^{tv(x)}\,dV(x),
$$

so $\mathfrak H_{g_\varepsilon}(v)$ diverges at least as fast as $\varepsilon^{-1}$. Choosing a heat time depending on the collapsing geometry cannot make the scalar trace bound uniform.

The obstruction is compatible with the precise vanishing-energy regime. If $v_n=a|\operatorname{Rm}_{ng_S}|$, then $\kappa_n=\kappa_1/n$. Let $n\to\infty$ through the very ample primitive subsequence and take $\varepsilon_n=n^{-1}$. Then $c_2H=36$ stays fixed and the volume-one curvature energy tends to zero, while

$$
N_-(\Delta-v_n)\ge\frac{b\sqrt{\kappa_1}}{2\pi}\sqrt n\longrightarrow\infty.
$$

Multiplying the metric and potential by the corresponding volume-normalization factors does not change this count or the optimized heat trace.

## Kato averaging does cancel the thin factor

For a nonnegative potential $v$, define

$$
k_T(v)=\left\|\int_0^T e^{-s\Delta}v\,ds\right\|_\infty,
\qquad
c_\alpha(v)=\|(\Delta+\alpha)^{-1}v\|_\infty
\quad(\alpha>0).
$$

These are scale invariant when $T$ and $\alpha$ transform as a time and an inverse time. In the preceding example, heat evolution of $v(s)$ remains independent of the elliptic variable. Hence, exactly,

$$
e^{-s\Delta_{X_\varepsilon}}v
=e^{-s\Delta_{ng_S}}v,
$$

after lifting to the product, and both $k_T(v)$ and $c_\alpha(v)$ are independent of $\varepsilon$. In particular $k_T(v)\le T\|v\|_\infty$ can be made as small as desired by one fixed choice of $T$, uniformly in the whole family. Nevertheless $N_-(\Delta-v)$ diverges.

Thus bounded, or suitably small fixed-time, Kato control of the potential does not bound spectral multiplicity. It controls the growth of the semigroup; the long circle still provides arbitrarily many low-frequency modes.

Let $\mu>0$ be the mean of $v$. Averaging the two positive functions above yields

$$
k_T(v)\ge\mu T,\qquad c_\alpha(v)\ge\frac\mu\alpha.
$$

The scalar Laplacian on $X_\varepsilon$ has an even long-circle test eigenfunction with eigenvalue $(2\pi\varepsilon/b)^2$. Therefore its global relaxation time is at least a constant times $\varepsilon^{-2}$. Evaluating the Kato norm at that scale, or the resolvent at the reciprocal scale, loses the uniform bound.

Even the mean-zero Green potential $\Delta^{-1}(v-\mu)$ is independent of $\varepsilon$, since it is pulled back from the fixed K3 surface. Removing the constant mode from the Green operator does not remove the negative band created by the positive mean of $v$ in $\Delta-v$.

## Global magnetic gap

Let $(X,\omega)$ be a compact Ricci-flat Kähler manifold of complex dimension $N$ with holomorphically trivial canonical bundle. Suppose $[\omega]=c_1(\mathcal L)$ is integral. Choose the Hermitian metric on $\mathcal L$ whose Chern curvature satisfies

$$
i\Theta(\mathcal L)=2\pi\omega.
$$

Such a metric exists by the $\partial\bar\partial$ lemma. With the convention $\Box_{\bar\partial}=\bar\partial\bar\partial^*+\bar\partial^*\bar\partial$,

$$
\boxed{
\Box_{\bar\partial,\mathcal L}^{(0,q)}\ge2\pi q
\quad(q\ge1),
\qquad
\operatorname{Spec}_+\Box_{\bar\partial,\mathcal L}^{(0,0)}\subset[2\pi,\infty).
}
$$

For the proof, choose a parallel unit holomorphic volume form. Wedge multiplication identifies $\mathcal L$-valued $(0,q)$-forms isometrically with $\mathcal L$-valued $(N,q)$-forms and intertwines their Dolbeault Laplacians. The Bochner–Kodaira–Nakano identity on the latter space gives

$$
\Box_{\bar\partial}=\Box_\partial+[i\Theta(\mathcal L),\Lambda]
=\Box_\partial+2\pi q.
$$

The curvature identity and eigenvalue formula are in [Demailly, *Complex Analytic and Differential Geometry*, Chapter VII, §1 and §3](https://people.math.harvard.edu/~demarco/Math274/Demailly_ComplexAnalyticDiffGeom.pdf). The first inequality follows from $\Box_\partial\ge0$. For a positive-eigenvalue section, $\bar\partial$ is nonzero and preserves the eigenvalue, so the $q=1$ inequality gives the second assertion.

This gap uses no diameter, injectivity-radius, or noncollapse bound. If $\widehat\omega=\lambda\omega$, its value becomes $2\pi q/\lambda$. It is a genuine spectral effect of the polarization connection, which scalar domination discards.

## Exact elliptic magnetic trace

The cancellation of the thin factor can be seen completely on a flat elliptic curve of area $A$. Let $\mathcal L_E$ have degree $b>0$ and constant curvature

$$
i\Theta(\mathcal L_E)=\beta\omega_E,
\qquad
\beta=\frac{2\pi b}{A}.
$$

Then the spectrum of $\Box_{\bar\partial,\mathcal L_E}^{(0,0)}$ is

$$
\{\beta j:j\in\mathbb Z_{\ge0}\},
$$

each eigenvalue having multiplicity $b$. Consequently

$$
\boxed{
\operatorname{Tr}e^{-t\Box_{\bar\partial,\mathcal L_E}^{(0,0)}}
=\frac{b}{1-e^{-\beta t}},
\qquad
\operatorname{Tr}e^{-t\Box_{\bar\partial,\mathcal L_E}^{(0,1)}}
=\frac{be^{-\beta t}}{1-e^{-\beta t}}.
}
$$

For completeness, identify $(0,1)$-forms with sections using a parallel unit antiholomorphic one-form, and let $a$ be the resulting $\bar\partial$ operator. Its adjoint satisfies $[a,a^*]=\beta$. Thus $a^*a=\Box^{(0,0)}$ and $aa^*=a^*a+\beta$. Lowering a positive eigenvector repeatedly shows that all eigenvalues are nonnegative integer multiples of $\beta$. Raising and lowering identify adjacent eigenspaces, while Riemann–Roch and negativity of $\mathcal L_E^{-1}$ give $\dim\ker a=b$. This proves the formula. For another explicit torus computation, see [Kordyukov–Taimanov, *Trace formula for the magnetic Laplacian*, §3.1](https://arxiv.org/abs/1901.05699).

In the collapsing family $A=b$, so $\beta=2\pi$ and both traces are exactly independent of $\varepsilon$. The same is true for the associated magnetic rough Laplacian trace $b/(2\sinh(\beta t))$. On the covering product, the twisted Dolbeault heat trace factors into the fixed K3 trace and one of these elliptic traces; passage to the invariant subspace gives an upper bound for the quotient trace. Thus for fixed $n,b$, the twisted heat trace stays uniformly bounded as the elliptic modulus degenerates, while the scalar comparison trace diverges.

## Index obstacle

The uniform magnetic gap does not bound its kernel multiplicity. On a Calabi–Yau threefold with $d=H^3$ and $c=c_2H$, Kodaira vanishing and Riemann–Roch give

$$
h^0(X,\mathcal L)=\chi(\mathcal L)=\frac d6+\frac c{12}.
$$

At fixed $c$, this can grow without bound. This obstruction also occurs on the fixed simply connected Beauville threefold with the primitive very ample $c=54$ sequence in [chern-energy.md](chern-energy.md). Thus even the full twisted heat trace cannot have a bound depending only on $c$, including in the simply connected class. Twisting removes the long-circle degeneracy but introduces a ground-state count that retains polarization degree.

The simplest cancellation of that degree is a signed index identity. With $e=\int_Xc_3(X)$,

$$
\chi(\Omega_X^1\otimes\mathcal L)
=\frac d2-\frac{3c}{4}-\frac e2,
$$

because $\operatorname{ch}(\Omega_X^1)=3-c_2-c_3/2$ and $\operatorname{td}(X)=1+c_2/12$. Hence

$$
3\chi(\mathcal L)-\chi(\Omega_X^1\otimes\mathcal L)
=c+\frac e2
=c+h^{1,1}-h^{2,1}.
$$

It does not measure the Hodge sum. Multiplication by a section of $\mathcal L$ does not in general inject untwisted cohomology into twisted cohomology: the exact sequence for its divisor contains the intervening divisor cohomology, whose numerical data again include $d$.

Thus the precise open step is a relation that retains the matrix or holomorphic structure of harmonic forms, uses the global magnetic gap, and controls the untwisted kernel without paying the leading $H^3$ term. No such relation is established here.
