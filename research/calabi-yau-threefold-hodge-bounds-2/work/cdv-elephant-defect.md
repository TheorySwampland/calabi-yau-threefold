# The defect of a generic Du Val section

Date: 2026-10-28. Status: new local deduction from sectional Milnor inequalities and the inherited small-resolution parity; the exact A-type statement is an application of the cited contraction theorem. No global smoothing is inferred.

Let $(Y,p)$ be an isolated terminal Gorenstein threefold singularity admitting a projective small crepant resolution $f:X\to Y$ with $X$ smooth. Let

$$
n=\#\{\text{irreducible exceptional curves}\},\qquad
m=\mu(Y\cap H,p),\qquad \mu=\mu(Y,p),
$$

where $H$ is a general hyperplane through $p$. Thus $m$ is the rank of the generic Du Val diagram, whereas $\mu$ is the Milnor number of the threefold hypersurface germ.

Then

$$
\boxed{0\le m-n\le\frac38(\mu-n).}
\tag{1}
$$

The constant $1/3$ suffices unless the generic section is $D_4$ and $n=1$. The argument below permits equality in (1) only for the numerical triple $(m,n,\mu)=(4,1,9)$; no realization or sharpness claim is needed here. In A-type, one has the stronger exact identity $m=n$.

In terms of the nonnegative integer $\delta=(\mu-n)/2$, (1) reads

$$
m-n\le\left\lfloor\frac{3\delta}{4}\right\rfloor.
\tag{2}
$$

Thus this generic-section defect is controlled by a strict fraction of the local excess Milnor number, without a classification of all reducible D-type flop configurations.

## Sectional Milnor inequality

Choose an equation $F=0$ for $(Y,p)\subset(\mathbb C^4,0)$, and write $\mu^{(j)}$ for the Milnor number of its restriction to a general $j$-dimensional linear space. In particular,

$$
\mu^{(4)}=\mu,\qquad \mu^{(3)}=m.
$$

Teissier's log-convexity theorem gives

$$
\bigl(\mu^{(3)}\bigr)^2\le\mu^{(2)}\mu^{(4)}.
\tag{3}
$$

See Teissier, *Appendice: sur une inégalité à la Minkowski pour les multiplicités*, Annals of Mathematics 106 (1977), 38–44; the precise sectional formulation is recalled in [Massey, Theorem 2.1, arXiv:2406.11758v1](https://arxiv.org/pdf/2406.11758v1#page=2).

For cDV threefolds the generic plane-section number in (3) has only two possibilities:

$$
\mu^{(2)}=
\begin{cases}
1,&\text{generic section of type A},\\
2,&\text{generic section of type D or E}.
\end{cases}
\tag{4}
$$

Indeed, in A-type the Hessian of $F$ has rank at least two, so its restriction to a general two-plane is nondegenerate. In D- or E-type the Hessian has rank one. After splitting off its square, write $F=x^2+G(y,z,t)$. The cubic part of $G$ is nonzero: otherwise the cubic part on the quadratic radical of every surface section would vanish, whereas each D- and E-type Du Val equation has a nonzero such cubic. A general two-plane therefore gives, after its own splitting lemma, $x^2+c y^3+O(y^4)$ with $c\ne0$, whose Milnor number is two.

Equations (3) and (4) give the useful rank-sensitive bounds

$$
\boxed{\mu\ge m^2\quad\text{in A-type},
\qquad \mu\ge\frac{m^2}{2}\quad\text{in D- or E-type}.}
\tag{5}
$$

These estimates concern the generic hyperplane section. Substituting an arbitrarily chosen, more singular section for $H$ is not justified.

## Small-resolution constraint

The general elephant gives a partial resolution of the Du Val surface: $n$ vertices of its $m$-vertex diagram remain as exceptional curves. Thus

$$
1\le n\le m.
\tag{6}
$$

The construction is recalled in [Katz–Morrison, §1, *Gorenstein threefold singularities with small resolutions via invariant theory for Weyl groups*](https://arxiv.org/pdf/alg-geom/9202002v1). The local topology of a smooth small resolution also gives

$$
\mu-n\in2\mathbb Z_{\ge0}.
\tag{7}
$$

Equation (7) is inherited from [the local topology argument in the earlier small-transition note](../../calabi-yau-threefold-hodge-bounds/work/cdv-small-transition-loss.md#local-topology): $\mu-n$ is the rank of the skew intersection form on the middle homology of the three-dimensional Milnor fibre. It is a local statement and does not assume a smoothing of any compact threefold containing the germ.

## Proof of the defect budget

First suppose the generic section has type A. Even without using the exact A-type classification below, (5)–(7) imply

$$
m-n\le\frac14(\mu-n).
\tag{8}
$$

For $m=1$ the defect is zero. For $m\ge3$, the required inequality is $\mu+3n-4m\ge0$, which follows from

$$
\mu+3n-4m\ge m^2+3-4m=(m-1)(m-3)\ge0.
$$

For $m=2$, the case $n=2$ again has zero defect. If $n=1$, (5) gives $\mu\ge4$ and parity gives $\mu\ge5$, proving (8).

Now suppose the section has type D or E, so $m\ge4$. If $m\ge6$, then

$$
\mu+2n-3m\ge\frac{m^2}{2}+2-3m>0,
$$

which proves $m-n\le(\mu-n)/3$. For $m=5$, integrality gives $\mu\ge13$, so $\mu+2n-15\ge0$ and the same bound holds. If $m=4$ and $n\ge2$, it follows from $\mu\ge8$, since $\mu+2n-12\ge0$. The remaining case is $m=4,n=1$. Parity strengthens $\mu\ge8$ to $\mu\ge9$, and therefore

$$
m-n=3\le\frac38(\mu-1).
$$

This proves (1). All steps are strict for a nonzero defect in the other cases if equality with the coefficient $3/8$ is required, giving the asserted numerical equality restriction. Integer-valuedness gives (2).

## Exact A-type conclusion and the irreducible case

For an A-type general elephant, the exceptional configuration is a linear chain, and every component has Kollár length one: the maximal-ideal cycle of an $A_m$ surface has coefficient one at every vertex. The source has a rational formal neighbourhood over the rational singularity. [Zerger, Theorem 1.6, *Contraction criteria for reducible rational curves with components of length one in smooth complex threefolds*, Pacific Journal of Mathematics 212 (2003)](https://msp.org/pjm/2003/212-2/pjm-v212-n2-p09-s.pdf#page=5) then identifies the generic hyperplane section of the contraction of an $n$-component chain as $A_n$. Hence

$$
\boxed{m=n\quad\text{for a smooth small resolution of a cA germ}.}
\tag{9}
$$

This strengthens (8), but is not needed for the universal budget (1).

When $n=1$, [Katz–Morrison's main theorem](https://arxiv.org/pdf/alg-geom/9202002v1) gives the six generic marked diagrams. Their lengths are $1,2,3,4,5,6$, and their ranks are respectively $1,4,6,7,8,8$. Thus $m-n$ is respectively $0,3,5,6,7,7$. This bounds the defect by seven in the irreducible case. The theorem does not justify applying the same six-diagram list to a reducible exceptional fibre, and no bound $m\le Cn$ for all reducible D-type fibres is asserted here.

## Additive use

For any finite collection of such germs, (1) can be summed directly:

$$
\boxed{\sum_p(m_p-n_p)
\le\frac38\sum_p(\mu_p-n_p).}
\tag{10}
$$

This supplies a local budget whenever $\sum_p(m_p-n_p)$ occurs as the difference between a generic-section or Chern–Mather correction and the correction from an actual smooth small resolution. It does not require the local Milnor fibres to be realized simultaneously in a global smoothing, and it does not replace the distinct intrinsic positive correction $\sum_p(\mu_p+n_p)$ in a virtual-Euler calculation.
