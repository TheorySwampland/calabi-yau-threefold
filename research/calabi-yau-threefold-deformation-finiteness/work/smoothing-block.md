# The retained cyclic block

## Result

For the exact lexicographic connected sum in [section-ring-calculation.py](section-ring-calculation.py), put \(N=4+r\) and index the original cyclic blocks by \(0,\ldots,N-1\). Their sizes are \(12\) for indices \(0,1,2,3\) and \(11\) thereafter. In a block of size \(n\), write

\[
F=\{0,1,2,3\},\qquad G=\{0,1,2,n-1\}
\]

for its local facets. Every block with index \(0,\ldots,N-3\) loses exactly \(F\) and \(G\). The last two blocks lose exactly \(F\). No block loses three or more facets.

The retained subcomplex of every original block is a closed PL three-ball, retains all its original vertices and edges, and hence contains a complete graph on \(11\) or \(12\) vertices. The retained blocks cover \(K_r\) and have pairwise disjoint topological interiors. Any face whose relative interior lies in a block interior has that unique block assignment.

## Facet calculation

The facets of the cyclic four-polytope used in the code are unions of two disjoint edges of the cyclically ordered \(n\)-gon. The only facets containing the local triangle \(\{0,1,2\}\) are \(F\) and \(G\). The lexicographically smallest facet is \(F\).

Inductively, every stage of the connected sum has exactly two retained facets containing the global triangle \(T=\{0,1,2\}\). A facet containing \(T\) precedes every facet not containing \(T\) in the code's lexicographic order. Thus the next removed facet is \(T\cup\{x\}\), where \(x\) is the smaller of the two available fourth labels.

The order-preserving identification of the new block's \(F\) with that facet sends its local \(0,1,2\) to the same global \(0,1,2\), and its local \(3\) to \(x\). All its remaining vertices receive fresh labels greater than every old label. Its only retained facet containing \(T\) is therefore its \(G\), with a fourth label greater than the other existing fourth label. The two available facets are consequently consumed in their order of creation.

The first attachment removes \(F\) from block \(0\) and attaches block \(1\). The second removes \(G\) from block \(0\) and attaches block \(2\). For every attachment with new block index \(j\ge3\), the removed facet is \(G\) of block \(j-2\). This proves the stated pattern for all \(r\).

The attachment edges are

\[
(0,1),\quad(0,2),\quad(j-2,j)\quad(3\le j<N).
\]

Their graph is a path. This is the graph of the performed attachments, not the entire final adjacency graph of retained blocks: the last two retained blocks also share the triangle \(T\). That extra boundary intersection does not affect the conclusions below.

## Topology

Each original block remains embedded as far as its vertices and retained simplices are concerned. A connected-sum step changes no old vertex identifications, and the map from the new block is injective: four distinct vertices are identified with four distinct old vertices and all other vertices are new.

Removing a single facet from the polytopal three-sphere leaves a closed PL three-ball. When both \(F\) and \(G\) are removed, they meet in the full triangle \(T\), and their union is a closed PL three-ball. Its complementary closure in the polytopal three-sphere is again a closed PL three-ball. Equivalently, after removing \(F\), removing \(G\) is the elementary boundary removal of a tetrahedron meeting the old boundary in exactly one triangular face. The common triangle \(T\), which has no retained incident tetrahedron in this block, is also absent from the retained subcomplex.

The cyclic four-polytope is two-neighborly, so its one-skeleton is complete. The link of every edge in its simplicial three-sphere is a simplicial circle with at least three edges. Hence every original edge belongs to at least three tetrahedra. Deleting at most two tetrahedra cannot delete any original edge, and therefore cannot delete any original vertex.

Each final tetrahedron has one original block as its owner. The retained block complexes cover all final tetrahedra and hence \(K_r\). If a point lies in the topological interior of a retained three-ball, a sufficiently small neighbourhood of the point in \(K_r\) belongs to that block. Another block interior cannot meet it, since every sufficiently small such neighbourhood contains tetrahedron interiors and no tetrahedron has two owners. This also proves unique ownership for the relative interior of an interior triangle or edge.

## Developing map

The open interior of each retained block, with its finitely many coordinate vertices removed, is simply connected. Thus any integral affine structure supplied there by zero charge has a developing map, without requiring an affine chart at a removed vertex.

The map is affine on each tetrahedron and extends over its closure. For a face of the retained ball, its link is a ball or sphere; consequently its incident tetrahedra are connected by shared interior triangular faces. The extensions therefore agree on the face, including at boundary vertices and edges. Normalizing one tetrahedron puts every developed vertex in \(\mathbf Z^3\), with every edge displacement primitive because each tetrahedron is a unit lattice simplex.

The complete graph on \(n\in\{11,12\}\) vertices would then require \(n\) distinct classes modulo \(2\mathbf Z^3\). Only eight classes exist. Thus a charge-free retained block is impossible whenever the preceding affine construction is available. No extra block-topology hypothesis remains.

## Finite check

An ownership-tracking execution of the exact connected-sum rule was run with \(r=0,1,2,9,100\). It verified the removed local facets, the two terminal blocks, unique tetrahedron ownership, the retained complete graph in every block, and respectively four or six boundary triangles for blocks losing one or two facets. The final tetrahedron counts were \(210,252,294,588,4410\), agreeing with \(210+42r\). This finite check supports the general induction above; the induction is the proof.
