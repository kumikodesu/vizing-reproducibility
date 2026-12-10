# Vizing (4,5): excluding an omitted coordinate, not solving the full conjecture

The six finite graph obstructions below have been encoded independently of any product graph. Each CNF was proved unsatisfiable by CaDiCaL 1.9.5, and every proof was independently replayed by the official DRAT-trim checker. Each encoding allows every simple edge (including edges between vertices of zero weight), and includes explicit connectivity. This proves impossibility of the six fixed weighted configurations; it is not an UNSAT result for the double-full-projection branch.

**Finite lemma.** Given positive weight vector w on the first k of n vertices and zero elsewhere, no connected graph of order n and domination number at least a has closed-neighborhood weight at least t at every vertex, for any listed tuple:
- (n,a,t; w)=(12,4,3;1⁷);
- (12,5,2;1⁷);
- (11,5,2;1⁸), (11,5,2;2 1⁶), (11,5,2;2² 1⁴), (11,5,2;3 1⁵).
Here superscripts denote multiplicities, not powers.

**Encoding.** One variable is introduced for each unordered pair of distinct vertices. For each vertex and each subset of support-neighbors with insufficient mass, a positive clause asks for an edge to the remaining support. For each (a−1)-subset Q another positive clause selects a vertex x outside Q; selecting x requires its nonadjacency to each element of Q. This is equivalent to absence of a dominating set of size less than a. For each nontrivial cut containing vertex 0 one clause requires a crossing edge. Two valid relabelings are used: the internal support-edge vector is lexicographically maximal under transpositions of equally weighted vertices; after this, the outside adjacency rows to the support are sorted lexicographically. These choices can be made sequentially because outside permutations never affect internal support edges.

**Seven-vertex check.** seven.cpp implements an independent exhaustive necessary condition for (12,4,3;1⁷) that does not even use connectedness. Each internal closed neighborhood of the seven support vertices has size ≥3. Every triple must be avoided by some closed neighborhood. For five outside vertices one may test every choice of five distinct 4-subsets (enlarging the avoidance sets if needed). All 324,632 choices are tested for each of 35 internal graph isomorphism types surviving a simple coverage bound; these represent 71,025 labeled graphs. None covers 35 triples (the maximum among the surviving candidates is 33). Compile: `c++ -std=c++20 -O3 seven.cpp -o seven && ./seven`.

**Boundary of the conclusion.** To deduce an omitted-layer exclusion in (4,5), combine the separate connected-minimal-pair reduction; the integer t-domination lower bound and its near-equality reductions; the known small-factor results (notably Han's finite γ=4, order≤11 claim); and the n=10,γ=5 corona case. Those results are NOT built into the finite formulas and are not certified by these certificates. The region with both projections full remains untreated here.

**Replay existing proof.** Obtain the checker source from https://github.com/marijnheule/drat-trim , commit 2e3b2dc0ecf938addbd779d42877b6ed69d9a985, then `cc -O2 drat-trim.c -o drat-trim`. Run `python3 verify.py /path/to/drat-trim` from the unpacked package.
**Regenerate.** CaDiCaL upstream https://github.com/arminbiere/cadical , rel-1.9.5 commit 146207318796f094dcded87349a64f0c6927309e. `python3 connected.py /path/to/cadical /path/to/drat-trim` recreates DIMACS files and DRAT logs in the directory containing connected.py. Original hashes are in hashes.json. This folder contains no external solver or checker binaries.

