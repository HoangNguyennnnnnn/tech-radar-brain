---
confidence: low
created: 2026-07-23
published: Wed, 22 Jul 2026 17:30:40 +0000
source: https://chatgpt.com/share/6a5fdc7a-d6f8-83e8-bbea-8deb42cfed56
status: draft
tags:
- type/rss-capture
- radar
type: rss-capture
---

# Terrence Tao's ChatGPT Conversation about the Jacobian Conjecture Counterexample

> Nguồn: https://chatgpt.com/share/6a5fdc7a-d6f8-83e8-bbea-8deb42cfed56 · 📅 Wed, 22 Jul 2026 17:30:40 +0000

The following polynomial from C^3 to C^3 was just announced as a counterexample to the jacobian conjecture! Det[D[{(1+x y)^3 z + y^2 (1 + x y) (4 + 3x y), y + 3x (1 + x y)^2 z + 3x y^2 (4 + 3x y), 2x - 3x^2 y - x^3 z}, {{x,y,z}}]] . It is remarkable that the jacobian is constant, that is an exceptional amount of cancellation. Does this polynomial map have any symmetry or other structure that makes this cancelation less miraculous? 
 
 
 
 
 
 
 
 
 
 
 Worked for 2m 54s 
 
 
 Yes. The cancellation becomes quite transparent after introducing two auxiliary rational coordinates. Moreover, the map seems to possess a three-sheeted/cubic structure , rather than being an arbitrary collection of polynomials. 
 Write 
 where 
 1. A hidden auxiliary polynomial 
 Set 
 Then immediately 
 Thus the first two coordinates are generated from the single polynomial . 
 More revealingly, introduce 
 Then 
 and a small calculation gives 
 Consequently, in the birational coordinates , the map is 
 The apparent denominators cancel when these expressions are pulled back to the original -coordinates. 
 2. The Jacobian cancellation is essentially one line 
 The coordinate change 
 has Jacobian 
 On the other hand, directly from (1), 
 Therefore 
 So the cancellation is not a miraculous term-by-term coincidence. The map is constructed so that the pole in the Jacobian of the rational transformation exactly cancels the in the birational coordinate change. 
 This resembles a cluster-type or birational-conjugation construction: one builds a simple rational étale map in adapted coordinates and arranges a Laurent-phenomenon-style cancellation making all three output coordinates polynomial. 
 3. A hidden cubic equation for the fibers 
 There is an even stronger indication of structure. Suppose . Eliminating from (1) gives an equation for the original coordinate : 
 where 
 Thus the map appears generically to be a degree-three covering: the original -coordinate is recovered as one of the roots of a depressed cubic. 
 There is a striking further identity: 
 Hence the discriminant of the cubic (2) is 
 The square factor is another unmistakable sign that the coefficients were engineered from a cubic-cover construction. 
 For example, 
 For this target point, equation (2) becomes 
 whose three distinct roots are 
 One would still substitute back to recover , but the elimination calculation strongly suggests three distinct preimages and hence generic degree . 
 Interpretation 
 The essential structure is therefore: 
 with Jacobians 
 So: 
 the constant Jacobian is structurally forced; 
 the coefficients encode the identities and (3); 
 
 the map has a hidden cubic, apparently three-sheeted geometry; 
 the right conceptual setting may be a rational self-map of a threefold, regularized by a Laurent cancellation. 
 I could not yet locate a public source for the purported announcement. Public references still describe the complex Jacobian conjecture as open, so the provenance and the argument establishing noninvertibility should be checked very carefully. But the displayed polynomial itself is certainly not random: its constant Jacobian follows from the explicit birational factorization above. 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 Given this structure can you see the non injectivity in a transparent way? 
 
 
 
 
 
 
 
 
 
 
 Worked for 30s 
 
 
 Yes. On the plane where the second and third output coordinates vanish, the noninjectivity is extremely explicit. 
 Recall the adapted coordinates 
 in which 
 Take and impose 
 Since , this gives . Then 
 so 
 Consequently 
 Recovering from , 
 and 
 Thus, for every , 
 Replacing by gives another preimage: 
 But there is also an obvious third preimage, obtained by setting . Since 
 we have 
 Hence every point 
 has at least the three distinct preimages 
 For example, 
 There is also a visible symmetry behind the last two preimages: 
 Therefore the involution 
 preserves every fiber lying over the -axis . The third point with is the remaining sheet of the cubic covering. 
 Indeed, for a target , the cubic equation for the possible -coordinates reduces to 
 When , this is 
 with the three roots 
 So the noninjectivity is not merely detectable by a complicated isolated collision: an entire punctured line in the target has transparently three-point fibers. 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 I can see why the jacobian map from x y z to x u r is so simple, this map is “upper triangular “ in some sense. But why is the jacobian from x u r to P Q R just a monomial? 
 
 
 
 
 
 
 
 
 
 
 In fact there is. The determinant identity is almost embarrassingly simple once one writes the map in the right way. 
 Recall 
 where 
 Notice the homogeneity pattern: 
 , 
 , 
 . 
 The -dependence is completely separated. 
 The Jacobian matrix is therefore 
 Every term in the determinant automatically carries the same factor , so one is reduced to checking a polynomial identity: 
 Now comes the pleasant surprise. Since 
 expanding along the last row gives 
 The key observation is that 
 So the middle term is simply 
 One is left with 
 and a direct expansion collapses to the constant 
 I checked symbolically: 
 So the determinant is exactly 
 Why does this happen conceptually? 
 The identity 
 is not an accident. It says that the two polynomials and are tied together by a first-order differential relation. 
 Indeed, 
 and 
 while 
 So is essentially the logarithmic derivative of the numerator of . The determinant computation is really a disguised Wronskian identity rather than three unrelated cancellations. 
 I suspect there is an even more invariant explanation. The pair 
 looks as though it comes from the cubic polynomial 
 or, equivalently, from a normal form for a cubic cover. The repeated appearance of the numbers , together with the perfect-square discriminant identity we found previously, strongly suggests that the map is descended from a simple cubic transformation on a rational surface, and that the constant Jacobian is a manifestation of that geometry rather than a lucky algebraic coincidence. 
 If this really is the announced counterexample, I would expect the authors to have exactly such a conceptual construction in mind, rather than having discovered these coefficients by brute-force search. 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 Does this suggest an ansatz that one could plausibly use to partly explain this jacobian structure in terms of a few unknown polynomials (like f or g) that obey some relatively few identities relative to their degrees of freedom so that the final cancellation becomes largely non miraculous? 
 
 
 
 
 
 
 
 
 
 
 Yes, I think there is. In fact, I think one can abstract away almost all of the miraculous-looking cancellation. The map you wrote seems to fit into a very small-dimensional ansatz. 
 The first observation is that the -dependence is entirely by weights: 
 where depend only on . 
 Then the Jacobian identity reduces to 
 Equivalently, 
 This is now just a first-order PDE relating and . 
 A better ansatz 
 What struck me in the example is that 
 This immediately kills about half the determinant. 
 So one could start with the ansatz 
 for some constant (equal to here). 
 Since acts diagonally on homogeneous powers of , this equation can always be solved coefficientwise in . Namely, if 
 then 
 except for the resonant term, which has to vanish or be treated separately. 
 Thus is essentially determined by . 
 After substituting this relation, (*) becomes a single nonlinear PDE for . 
 So instead of solving for two unrelated polynomials, one is solving for one polynomial satisfying one equation. 
 An even stronger possibility 
 Your example satisfies something even nicer. 
 Write 
 where 
 Then 
 Thus both and come from the single polynomial . 
 Indeed, 
 and 
 For arbitrary , 
 so if satisfies a simple scaling law 
 or more generally 
 then one gets 
 Your particular 
 does satisfy exactly the right weighted identities. 
 A Hamiltonian interpretation? 
 There is another thing that caught my eye. 
 The reduced determinant can be written as 
 where 
 is the Poisson bracket in the -plane. 
 Constant Jacobians often arise from Hamiltonian constructions. Here the weighted -dependence modifies the Poisson bracket by Euler operators, but the structure is extremely similar. 
 So I would not be surprised if the "correct" ansatz were: 
 choose one polynomial ; 
 define from a first-order linear operator applied to ; 
 the remaining Jacobian condition becomes a single Monge–Ampère/Hamilton–Jacobi type equation for . 
 Why I think this is promising 
 The original map looks as though it has dozens of unrelated coefficients conspiring to cancel. But after these reductions: 
 the -dependence is forced by weights; 
 is almost determined by ; 
 the Jacobian is one scalar PDE. 
 That is a drastic reduction in degrees of freedom. It suggests that the announced example was probably not found by searching over arbitrary triples of cubic polynomials, but rather by searching within a low-dimensional family parameterized by one polynomial (or perhaps even one or two parameters after imposing degree bounds). 
 One further direction that I think is especially worth exploring is to reverse-engineer the construction from the inverse problem . Since the fibers are governed by a depressed cubic whose discriminant factors as a perfect square, it may be that the true fundamental object is not at all, but the cubic covering itself. In that picture, and would emerge as the covariants of a binary cubic, and the constant Jacobian would become an invariant-theoretic identity rather than a fortuitous polynomial cancellation. That would explain both the repeated appearance of the coefficients and the remarkable discriminant factorization. I suspect that viewpoint is closer to whatever conceptual construction led to this example. 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 The homogeneity in x is an intertwining between a dilation (x,r,u) to (lambda x, r,u) and a dilation (P,Q,R) to (lambda^-2 P, lambda^-1 Q, lambda R) which seems to collapse the 3d jacobian to a sort of twisted 2d jacobian. Is there a general theory of such twisted jacobians and do you have any sense why those particular dilation weights were used? 
 
 
 
 
 
 
 
 
 
 
 Yes. I would phrase it as an equivariant Jacobian problem for a one-dimensional torus action , and the “twisted two-dimensional Jacobian” is the Jacobian induced on the quotient transverse to the orbits. 
 Let 
 on the source, and 
 on the target. Then is -equivariant. 
 The source weights are 
 and the target weights are 
 Their sums are both and , respectively, so the ordinary volume forms transform as 
 while 
 Consequently the Jacobian determinant must have weight 
 Since have weight zero and is the only nonzero-weight source coordinate, equivariance alone forces 
 for some function . So the monomial is completely dictated by the weights; only the assertion that is constant requires cancellation. 
 The quotient or “twisted Jacobian” 
 Let 
 be the infinitesimal generator of the source action. Equivariance says 
 Contract the target volume form with the target Euler vector field: 
 Explicitly, 
 This is the natural horizontal two-form for the weighted quotient. 
 On the source, 
 If 
 then equivariance gives 
 Thus 
 Because the target volume form itself has weight , the quotient two-form carries an additional , producing the total . 
 For 
 this becomes 
 where 
 This is the precise twisted two-dimensional Jacobian. It combines: 
 a weighted Euler correction, 
 the ordinary planar Poisson bracket 
 and the character weights . 
 This belongs to the general language of: 
 equivariant maps under algebraic torus actions; 
 weighted-homogeneous or quasi-homogeneous maps; 
 Jacobians on quotients or associated line bundles; 
 logarithmic volume forms and semi-invariant differential forms; 
 Poisson/Jacobi brackets arising after reduction by a scaling action. 
 I do not know a universally standard name specifically for the displayed operator , but it is naturally a Jacobian semi-invariant reduced along a -action . 
 Why the particular weights ? 
 There are several likely reasons. 
 1. They match the polynomialization substitution 
 The birational coordinates were 
 Under the artificial scaling 
 one has 
 Thus the original variables naturally acquire weights 
 The output coordinates have exactly the same sort of grading: 
 So the output weights are essentially the source weights reordered: 
 This is important: the map preserves the total multiset of weights, and hence resembles a nonlinear graded permutation of coordinates. 
 2. They make the Jacobian weight exactly cancel the birational Jacobian 
 The coordinate change 
 has determinant . Therefore the second map must have determinant proportional to to produce a constant composite Jacobian. 
 The weight difference predicts 
 So these target weights force precisely . 
 This is probably not retrospective luck. A constructor seeking a polynomial map with constant Jacobian could deliberately choose weights so that 
 matches the monomial Jacobian of the birational change of variables. 
 3. The weights are minimal enough to support a cubic cover 
 With 
 eliminating and the invariant naturally produces an equation cubic in . Roughly: 
 introduces , 
 introduces , 
 introduces when substituted into , 
 and the resulting balance closes at degree . 
 So the exponent pattern 
 is exactly the compact pattern one would expect for a three-sheeted construction. It is also the arithmetic progression 
 with the zero weight omitted; that gap may be what permits the invariant coordinate to mediate the cubic relation. 
 A general ansatz 
 A broad version would be 
 with a one-dimensional source action of weight on and weight zero on the . Then 
 where is a reduced -dimensional twisted Jacobian obtained by contracting the target volume form with the weighted Euler vector field 
 In dimension three, 
 Your case has 
 The problem of finding constant-Jacobian maps reduces to solving 
 That is a genuine two-dimensional first-order differential equation, and its space of solutions is plausibly large enough to search systematically. In this sense, the original three-dimensional cancellation is not really three-dimensional: equivariance converts it into a reduced weighted area-preservation condition on the -plane. 
 My guess is that the weights were selected in the following order: 
 choose a triangular birational coordinate change with Jacobian ; 
 demand an equivariant second map whose Jacobian has weight ; 
 choose the smallest output weights compatible with polynomialization and a nontrivial finite-degree cover; 
 solve the resulting reduced twisted-Jacobian equation. 
 That would make close to inevitable rather than mysterious. 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 Given this weight structure, why exactly is x given by a cubic equation from P,Q,R? 
 
 
 
 
 
 
 
 
 
 
 I think this is actually a consequence