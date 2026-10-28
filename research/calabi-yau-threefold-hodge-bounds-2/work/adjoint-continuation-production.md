# Finite continuation of the actual adjoint pencil

Date: 2026-10-28. Starting state: b151f8f. Status: a new finite continuation invariant and a forced attached-null-curve endpoint, with derivation below and the local endpoint proof in the companion note; pending separate mathematical review. No unrestricted admissible endpoint or Hodge bound is asserted.

## Result

Start after the actual first smooth E1 contraction of [adjoint-wall-production.md](adjoint-wall-production.md). On the resulting smooth projective threefold $T_1$, retain

$$
M_1\text{ integral nef and big},\qquad
N_1=K_{T_1}+M_1\text{ big},\qquad
\operatorname{vol}(N_1)<\nu,
$$

where $\nu=\mu_{\rm adj}(X)$ is attained by the original pair. The pushed complete pencil $|S_1|$ satisfies

$$
w=M_1^3,\qquad d=M_1^2S_1\le35,\qquad M_1S_1^2=0.
$$

Assume

$$
\boxed{w>d^2+2d.}
\tag{1}
$$

For the original free-pencil model, $w=a-3d$, so $a>d^2+5d$ suffices; the uniform threshold is $a>1400$.

**Continuation theorem.** Successively contract a negative extremal ray for $N_i=K_{T_i}+M_i$ while the target remains smooth. Every such step is an $M_i$-trivial smooth curve or smooth point blowdown. At every smooth stage:

$$
\boxed{
M_i^3=w,\qquad M_i^2S_i=d,\qquad M_iS_i^2=0,
\qquad h^0(T_i,S_i)=2.
}
\tag{2}
$$

The full pencil remains connected, and every base curve is $M_i$-null. The complete section rings of $M_i$ and $N_i$ are unchanged. In particular, this continuation does not create global generation of $M_i$ if it was absent initially.

The process is finite, since each step lowers the Picard number. A globally nef $N_i$ would be an admissible pair of cube $\operatorname{vol}(N_1)<\nu$, contradicting attainment. Therefore it reaches an actual first singular point contraction of type E3, E4 or E5.

**Forced endpoint.** At that point contraction $f:T_i\to Y$, with exceptional surface $E$, one has $M_i=f^*M_0$ for an integral nef-big Cartier divisor $M_0$. There is an integral curve $C\subset T_i$ such that

$$
\boxed{C\not\subset E,\qquad C\cap E\ne\varnothing,\qquad M_iC=0.}
\tag{3}
$$

Consequently

$$
\boxed{(kM_i-tE)C<0\qquad\text{for every }k>0,\ t>0.}
\tag{4}
$$

Thus the isolated-point repair by subtracting its exceptional divisor fails nefness for every multiple of this retained polarization. The obstruction is stronger than an unproved generation hypothesis. A successful continuation must change the polarization or modify the attached null-curve configuration; it cannot just increase the same multiple and apply the isolated-point formula.

## The retained positivity outside the base locus

Define the pushed original class at a smooth stage by

$$
B_i=N_i+S_i=K_{T_i}+M_i+S_i.
$$

The additional invariant is

$$
\boxed{B_iD\ge0
\quad\text{for every integral curve }D
\text{ not contained in }\operatorname{Bs}|S_i|.}
\tag{5}
$$

It holds at $T_1$: if the first E1 step has $S=f^*S_1-sE$ with $s\ge1$, then the original nef $L$ satisfies

$$
L=f^*B_1-(s-1)E.
$$

The strict-transform curve test proves (5) away from the new centre, and that centre belongs to the new pencil base.

The role of (5) is substantive. It ensures positivity of the pencil degree on a general curve of every later negative extremal ray, even though the pushed original adjoint need not be nef everywhere.

## The positive-weight smooth point step is excluded

Suppose $T_i$ is smooth and (2), (5) hold. Since $M_i$ is nef, an $N_i$-negative ray is $K_{T_i}$-negative. Its contraction is birational because $T_i$ is nonuniruled.

The smooth-threefold contraction classification says that an E1 curve contraction has minimal anticanonical degree one, and an E2 smooth point contraction has degree two. For E1, negativity and integrality force $M_i$-degree zero on the ray. For E2 the possibilities are degrees zero or one.

Assume, for contradiction, that an E2 contraction $f:T_i\to T_{i+1}$ has degree one. With exceptional plane $E$,

$$
M_i=f^*M_{i+1}-E,\qquad
N_i=f^*N_{i+1}+E.
$$

The pushed $M_{i+1}$ is integral nef and big by the strict-transform test on curves through a point. Write

$$
S_i=f^*S_{i+1}-sE.
$$

A general line in $E$ is not contained in the one-dimensional pencil base. Equation (5) and $N_i\ell=-1$ force $s=S_i\ell\ge1$.

Point-blowup intersections give

$$
M_{i+1}^3=w+1,\qquad
M_{i+1}^2S_{i+1}=d+s,\qquad
M_{i+1}S_{i+1}^2=s^2.
$$

Hodge index therefore gives

$$
(d+s)^2\ge(w+1)s^2.
$$

Since $s\ge1$, this implies $w\le d^2+2d$, contradicting (1). Thus no positive-weight E2 step can occur.

The classification used here is [Mori, *Threefolds whose canonical bundles are not numerically effective*, Theorem 3.3](https://annals.math.princeton.edu/1982/116-1/p04). The intersection argument, rather than a transplanted source-atomicity statement, removes its one remaining positive-$M$ smooth case.

## Every smooth step preserves the pencil data

Every smooth step is therefore an E1 or E2 contraction with

$$
M_i=f^*M_{i+1}.
$$

The target divisor is integral Cartier, nef and big. Let $r=1$ for E1 and $r=2$ for E2. Then

$$
K_{T_i}=f^*K_{T_{i+1}}+rE,\qquad
N_i=f^*N_{i+1}+rE.
\tag{6}
$$

Hence the section rings of both $M_i$ and $N_i$ agree with their target rings. The same is true of global generation of $M_i$, since it is the actual pullback of $M_{i+1}$ and the fibres are connected.

Write $S_i=f^*S_{i+1}-sE$. A general contracted ruling or line avoids containment in the pencil base. Equation (5) gives

$$
s\ge r>0.
\tag{7}
$$

Pushing two general members supplies a moving family of integral prime divisors in $|S_{i+1}|$. Projection gives

$$
M_{i+1}^3=w,\qquad M_{i+1}^2S_{i+1}=d.
$$

Since $w>d^2$, the low-degree pencil argument applied to $M_{i+1}$ makes the complete $|S_{i+1}|$ a connected pencil and gives

$$
M_{i+1}S_{i+1}^2=0.
$$

Its two-dimensional section space is exactly the pushed pencil. In particular all target base curves are $M_{i+1}$-null; an E1 centre is one such curve. This proves (2).

Finally,

$$
B_i=f^*B_{i+1}-(s-r)E.
$$

For a target curve not in the pencil base, its strict transform is not in the previous base and is not contracted. Thus (5) follows from the previous (5), effectivity of $E$, and $s-r\ge0$. In the curve-contraction case, the centre is excluded from this test precisely because (7) makes it a base curve. This closes the induction.

Nothing here preserves the separate canonical degree of a particular old base curve. The invariant is its null-degree and incidence with the actual complete pencil.

## A singular point must occur after finitely many smooth steps

At every smooth stage $N_i$ remains big and has the same volume as $N_1$. If it becomes globally nef, then

$$
L_{\rm new}=N_i,\qquad L_{\rm new}-K_{T_i}=M_i
$$

is an admissible integral pair with cube below $\nu$. This is impossible at the attained minimum.

Otherwise the cone theorem gives another negative extremal contraction. The preceding argument either continues smoothly with lower Picard number or reaches a singular point contraction. There are no small $K$-negative contractions from a smooth threefold in this classification, and a fibre-type outcome would make it uniruled. The remaining cases are exactly E3, E4 and E5.

This produces a finite endpoint alternative, not an infinite unresolved choice of smooth model changes.

## The actual endpoint has an attached null curve

The local argument is proved in the companion [null-incidence note](adjoint-null-incidence.md). Its hypotheses are exactly the invariants retained above.

At the singular contraction, $M_i$ has degree zero on its ray, so it descends Cartier. A general exceptional ruling or line has $N_i$-degree $-1$ and is not contained in the pencil base. Equation (5) forces the restriction of $S_i$ to have positive degree. Consequently both pushed pencil sections vanish at the contracted point.

For E3 and E4, the pushed pencil class is Cartier locally. This follows from the diagonal restriction on the smooth quadric, or the hyperplane class on the quadric cone, and the contraction's Picard sequence. For E5 its local index divides two; on the smooth index-one cover, the two section germs are semi-invariant functions vanishing at the origin.

In either case, two such local equations on a three-dimensional germ have a common-zero curve through the point. They have no common prime divisor, since the pencil has none. The strict transform of this curve meets $E$, is not contained in it, and lies in the actual pencil base away from $E$. Equation (2) therefore gives $M_iC=0$. This proves (3).

Since $E$ is an effective Cartier divisor and $C$ meets but is not contained in it, $EC>0$. Equation (4) follows immediately. The target curve $f(C)$ is $M_0$-null and passes through the singular point. If a multiple of $M_0$ is generated, its morphism contracts that curve, so its fibre there is positive-dimensional.

More strongly, $I_p\otimes\mathcal O_Y(kM_0)$ cannot be generated for any positive integer $k$: every section vanishing at $p$ restricts to zero along the null curve. Thus neither generation by a larger multiple nor an isolated-point ideal can remove this obstruction.

For disjoint point fibres the same curve meets the selected exceptional surface and is contained in none of the others. Subtracting any positive exceptional weight at that point, with nonnegative weights at the other disjoint points, remains negative on it.

## Consequence for continuation

The [positive-charge point repair](positive-charge-repair.md) is valid under its stated isolated-fibre or generated point-ideal conditions. The actual pencil endpoint above fails those conditions for a proved geometric reason. The attached curve need not be the original first E1 centre; the argument tracks the full base locus, so no unproved persistence of a chosen curve or its canonical degree is used.

All smooth continuation steps preserve the same $M$-section ring. They therefore cannot supply missing generation of $M$ as an accidental by-product. At the forced singular endpoint, even generation would not fix the zero point-Seshadri constant along the attached curve.

A further operation must change the integral class on that curve, include its full configuration in a different exceptional correction, or use a different source construction. The present theorem does not produce such a class. It does provide a finite, explicit continuation and a structural obstruction that rules out every positive isolated-point subtraction from every multiple of the retained polarization. The unrestricted adjoint minimum and Hodge-bound problem remain open.
