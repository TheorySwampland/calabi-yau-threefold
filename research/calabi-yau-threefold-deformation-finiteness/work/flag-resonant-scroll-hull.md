# The scroll attachment has no quadratic smoothing term

Subsequent result (2026-10-14): [cubic probes](flag-resonant-scroll-cubic.md) treat all nine generic-node coefficient weights, while [the intrinsic deformation-sheaf calculation](flag-resonant-double-surface.md) gives a negative divisorial image. Neither gives a universal all-order obstruction. A changed coupled chart has an [exact full local smoothing](flag-coupled-local-smoothing.md), whose projective globalization remains unresolved.

## Result

Let \(R\) be the homogeneous ring of the apex-\(u\) scroll fiber in [flag-resonant-scroll.md](flag-resonant-scroll.md), at scroll parameter one. Its complete homogeneous tangent space has
\[
\dim T^1_R(0)=291,
\]
distributed over \(260\) characters of the residual torus. The full calculation tests \(9{,}736\) characters, including ambient coordinate changes before taking their quotient.

For **every homogeneous flat deformation over \(\mathbf k[\epsilon]/(\epsilon^3)\)**, the generic double crossing at \(qb_3=0\) remains unsmoothed. In a local node presentation its smoothing parameter is zero modulo \(\epsilon^3\). This strengthens the known first-order vanishing: arbitrary lower-order deformations and all second-order companion corrections are allowed.

This is a second-order statement, not an all-order obstruction. The support contains cubic character combinations capable of contributing to the same node coefficient. One such combination leads to the exact global three-parameter continuation in [flag-resonant-scroll-continuation.md](flag-resonant-scroll-continuation.md), but its attachment equation also remains a product.

## Tangent support

Retain \(u=a_0,a=a_1,x=b_2,d=b_{22},y=a_2\), and put \(z_i=b_{i+3}\) for \(0\le i\le18\). Use the independent degree coordinates
\[
(u,a,a_3,a_4,a_5,a_6,z_0,z_{18},p).
\tag{1}
\]
The remaining central degrees are those of the resonant fiber, and
\[
\deg z_i=(18-i)(\deg z_0-\deg u)+\deg z_{18}
\qquad(1\le i\le17).
\tag{2}
\]
Every degree-zero ideal homomorphism decomposes into these characters. This does not require a deformation to preserve the torus action.

The script [flag-resonant-scroll-weight-calculation.py](flag-resonant-scroll-weight-calculation.py) assigns every pair consisting of one of the \(329\) quadratic generators and one of the \(266\) degree-two standard monomials to its correction character. It imposes the syzygies from the \(6{,}821\) shared-factor S-pairs, and subtracts the ranks of all degree-zero derivations of the ambient polynomial ring. Thus the support is that of \(T^1_R(0)\), rather than of embedded homomorphisms before coordinate changes.

The previously known target-image calculation is not rerun. The new full-support calculation is needed to exhaust the possible quadratic interactions.

## Generic node

On \(uax\ne0\), the exact four-cycle chart reduces to
\[
R[(uax)^{-1}]
\cong
\mathbf k[u^{\pm1},a^{\pm1},x^{\pm1},q,z_0]/(qz_0).
\tag{3}
\]
Indeed \(xz_{18}=0\) kills \(z_{18}\) and hence every interior path variable. On the double surface \(q=z_0=0\), the only nonzero degree-one coordinates are
\[
u,a,c,x,\qquad c=u^2/a.
\]
Consequently every quadratic global correction restricts to a linear combination of
\[
u^2,\ ua,\ uc,\ ux,\ a^2,\ ax,\ c^2,\ cx,\ x^2.
\tag{4}
\]
These give nine distinct characters in the Laurent coefficient ring of (3).

The known first-order image at \(qz_0\), modulo \((q,z_0)_2\), is zero. Therefore an ambient linear coordinate change can normalize the first-order equation to remain exactly \(qz_0\). After this normalization, the restriction of its second-order correction to the double surface is the quadratic term of the intrinsic node parameter. Corrections to the elimination of the other coordinates affect this expression only at order three or later.

## Exhaustive quadratic interaction

Define
\[
\alpha=\deg p-\deg z_0.
\tag{5}
\]
The \(\alpha\)-part of \(T^1_R(0)\) is one-dimensional. A normalized representative is
\[
\theta_\alpha(dz_i)=y z_{i+1}
\qquad(1\le i\le17),
\tag{6}
\]
with zero correction to every other generator. Its equation at \(qz_0\) is unchanged.

For each target in (4), enumerate all unordered pairs of characters in the complete tangent support whose sum is the required correction character. The resulting list is particularly small:

| Node coefficient | Only possible character pair | Dimension of the second factor |
|---|---|---:|
| \(u^2\) | \(\alpha+0\) | 2 |
| \(ua\) | \(\alpha+(\deg a-\deg u)\) | 3 |
| \(uc\) | \(\alpha+(\deg u-\deg a)\) | 2 |
| \(ux\) | \(\alpha+(\deg p-\deg u)\) | 4 |
| \(cx\) | \(\alpha+(\deg p-\deg a)\) | 1 |
| \(a^2,ax,c^2,x^2\) | no pair | 0 |

Thus exactly twelve mixed directions can contribute. This list includes directions invisible on the node to first order; they have not been discarded.

For every second-factor character, the calculation chooses a basis modulo ambient derivations and normalizes its \(qz_0\) equation to be unchanged at first order. Substitute the two first-order corrections into the complete quadratic ideal over
\[
\mathbf k[s,t]/(s^2,t^2).
\]
The mixed S-remainder is a known inhomogeneous term. Allow every quadratic companion of the sum character at order \(st\), and solve the resulting exact linear system. When the second-factor space has dimension greater than one, its mixed obstruction columns are solved together. This allows cancellations between them.

The result is:

| Node coefficient | Second-factor dimension | Dimension of mixed combinations that lift | Image in the node coefficient |
|---|---:|---:|---|
| \(u^2\) | 2 | 2 | zero |
| \(ua\) | 3 | 1 | zero |
| \(uc\) | 2 | 2 | zero |
| \(ux\) | 4 | 4 | zero |
| \(cx\) | 1 | 1 | zero |

The two obstructed directions in the \(ua\) row can be represented by changing the scroll apex from \(u\) toward \(a\) or toward \(y\). Each of their mixed remainders with (6) has \(34\) nonzero coefficient entries. They cannot be removed by any homogeneous mixed companion. The remaining basis direction in that row, and all other listed rows, have zero mixed remainder in the chosen representatives.

Every liftable mixed system has zero node image, even after allowing its full homogeneous solution space. Together with the absence of a weight pair for the other four targets, this proves the stated second-order vanishing.

The exact script is [flag-resonant-scroll-second-order-calculation.py](flag-resonant-scroll-second-order-calculation.py). It uses full polynomial quotient reduction and exact rational row reduction. It does not impose an equation-replacement ansatz on the mixed companions.

## Scope of the formal assertion

For an embedded flat deformation, the old standard monomials lift to bases of the finite graded pieces over the Artin base. The quadratic generators can consequently be written in the same normal-form coordinates, and the lifted S-relations give the complete compatibility conditions. Quadratic generation persists over this Artin neighborhood by Nakayama's lemma.

Ambient derivations are removed before the support calculation, and the target equation is normalized separately. A general first-order class is a sum of character components. Its quadratic obstruction and target correction are bilinear in these components, so the exhaustive pair list above covers arbitrary sums. In characteristic zero, the mixed calculation also captures the polarized quadratic terms of a one-parameter deformation. Homogeneous second-order additions are already included in the solution spaces and cannot change the node image, by the original first-order target vanishing.

Thus this result concerns the full homogeneous deformation problem through order two. It does not prove persistence of a product relation to all orders, smoothability of a local affine chart, or non-smoothability of the projective threefold.

## Cubic continuation

There are \(99\) unordered triples of support characters summing to \(\alpha\) without containing \(\alpha\) itself. A particularly small triple, with each tangent space one-dimensional, is
\[
\deg z_{18}-\deg u,\qquad
\deg p-\deg a,\qquad
\deg u+\deg a-\deg z_0-\deg z_{18}.
\tag{7}
\]
Its first and third directions require a mixed correction, while the other two mixed pairs need none. The resulting three-parameter family integrates exactly; its complete formula and new Gröbner certificate are in the continuation note. At the fiber where all three parameters equal one, the complete global images at both \(qz_0\) and \(xz_{18}\) still vanish.

This example explains the remaining limit of the second-order result. Cubic weight combinations exist, and actual compatible global families can move in some of them. The calculation rules out every quadratic opening at the present fiber; it does not turn that delay into an all-order obstruction.

## Reproduction

Run the support calculation before the mixed-order calculation, which reads its generated support data:

~~~sh
uv run python research/calabi-yau-threefold-deformation-finiteness/work/flag-resonant-scroll-weight-calculation.py
uv run python research/calabi-yau-threefold-deformation-finiteness/work/flag-resonant-scroll-second-order-calculation.py
~~~

These were new computations on the scroll fiber. The earlier resonant-family flatness and attachment-image checks were not repeated as independent verification.
