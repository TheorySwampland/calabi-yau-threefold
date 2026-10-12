# A Type E model excluded by formal cohomology

This note excludes one natural candidate for an isolated rational curve with an infinite-dimensional noncommutative deformation algebra: the Brown–Wemyss model with potential \(x^3/3+y^4/4\). Its fifth infinitesimal neighborhood already has nonzero \(H^1\). The argument below is a direct Čech calculation.

## Model

Take two affine charts with coordinates \((a,v_1,v_2)\) and \((b,w_1,w_2)\), glued on \(a\ne0\) by

\[
b=a^{-1},\qquad
w_2=a^{-1}v_2,\qquad
w_1=a^3v_1+a^2v_2^2+a^{-2}v_2^3.
\]

This is the local Calabi–Yau model in Brown–Wemyss, equation (1.A), with \(\lambda_{30}=\lambda_{04}=1\) and all other coefficients zero. The zero sections glue to \(C\cong\mathbb P^1\), whose normal bundle is \(\mathcal O_C(-3)\oplus\mathcal O_C(1)\). Their Corollary 1.2 identifies the noncommutative deformation algebra as

\[
\Lambda_{\mathrm{def}}
\cong
\operatorname{Jac}\!\left(\frac{x^3}{3}+\frac{y^4}{4}\right)
=\frac{\mathbb C\langle\!\langle x,y\rangle\!\rangle}{((x^2,y^3))}.
\]

It is infinite dimensional: the alternating words \((xy)^m\) survive independently. Its abelianization is the length-six algebra \(\mathbb C[[x,y]]/(x^2,y^3)\).

Let \(I=I_C\), and write \(C_n=V(I^{n+1})\). We prove

\[
H^1(C_5,\mathcal O_{C_5})\ne0.
\]

## Čech obstruction

The two affine charts of \(C_5\) have coordinate rings

\[
R_0=\frac{\mathbb C[a,v_1,v_2]}{(v_1,v_2)^6},
\qquad
R_1=\frac{\mathbb C[b,w_1,w_2]}{(w_1,w_2)^6}.
\]

Their intersection has coordinate ring

\[
R_{01}=\frac{\mathbb C[a,a^{-1},v_1,v_2]}{(v_1,v_2)^6}.
\]

Consequently \(H^1(C_5,\mathcal O_{C_5})=R_{01}/(R_0+R_1)\), with \(R_1\) embedded by the displayed transition. Define a linear functional on \(R_{01}\) by

\[
\ell(f)
=[a^{-3}v_2^5]f
-[a^{-2}v_1v_2^3]f
+[a^{-1}v_1^2v_2]f,
\]

where brackets mean coefficient extraction. Every selected power of \(a\) is negative, so \(\ell\) vanishes on \(R_0\).

To check \(R_1\), expand its monomials \(b^k w_1^i w_2^j\), where \(k,i,j\ge0\). The only monomials contributing to any of the three selected coefficients are the following:

| Second-chart monomial | Coefficient of \(a^{-3}v_2^5\) | Coefficient of \(a^{-2}v_1v_2^3\) | Coefficient of \(a^{-1}v_1^2v_2\) |
| --- | ---: | ---: | ---: |
| \(b^2w_1w_2^3\) | 1 | 1 | 0 |
| \(b^6w_1^2w_2\) | 1 | 2 | 1 |
| \(b^3w_1^2\) | 2 | 2 | 0 |

For completeness, a term in such an expansion, obtained by choosing \(p\) copies of \(a^3v_1\), \(q\) copies of \(a^2v_2^2\), and \(r\) copies of \(a^{-2}v_2^3\) from \(w_1^i\), has exponents

\[
a^{3p+2q-2r-j-k}v_1^pv_2^{2q+3r+j},
\qquad p+q+r=i.
\]

Matching these exponents with the three selected monomials gives exactly the three rows in the table. Each coefficient triple pairs to zero with \((1,-1,1)\). Thus \(\ell\) vanishes on \(R_1\) as well.

However,

\[
\ell(a^{-3}v_2^5)=1.
\]

Therefore \(a^{-3}v_2^5\) represents a nonzero Čech cohomology class, proving the claim.

## Scope

The residual quotient argument requires \(H^1(T,\mathcal O_T)=0\) for every finite infinitesimal thickening supported on a null curve. This explicit model violates that requirement already for \(T=C_5\), independently of the additional isolation requirement for every Chow multiple \(m[C]\).

The calculation excludes this particular infinite-dimensional Type E candidate. It does not prove that every infinite-dimensional noncommutative deformation algebra violates formal cohomology vanishing, and it does not establish that formal cohomology vanishing together with isolation of all Chow multiples forces a finite-dimensional deformation algebra.

## Source

G. Brown and M. Wemyss, *Derived deformation theory of crepant curves*, Journal of Topology 17 (2024), e12359; [arXiv:2310.06133v2](https://arxiv.org/pdf/2310.06133v2), equation (1.A), Corollary 1.2, and Corollary 1.3. The cohomology obstruction above is a direct calculation in that model.
