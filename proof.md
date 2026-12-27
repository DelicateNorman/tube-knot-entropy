# Knot entropy in a lattice tube

**Xinglang Zhang** (Independent Researcher) and **Zhiqing Cui** (HKUST)  
Equal proposers of this submission. Literature question of Beaton and collaborators [1,2]. Partial results submitted for review.

## 1. The cost of fixing the topology of a ring

A ring polymer in a narrow channel can double back many times. Where a transverse plane meets just two strands, the ring splits into two summands. Does each prime knot factor have order $n$ possible positions along an $n$-edge ring? And does fixing the ring to be unknotted leave a purely exponential count, including a limiting prefactor?

We address these questions for self-avoiding lattice polygons. A count of positions alone could give the right power without a limiting prefactor. Our approach is to control the generating series of pieces **between successive two-strand sections**. The pieces may be arbitrarily long. We need their total series to be analytic beyond the critical point of the unknotted rings.

We give a sufficient test involving two finite nonnegative matrices. The smaller counts pairs of disjoint paths in a single transverse grid. The other permits extra loops and forgets how the strands connect. Neither matrix requires recognizing knots.

We verify the test with integer bounds for **every rectangular cross section with both sides at least two sites and at most 18 sites in total**. It gives the conjectured asymptotic there, with a positive amplitude for every fixed embeddable knot, including the unknot. It also works in any fixed rectangle at sufficiently large positive pulling force.

The open question here concerns **zero force and arbitrary fixed rectangles**. No uniformity in the tube dimensions is implicit.

\newpage

## 2. The conjecture and the counting convention

Let $M\ge N\ge1$ be integers. Take the cubic nearest-neighbor graph on
$$
 T=\{(x,y,z)\in\mathbb Z^3:x\ge0,\ 0\le y\le M,\ 0\le z\le N\}.
$$
The transverse grid has $m=N+1$ sites along the shorter side, $r=M+1$ along the longer, $d=mr$ in all. Thus the $2\times1$ tube of [1] has $d=6$.

Count simple cycles of $n$ edges with minimum $x=0$ as edge sets. There is no marked monomer, direction of traversal, or quotient by rotations or reflections. Determine knot type by ordinary ambient isotopy in three-space, with no identification of distinct mirror types. The isotopy need not stay in the tube.

Write $p_{T,n}(K)$ for the count of a fixed **unoriented** knot type $K$ that occurs in $T$. Let $f(K)$ count nontrivial prime summands with multiplicity, with $f(0_1)=0$. The count is independent of the choice of orientation for this purpose.

**Literature question.** Does every such $T$ admit a common $\mu_{T,0}>0$ and, for each such $K$, a constant $A_{T,K}>0$ such that
$$
 \boxed{p_{T,n}(K)\sim A_{T,K}\,n^{f(K)}\,\mu_{T,0}^{\,n}}
 \qquad(n\longrightarrow\infty,\ n\text{ even})?
$$
Both constants are finite. The parity condition is forced by the lattice. This is [2, (8)–(9)] and the one-component case of [1, Conjecture 2, (2.9)], including the specified expectation for the unknot exponent. We make no assertion about multicomponent links.

\newpage

## 3. What needs proving

For the unknot alone, existence of the exponential growth rate [1, (2.7)] permits subexponential corrections. A ratio estimate for other knots in terms of the unknot leaves those corrections intact. In particular, [1, Theorem 1, (1.4)] establishes in the $2\times1$ tube bounds by positive constant multiples of
$$
 n^{f(K)} p_{T,n}(0_1).
$$
See also the qualification on p. 4 of [1]. Neither those two-sided bounds nor the numerical evidence in [2] supplies the full equivalence in §2. For counts summed over all knot types, a finite transfer matrix suffices [1, (2.5)]. At fixed topology one must keep track of long tangled pieces.

**Partial theorem.** For $d\le18$ the answer in §2 is yes. In fact for each fixed type there are a real polynomial $P_{T,K}$ of degree $f(K)$ with positive leading coefficient and some $0<\eta<1$ such that, on even lengths,
$$
 p_{T,n}(K)=\mu_{T,0}^{\,n}
             \left(P_{T,K}(n)+O(\eta^n)\right).
$$
The proof uses the topology results identified in §5 and the finite computations in §§11–13. It does not determine the numerical value of $\mu_{T,0}$.

**General sufficient condition.** Define $L(t)$ and $U(t)$ as in §§6–7, at a positive weight $t$ per occupied vertex. The same conclusion holds in any fixed tube for which, at some $t$,
$$
                  \rho(L(t))>1>\rho(U(t)).
$$
Here $\rho$ is spectral radius. We prove this implication first, without restricting $d$. The inequalities put the singularity for chains of unknotted pieces strictly inside the region of analyticity for individual pieces.

\newpage

## 4. Cutting the ring

Label the transverse sites once and for all. Each plane at half-integer $x$ between the extreme occupied layers meets a positive even number of axial edges: connectedness gives positivity and the cycle crosses each way equally often. Call the set of their transverse sites a mask. Cut at **all** planes with mask size two, following [1, pp. 7–8].

With no cut, count the ring separately. Otherwise there are:

- a left and a right cap, each one arc joining its two cut ends;
- zero or more interior pieces, each two disjoint arcs from the left face to the right face.

There is no closed component inside any piece, since it would exhaust the ring. A pairing within one face of an interior would force the same on the other face and close a separate component with the portion beyond the first face. Thus both arcs go through. Each piece has at least one integer layer. Each of its internal masks has size at least four; call such a piece irreducible with respect to these cuts.

Give the ring a direction. At a cut use the ordered state $(i,j)$, where $i$ crosses towards increasing $x$ and $j$ towards decreasing $x$. An interior connects first to first and second to second in these labels. Matching the ordered states suffices: joining successive half-edges makes exactly one oriented cycle, with the prescribed cut list. Disjointness holds since the pieces occupy disjoint integer layers and the joining edges are distinct.

Count pieces relative to their first layer. Translation on concatenation is forced by the list of thicknesses and the minimum $x=0$. Use a formal weight $z$ per occupied lattice vertex, ignoring the points of cutting. The vertex counts add, and for a cycle their sum is exactly its number of edges.

\newpage

## 5. Which knot factors can occur?

Close the two ends on each cut face by a simple arc in that face, respecting orientation. Such a closure can equivalently be pushed just outside the piece. A cut plane compactified to a sphere meets the ring in two points; the capped portions are connected summands. One may instead complete each plane to a large separating sphere away from the ring. Simple closing arcs on the sphere are equivalent relative to the two points. Applying the splitting successively gives the oriented connected sum of all the closures [1, pp. 7–8].

We use unique prime decomposition for **oriented** knots [3]. Thus the prime multiset of the ring is the multiset union for the pieces. This avoids treating a noninvertible summand as interchangeable with its reverse.

Fix an oriented target $J$ embeddable in the tube. Every prime factor $P$ of $J$ also fits: the tube criterion is $\operatorname{trunk}(J)<d$ [1, Proposition 1; 4], and trunk of a connected sum is the maximum of the trunks [5]. Orient the embedding as required.

In fact some irreducible **interior** closes to $P$. Take a polygon of type $P$. Its extreme layers are distinct since a planar polygon is unknotted. Each extreme has a transverse edge, since a vertex there has at most one axial neighbor towards the inside. Remove one such edge in each extreme layer and attach outward axial half-edges at its endpoints. The remaining arcs go through. Closing at these new faces restores $P$ by a small rectangular detour at each end. This is a relative piece; it can be translated and capped in the tube.

Cut it at all internal masks of size two. The same splitting argument applies to its closure. Since $P$ is prime, exactly one resulting interior closes to $P$ and all others to the unknot. This also explains the refinement of the pattern statement [1, Proposition 2] needed here.

\newpage

## 6. An upper bound that allows extra loops

For input mask $I$ and output mask $J'$ consider one integer layer. For a subset $E$ of transverse grid edges, set
$$
 q_v=\deg_E(v)+{\bf1}_{v\in I}+{\bf1}_{v\in J'}.
$$
Use the entry
$$
 B_{I,J'}(z)=
 \sum_{E:\ q_v\in\{0,2\}\ \forall v} z^{|\{v:q_v=2\}|}.
$$
This is symmetric in the masks. It imposes only vertex degrees. It can count closed loops disjoint from the through paths, or connections inconsistent with a single ring.

Let $U$ be the principal submatrix on even masks of size at least four, called high masks. Suppose $\rho(U(t))<1$. By continuity choose $s>t$ with $\rho(U(s))<1$.

**Analyticity lemma.** The generating series for each cap class, each irreducible interior class and each no-cut ring class has radius at least $s$, even if all closure types are allowed.

Indeed, for a thickness $h\ge2$ the two outside masks are empty or two-site as appropriate. Every internal mask must be high. With outside masks $I,J'$ the unoriented count at weight $s$ is bounded by
$$
 B_{I,\mathrm{high}}(s)\ U(s)^{h-2}\ B_{\mathrm{high},J'}(s).
$$
A sequence of masks and edge subsets determines the unoriented configuration. Orienting contributes at most a constant (at most four choices for two arcs). Sum over $h$ using the convergent matrix geometric series. One-layer objects are covered by a finite polynomial, including planar rings. All coefficients are nonnegative, so the bound also controls every subseries throughout $|z|<s$.

\newpage

## 7. A lower bound made of unknotted pieces

For each pair of two-site masks use only one-layer interiors. Count a pair of vertex-disjoint simple paths in the transverse grid, one from each left site to a distinct right site, covering both right sites. A single vertex qualifies as a path. There are no other occupied sites. Their total weight $z^{\#\text{ vertices}}$, summed over these configurations, defines the unordered matrix $L(z)$.

**Closure.** These interiors close to unknots. Keep the axial half-edges and perturb the two planar paths so each runs strictly forward in $x$ when followed from left to right. For example put their successive vertices at strictly increasing, arbitrarily small axial offsets and interpolate on edges. The projection of each path is simple and the projections are disjoint, so this deformation from zero offsets, including the shortened or lengthened axial stubs, stays embedded. A singleton just runs straight. Close by segments in the two cut planes. At every axial level join the two points by a straight segment. The segments vary continuously with distinct endpoints and lie in different planes for different levels. They sweep out an embedded disk bounded by the closure.

For each ordering at the left, a configuration prescribes exactly one ordering at the right. Hence the ordered lift of $L$ acts on vectors constant over the two orderings exactly as $L$ does.

The ordered lift is irreducible for every positive weight. Move one site at a time to an adjacent unoccupied site. Removing any one vertex leaves the grid connected: each remaining vertex can reach the perimeter along its row in at least one direction, and the surviving perimeter is connected. To place label one at a target currently occupied by label two, first move label two to a spare site, then place label one and finally label two. Two straight paths also give a diagonal $z^2$ at every ordered state.

\newpage

## 8. The unknotted interior matrix

Let $G(z)$ on ordered states sum **all** irreducible interiors with unknotted closure, with row for the input state. It is analytic for $|z|<s$ by §6. It dominates the ordered lift of $L$ at positive arguments by §7. A nonnegative Perron vector of $L(t)$ lifts to a nonzero nonnegative vector with the same eigenvalue for that lift. Multiplying the comparison by the positive left Perron vector of $G(t)$ gives
$$
                 \rho(G(t))\ge \rho(L(t))>1.
$$
For $0<x\le t$, $G(x)$ is irreducible with positive diagonal. Its Perron root increases strictly from zero by positivity and the diagonal terms. There is a unique $R\in(0,t)$ with Perron root one. Write $v,w$ for positive right and left eigenvectors at $R$, with $w^T v=1$. The eigenvalue is simple and its derivative is $w^T G'(R)v>0$.

Thus $Q=(I-G)^{-1}$ is analytic for $|z|<R$ by absolute domination and has expansion
$$
 Q(z)=\frac{D}{1-z/R}+O(1),\qquad
 D=\frac{v w^T}{R\,w^T G'(R)v}
$$
near $R$, by the simple eigenprojection formula. Every entry of $D$ is positive.

If $G(z)u=u$ for $u\ne0$ at $|z|=R$, then $|u|\le G(R)|u|$. Multiplication by $w^T$ forces equality everywhere, so $|u|$ is strictly positive. Each individual nonzero summand in row $i$ must point along $u_i$ for triangle equality. In particular $z^2u_i$ does so. This forces $z=R$ or $-R$. There are no other candidate dominant poles.

\newpage

## 9. Keeping exactly the target knot

For a fixed oriented knot $J$ give its distinct oriented primes separate commuting marks $u_i$. Let the target monomial be $u^\alpha$, with exponents equal to their multiplicities and total degree $f$. Use the quotient by all $u_i^{\alpha_i+1}$. Mark each piece by its closure's prime multiset, dropping any piece containing a prime outside the list. For the unknot the list is empty. By §5 discarded terms can never contribute later.

Write $a^T,b$ for marked left and right cap series, $c$ for the marked no-cut series and $G+H$ for the marked irreducible interior matrix. Here $G$ is as before and $H$ has strictly positive mark degree in every term. These are all analytic coefficientwise in $|z|<s$.

The desired oriented count series is
$$
 F_J(z)=[u^\alpha]\left(c+a^T\sum_{j=0}^f Q(HQ)^j b\right).
$$
This identity first holds formally: between marked interiors any number of unknotted ones is allowed, including zero. Each interior has positive vertex count, and §4 gives unique assembly. Hence the right side gives a meromorphic continuation. The only possible poles on the first circle are at $\pm R$.

At $R$ the highest possible order is $f+1$. Its coefficient in powers of $(1-z/R)^{-1}$ is
$$
 C_J=[u^\alpha]\, a_0(R)^T D
          \left(\sum_i u_i H_i(R) D\right)^f b_0(R),
$$
with subscript $0$ for unmarked caps and $H_i$ the coefficient of $u_i$ alone. Indeed one must use $f$ marked interiors, each contributing exactly one prime. A prime carried by a cap or two primes in one interior would reduce the possible order.

\newpage

## 10. Positivity, parity and amplitudes

Both unmarked cap vectors are positive: join the two sites in a single layer by a simple transverse path. Its closure is unknotted, for one can take a parallel copy of the path in the cut plane and use the strip between them. Each $H_i(R)$ is nonnegative and nonzero by §5. Write $D=v\ell^T$ with $\ell$ strictly positive. The multinomial theorem now gives
$$
 C_J=(a_0(R)^T v)(\ell^T b_0(R))\,
       \frac{f!}{\prod_i\alpha_i!}
       \prod_i (\ell^T H_i(R)v)^{\alpha_i}>0.
$$
This includes $f=0$. There is no need to label repeated identical prime factors.

Every cycle has even length. Therefore $F_J(-z)=F_J(z)$ as series at zero and hence as meromorphic functions. The polar part at $-R$ is the reflection of that at $R$. The two contributions add on even lengths, ruling out a hidden further period by §8.

The determinant of $I-G$ is analytic and nonzero at zero. Its zeros are isolated. Choose $R'>R$ below $s$ so that after removing these two polar parts the remainder is analytic on a neighborhood of the closed disk of radius $R'$. Cauchy's estimate bounds its coefficients by $O((R')^{-n})$. A term $(1-z/R)^{-j}$ contributes $\binom{n+j-1}{j-1}R^{-n}$. Thus the polynomial for the oriented count has degree $f$ and leading coefficient $2C_J/f!$ on even lengths.

Finally sum over the **distinct** oriented types above $K$ (one or two) and divide by two. Each edge set admits exactly two directions, even for an invertible knot. This proves §3 under its spectral condition with $\mu_{T,0}=1/R$.

\newpage

## 11. Finite spectral certificates

For each rectangle in the table use $t=Z/10000$. The quantities certified are
$$
 \rho(L(t))\ \ge\ \frac{l}{10^8}>1,\qquad
 \rho(U(t))^k\ \le\ \frac{h}{10^{10}}<1.
$$
The column $j$ specifies the lower test vector. Dimensions in this table are **numbers of sites**, not tube labels. It is exhaustive since $2\le m\le\lfloor\sqrt{18}\rfloor$ and $m\le r\le\lfloor18/m\rfloor$.

$$
\begin{array}{rr|r|rr|rr}
 m&r&Z&j&l&k&h\\ \hline
 2&2&6000&1&118080000&1&1296000000\\
 2&3&5000&1&110937500&1&3593750000\\
 2&4&4350&2&125214515&1&5521410951\\
 3&3&4200&1&111967752&1&8718246318\\
 2&5&3950&2&100367918&1&6970450739\\
 2&6&3680&4&107757383&1&8419974995\\
 3&4&3580&2&105205509&1&8940199881\\
 2&7&3550&4&101235606&2&8471199825\\
 3&5&3350&3&104085183&2&9659200144\\
 2&8&3450&5&100518288&4&9286944694\\
 4&4&3250&3&103408107&3&7611765425\\
 2&9&3360&8&100719821&12&5809061945\\
 3&6&3200&4&101127105&6&8301554820
\end{array}
$$

The finite part is reproducible with the supplied Python and C++ programs. Run `python3 -B check.py` in the material directory. It enumerates the target rectangles separately, rebuilds the tests and checks the output files. The following two sections give the full algorithms so the numbers can be verified independently.

\newpage

## 12. Reconstructing the lower test

Order sites row by row in rows of $m$ sites. For an unordered input $\{a,b\}$ with $a<b$, mark both sites used. Start the first path at $a$. At every step try each unused transverse neighbor, marking it used on that branch. Also try stopping at the present site $c$, in which case start the second path from the reserved $b$, retaining all used sites. Grow by the same rule. On stopping the second path at $e$, record one count with output $\{c,e\}$ and weight exponent the number $q$ of used sites.

The stopping option is available immediately. Reserving $b$ prevents the first path from occupying the other start. Conversely each allowed configuration has a unique path from each specified start, including when a start is also its own endpoint. Reading those paths in the prescribed order recovers exactly one branch. Thus there is no factor of two. The weight counts exactly the union of the two disjoint paths.

Let $D_0=10000^d$. Add $Z^q 10000^{d-q}$ for each count to the corresponding entry of $C$, giving $C=D_0 L(t)$. Using integer arithmetic, form
$$
 x=C^{j-1}{\bf1},\qquad
 l=\min_i \left\lfloor 10^8\,\frac{(Cx)_i}{D_0 x_i}\right\rfloor.
$$
The diagonal is positive, so every denominator is positive. By iteration of $L(t)x\ge(l/10^8)x$, or the Perron bound, this proves the first inequality in §11. Computing $l$ with downward rounding makes the inequality safe even for a vector far from an eigenvector.

For a small direct check, on the four-site square the two input classes are adjacent and opposite. Their row sums are respectively $t^2+2t^3+3t^4$ and $t^2+4t^3+2t^4$.

\newpage

## 13. Reconstructing the upper test

Start with value $S=10^{10}$ on each high mask and zero elsewhere. Process a layer one site at a time in row order. Besides the $d$ axial bits use one bit for the transverse edge to the next row in each column, and one bit for the next site of the current row. These auxiliary bits start at zero.

At the current site read its axial, column and row bits as incoming edges and overwrite them by the outgoing triple. Other bits are fixed. For each fixed choice of those other bits let $b_j$ be the sum of the old values over incoming triples of Hamming weight $j$. Assign to **each** outgoing triple of weight $a$ the following value:
$$
\begin{array}{c|c}
 a&\text{value}\\ \hline
 0& b_0+\lceil t b_2\rceil\\
 1& \lceil t b_1\rceil\\
 2& \lceil t b_0\rceil\\
 3&0
\end{array}
$$
Forbid outgoing transverse bits beyond a boundary by setting the corresponding values to zero. Without rounding this sums exactly the choices with degree zero or two from §6. Every transverse edge is chosen at its earlier endpoint and read at its later one. At layer end all auxiliary bits vanish; zero out non-high axial masks.

The exact update is multiplication by $U(t)^T=U(t)$. All operations preserve order and ceilings round up. Thus the maximum $h$ after $k$ layers bounds $S\|U(t)^k{\bf1}\|_\infty$ from above, proving §11 by the row-sum norm.

Each stored value is checked against $10^{14}$. Given this bound before a local update, at most three inputs enter a rounded product. The numerator is at most $3\cdot10^{18}+9999$, and adding the unweighted input after division is safe in unsigned 64-bit arithmetic. This closes the induction and completes the finite proof.

\newpage

## 14. A force regime and the missing estimate

Give each polygon $\pi$ the extra weight $\exp(g\,s(\pi))$, where $s(\pi)$ is its largest $x$ coordinate, as in [6, §2]. Here $g$ is a fixed dimensionless pulling force.

**Corollary.** For any fixed rectangle, for every sufficiently large fixed $g>0$, the weighted count at fixed $K$ has the polynomial form in §3, with constants and polynomial now depending on $g$.

Indeed multiply each occupied layer's weight by $e^g$. There are $s(\pi)+1$ layers, so divide the whole series by $e^g$ at the end. Both single-layer test matrices acquire the same factor $e^g$. At
$$
                         t=2e^{-g/2}
$$
the lower matrix has diagonal at least $e^g t^2=4$. Every high input occupies at least four sites, so for $t\le1$ the upper matrix has row sums bounded by
$$
                 C_T e^g t^4=16C_T e^{-g},
$$
where $C_T$ can be taken as the maximum row sum of $U(1)$. This is strictly below one for $g$ large enough. The analytic argument applies unchanged since the weights are positive and multiplicative across layers.

**At zero force.** The high-mask upper bound is deliberately wasteful: it counts paths with impossible connectivity and configurations with detached loops, regardless of topology. The lower test ignores unknotted pieces of thickness greater than one. Either loss can destroy the separation. Failure of the test would not refute the conjecture.

For wider tubes it would suffice to bound the generating series of the actual irreducible pieces for the relevant prime submultisets beyond the unknotted Perron crossing. A radius bound valid only up to that crossing, with no gap, would not justify the pole analysis.

\newpage

## 15. Sources and scope

[1] N. R. Beaton, K. Ishihara, M. Atapour, J. W. Eng, M. Vazquez, K. Shimokawa and C. E. Soteros, [Entanglement statistics of polymers in a lattice tube and unknotting of 4-plats](https://arxiv.org/abs/2204.06186v3). See Theorem 1 and pp. 3–4, §2.1 (especially Conjecture 2, (2.9), and Propositions 1–2), §4 and §7. Numbering here refers to the preprint; [journal record](https://doi.org/10.1016/j.dam.2025.08.042).

[2] N. R. Beaton, J. W. Eng and C. E. Soteros, [Knotting statistics for polygons in lattice tubes](https://arxiv.org/abs/1811.12581v1), §1, (8)–(9), for the knot prediction and numerical context. Counts at fixed span and counts at fixed length need not have the same constants.

[3] M. Mastin, [An enhanced prime decomposition theorem for knots with symmetry information](https://arxiv.org/abs/1411.2527v2), Definition 2, Proposition 3 and Theorem 4, for oriented factors and uniqueness.

[4] K. Ishihara et al., [Bounds for minimum step number of knots confined to tubes in the simple cubic lattice](https://doi.org/10.1088/1751-8121/aa6a4f). The tube criterion is used as stated in [1, Proposition 1]; see also R. Blair and M. Ozawa, [§1.2](https://arxiv.org/abs/1709.07123v1).

[5] D. Davies and A. Zupan, [Natural properties of the trunk of a knot](https://arxiv.org/abs/1608.00019v1), Theorem 1.

[6] N. R. Beaton, J. W. Eng and C. E. Soteros, [Polygons in restricted geometries subjected to infinite forces](https://arxiv.org/abs/1604.07465v1), §2, for the force convention.

The criterion, certificates and deductions here are offered for review. The source conjecture is credited to the cited works. We do not claim priority for the individual techniques or a solution at arbitrary zero-force width.
