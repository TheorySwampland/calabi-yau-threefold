# Birational polarization on the even-scroll cover

Date: 2026-10-23. Status: new strengthening of the actual even-scroll cover reduction, pending separate mathematical review. The carried cover polarization is birational even though it is not known to attain the cover's movable minimum. Consequently its anti-invariant section space has dimension exactly one. The argument uses the original source's actual minimum through its curve-family and prime-degree bounds.

## Result

Retain all hypotheses and notation of [the even-scroll cover reduction](even-scroll-cover-reduction.md). In particular

$$
X\xrightarrow{g}Z\xrightarrow{h}Y,\qquad
\nu:X^{\dagger}\longrightarrow Z,\qquad
H^{\dagger}=\nu^*h^*A,
$$

$$
H^3=V\ge730,\qquad c=c_2(X)H\le2V+24,\qquad
r=\frac{2V+c}{12},\qquad E=2D.
$$

The source $H$ is the actual minimum selector in the nonfibred branch. The cover is smooth and strict, the source has only the one null prime $E$, and the full-ring morphism of $H^{\dagger}$ is small. The previous result gives

$$
\epsilon=h^0(X,H-D)\in\{0,1\},\qquad
a=4(r-\epsilon),\qquad
c^{\dagger}=c-2V+12\epsilon\in[0,36].
\tag{1}
$$

Then

$$
\boxed{|H^{\dagger}|\text{ is birational},\qquad \epsilon=1.}
\tag{2}
$$

In particular

$$
\boxed{a=4(r-1),\qquad c^{\dagger}=c-2V+12,\qquad
h^0(H^{\dagger})=r+1.}
\tag{3}
$$

No minimum hypothesis or nonfibration hypothesis is imposed on $X^{\dagger}$ itself. The complete system is not asserted to be free. In fact $H^{\dagger}$ cannot be very ample; if it is free, its first image is nonnormal in codimension one.

## Prime degree on the cover

Let $S\subset X^{\dagger}$ be any prime divisor. Its finite image $\nu(S)$ is a prime divisor on $Z$. Let $F\subset X$ be the strict transform of that image. It is distinct from $E$, and the previous cover result proved that $E$ is the only $H$-null prime. Hence $H^2F>0$.

Projection formula and the original source's [positive-prime degree theorem](minimum-selector-positive-prime-degree.md) give

$$
\boxed{(H^{\dagger})^2S
=\deg(S\to\nu(S))\,H^2F\ge r-3.}
\tag{4}
$$

This holds for every prime, without requiring it to move. From (1), $c\ge2V-12$, so

$$
r\ge\frac V3-1,\qquad
r-3\ge\frac V3-4\ge\frac V4.
\tag{5}
$$

Thus every prime surface on the cover has $H^{\dagger}$-square degree at least $V/4$.

## Covering curves and a common open set

Suppose a family of integral curves $B_t$ covers $X^{\dagger}$ and has general $H^{\dagger}$-degree $e$. Its images under the generically finite rational correspondence $X^{\dagger}\dashrightarrow X$ give a covering family of integral curves $C_t$ on $X$, after restriction and normalization of the parameter family. The general curve does not lie in the exceptional locus. If its finite image degree is $d_t\ge1$, projection formula gives

$$
e=d_t\,HC_t,\qquad HC_t\le e.
$$

The [source minimum-selector covering-degree theorem](minimum-volume-birationality.md#result) therefore implies

$$
\boxed{V\le27e^3.}
\tag{6}
$$

In particular no family of curves of $H^{\dagger}$-degree at most three covers $X^{\dagger}$.

The bounded-Chow argument of [the source birationality theorem](minimum-volume-birationality.md#a-common-open-set-avoiding-small-curves) now supplies a common nonempty Zariski open set $U\subset X^{\dagger}$ through whose points every integral curve has degree at least four. For clarity, choose a very ample $P$ and a big decomposition $H^{\dagger}\equiv\eta P+B$ with $\eta>0$ rational and $B\ge0$. Curves of degree at most three not contained in $\operatorname{Supp}B$ have bounded $P$-degree. Their cycles lie in finitely many projective Chow components, whose incidence images have a closed union. That union cannot cover $X^{\dagger}$ by (6). Remove it and $\operatorname{Supp}B$ to obtain $U$. Nefness ensures that components of the relevant cycles have nonnegative $H^{\dagger}$-degree.

This produces one open set for all pairs of points, including pairs exchanged by the involution.

## Point separation

Apply [Fujita, Theorem 2.7 and conditions NA1–NA2](https://arxiv.org/pdf/alg-geom/9411001#page=5), in exactly the nef form used in the source theorem. On $X^{\dagger}$ take

$$
A=B=H^{\dagger},\qquad d_1=4,\qquad d_2=V/4,\qquad d_3=2V.
\tag{7}
$$

The curve requirement holds on $U$, the surface requirement holds everywhere by (4)–(5), and the volume is $(H^{\dagger})^3=2V$. The two strict numerical conditions become

$$
4V^2(54V-3456)>125V^3>0,
\qquad
4V^2(16V-1728)>27V^3>0.
$$

Equivalently they are $91V>13824$ and $37V>6912$, both true for $V\ge730$. Thus $|H^{\dagger}|$ separates every two distinct points of the common open set $U$, and is birational.

The invariant subspace of its sections is precisely $H^0(X,H)$ and the anti-invariant subspace has dimension $\epsilon$. If $\epsilon=0$, every section is invariant, so the complete map factors through the nontrivial double quotient. It cannot be birational. Consequently $\epsilon=1$, proving (2)–(3).

## Fixed hyperplane and the unique source divisor

The action on $H^0(H^{\dagger})$ has an $r$-dimensional invariant subspace and one anti-invariant line. If the complete system were an embedding, the invariant fixed hyperplane in projective space would meet its threefold image in a divisor. This would produce a fixed divisor of the involution, whose fixed locus is instead the single curve $C^{\dagger}$. Thus $H^{\dagger}$ is not very ample.

More generally, suppose the complete system is free. Its birational first-image morphism cannot contract a prime divisor: such a divisor would have $(H^{\dagger})^2S=0$, contrary to (4). Over a normal codimension-one point of its image it is an isomorphism. If that image were normal in codimension one, the invariant fixed hyperplane would therefore again give a fixed divisor upstairs. Hence the first image is nonnormal in codimension one. This conclusion is conditional on freeness and makes no claim about the first image in the nonfree case.

The source also has a unique effective Cartier divisor $F\in|H-D|$. The vanishing proved in the cover construction gives $h^i(X,H-D)=0$ for $i>0$, so

$$
\boxed{
F^3=5-\frac c2,\qquad c_2(X)F=c+2,\qquad
H^2F=V,\qquad h^0(\mathcal O_F)=1,\qquad
h^1(\mathcal O_F)=h^2(\mathcal O_F)=0.
}
\tag{8}
$$

The intersection identities follow from $2D=E$ and (3); the structure-sheaf identities follow from the divisor exact sequence, Serre duality and the stated vanishing. The divisor $F$ need not be prime, reduced, normal or smooth. By the source positive-prime degree floor, the sum of multiplicities of its positive-$H^2$ prime components is at most

$$
\frac{V}{r-3}\le\frac{V}{V/3-4}<4.
$$

Thus that sum is at most three. Components supported on the sole null prime $E$ are not counted by this inequality.

## Remaining issue

The cover is now known to have a birational carried polarization with exactly one anti-invariant section, bounded second-Chern pairing, and no divisorial ample-model exception. A free first system necessarily has a divisorial normalization defect. The polarization is still not proved to be the actual minimum on the cover, so the source's minimum-selector normalization exclusions cannot be transferred to it. These deductions give neither an absolute Hodge bound nor control of the remaining small exceptional curves.

The [anti-divisor continuation](even-cover-anti-divisor-surface-fibration.md) proves without freeness that the unique anti-invariant divisor has at most six weighted prime components, each resolved by a surface fibred in polarization degree one, two, or three. If the first system is free, that divisor cannot be a normal surface with canonical singularities. Independently, the [conductor-algebra theorem](even-cover-conductor-algebra.md) identifies the intrinsic quadratic intermediate ring $A[z]\subset R$ and its exact conductor $zR$; this is defined using the full invariant ring and is not identified with the first projective image. Neither result assumes that the carried polarization is a minimum.
