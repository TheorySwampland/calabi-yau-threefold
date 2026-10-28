# Global restrictions on varying a cubic map

Date: 2026-10-28. Status: new global obstruction and conditional field construction, with proofs below, pending separate mathematical review. The results concern rational lower fields, a subclass of the rationally connected targets in the problem. They show that two natural ways of prescribing high-order changes of a cubic map cannot produce a new cubic field on a fixed Calabi–Yau source. A special residual-pencil construction does produce a new rational lower field with proved degree, but no improvement of its half-branch singularities is established.

## A fixed resolved linear system has no extra section

**Theorem.** Let $W$ be a smooth projective nonuniruled threefold and let $M$ be a globally generated line bundle with $M^3=3$. Then

$$
\boxed{h^0(W,M)=4.}
\tag{1}
$$

To prove this, let the complete linear system define $W\to V\subset\mathbf P^n$, where $n=h^0(W,M)-1$. The image has dimension three because $M^3>0$. If $a$ is the generic degree of this morphism and $\delta=\deg V$, then

$$
a\delta=3.
\tag{2}
$$

The nondegenerate degree bound is $\delta\ge\operatorname{codim}V+1=n-2$. If $n\ge4$, equations (2) and this bound force $a=1$, $\delta=3$, and $n\in\{4,5\}$.

If $n=4$, the image is a cubic hypersurface in $\mathbf P^4$. It is covered by lines. Indeed, at a general smooth point, a line lies on the cubic precisely when its direction satisfies the linear, quadratic, and cubic terms of the local homogeneous expansion. The linear term cuts a $\mathbf P^2$ in the space of directions; the quadratic and cubic terms have a common zero there. Hence a line passes through a general point, making $V$ uniruled.

If $n=5$, project $V$ from a general smooth point to $\mathbf P^4$. This projection is generically finite; otherwise that general point would be a cone vertex. A general complementary plane through the center meets $V$ in degree three, with multiplicity one at the center. Thus

$$
(\deg\text{ projection})(\deg\text{ image})=2.
$$

The image is a nondegenerate threefold in $\mathbf P^4$, so its degree is at least two. It is therefore a quadric, and the projection is birational. Again $V$ is uniruled. Either case contradicts nonuniruledness of $W$. Hence $n=3$, proving (1).

Now let $X$ be a smooth projective threefold with $K_X\simeq\mathcal O_X$, and let

$$
\phi:X\dashrightarrow\mathbf P^3
$$

have degree three. Resolve it by $p:W\to X$ and $f:W\to\mathbf P^3$, and put $M=f^*\mathcal O_{\mathbf P^3}(1)$. Then $M$ is globally generated and $M^3=3$. The nowhere-zero source volume form excludes uniruledness of $X$ and hence of $W$. Therefore

$$
H^0(W,M)=f^*H^0(\mathbf P^3,\mathcal O(1)).
\tag{3}
$$

Every four-dimensional generating subsystem of this same resolved line bundle is the entire space. Changing its basis only postcomposes $f$ with an element of $\operatorname{PGL}_4$. It leaves the embedded lower field $K=\phi^*\mathbf C(\mathbf P^3)\subset\mathbf C(X)$ unchanged.

Thus a genuine variation cannot be obtained by adding sections while retaining this resolved line bundle. It must change the base ideal or the resolved divisor, change the source, or use another construction of a lower field. The assertion does not exclude families whose unresolved base centers move.

## A degree cost for changing one coordinate

Let $k$ be a characteristic-zero field and let $F=k(C)$ be the function field of a smooth geometrically integral projective curve. Suppose

$$
K=k(s)\subset F,\qquad [F:K]=3.
$$

If $t\in F\setminus K$ and $m=[F:k(t)]$, the product map

$$
C\longrightarrow\mathbf P^1_k\times\mathbf P^1_k,
\qquad (s,t)
$$

is birational onto its image. Indeed, $[F:k(s,t)]$ divides three. If it were three, then $k(s,t)=k(s)$, contradicting $t\notin K$. The image is a curve of bidegree $(3,m)$, whose arithmetic genus is $(3-1)(m-1)$. Normalization cannot increase arithmetic genus, so

$$
\boxed{g(C)\le2(m-1),\qquad
m\ge\left\lceil\frac{g(C)+2}{2}\right\rceil.}
\tag{4}
$$

In particular, if $g(C)\ge5$, there is no distinct cubic subfield $k(t)$ of $F$ containing this fixed $k$. This is the degree-three case of the Castelnuovo–Severi argument, with its full proof given above. It applies to arbitrary rational expressions $t$, not merely linear changes of a primitive element or polynomial changes of a specified order.

## The generic projection curve of a Calabi–Yau cubic map

Continue with the resolution $p:W\to X$, $f:W\to\mathbf P^3$ and $M$ above. Choose a point $o\in\mathbf P^3$ over which $f$ is finite étale, and project from $o$ to $\mathbf P^2$. Its field gives

$$
k=\mathbf C(\mathbf P^2)\subset K=\mathbf C(\mathbf P^3)=k(s)\subset F=\mathbf C(X).
\tag{5}
$$

The algebraic closure $k'$ of $k$ in $F$ has degree dividing three. If $[k':k]=3$, then $F=k'(s)$, making $X$ birational to a ruled threefold over a surface model of $k'$. This contradicts nonuniruledness. Hence $k'=k$, and the generic curve over $k$ is geometrically integral.

For a general choice of $o$ and a general line through it, this curve $C$ is smooth and has class $M^2$ on $W$. Here is a direct justification accommodating the projection's base points. The fiber $f^{-1}(o)$ consists of three distinct étale points. Blow them up to resolve the composed rational map to $\mathbf P^2$. Generic smoothness gives a smooth generic fiber, and the field argument gives geometric integrality. Away from these points, Bertini applies to the two pulled-back hyperplanes through the line. At the three points the étale local model is an ordinary line through a smooth point, so the curve is smooth there too; its strict transform under the blowup is isomorphic to it.

Write the canonical divisor determined by the source volume form as

$$
K_W=\sum_i a_i E_i,
\qquad a_i\in\mathbf Z_{>0},
\tag{6}
$$

where the $E_i$ are the prime divisors exceptional over smooth $X$. Put

$$
R:=K_W\cdot M^2\ge0,
\qquad A=M|_C.
$$

The line bundle $A$ is the existing trigonal pencil and has degree three. Adjunction gives

$$
2g(C)-2=(K_W+2M)M^2=R+6,
\qquad
\boxed{g(C)=4+\frac R2.}
\tag{7}
$$

Thus the generic projection curve always has genus at least four.

If $R=0$, the effective divisor $K_W$ has zero intersection with this general curve, so $C$ avoids its support. Adjunction then gives the stronger line-bundle identity

$$
\boxed{g(C)=4\quad\Longrightarrow\quad K_C\simeq A^{\otimes2}.}
\tag{8}
$$

This also rules out a second cubic pencil in the genus-four case. If a distinct cubic field $k(t)$ existed, the product map would be birational onto a curve of bidegree $(3,3)$. Its arithmetic and geometric genera would both be four, so this image would be smooth and isomorphic to $C$. Writing $A'$ for the second pencil, adjunction on $\mathbf P^1\times\mathbf P^1$ would give

$$
K_C\simeq A\otimes A'.
$$

Together with (8), this forces $A'\simeq A$. A degree-three pencil on a genus-four curve has exactly two sections by Clifford's theorem, so these maps differ only by a change of basis and define the same subfield, a contradiction. This is consistent with the classical half-canonical, unique-trigonal-pencil case recalled in [*Geometry of Prym semicanonical pencils and an application to cubic threefolds*, §5](https://onlinelibrary.wiley.com/doi/full/10.1002/mana.202100631).

Combining (4), (7), and (8) proves the global statement

$$
\boxed{
[F:k(t)]=3\quad\Longrightarrow\quad k(t)=K
}
\tag{9}
$$

for the surface field of this general projection. Equivalently, every permitted cubic coordinate is

$$
t=\frac{a s+b}{c s+d},
\qquad a,b,c,d\in k,\quad ad-bc\ne0.
\tag{10}
$$

These coefficients may themselves have arbitrarily complicated rational expressions in the two preserved base coordinates. Equation (10) nevertheless leaves the lower field and normal closure unchanged.

For a genuine new coordinate $t\notin K$, the degree cost is

$$
\boxed{
[F:k(t)]\ge
\max\left\{4,\ 3+\left\lceil\frac R4\right\rceil\right\}.
}
\tag{11}
$$

Thus prescribing higher-order changes while retaining these two base coordinates cannot be assumed to preserve degree three or any chosen larger degree bound. The required degree is constrained by the global curve genus, not only by the local polynomial expression near a bad branch center.

## Relation with extraction

For an exceptional prime $E_i$ in (6), the projection formula gives

$$
M^2\cdot E_i=
\begin{cases}
\deg(E_i\to f(E_i))\deg f(E_i)>0,&\dim f(E_i)=2,\\
0,&\dim f(E_i)\le1.
\end{cases}
\tag{12}
$$

The prime divisors of the finite normalization of $\mathbf P^3$ in $F$ which are exceptional over $X$ are precisely those represented on $W$ by exceptional primes mapping to surfaces. Consequently

$$
\boxed{R=0\quad\Longleftrightarrow\quad
\text{the extraction support on }\mathbf P^3\text{ is zero}.}
\tag{13}
$$

The zero-support case already lies in the bounded class of the [extraction-support theorem](extraction-support-bound.md). A genuinely residual map with nonzero extraction support has $R>0$ and $g(C)\ge5$, so the simpler uniqueness argument (4) already excludes every new cubic field preserving this generic surface field. The half-canonical argument additionally treats $R=0$ without introducing a spurious residual-pencil candidate.

## A special presentation can give an actual new field

The preceding obstruction uses the surface field from a general projection. There is a conditional construction for a different, possibly special presentation, and its global field degree can be proved exactly.

Suppose

$$
k=\mathbf C(u_1,u_2)\subset K=k(s)\subset F,
\qquad [F:K]=3,
$$

and let $C/k$ be the associated smooth geometrically integral curve. The constant-field obstruction above again makes $k$ relatively algebraically closed in $F$ when $X$ is nonuniruled. Let $A$ be the existing degree-three pencil on $C$.

**Residual-pencil construction.** If $g(C)=4$ and $A^{\otimes2}\not\simeq K_C$, then

$$
A'=K_C\otimes A^{-1}
\tag{14}
$$

is a distinct base-point-free degree-three pencil defined over $k$. Choose a $k$-basis of its two sections and let $t$ be their ratio. Then

$$
\boxed{K'=k(t)\subset F,\qquad [F:K']=3,
\qquad K'\ne K.}
\tag{15}
$$

Moreover, $K'=\mathbf C(u_1,u_2,t)$ is a rational threefold field. It therefore has a rationally connected projective model, and the three functions $u_1,u_2,t\in F$ define an actual dominant degree-three rational map from the fixed $X$ to that model.

Here is the proof of the pencil assertions. Riemann–Roch gives $\deg A'=3$ and $h^0(A')=h^0(A)=2$. If $A'$ had a base point, it would give a degree-two pencil. Combining it with the existing degree-three map would make $C$ birational to a curve of bidegree $(2,3)$ and force genus at most two, a contradiction. Thus $A'$ is generated. If $K'=K$, the two maps differ by $\operatorname{PGL}_2(k)$ and their line bundles agree, contradicting $A^2\not\simeq K_C$. Every ingredient is defined over $k$, so no field extension of constants or unproved globalization of local sections is required.

There is also a strict degree reduction in a different low-genus case: if $g(C)=2$, its canonical pencil is defined over $k$, has degree two, and supplies a rational subfield $K'=k(t)$ with $[F:K']=2$. Such a source lies in the existing bounded degree-two class.

Neither construction can be obtained from the general-line genus-four situation in (8): there the residual pencil equals the original pencil. A nontrivial application must produce a genuinely special surface presentation, for example one for which the projection has fixed or excess components affecting the generic curve. This note does not prove that such a presentation exists in the residual Calabi–Yau class.

## What is still missing for branch improvement

The field $K'$ in (15) is a genuine change of lower field on the fixed source, with rational connectedness and degree proved. No claim is made that its normal closure differs from the old one in every case, or that its half-branch boundary is klt. Those properties require analysis of the new field and its divisorial valuations.

The two rigidity statements identify restrictions on a proposed high-order perturbation. Keeping the same resolved degree-three line bundle supplies no new sections. Keeping the surface field of a general projection supplies no new cubic subfield, and incurs the explicit degree cost (11) for a genuine coordinate change. A valid perturbation must therefore change the global base geometry or couple the map to an actual source deformation; arbitrary local changes of a branch equation do not establish either operation.

The results do not cover nonrational rationally connected lower fields without an additional ruled presentation. They do not prove a global deformation realizing improved half-branch singularities. The remaining task is to produce a special global presentation or a coupled family whose generic degree and source Calabi–Yau structure can be controlled, and then verify the new branch condition. The unrestricted Hodge-number bound remains unresolved.
