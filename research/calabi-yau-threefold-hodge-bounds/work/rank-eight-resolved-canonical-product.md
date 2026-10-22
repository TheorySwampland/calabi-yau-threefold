# Rank-eight resolved canonical product

Date: 2026-10-23. Status: new deduction, pending separate mathematical review. Under equality of the integral closures of the coordinate and complete base ideals, the rank-eight construction can be performed on a smooth resolution of the base. The product surface on the original threefold need not be smooth, normal, semismooth or stable. The exceptional divisor is the full canonical fixed part on the resolved product surface, which cancels the cohomological correction previously estimated along a curve. Its remaining intersection correction is at most twenty in the high-Chern range.

## Result

Let $X$ be a smooth strict projective Calabi–Yau threefold, and let $H$ be nef and big. Assume that $|H|$ has no fixed prime divisor and defines a birational rational map. Put

$$
d=H^3\ge730,\qquad c=c_2(X)H\ge2d,\qquad
r=h^0(X,H)=\frac{2d+c}{12},\qquad
j=\frac{c-2d}{4}=3r-d\ge0.
\tag{1}
$$

Suppose that eight independent sections span $W\subset H^0(X,H)$ and satisfy a nondegenerate quadratic relation. Write $I$ for the complete base ideal and $J$ for the coordinate base ideal. Impose the additional hypothesis

$$
\boxed{\overline J=\overline I.}
\tag{2}
$$

On a smooth common principalization $\pi:Y\to X$, write

$$
I\mathcal O_Y=J\mathcal O_Y=\mathcal O_Y(-F),\qquad
M=\pi^*H-F,\qquad m=M^3.
$$

The eight divided sections give a morphism $\phi:Y\to Q^6$, with three-dimensional image. Let $a,b$ be its two moving ruling degrees, so $a+b=m$. Then

$$
\boxed{0\le d-m\le10-j.}
\tag{3}
$$

There is a smooth product surface $T\in|M|$ and, for either choice $a_0\in\{a,b\}$, a rank-two vector bundle $V$ on $T$ satisfying

$$
\begin{gathered}
P=M|_T,\qquad D=K_Y|_T\ge0,\qquad K_T=P+D,\\
\det V=P,\qquad 0\le c_2(V)\le a_0,\qquad H^0(T,V^*)=0,
\end{gathered}
\tag{4}
$$

where $V$ is generated outside finitely many points. Its exact Serre-duality correction is

$$
\theta=\frac{PD}{2}=\frac{K_YM^2}{2}\in\mathbf Z_{\ge0},\qquad
\boxed{\theta\le2(m-3r+10)=20-2j-2(d-m)\le20.}
\tag{5}
$$

Consequently

$$
\boxed{\min(a,b)<r-2-\theta
\quad\Longrightarrow\quad
\text{a nonzero quadratic relation of rank at most six in }H^0(X,H).}
\tag{6}
$$

A sufficient uniform condition is $\min(a,b)<r-22$. If $\rho(X)=1$ and $H$ is numerically primitive, the resulting rank is five or six. No assertion about the vertex of the new relation is included.

Hypothesis (2) is precisely the integral-closure conclusion of the [rank-eight tangent selection criterion](rank-eight-tangent-base-selection.md). It does not require the base to be locally a complete intersection or its ideals to be equal before principalization. The theorem removes the smooth-product and local-thickness hypotheses after that selection criterion succeeds; it does not prove the criterion or bound $\min(a,b)$.

## Complete base on a resolution

Choose a projective log resolution principalizing $I$ and $J$. Equality of integral closures gives equality of their orders at every prime divisor on this resolution. Their now invertible pullbacks are therefore equal, proving the displayed equality defining $F$. Since the complete system has no fixed prime on $X$, $F$ is exceptional.

The divided complete system is the complete system of $M$:

$$
H^0(Y,M)\simeq H^0(X,H).
\tag{7}
$$

Every section on the right vanishes along $F$, while multiplication by its defining section supplies the reverse inclusion. Moreover, the divided eight coordinates generate $M$. Thus $M$ is free, nef and big, and its complete map is birational. Its eight-section map has three-dimensional image because $M^3>0$; that image spans $\mathbf P^7$ by independence of the eight sections.

The relative canonical divisor $K_Y=K_{Y/X}$ is effective and exceptional. There is a useful equality that requires no stable-section assumption:

$$
\boxed{h^0(Y,K_Y+M)=r.}
\tag{8}
$$

Indeed, multiplication by the defining section of $K_Y$ injects $H^0(Y,M)$ into this space. In the other direction, $F\ge0$ gives an inclusion into $H^0(Y,K_Y+\pi^*H)$, whose dimension is $r$ because $\pi_*\omega_Y=\omega_X\simeq\mathcal O_X$. Both outer spaces therefore have dimension $r$.

Let $T$ be any smooth member of $|M|$ whose restriction of the complete map is birational. Adjunction, $h^0(K_Y)=1$, and $H^1(K_Y)=H^2(\mathcal O_Y)^*=0$ give

$$
p_g(T)=r-1=:p.
$$

Kawamata–Viehweg vanishing and Serre duality on the smooth threefold give $H^i(Y,-M)=0$ for $i=1,2$. Hence $T$ is connected and $q(T)=0$. A smooth connected member is integral. Restriction of $M$, using $H^1(Y,\mathcal O_Y)=0$, also gives

$$
h^0(T,P)=r-1=p,\qquad
H^0(Y,M)/\mathbf C\omega\simeq H^0(T,P),
\tag{9}
$$

where $\omega$ defines $T$. Since $K_T=P+D$ and $D\ge0$, (8)–(9) prove the equality of spaces

$$
\boxed{H^0(T,K_T)=\delta_D\,H^0(T,P).}
\tag{10}
$$

Thus $D$, with every exceptional multiplicity retained, is the entire canonical fixed divisor. There are no additional canonical sections on the resolution. Dividing by $\delta_D$ and using (9) identifies all of them with restrictions of the original $H$-sections. This proves the descent assertion directly, without assuming any singularity classification for the image of $T$ on $X$.

## Smooth resolved product

Pull the two globally generated rank-four halfspinor bundles from $Q^6$ to $Y$, and denote them by $E,F$. They have determinant $2M$, cross-duality $F(-M)\simeq E^*$, and canonical eight-dimensional section spaces. The relevant exact sequences and the description of the vanishing loci of pure sections are in [Ottaviani, Theorem 2.8 and the proof of Theorem 3.2, pp. 309–313](https://people.dimai.unifi.it/ottavian/pubblic/spinor.pdf#page=9).

Choose a general pure canonical section $s$ of $E$. Its zero locus is the inverse image of a general ruling $\mathbf P^3$. This is a finite reduced scheme $Z$ of length $a$, by generic transversality. A general ruling also avoids the image of every exceptional divisor, whose image has dimension at most two, so $Z$ is disjoint from the exceptional locus of $\pi$.

The four-dimensional space of canonical products $s\cdot H^0(F)_{\mathrm{can}}$ generates $\mathcal I_Z(M)$. Its first jets span the cotangent space at every point of the reduced scheme $Z$. Bertini away from $Z$ and these first jets show that a general canonical section $t$ gives a smooth divisor

$$
T=(s\cdot t=0)\in|M|.
\tag{11}
$$

The preceding vanishing makes it integral. The complete map of $M$ is birational, and a general member of this product family is not one of its exceptional prime divisors: the four-product system has only the finite base $Z$. Hence the complete map restricts birationally to $T$, as required in (9)–(10). Exchanging the halfspinors supplies the construction with $b$.

The original divisor $(\omega=0)\in|H|$ can remain singular along an arbitrarily complicated base. Smoothness is required and obtained only for its resolved strict transform (11).

## Dual span and exceptional contribution

On $T$, contraction by $s$ gives a rank-three bundle

$$
B=\ker\bigl(F|_T\longrightarrow\mathcal I_{Z/T}(P)\bigr).
$$

Let $G\subset B$ be the image of the four canonical kernel sections. Their single relation has the ruling coordinate vector, so

$$
0\longrightarrow\mathcal O_T(-P)\longrightarrow\mathcal O_T^4
\longrightarrow G\longrightarrow0.
\tag{12}
$$

There is no divisorial common factor after principalizing the coordinate base. Away from $Z$, $G=B$. At a point of $Z$, the relation vector generates the maximal ideal of the smooth surface. A local change of basis puts it in the form $(x,y,0,0)$, giving $G\simeq\mathfrak m\oplus\mathcal O^2$. Its double dual is $B$, and $B/G$ has length one there.

Add the fifth section $t|_T\in H^0(B)$ and let $K$ be the kernel of its five-section evaluation. Projection to the fifth coordinate gives

$$
0\longrightarrow\mathcal O_T(-P)\longrightarrow K
\longrightarrow\mathcal I_R\longrightarrow0,
\qquad R\subset Z.
\tag{13}
$$

Here $R$ is a subset of the reduced scheme $Z$: at each point the fifth section either removes the length-one quotient or does not. The kernel $K$ is locally free, by the depth lemma over the regular local rings of the smooth surface. Thus

$$
\det K=-P,\qquad c_2(K)=\operatorname{length}R\le a.
$$

The five sections are independent on $T$. Indeed the canonical eight sections of each pulled-back halfspinor are independent because a nonzero constant spinor vanishing on all of $\phi(Y)$ would force its image into a ruling $\mathbf P^3$, contrary to its span $\mathbf P^7$. The same exact sequences give $H^0(Y,E^*)=0$, so $H^0(Y,F(-M))=0$ and restriction of these sections to $T$ is injective. The fifth section is independent of the four kernel sections because its product with $s$ is nonzero on $Y$.

Consequently $H^0(K)=0$. Set $V=K^*$. Dualizing the evaluation sequence makes $V$ generated outside the finite set $Z$, proving (4). In particular, there is no exceptional contribution to $c_2(V)$. All exceptional information occurs in the determinant difference $D=K_Y|_T$.

## Canonical moving cube and fixed-part intersection

This section applies to the resolution of any complete birational system satisfying (1), independently of a rank-eight relation. Choose a general smooth $T\in|M|$ and retain $P,D,p$ as above. Then

$$
P^2=m=M^3\le d.
\tag{14}
$$

For example, with $A=\pi^*H$, the divisors $A,M$ are nef and $F=A-M$ is effective exceptional. Since $A^2F=0$,

$$
d-m=F(AM+M^2)\ge0.
$$

Take a general smooth integral curve $C\in|P|$. The complete system $P$ is free and birational, and $q(T)=0$, so its restriction to $C$ has $p-1$ independent sections and defines a birational map to $\mathbf P^{p-2}$. Adjunction gives

$$
g(C)=m+\frac{PD}{2}+1\ge m+1.
\tag{15}
$$

Apply the classical curve Castelnuovo bound in the form stated in [Mendes Lopes–Pardini, Lemma 2.5, p. 4](https://arxiv.org/pdf/0904.1004#page=4). Write $n=p-2$ and $m-1=k(n-1)+\varepsilon$, $0\le\varepsilon\le n-2$. The bound is

$$
g(C)\le\binom{k}{2}(n-1)+k\varepsilon.
$$

If $m<3n-2$, then $k\le2$; the expressions for $k=1,2$ are respectively $m-n$ and $2m-3n+1$, both smaller than $m+1$. Nondegeneracy gives $m\ge n$, so $k=0$ does not occur. The boundary $m=3n-2$ has $k=3,\varepsilon=0$, and again gives $g(C)\le3n-3<m+1$. This proves

$$
m\ge3n-1=3p-7=3r-10.
\tag{16}
$$

Here $p\ge243$. In the resulting interval $3p-7\le m\le d\le3p+3$, the integer $k$ is exactly three. The same curve bound therefore reads

$$
g(C)\le3m-6p+15.
$$

Combining this with (15) gives

$$
\boxed{\frac{PD}{2}\le2(m-3p+7).}
\tag{17}
$$

Equations (14), (16), and $d=3p+3-j$ prove (3) and (5). Adjunction in (15) also shows that $PD$ is even. These estimates count the full discrepancy divisor with its multiplicities, including components mapping to points. They do not estimate it merely by the degree of the reduced conductor.

## Cancellation of the cohomology correction

The full fixed-part equality (10) gives more than a numerical bound along $D$:

$$
\boxed{H^0(T,V(D))=H^0(T,V).}
\tag{18}
$$

To prove this, take $u\in H^0(V(D))$ and $v\in H^0(V)$. Their wedge lies in

$$
H^0(\det V(D))=H^0(K_T)=\delta_D H^0(P).
$$

At the generic point of each component of $D$, two global sections of $V$ form a basis, since $V$ is generated outside finitely many points. Wedge $u$ with both. Divisibility of both determinants by the local equation of $D$, with its actual multiplicity, forces $u$ to belong to the subsheaf $V\subset V(D)$ there. It already belongs to $V$ away from $D$; local freeness and extension across a finite set prove (18).

Let $q=c_2(V)$ and $N=h^0(V)$. Since $\chi(\mathcal O_T)=p+1=r$, Riemann–Roch and Serre duality now give

$$
\chi(V)=2r-q-\frac{PD}{2},\qquad
h^2(V)=h^0(V^*\otimes K_T)=h^0(V(D))=N.
$$

Thus

$$
\boxed{2N\ge2r-q-\theta.}
\tag{19}
$$

The term $h^0(D,V(D)|_D)$ from the [divisorial correction theorem](rank-eight-divisorial-subpencil-reduction.md) is unnecessary here. Completeness has forced its possible new global sections to disappear.

## Subpencil and descent to the original polarization

If no pair of independent sections of $V$ is dependent at the generic point, the Grassmannian dimension argument for the determinant map gives

$$
p=h^0(P)\ge2N-3.
$$

Together with (19), this implies $q+\theta\ge r-2$. Therefore $a_0<r-2-\theta$ produces a dependent pair. Saturating its image gives

$$
0\longrightarrow\mathcal O_T(U)\longrightarrow V
\longrightarrow\mathcal I_Z(B)\longrightarrow0,\qquad U+B=P.
$$

There are at least two sections of $U$. The quotient is generated outside a finite set. If $B$ had only one section, it would be trivial, giving a nonzero map $V\to\mathcal O_T$, contrary to $H^0(V^*)=0$. Hence $h^0(B)\ge2$ as well. Since $\theta$ is integral, the strict inequality and (19) give $2N\ge r+3$, so $N\ge6$ and at least one of $U,B$ has three sections. The [four-independent-product lemma](rank-eight-canonical-subpencil-reduction.md#four-independent-products) yields four independent sections

$$
z_{ij}=u_i v_j\in H^0(T,P),\qquad
z_{00}z_{11}-z_{01}z_{10}=0.
\tag{20}
$$

They can be viewed as canonical sections by multiplication by $\delta_D$, but the direct descent is simpler. By (9), all four lift to $x_{ij}\in H^0(Y,M)$. Their determinant vanishes on $T=(\omega)$, so

$$
x_{00}x_{11}-x_{01}x_{10}=\omega\eta
\quad\text{for some }\eta\in H^0(Y,M).
$$

The formal quadratic tensor

$$
Q=x_{00}x_{11}-x_{01}x_{10}-\omega\eta
\tag{21}
$$

is nonzero and has rank at most six. Nonzeroness follows after quotienting by $\omega$: the four sections in (20) are independent. Under (7), multiplying the evaluated identity by the square of the defining section of $F$ turns (21) into a relation among sections of the original $H$ on $X$. This preserves the tensor rank. Thus no product is lifted merely because it happens to be a canonical section on some unrelated resolution.

When $\rho(X)=1$ and $H$ is numerically primitive, every effective divisor in $|H|$ is prime and reduced. The prime-divisor argument in the canonical subpencil note excludes ranks at most four, giving rank five or six as claimed.

## Remaining selection

The complete-base reduction hypothesis has two roles: it makes the resolved polarization $M$ the complete original section space, and it makes the discrepancy divisor the full canonical fixed part. These are exactly what permit (18) and the lift (21). Merely bounding the reduced conductor, or choosing an arbitrary stable section of $|H|$, does not supply them.

For comparison, on an independently chosen stable surface, a general ruling avoids its two-dimensional resolved image. The four canonical kernel sections then have a presentation $0\to\mathcal O(-P)\to\mathcal O^4\to B_s\to0$. If $P$ is nef and big and the surface is regular, vanishing gives $h^0(B_s)=4$. One cannot insert the fifth section used above without first arranging the product incidence.

The resolved product construction does arrange that incidence. It closes the local smoothness, conductor and exceptional-thickness issues under (2), and bounds their full cohomological cost. The remaining problems are to obtain a rank-eight relation satisfying (2), to force a sufficiently small ruling degree, and to control the new rank-five or rank-six relation if one is produced. No unrestricted Hodge bound follows from the present theorem alone.

## Further geometric refinement

The [low-rank follow-up](rank-six-complete-base-selection-obstruction.md) shows that complete-base reduction is impossible for every rank-five or rank-six relation of the large-volume high-Chern minimum selector. In general, such a reduced-base relation gives volume at most 168 or a rank-three/four relation; a minimum movable selector excludes the latter at any Picard rank. Rank-six components therefore have excess dimension or are generically nonreduced. This does not contradict the conditional rank-eight theorem: a newly produced lower-rank relation need not retain the original base reduction.
