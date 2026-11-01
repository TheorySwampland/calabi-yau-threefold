# Spectral regularity and the remaining surface singularity

Date: 2026-11-01. Eighth-batch continuation from `32a76b3`. Transverse scalar zeros of an actual endomorphism are smooth points of its source member away from the elliptic witness. The unresolved generic nonnormal curves can instead lie where the spectral cover is étale. A new use of section atomicity bounds the genus and multiplicity of any integral lci curve carrying such a multiple base. These are actual source constraints, not a universal canonical-member theorem. New deductions await separate mathematical review.

## Retained actual system

Use the smooth strict CY source $X$, integral nef-big selector $H$, finite complete base, and smooth elliptic witness $C$ of [elliptic-serre-operation.md](elliptic-serre-operation.md). Retain the actual rank-two Serre bundle, its nilpotent, and the complete subsystem

$$
0\to\mathcal O_X\xrightarrow{s}\mathcal E\xrightarrow{q}I_C\to0,
\qquad J=sq,
$$

$$
U_1=H^0(HI_C),\qquad U_2=H^0(HI_C^2),\qquad
\dim U_2=r-3,\quad r=h^0(H).
$$

For an actual trace-free section $K\in H^0(\mathcal End_0\mathcal E(H))$, put $u_K=\operatorname{tr}(JK)\in U_2$. This trace map is surjective. On $W=\operatorname{Bl}_C X$, with exceptional divisor $E_C$, it gives the actual member

$$
S_K\in|Q|,\qquad Q=\pi^*H-2E_C.
$$

The companion eigenline hypersurface in $\mathbf P(\mathcal E)$ and its finite spectral cover are those of [elliptic-endomorphism-algebra.md](elliptic-endomorphism-algebra.md). The regular-section and Koszul conclusions of that note are retained, including the length $V+4$ of the scalar-zero scheme when $K$ is regular. No spectral smoothness is inferred from that length.

## An exact local separation of the three phenomena

Away from $C$, choose a local Serre frame with $s=e_1$ and $q(e_2)=1$. Trivialize $H$ and write

$$
J=\begin{pmatrix}0&1\\0&0\end{pmatrix},\qquad
K=\begin{pmatrix}a&b\\c&-a\end{pmatrix}.
$$

Then the actual source member, spectral discriminant, and finite cover have equations

$$
u_K=c,\qquad S_K=(c=0),\qquad
d_K=a^2+bc,\qquad Y_K=(w^2=a^2+bc).
\tag{1}
$$

Thus at a point of $S_K\setminus C$:

* If $a\ne0$, the cover is étale, independently of whether $dc$ vanishes. Surface singularity here is tangency to the fixed Serre divisor, not singularity of the spectral cover.
* If $a=0$ and $b\ne0$, the endomorphism is nonzero nilpotent. At its unique spectral point, the cover is singular exactly when $dc=0$, which is also the surface-singularity condition.
* If $a=b=c=0$ and $dK$ has rank three, then $dc\ne0$. The source surface is smooth at that transverse scalar zero.

These assertions follow directly by differentiating (1). They distinguish nonzero nilpotence from a scalar zero, and distinguish spectral ramification from surface nonnormality.

At a transverse scalar zero off $C$, the spectral threefold is an ordinary double point. Its projective eigenline resolution has an exceptional $\mathbf P^1$. The Serre divisor meets that fibre in one point, since $s$ is nonzero there. Equation $dc\ne0$ shows that its surface intersection is the smooth source-surface germ and meets the exceptional fibre transversely. Hence these ordinary spectral nodes do not cause the missing canonical-member gate.

At a scalar zero on $C$, $J=0$, so the same argument is unavailable. The ruled boundary and the next transverse coefficient must be retained there. The previous [quadratic-boundary theorem](elliptic-quadratic-boundary.md) treats its stated image-dimension-at-least-two scope; this note does not replace that hypothesis.

## A bad base curve can be spectrally invisible

Let $D\ne C$ be an integral curve component of $\operatorname{Bs}(U_2)$ not contained in $\operatorname{Bs}(U_1)$. At its generic point, the actual bundle $\mathcal E(H)$ is generated, by the earlier Serre argument. The kernel of the trace map to $U_2$ is multiplication by $s$ of this bundle's section space. In the frame of (1), those kernel lifts span the two-dimensional upper-triangular trace-free space at the generic point of $D$, including a nonzero diagonal value.

Consequently, while keeping an actual $u\in U_2$ fixed, a general lift $K$ can be chosen with $a\ne0$ generically on $D$. If the subsystem has multiplicity at least two there, then every such $u$ satisfies $dc=0$ generically on $D$. The actual surface is generically singular, but its chosen spectral cover is étale there by (1).

When $\mu_1\ne0$, regular endomorphisms form a nonempty open set. The same argument applies to general regular lifts and general source members: the zero scheme and its Koszul postulation do not detect this semisimple surface tangency. Thus regularity of $K$, or smoothness of the spectral cover at the generic point of a remaining base curve, does not by itself imply normality of the second-subtraction member.

## The residual curve forces a new endomorphism generator

There is a corresponding actual algebraic obstruction. On $D$, every degree-one endomorphism preserves the Serre line because its lower-left entry $u_K$ vanishes there. The degree-zero algebra, generated by $1,J$, also preserves that line. Hence every product and commutator formed from these degree-zero and degree-one sections preserves the same line on $D$.

But $D\not\subset\operatorname{Bs}(U_1)$ supplies an actual $v\in H^0(\mathcal E(H))$ with $q(v)$ nonzero generically on $D$. Its symmetric square is a genuine degree-two trace-free endomorphism. Its lower-left coefficient is a nonzero scalar multiple of $q(v)^2$, so it does not preserve the Serre line there. Therefore

$$
\boxed{D\subset\operatorname{Bs}(U_2),\quad
D\not\subset\operatorname{Bs}(U_1)
\quad\Longrightarrow\quad
\text{the full endomorphism section algebra needs a new degree-two generator}.}
\tag{2}
$$

This is generation as an algebra over scalar source sections, not merely as a vector space. Adding scalar sections in any degree does not break the preserved line.

More generally, if the degree-one subsystem vanishes on $D_{(m)}=V(I_D^m)$, its endomorphisms and the algebra they generate preserve the Serre line on that entire thickening. In the frame (1), all their lower-left entries belong to $I_D^m$. In particular

$$
d_K\equiv a_K^2\pmod{I_D^m}.
\tag{3}
$$

Thus a global nonsplit spectral field may be split to the full order of this actual multiple base. Nonsquareness over $\mathbf C(X)$ does not exclude (3).

## Atomicity bounds a multiple lci base curve

The following result uses a different global input and gives a new restriction on these bad curves.

**Theorem.** Assume $r\ge8$. Let $D\ne C$ be an integral lci curve in $X$, and suppose every member of $U_2$ vanishes to generic order at least $m\ge2$ along $D$. Put

$$
d=HD,\qquad g=p_a(D),\qquad
\rho_D=\operatorname{rank}\{H^0(X,H)\to H^0(D,H|_D)\}.
$$

Then

$$
\boxed{
\frac{m(m+1)}6\bigl(3d-(2m+1)(g-1)\bigr)\ge\rho_D\ge1.
}
\tag{4}
$$

In particular a generic double base requires

$$
\boxed{3d-5g+5\ge\rho_D.}
\tag{5}
$$

**Proof.** Powers of the prime lci ideal $I_D$ have no embedded associated prime, so generic order at least $m$ gives the actual global containment $U_2\subset H^0(HI_D^m)$. Hence the restriction rank of the complete source system to $D_{(m)}$ is at most three.

The inherited [section-atomic Serre theorem](../../calabi-yau-threefold-hodge-bounds/work/section-atomic-serre-cohomology.md), under its recorded pending-review status, says that $2\rho_Z<r-1$ forces $H^1(Z,H)=0$ for an actual scheme of dimension at most one. Here $\rho_Z\le3$ and $r\ge8$, so

$$
H^1(D_{(m)},H)=0.
$$

The regular-immersion filtration has successive quotients $\operatorname{Sym}^jN_{D/X}^*$ for $0\le j<m$. Adjunction gives $\det N_{D/X}=\omega_D$, of degree $2g-2$. Riemann–Roch on the integral Gorenstein curve therefore gives

$$
\chi\bigl(D,\operatorname{Sym}^jN_{D/X}^*\otimes H|_D\bigr)
=(j+1)\bigl(d-(j+1)(g-1)\bigr).
$$

Summing yields the left side of (4). It equals $h^0(D_{(m)},H)$ by the vanishing, and is at least the actual restriction rank on $D$. The latter is positive because the original complete base is finite. This proves (4) and (5). $\square$

The lci hypothesis is explicit. It includes smooth curves; no claim about symmetric powers of a non-locally-free conormal sheaf is used for other singular source curves.

## A plane-conductor consequence

Outside the original complete base, every component of $\operatorname{Bs}(U_2)$ maps into the exceptional raw plane. If the image is a nonline plane curve, then $\rho_D=3$; if it is a line, $\rho_D=2$; a contracted image has rank one.

Suppose an integral lci source component avoids the original complete base and maps birationally onto a smooth plane curve of degree $b\ge4$. The actual restricted system is then basepoint-free. Its finite birational map to that normal curve is an isomorphism, so

$$
d=b,\qquad g=\frac{(b-1)(b-2)}2,\qquad \rho_D=3.
$$

These numbers violate (5), already for a plane quartic: its left side is $2<3$. Therefore

$$
\boxed{\text{such a component cannot be a generic double base of }U_2.}
\tag{6}
$$

A general actual member is consequently smooth at its generic point. This removes one source of codimension-one nonnormality without any smoothness assertion about its spectral cover.

For a smooth $D$ avoiding the original complete base, with a finite map of degree $e$ to the normalization of a plane curve of degree $b$ and normalization genus $g_\Gamma$, Riemann–Hurwitz and (4) give the necessary condition

$$
3b>(2m+1)(g_\Gamma-1).
\tag{7}
$$

Thus a double base disjoint from the original complete base cannot lie over a smooth plane curve of degree at least five, whatever the covering degree. If the restricted system instead has a base divisor of degree $t$ on the normalization, then $d=eb+t$ and the corresponding necessary inequality is $3(b+t/e)>(2m+1)(g_\Gamma-1)$. That extra term must not be discarded. A multiple cover of a plane quartic, or a highly singular high-degree plane curve, is not excluded by (7). Rational and genus-one components retain no useful multiplicity bound from (4).

## Remaining canonical-member gate

Equations (1)–(3) identify a genuine limitation of the spectral method: semisimple tangency can carry the unresolved multiple base while the spectral cover is étale. The regular zero scheme and its exact interpolation concern different points. The new inequality (4) excludes sufficiently high-genus lci multiple-base components and bounds their possible generic order, but it does not handle all rational or genus-one conductor curves, all non-lci curves, or isolated singularities after generic normality is obtained.

To obtain an integral normal Du Val member universally, the remaining first-normal rank and isolated-singularity conditions must still be supplied on those actual components, together with the existing ruled-boundary analysis over $C$. No universal canonical-member or Hodge bound follows from spectral regularity alone.
