# Twelve Ways to See a Perfect Number: blog series outline (revision 3)

For yetanothermathblog.com. Based on "Graph-theoretical equivalences to the odd perfect number conjecture", **Draft 4** (December 28, 2026), `notes/graph-equivalences-draft4.tex` in this repository (github.com/wdjoyner/opn-sigma-graphs, commit `cbcce0f`).

First outline by Neon (Gemini). Revised by Claude. Refereed by ChatGPT. Edited by David Joyner. Revision 2 (December 29, 2026) responds to ChatGPT's report and adds the historical background. Revision 3 (December 30, 2026) sets a new reader level and the example–abstraction–example pattern, following the referee reports by Neon and ChatGPT on Post 1, and adds Post 0.

**Theme.** Mathematicians often attack a hard problem by restating it. Each post restates the same problem, then asks what the new version gains, what it loses and what stays open.

**Reader.** Has studied high-school algebra, including prime factorization, exponents and elementary algebraic notation. Has not necessarily studied graph theory or university-level number theory.

Each post has two tiers:

1. **Opening.** Concrete: one or two numbers worked out in full, with the picture and the everyday comparison. New ideas are named as they appear.
2. **The precise version.** The same ideas in general notation, with the theorem and its proof, then back to examples. It ends with *What have we gained?* and *Try it yourself*.

The tiers differ in abstraction and depth, not in the arithmetic they expect of the reader. The transition should invite the reader on.

## Series map

| Post | Title | Results in Draft 4 |
| --- | --- | --- |
| 0 | Twelve Ways to See a Perfect Number: An Introduction | History, road map (no results) |
| | **Part I. Drawing a number** | |
| 1 | Balancing the Books: Perfect Numbers as Supply and Demand | Defect form, Thm 3.1 |
| 2 | A Number Drawn as a Grid | Product of paths, Thm 3.2 |
| 3 | One Infinite Catalog | Supply graph and 𝒰, Thm 3.5; Euler's theorem (classical) |
| | **Part II. Discovering hidden structures** | |
| 4 | Perfect Numbers as Arrows That Add Up | Circuit form, Thm 4.1; projections, Prop 7.1 |
| 5 | Who Supplied You? A Random Walk on Primes | Stochastic form, Thm 4.3; strong connectivity |
| 6 | Counting the Ways News Can Spread | Arborescences, Thms 4.4 and 4.18 |
| | **Part III. Changing the language** | |
| 7 | The Shape of a Perfect Number | Threshold form, Thm 4.6 |
| 8 | A Road Map with Every Odd Number on It | Gain form, Thm 4.9; Remark 4.11 |
| 9 | Keeping Two Ledgers at Once | Enlarged circuit, Thm 4.12; matroid 𝒵, Thm 4.14; rank, Prop 4.16 |
| | **Part IV. Testing the limits** | |
| 10 | A Chip Game That Is Almost Right | Orientation form, Thm 5.1; Props 5.2, 5.4 |
| 11 | No Group Can Stand Alone | Cut form, Thm 5.6; class order, Prop 5.10; orientations, Thm 5.12 |
| 12 | Descartes's Impostor | Spoof filter, Prop 6.1 |

---

## Preamble (paste above any single post outline)

```text
Write a blog post for yetanothermathblog.com from the outline below and the
attached LaTeX paper (Draft 4, December 28, 2026). American English spelling.

READER
- Has studied high-school algebra: prime factorization, exponents, and
  elementary algebraic notation such as n = 2m or a formula with subscripts.
- Has not necessarily studied graph theory or university-level number theory.
- Do not explain elementary mathematics (what a prime is, what 2^3 means).
  Do define every specialized concept at the point where it is first needed.

TWO TIERS
- The Opening, then "The precise version". They differ in mathematical
  abstraction and depth, NOT in arithmetic literacy.
- Start from the drafted Opening. Keep its worked example and its comparison,
  but adapt it to this reader. The drafts of Posts 2-12 were written for an
  earlier, more elementary level.
- Make the transition inviting: say what the general version will let us do
  that the examples could not. Never tell readers that they can stop.

PATTERN: EXAMPLE - ABSTRACTION - EXAMPLE
- Introduce every abstract notion through a number already worked out, state
  it in general, then apply it to an example again.
- Unpack a nested formula from the inside out on a specific number before
  stating it, as Post 1 does for w(3,2) with n = 135.
- After a theorem, say what it means for an example that satisfies it and
  one that does not.

RULES FOR THE OPENING
- First two sentences: what the series is, and what this post is about.
- Use exponent notation from the beginning: 28 = 2^2 * 7. Write repeated
  factors (2 * 2 * 2) only when counting copies helps the comparison.
- Introduce terms such as proper divisor, directed graph, vertex, arrow and
  weight naturally, in the sentence where they are first used.
- One principal everyday comparison. Say where it breaks down.
- One picture early on. Say in the text what its circles, arrows, weights
  and any special styles stand for.
- Say plainly why anyone would care, and what is NOT being claimed.
- Keep general formulas, and sigma(n), v_r(m) and the like, for the precise
  version.
- Paragraphs of one to four sentences. Link names and standard terms.

RULES FOR THE MATHEMATICS
- Define every symbol before using it. Restate the notation this post needs,
  each item with a one-line example; do not assume the reader has seen it.
- Explain notation that high school may not cover: the product sign, "q | n"
  for "q divides n", and the convention that v_r(m) = 0 when r does not
  divide m.
- Say each theorem in words immediately before or after stating it.
- When a condition is both necessary and sufficient, say so and say what each
  half means.
- Prove short results completely, including edge cases. For long ones, give
  the idea and point to the paper.
- Cite results by NAME, with the Draft 4 number in parentheses.
- "OPN conjecture" = the claim that no odd perfect number exists. Never use
  "OPN" alone as a statement; it could mean the conjecture or its opposite.
- When an example lies outside a theorem's domain (usually an even number in
  a theorem about odd ones), say so and say what changes.
- Make clear which kind of claim each statement is: (1) established in the
  literature, with a citation; (2) proved in the project paper, whose novelty
  has not been established; (3) observed by computation; (4) open question.

CLOSING SECTIONS
- "What have we gained?": what this version makes possible, what it loses,
  and what stays open. Include one concrete payoff if there is one. An
  equivalent statement is not progress toward a proof by itself. Do not just
  name a field of mathematics.
- "Try it yourself": the exercises given in the outline, two or three.

FORMAT
- WordPress math: $latex ...$ only. No $...$ and no $$...$$.
- Subscripts: \sb{...} instead of _ (underscores turn into italics).
- Diagrams: high-resolution PNG files with alt text, exported from TikZ. Do
  not paste TikZ, SVG or ASCII art into the post. Use the same colors and
  styles in every post: a filled circle for a prime that divides n, a dashed
  open circle for one that only receives, red for the prime 2, blue for odd
  primes. The first image is the thumbnail, so make it the picture described
  in the outline.
- Also produce a proofreading copy in LaTeX (12pt Times, letter paper,
  pdflatex) with the TikZ code inline and exactly the same wording.
- Length: about 1,500-2,200 words. Do not cut examples or proofs to save
  space; cut side remarks first.
- Code: show complete output for at least one example that satisfies the
  condition and one that does not. Where the paper's computations are quoted,
  link examples/graph_equivalences.py in github.com/wdjoyner/opn-sigma-graphs
  and name the commit used.

TOP OF POST (one line, italic)
"The paper behind this series was written by the AI models Claude (credited
as Fable) and ChatGPT, reviewed by Gemini, and edited by David Joyner. It has
not been independently certified by a human referee."
Then links to the previous post, next post and series index.
```

### Shared notation (paste only the lines a post needs, each with an example)

- `n` is a positive integer; for each prime `q` dividing it, `a_q` is the exponent of `q`. *(Posts 2–12)*
- `σ(n)` is the sum of all divisors of `n`, including `n`. Perfect means `σ(n) = 2n`. *(2–12)*
- The *local sum* of `q` is `σ(q^{a_q}) = 1 + q + … + q^{a_q}`. *(3–6, 10–12)*
- `v_r(m)` is the exponent of the prime `r` in `m`, and is 0 when `r` does not divide `m`. Example: `v_2(40) = 3`, `v_7(40) = 0`. *(3–6, 9–12)*
- `w(s,r) = v_r(σ(s^{a_s}))` is the number of copies of `r` that `s` supplies. Example for `n = 135`: `w(3,2) = v_2(σ(3³)) = v_2(40) = 3`. *(5, 6, 10, 11)*
- `I(n) = σ(n)/n` is the abundancy index. Perfect means `I(n) = 2`. *(4, 8, 9, 12)*
- *Closed odd support* means that every odd prime factor of `σ(n)` divides `n`. *(5, 6, 11)*

---

## Post 0. Twelve Ways to See a Perfect Number: An Introduction

**Written:** `blog-posts/opn-blog-post-00.md`. Perfect numbers, the origins of the word, the unsolved problem, a road map of the twelve posts, and what the reader needs to know. It can serve as the series index once links are added.

- Historical sources: Euclid, *Elements* VII (definition) and IX.36; Genesis 1; Exodus 26:2; Quran 7:54 (six days) and 36:39 (stages of the moon, which commentators count as 28); Philo, *On the Creation*; Augustine, *City of God* XI.30.
- Keep the scriptural material descriptive and respectful. David's own remark, "I have always suspected a connection", stays in his voice. Say plainly that there is no known evidence that scripture suggested the Greek name.

---

## Post 1. Balancing the Books: Perfect Numbers as Supply and Demand

**Written.** The current text is `blog-posts/opn-blog-post-01.md` (December 30, 2026), and it is the model for the level and pattern of the later posts. It replaces the opening that was drafted here. The history of the word "perfect" is now in Post 0.

**Lead picture:** the σ-graph of 28, with its weights.

### The mathematics

- State that `σ` is multiplicative on coprime factors, `σ(28) = (1+2+4)(1+7)`, and that the whole series rests on this.
- Define `v_r`, local sums, `w(s,r)` and the extended σ-graph `G(n)`. No loops, because `q` never divides `σ(q^a)`.
- **Defect form (Thm 3.1).** For `n > 1`, `n` is perfect iff every vertex `r` of `G(n)` has weighted in-degree `v_r(2n)`. Prove it, including the case where 2 is not a vertex.
- Odd case as a corollary: `n` is perfect iff each prime of `n` receives exactly its exponent, 2 receives exactly one unit, and nothing else is supplied. The three conditions are necessary, and together sufficient.
- Vertices that only receive: primes dividing `σ(n)` but not `n`, such as 2 for `n = 135`.
- Examples: 28 (balanced), 135 (not), and 9, where 2 is not a vertex.
- Mention Euler's theorem in one sentence, to be proved in Post 3: in an odd perfect number exactly one prime occurs an odd number of times.

**What have we gained?** The books turn one equation about a huge number into many small local accounts, one for each prime, and that is how computer searches rule out candidates. Nothing has been lost, since the accounts are equivalent to the equation, but nothing has been proved either.

**Try it yourself**

1. Draw the supply graph of 496 = 16 × 31 and check that it balances.
2. Do the same for 30 = 2 × 3 × 5. Which primes get too many deliveries, and which gets too few?
3. For 45 = 3² × 5, find the nonzero weights, the vertices that only receive, and which of the three conditions hold.

**Next:** a different picture, using all the divisors at once.

---

## Post 2. A Number Drawn as a Grid

### Opening (draft)

> Last time we met perfect numbers, such as 28, and treated their prime pieces as suppliers. This time we will draw a number as a picture and ask whether the picture alone can tell us that it is perfect.
>
> Here are the divisors of 28, arranged in a grid. Each step to the right multiplies by 2, and the step up multiplies by 7:
>
> 7 – 14 – 28
> 1 – 2 – 4
>
> Add all six numbers and you get 56, which is exactly twice the number in the top corner. That is what makes 28 perfect.
>
> Now take 45 = 3 × 3 × 5. Its divisors make a grid of *exactly the same shape*. Each step to the right multiplies by 3, and the step up multiplies by 5:
>
> 5 – 15 – 45
> 1 – 3 – 9
>
> This time the total is 78, well short of twice 45. The shape is the same but the verdict is different.
>
> That is the lesson of this post. Every whole number has a grid, sometimes in three, four or more dimensions. The shape does tell us something: how many divisors there are, for instance. But it can't tell us whether a number is perfect, because two numbers with the same shape can have different verdicts. For that we need the labels.

**Signpost:** "Now let's say this for every number, in any number of dimensions."

**Lead picture:** the two grids side by side, with totals 56 = 2 × 28 and 78 ≠ 2 × 45.

### The mathematics

- The Hasse graph of the divisor lattice of `n = ∏ q_i^{a_i}` is the Cartesian product of paths `P_{a_1+1} □ … □ P_{a_k+1}`. Call it a *grid*. It is a hypercube only when `n` is squarefree.
- **Product of paths (Thm 3.2).** With weight `∏ q_i^{j_i}` at `(j_1,…,j_k)`, `n` is perfect iff the total weight is twice the weight of the top corner. Short proof.
- What the unlabeled graph knows: the multiset of exponents, hence `τ(n)` and `ω(n)`. What it cannot decide: perfection, since replacing the primes by large ones gives a deficient number with the same grid. (Draft 4 says that it "carries no information"; that is too strong and should not be copied.)
- The shape is still constrained. By Euler's theorem (Post 3), the grid of an odd perfect number has exactly one side with an odd exponent.
- Preview of Post 12: Descartes's impostor also passes this test, if 22021 is treated as a prime and formal divisors are used.

**What have we gained?** The grid separates what depends only on the exponents from what depends on the primes. It loses the primes, so it cannot decide perfection alone. Which grids could belong to an odd perfect number is partly answered by Euler's theorem and otherwise open.

**Try it yourself**

1. Find three numbers with the same grid as 45. Is any of them perfect?

**Next:** one graph that holds every number at once.

---

## Post 3. One Infinite Catalog

### Opening (draft)

> In this series we are looking for an odd perfect number, or for a reason that there isn't one. In Post 1 we saw that each prime-power piece of a number supplies certain primes, and that a number is perfect when supply matches demand.
>
> So far we have drawn a new picture for each number. Let's instead imagine one enormous catalog, listing every possible supplier and what it ships. A few entries:
>
> - 9 ships one 13 (because 1 + 3 + 9 = 13)
> - 169, which is 13 squared, ships one 3 and one 61 (because 1 + 13 + 169 = 183 = 3 × 61)
> - 61 ships one 2 and one 31 (because 1 + 61 = 62 = 2 × 31)
>
> Finding an odd perfect number means choosing a finite list of odd suppliers from this catalog. There are three rules. Use each prime at most once, so 3 × 3 and 3 × 3 × 3 × 3 can't both be on the list. Supply must match demand exactly, with nothing missing and nothing left over. And the number 2 must be supplied exactly once, because we are aiming for *twice* an odd number.
>
> Watch what happens if you try. Pick 9. It ships a 13, so 13 has to be part of your number. Suppose you put in 13 squared. That ships a 61, so 61 must be in too. That ships a 31, and so on. Each purchase creates new obligations.
>
> The rule about 2 is stronger than it looks. Some suppliers, like 9 and 169, ship no 2s at all. Others, like 61, ship at least one. Since only one 2 is allowed, a list can contain exactly one supplier of the second kind. Leonhard Euler worked this out in the eighteenth century, and it is still the first thing anyone learns about odd perfect numbers.
>
> For one to exist, the chase must stop, with every account settled at the same moment. Nobody has seen that happen, and nobody has proved that it can't.

**Signpost:** "The catalog is really a graph with infinitely many vertices. Here is the exact statement."

**Lead picture:** suppliers on the left (9, 169, 61), primes on the right (2, 3, 13, 31, 61), arrows as above.

### The mathematics

- Define `𝒰`: prime powers `q^a` on the left, primes `r` on the right, edge weight `v_r(σ(q^a))`. Define *distinct bases* and `deg_T(r)`.
- **One fixed graph (Thm 3.5).** An odd perfect number exists iff `𝒰` has a finite nonempty left set `T` with odd distinct bases such that `deg_T(r) = a` if `r^a ∈ T`, `1` if `r = 2`, and `0` otherwise. For fixed `n` this is the bipartite supply graph of `n`.
- Even analog: `T = {4, 7}`, with the condition at 2 changed to `a + 1`.
- `T = {3², 7², 11², 13²}` has right-degrees 2 at 3, 1 at 7, 0 at 11, 1 at 13, 2 at 19, 1 at 61. It fails in two ways: 19 and 61 are supplied but not wanted, while 7, 11, 13 and 2 are undersupplied.
- **Euler's theorem (classical), with proof.** For odd `n`, the condition `v_2(σ(n)) = 1` holds iff `n = p^e m^2` with `p` prime, `p ∤ m` and `p ≡ e ≡ 1 (mod 4)`. So every odd perfect number has this form.
  - `σ(q^a)` is a sum of `a + 1` odd numbers, so it is even iff `a` is odd. Exactly one exponent `e` is therefore odd.
  - For that prime, `σ(p^e) = (1+p)(1+p²+…+p^{e−1})` must be 2 mod 4. The first factor gives `p ≡ 1 (mod 4)`. The second must be odd, and it has `(e+1)/2` odd terms, so `e ≡ 1 (mod 4)`.
  - Two kinds of supplier: ordinary ones (even exponent, no 2s) and one exceptional *Euler* supplier. This is the meaning of the hypothesis `v_2(σ(n)) = 1` in Posts 5, 6 and 11.
- Searches: the role-assignment trees in the companion paper "Odd perfect numbers with two large even exponents" are searches in `𝒰` for a balanced set containing a prescribed power of 3.

**What have we gained?** The whole conjecture now concerns one fixed object, so it can be searched like a puzzle, and a failed branch rules out infinitely many numbers at once. The price is that the object is infinite and the search has no known end.

**Try it yourself**

1. Start with 3 × 3 × 3 × 3 = 81. What does it ship? Choose a power of that prime and follow the chain for three more steps.

**Next:** turning multiplication into addition.

---

## Post 4. Perfect Numbers as Arrows That Add Up

### Opening (draft)

> We are looking at different ways to picture perfect numbers, such as 28, whose smaller divisors add up to the number itself. Today's idea is to turn each piece of a number into an arrow.
>
> The two pieces of 28 are 4 and 7. Compare each piece with the sum of its divisors:
>
> - 4 becomes 7. We *lose* two 2s and *gain* one 7.
> - 7 becomes 8. We *gain* three 2s and *lose* one 7.
>
> Think of these as two walks on graph paper, where east-west counts 2s and north-south counts 7s. The first walk goes two steps west and one step north. The second goes three steps east and one step south.
>
> Do one after the other and you end up exactly one step east of where you began. One extra 2, nothing else changed. In other words, the total has doubled, and that is what it means to be perfect.
>
> For a bigger number there are more arrows and more directions, one direction for each prime. The rule stays the same: a number is perfect when its arrows, laid end to end, finish one step in the "2" direction.
>
> The advantage is that adding arrows is something mathematicians understand very well. The disadvantage, as we'll see, is that you can be badly fooled if you look in only some of the directions.

**Signpost:** "Arrows of this kind are vectors, and the tools come from linear algebra."

**Lead picture:** arrows (−2, 1) and (3, −1) on graph paper, tip to tail, ending at (1, 0).

### The mathematics

- `x(q,a) = val(I(q^a))`, the vector of prime valuations of `I(q^a)`.
- **Circuit form (Thm 4.1).** The equivalence is `Σ x(q,a_q) = e_2`. *In that case* the vectors `x(q,a_q)` with `e_2` form a circuit, with dependencies the multiples of `(1,…,1,−1)`. The circuit is a consequence, not the test: a matroid does not remember coefficients. (Post 9 repairs this.)
- Warm-up before circuits: `2(1,0) + 3(0,1) − (2,3) = 0` is a dependence with unequal coefficients. A matroid records only that these three vectors are dependent, not the numbers 2, 3 and −1.
- Key lemma (Lemma 2.2): a proper unitary divisor `m > 1` of a perfect number has `I(m) < 2`, so `m` does not divide `σ(m)`. Prove it here; Posts 5 and 11 use it.
- Example: `x(2,2) = (−2,1)`, `x(7,1) = (3,−1)`.
- Multiperfect analogs, with `e_2` replaced by `val(k)`: `k = 3` for 120, 672, 523776 and `k = 4` for 30240, 32760, 2178540.
- **Limits of projection (Prop 7.1).** The matroid has infinite rank. For any finite set `P` of primes containing 2, some single `x(q,1)` looks exactly like `e_2` on `P`. Example: `P = {2,3,5,7}`, `q = 421`, since `I(421) = 2·211/421`. So looking at finitely many prime coordinates cannot settle the conjecture *without further arithmetic restrictions*, for example on which primes may divide `nσ(n)`. This rules out one kind of argument, not every argument that uses finitely many primes.

**What have we gained?** We can now use linear algebra, and Prop 7.1 tells us in advance about one approach that cannot work. The circuit alone forgets the coefficients, which Post 9 will recover.

**Try it yourself**

1. Draw the two arrows for 6 = 2 × 3 and check that they end one step east.

**Next:** a walk among the primes.

---

## Post 5. Who Supplied You? A Random Walk on Primes

### Opening (draft)

> In this series each prime piece of a number is a supplier, and a perfect number is one where supply meets demand. Today we follow the deliveries backward.
>
> Our example is 120 = 8 × 3 × 5. It isn't perfect, but it is a close cousin: its divisors add up to exactly *three* times 120. Its suppliers are:
>
> - 8 ships a 3 and a 5 (1 + 2 + 4 + 8 = 15)
> - 3 ships two 2s (1 + 3 = 4)
> - 5 ships a 2 and a 3 (1 + 5 = 6)
>
> Stand on the prime 2. Three 2s were delivered here, two of them from 3 and one from 5. Pick one of the three at random and walk to whoever sent it. Then ask the same question there, and keep going.
>
> Where do you spend your time? In the long run, out of every seven steps you are at 2 about three times, at 3 about twice, and at 5 about twice.
>
> Notice that you never get stuck in a corner. From any prime you can eventually reach any other. For an odd perfect number, if there is one, this would always be true of the primes that divide it: no smaller group of them could supply all its own needs. (The prime 2 gets one delivery, but it doesn't divide an odd number, so it isn't one of the stops.) That simple fact turns out to be one of the most useful things we know about these pictures.

**Signpost:** "To see why no group can be self-sufficient, we need to set up the walk carefully."

**Lead picture:** primes 2, 3, 5 with the supply arrows, and the long-run shares 3/7, 2/7, 2/7.

### The mathematics

- `P_{r,s} = w(s,r)/a_r`, rows indexed by receivers.
- **Stochastic form (Thm 4.3).** An odd `n > 1` is perfect iff it has closed odd support, every row of `P` sums to 1, and `v_2(σ(n)) = 1`.
- Transition matrix for 120, primes in the order 2, 3, 5: rows `(0, 2/3, 1/3)`, `(1/2, 0, 1/2)`, `(1, 0, 0)`. Stationary distribution `(3/7, 2/7, 2/7)`.
- For 120 the row is normalized by the weighted in-degree instead of `a_r`. Say so.
- **Strong connectivity, proved here,** for the σ-graph restricted to the primes dividing `n`. It fails on the extended graph, where 2 has no outgoing edge. The paper proves it inside the cut theorem (Thm 5.6), so this post must supply the argument. If a proper set `U` of primes received nothing from outside, then `m = ∏_{q∈U} q^{a_q}` would divide `σ(m)`, against Lemma 2.2. Restate that lemma.

**What have we gained?** We gain a structural fact, strong connectivity, that every odd perfect number must satisfy. Connectivity alone is far from enough: many numbers that are not perfect have it.

**Try it yourself**

1. Simulate the walk for 120 for 1,000 steps and compare with 3/7, 2/7, 2/7.
2. Find those shares exactly by solving three equations.

**Next:** the long-run shares can be found by counting trees.

---

## Post 6. Counting the Ways News Can Spread

### Opening (draft)

> Last time we took a random walk among the primes 2, 3 and 5, following the supply arrows of the number 120 backward. In the long run the walk visited them in the proportions 3 to 2 to 2. Today we will get those numbers in a completely different way, with no randomness at all.
>
> Imagine that one prime hears some news and passes it on along the supply arrows, so that every other prime hears it from exactly one neighbor. In how many ways can that happen?
>
> The arrows are: one from 2 to 3, one from 2 to 5, two from 3 to 2, one from 5 to 2 and one from 5 to 3. Counting carefully:
>
> - news starting at 2 can spread in 2 ways
> - news starting at 3 can spread in 2 ways
> - news starting at 5 can spread in 4 ways
>
> Now multiply each count by the number of deliveries that prime received, which is 3, 2 and 1. You get 6, 4 and 4, and these are in the proportions 3 to 2 to 2. Exactly the long-run shares of the random walk!
>
> This is not a coincidence. It is a beautiful general fact about random walks, and it gives every odd perfect number, if there are any, its own list of whole numbers. Whether those whole numbers must obey some hidden rule is a question we can't answer.

**Signpost:** "The general fact is the Markov chain tree theorem. Here is what it says about perfect numbers."

**Lead picture:** all eight rooted trees for 120, in rows of 2, 2 and 4. Draw the double delivery from 3 to 2 as two separate arrows; without that there are only six different pictures and the counts will look wrong.

### The mathematics

- Weighted spanning out-arborescences; `κ_s` is their weighted count from root `s`. `M = diag(a) − W`, with `W_{s,r} = w(s,r)`.
- **Arborescence form of the kernel (Thm 4.4).** For an odd perfect number, `κ` is positive and spans `ker M`. Quote the Markov chain tree theorem; do not prove it. Strong connectivity comes from Post 5. Equivalently, `κ_s` is a diagonal cofactor of `M`. Long-run shares: `π_s = a_s κ_s / Σ_r a_r κ_r`. For 120 replace `a_r` by the in-degrees 3, 2, 1, because 120 is not perfect and the two differ.
- **Arborescence form (Thm 4.18).** For odd `n` with closed odd support and `v_2(σ(n)) = 1`: `n` is perfect iff every `κ_s > 0` and `Mκ = 0`. Sketch: compare with the same identity for the in-degrees `b_s` and get `(a_s − b_s)κ_s = 0`. Treat a single prime separately, as the paper does: there `b_s = 0` and the walk is undefined.
- Examples: 28 has `κ = (1,3)`; 120 has `κ = (2,2,4)`, using in-degrees in place of `a`.
- Census below 300,000: 1465 even `n` satisfy the even analog of the hypotheses, and only 6, 28, 496, 8128 pass. **No odd `n` in that range satisfies the hypotheses, so the census tests only the even analog.**
- Open question: must the entries of `κ` satisfy congruences, as the exponents do by Euler's theorem? A concrete, exploratory version: is there a restriction on the parity of the entries?

**What have we gained?** Each odd perfect number would come with a list of positive integers, computable as determinants, and integers can be tested by congruences. No such congruence is known.

**Try it yourself**

1. Count the rooted trees for 6 and for 28. (Answers: 1 and 2; 1 and 3.)

**Next:** forget the suppliers and look at shapes.

---

## Post 7. The Shape of a Perfect Number

### Opening (draft)

> What shape is the number 6? That sounds like nonsense, but there is a sensible answer, and perfect numbers turn out to have a very special shape.
>
> Take the divisors of 6 that are smaller than 6: they are 1, 2 and 3. Think of them as weights, and suppose you have a shelf that holds anything *lighter than* 6.
>
> Any one weight is fine. Any two are fine: 1 + 2, 1 + 3 and 2 + 3 are all less than 6. But all three together weigh exactly 6, and the shelf gives way.
>
> Now draw this. Make a dot for each weight, and join two dots if the shelf holds both. You get a triangle. If the shelf held all three, we would color in the middle. It doesn't, so the triangle stays *hollow*.
>
> Compare 10. Its smaller divisors are 1, 2 and 5, which add up to only 8, so a shelf for things lighter than 10 holds them all. This triangle is *filled in*.
>
> For 12 the smaller divisors are 1, 2, 3, 4 and 6, and they add up to 16. Even if you leave off the 1, the rest weigh 15 and are still too heavy. This shape has pieces missing.
>
> Perfect numbers sit exactly at the edge: everything together is too much, but leave out anything at all and it fits. The result is always a hollow shell with nothing missing except the inside.

**Signpost:** "In more dimensions, a hollow shell like this is a sphere. That can be made precise."

**Lead picture:** hollow triangle for 6, filled triangle for 10.

### The mathematics

- `E` is the set of proper divisors; `Δ(n)` is the family of subsets of `E` with sum less than `n`.
- **Threshold form (Thm 4.6).** `n > 1` is perfect iff `Δ(n)` is the family of all proper subsets of `E`, that is, the independent sets of the uniform matroid `U_{m−1,m}` with `m = |E|`. Short proof. Stress the role of the divisor 1: since `E` is too heavy but `E` without 1 is not, the sum of `E` is at least `n` and less than `n + 1`, so it is exactly `n`.
- This is a combinatorial restatement of a theorem of Pakianathan and Winfree: `n` is perfect iff `Δ(n)` is homotopy equivalent to a sphere of dimension `τ(n) − 3`. Credit them prominently. The boundary of a simplex is such a sphere, and for deficient `n` the complex is the full simplex, which is contractible.
- Odd example: 945 is abundant. Its proper divisors sum to 975, and removing 1 leaves 974 ≥ 945, so a proper subset is missing.

**What have we gained?** Perfection becomes a statement about shape, so topology applies. This version uses all the divisors and hides the prime factorization, which makes it hard to combine with what is known about the primes.

**Try it yourself**

1. Decide whether the shapes of 8 and 28 are filled in, hollow, or missing pieces.

**Next:** a map with every odd number on it.

---

## Post 8. A Road Map with Every Odd Number on It

### Opening (draft)

> Suppose you change dollars into euros, euros into yen, and yen back into dollars. Usually you end up with a little more or a little less than you started with. A round trip that brings you back with *exactly* the same amount is special.
>
> In this post we will draw a map on which every odd number larger than 1 is a round trip, and an odd perfect number would be a trip that returns exactly what you started with.
>
> The stops on the map are the odd primes, plus a start and a finish. Each road has an exchange rate. For example, 135 = 27 × 5 is the trip that goes from the start to 3, then to 5, then to the finish, and back to the start:
>
> - leaving 3 with the piece 27, multiply by 40/27 (40 is the sum of the divisors of 27)
> - leaving 5 with the piece 5, multiply by 6/5 (6 is the sum of the divisors of 5)
> - on the road home, always multiply by 1/2 (because perfect means the divisors add up to *twice* the number)
>
> Unlike real exchange rates, these never change, and they are exact fractions. Multiply them together and you get 8/9. Start with 9 dollars and you come home with 8. The number 135 falls short.
>
> The number 945 = 27 × 5 × 7 makes a longer trip, and it comes home with 64/63 of what it started with: a tiny profit. So odd numbers can fall short, and they can overshoot. Can one land exactly on 1? That is the odd perfect number problem again, as a question about a single map.

**Signpost:** "A map with exchange rates on its roads is called a gain graph."

**Lead picture:** the round trip for 135 with its rates, result 8/9.

### The mathematics

- Define `𝒢`: vertices `s`, `t` and the odd primes; edges `s→p` with gain 1; `p→q` for `p < q` with gain `I(p^a)`, one for each `a ≥ 1`; `p→t` with gain `I(p^a)`; `t→s` with gain 1/2.
- **Gain form (Thm 4.9).** Simple directed cycles correspond one-to-one with odd `n > 1`, and the gain is `I(n)/2`. Hence **the OPN conjecture holds iff `𝒢` has no simple directed cycle of gain 1**. Equivalently, an odd perfect number exists iff there is one. State both directions, because this is easy to reverse.
- Two separate cautions (Remark 4.11):
  - *Directed* matters. Going out along 135 and back along 819 gives a closed route of gain 1, because `I(135) = I(819) = 16/9`. It does not come from a perfect number.
  - *Simple* matters for a different reason. A closed walk using `t→s` twice has gain `I(n_1)I(n_2)/4`, which says nothing about a single `n`. The 135/819 example does not illustrate this point.

**What have we gained?** All odd numbers now live in one graph, and perfection is a condition on a single loop. The labels are exact fractions, so the arithmetic has moved into the labels and has not gone away.

**Try it yourself**

1. Check that 30 and 140 have the same divisor sum per unit, 12/5. Find another such pair in which neither number is perfect.

**Next:** getting linear algebra to follow the map.

---

## Post 9. Keeping Two Ledgers at Once

### Opening (draft)

> Last time we drew a map on which every odd number is a round trip, and an odd perfect number would be a trip that brings you home with exactly what you started with. Today we ask how a bookkeeper would recognize such a trip.
>
> The bookkeeper keeps two ledgers. One records *where you are*. The other records *what you hold*. Here is the trip for 135 = 27 × 5:
>
> | Road | Place ledger | Money ledger |
> | --- | --- | --- |
> | start to 3 | leave start, arrive at 3 | × 1 |
> | 3 to 5 | leave 3, arrive at 5 | × 40/27 |
> | 5 to finish | leave 5, arrive at finish | × 6/5 |
> | finish to start | leave finish, arrive at start | × 1/2 |
> | **Result** | **balanced** | **× 8/9** |
>
> The place ledger balances: every stop is left once and reached once. The money ledger doesn't, because we come home with 8/9 of what we had. A perfect trip would balance both.
>
> Why bother with the place ledger, if every round trip balances it? Because it stops a kind of cheating. In Post 4 we had only the other ledger, and its entries could cancel in a lopsided way, say by counting one road twice and another three times. That has nothing to do with perfect numbers.
>
> The place ledger won't allow it. If you count the road into 5 twice, you must count the road out of 5 twice as well, and so on all the way around. Every road on the loop has to be counted equally often.
>
> So a second set of books, which seems like extra work, makes the test cleaner.

**Signpost:** "Two ledgers that must balance together form a linear matroid."

**Lead picture:** the loop for 135, with a check mark for the place ledger and "8/9" for the money ledger.

### The mathematics

- **Enlarged circuit form (Thm 4.12).** Give all the vectors, including the one for `e_2`:
  `y_0 = (−e_2, f_0 − f_1)`, `y_i = (x_i, f_i − f_{i+1})` for `1 ≤ i < k`, and `y_k = (x_k, f_k − f_0)`.
  Then `n` is perfect iff `{y_0,…,y_k}` is a circuit. Without `y_0` there is no circuit.
- **Fixed matroid form (Thm 4.14).** `z(e) = (val γ(e), ε_v − ε_u)` for each edge `e: u→v` of `𝒢`. The cycle `C_n` is dependent iff `n` is perfect, and then it is a circuit. Contracting `s→p_1` recovers the enlarged form (Remark 4.15).
- **Advanced subsection, may be skipped: rank formula (Prop 4.16).** `r(F) = |V(F)| − c(F) + dim A_F(ker B_F)`.
- Example. Both cycles below have rank 4; what differs is the number of edges.
  - The 135 cycle has 4 edges and rank 4, so it is independent, and 135 is not perfect.
  - The undirected 135/819 cycle has 5 edges and rank 4, so it is dependent. This is why "directed" is needed again.

**What have we gained?** One fixed matroid now decides the question with no coefficients to inspect. The word "directed" still has to be added by hand, and no known matroid theorem uses this structure to exclude a perfect loop.

**Try it yourself**

1. Write out the four vectors for the 135 loop and check that they are independent.
2. Do the same for the five-edge loop through 135 and 819, and find the dependence.

**Next:** a game with chips.

---

## Post 10. A Chip Game That Is Almost Right

### Opening (draft)

> Here is a game. Put some poker chips on the dots of a network. A move is simple: pick a dot, and have it send one chip along each of its lines to its neighbors. Two arrangements count as "the same" if you can get from one to the other by such moves, forward or backward.
>
> This little game has been a surprisingly rich subject. It has its own version of a famous nineteenth-century theorem about curved surfaces, found by Matthew Baker and Serguei Norine in 2007.
>
> It is tempting to try it on perfect numbers. In Post 1 we compared two lists, supply and demand, and a number was perfect when they agreed exactly. We can turn both lists into arrangements of chips. Maybe we could ask only that the two be the same *in the game*, and let the theorem do some work.
>
> Try the number 5. Its divisors add up to 6 = 2 × 3, so our network is a line of three dots: 2 – 5 – 3. The supply is one chip on 2 and one chip on 3. The demand comes from twice 5, which is 2 × 5: one chip on 2 and one chip on 5.
>
> These are different, as they should be, because 5 isn't perfect. But now make one move. The dot 3 has a single neighbor, 5, so let it send its chip there. Supply has turned into demand.
>
> So according to the game, 5 looks perfect. The game is too forgiving, and in this post we'll see how forgiving it is. Next time we'll see what it takes to repair it.

**Signpost:** "First, the vocabulary: divisors on graphs, chip-firing and rank."

**Lead picture:** the line 2 – 5 – 3 before and after the move.

### The mathematics

- Warn that *divisor* now has two meanings: a divisor of an integer, and an arrangement of chips on a graph (debts allowed).
- Explain the "minus one": `D_O` and `A(n)` subtract one chip from every vertex. The same amount comes off both sides, so linear equivalence is unchanged, and the total becomes `g − 1`, which Riemann–Roch needs. For 5 this turns the chips into debts: `D_O = −(5)`, `A(5) = −(3)`.
- Rank in words before the definition: how many chips an opponent may remove, wherever they like, while you can still get every dot out of debt.
- `Γ(n)`, divisors, `D ∼ D'`, genus, canonical divisor `K`, rank, orientation divisor `D_O`. State Riemann–Roch for graphs; do not prove it.
- **Orientation form (Thm 5.1).** `n > 1` is perfect iff `D_O = A(n)`. For an odd perfect number `Γ(n)` is connected of genus `Ω(n) − ω(n) + 1`.
- **Duality (Prop 5.2).** For `Γ(n)` connected, `rk(D_O) = rk(D_{Ō})`, and `rk(D_O) ≥ 0` iff `G(n)` has a directed cycle. Not an equivalence with perfection. Example `n = 6`: genus 2, both ranks 0. Give the equal-rank proof (one line); sketch the rest.
- **Linear equivalence is weaker (Prop 5.4).** Among `2 ≤ n < 60000` with `Γ(n)` connected and containing the vertex 2, `D_O ∼ A(n)` holds for 2007 values, of which 4 are perfect. Allowing disconnected graphs adds 85 more, none perfect.
- Open question (Question 5.5): does `rk(D_O)` grow with the number of prime factors of an odd perfect number?

**What have we gained?** We gain a Riemann–Roch theorem and lose exactness: thousands of false positives. So the game measures something real about the supply graph, but not perfection.

**Try it yourself**

1. Show that 10 also passes the chip test. Which other nonperfect numbers below 50 do?

**Next:** the repair.

---

## Post 11. No Group Can Stand Alone

### Opening (draft)

> Last time we tried to recognize perfect numbers with a chip game, and the game was too forgiving. Below 60,000 it accepted 2,007 numbers in our main test, and only four of them were perfect. Can it be repaired?
>
> Most of the repair is easy. The game was accepting numbers whose suppliers ship primes that nobody ordered. If we insist from the start that everything shipped is wanted by somebody, almost all of the false alarms disappear. Below 60,000 only two are left: 3276 and 24,948.
>
> Look at 3276 = 4 × 9 × 7 × 13. Its suppliers are:
>
> - 4 ships a 7
> - 9 ships a 13
> - 7 ships three 2s
> - 13 ships a 2 and a 7
>
> Twice 3276 calls for three 2s, two 3s, one 7 and one 13. In total, seven items are shipped and seven are wanted, so at first glance all is well. But look at the primes 2, 7 and 13 as a group. Together they need five items, and they ship *six* items to one another. This group is swamped with its own goods, while poor 3 is left waiting for two deliveries that never come.
>
> In a perfect number this can't happen. Any smaller group of its primes must need *more* items than its members ship to one another, so that at least one has to come from outside.
>
> This sounds like what we saw in Post 5, where every prime could be reached from every other, but it isn't the same rule. That one asks only whether there is a road into the group. This one counts, and compares the count with what the number demands. A number can pass either test and fail the other.
>
> Add the counting rule to the repaired game, and it becomes exactly right: the numbers that pass are the perfect ones and no others. That has been proved. What the computer has checked is less than it may seem, though. Below 300,000 not one *odd* number gets far enough to be tested, so all the examples are even.

**Signpost:** "The rule is a family of inequalities, one for each group of primes."

**Lead picture:** the supply graph of 3276 with the group {2, 7, 13} circled and 3 left outside.

### The mathematics

- `H(n)`: the multigraph on the primes `S` of `n`, with `D_H` and `A_H`. For odd `n` the vertex 2 is dropped, because it has no outgoing edge and `U = S` would give equality in (ii).
- **Cut form (Thm 5.6).** For odd `n > 1` with closed odd support and `v_2(σ(n)) = 1`: `n` is perfect iff (i) `D_H ∼ A_H` and (ii) `Σ_{q∈U} a_q > e(U)` for every nonempty proper `U ⊂ S`. Prove it.
- **Tell the census story accurately.** The connected census of Post 10 has 2003 false positives. The hypotheses alone remove 2001 of them; the cut inequalities remove the last two, 3276 and 24948. Do not say that the cuts fix all 2003.
- Even analog below 300,000 (exponents of `2n`, vertex 2 kept): 1465 numbers satisfy the hypotheses; (i) without (ii) holds for 3276 and 24948; (ii) without (i) holds for 15, including 120, 672 and 30240; both hold only for 6, 28, 496, 8128. For 3276 and `U = {2,7,13}`: 5 against `e(U) = 6`. **No odd `n < 300000` satisfies the hypotheses.**
- **Cuts versus strong connectivity.** For a perfect number the two agree, because in-degrees equal the prescribed exponents. For a general candidate neither implies the other. Among the 1465 numbers of the even census, 11 are strongly connected but violate a cut inequality (the smallest is 1638, with `U = {2,7}`: 3 against 3), and 4 satisfy all the cuts without being strongly connected (8910, 30294, 131040, 288288). In this range (i) with strong connectivity also leaves only the four perfect numbers, so the census does not show the difference; the theorem is proved for the cuts. (These counts were computed for this outline and are not in Draft 4 or its script.)
- **Orientation form (Thm 5.12).** Under the same hypotheses, `n` is perfect iff `H(n)` has a strongly connected orientation `O'` with in-degrees `a_q` and `D_H ∼ D_{O'}`. Short proof from the cut form.
- Context (Remark 5.13): Hakimi's theorem on prescribed in-degrees; strict inequality corresponds to strong connectivity; Backman on cycle and cut reversals. Do not present this as avoiding an exponential check: the cut inequalities can be tested in polynomial time by maximum-flow methods.
- **Final subsection, "A possible research direction": order of a class (Prop 5.10).** Hypotheses: those of the cut form, *plus* the cut inequalities (ii), *plus* `Ω(σ(n)) = Ω(2n)`. Then `n` is perfect iff the class of `D_H − A_H` in the critical group has order `h(n) = 1`.
  - Concretely, `h(n) = min{k ≥ 1 : k(L′)^{-1}d′ is an integer vector}`, where `L′` is the Laplacian and `d′` the vector of `D_H − A_H`, each with one vertex deleted. So `h(n)` is the least common multiple of some denominators.
  - Caution: the paper's order-4 example is the divisor `(2) − (7)` on the four-edge graph of 28. It is **not** `D_H − A_H`, which is 0 because 28 is perfect.
- Open question: can arithmetic force `h(n) > 1`?

**What have we gained?** This is the first version in which the chip game and perfection match exactly, and it reduces the problem, for eligible numbers, to whether one element of a finite group is zero. No reason is known why it must be nonzero for odd numbers.

**Try it yourself**

1. For 30 (the even analog), compare what the group {2, 3} needs with what it ships to itself. Why does a tie count as a failure?

**Next:** an impostor.

---

## Post 12. Descartes's Impostor

### Opening (draft)

> In 1638 René Descartes, better known for "I think, therefore I am", found something remarkable. Take the number
>
> 198585576189 = 9 × 49 × 121 × 169 × 22021.
>
> Pretend that 22021 is a prime, and add up the divisors in the usual way. The total comes out to exactly twice the number. It is an odd perfect number!
>
> Except that it isn't, because 22021 = 19 × 19 × 61. It is not a prime, so the sum was done wrong. What Descartes had found is an *impostor*: a number that would be perfect if one false statement were true.
>
> Impostors are useful, in the way that a good forgery is useful for testing a bank's detectors. Suppose someone shows you a proof that odd perfect numbers can't exist. Ask whether the argument would work just as well if false primes were allowed. If it would, it must be wrong, because Descartes's number is a false prime that works.
>
> A correct proof has to use, somewhere, a fact about real primes that 22021 doesn't share. The impostor tells us to go and find that step.
>
> Over this series we have built many different tests for perfect numbers. Now we'll run the impostor through all of them. Some are completely fooled. Others catch it, and it is worth understanding why.

**Signpost:** "To run the test fairly, we have to say what each method would do with a false prime."

**Lead picture:** the supply diagram of the impostor, with 22021 receiving nothing and 19 and 61 receiving goods nobody ordered.

### The mathematics

- **Spoof filter (Prop 6.1).** Treat 22021 as a formal prime with local sum 22022 = 2 · 7 · 11² · 13.
- Give the results as a table with three outcomes, *fooled*, *condition fails* and *hypotheses fail*. The last two are different: when a hypothesis fails, the theorem says nothing.
- *(a) Fooled:* product of paths, threshold complex, valuation-vector identity, gain graph `𝒢`, enlarged circuit, fixed matroid `𝒵`. The first two use formal divisors, not the true divisors. The five vectors are linearly independent, so with `e_2` they form a circuit.
- *(b) Not fooled.* Separate two cases:
  - Its *conditions* fail: σ-graph, infinite graph `𝒰`, supply matrix, orientation divisor.
  - Its *assumptions* fail, so the theorem does not apply: arborescence form, cut form, orientation form of the cut theorem.
- Include the table of local sums: 3² → 13; 7² → 3·19; 11² → 7·19; 13² → 3·61; 22021 → 2·7·11²·13.
- Mechanism: the label 22021 receives nothing, while 19 receives 2 and 61 receives 1. Nothing in the σ-graph can glue those three units, which come from three different local sums, into one label.
- Caution: group (b) has not been checked against every known spoof. One in which a single local sum is divisible by a composite label would need separate discussion.
- **Close the series** with what restating a problem is good for: it suggests new tools, and it exposes the weak points of old ones. Then give the open directions: growth of the Riemann–Roch rank (Post 10), the order of the critical-group class (Post 11) and congruences for the tree counts (Post 6). None of them is known to lead to a proof.

**What have we gained?** We gain a filter for proposed proofs, which is worth having even though it proves nothing about odd perfect numbers directly.

**Try it yourself**

1. Compute the true divisor sum of 198585576189, using 22021 = 19 × 19 × 61. Is it more or less than twice the number?

---

## Editor's checklist

- [ ] Someone who knows high-school algebra, but no graph theory, has read the post and can say what it is about.
- [ ] Every abstract definition comes after an example and is followed by one.
- [ ] The opening has a worked example, exponent notation and no undefined term.
- [ ] The transition invites the reader on.
- [ ] The first image makes sense as a thumbnail.
- [ ] Examples outside a theorem's domain are identified, with the change explained.
- [ ] Each claim is marked as known, proved in the project, computed, or open.
- [ ] *What have we gained?* names a loss as well as a gain.
- [ ] Computations name the repository commit.
- [ ] Theorem numbers match the current draft of the paper.
- [ ] Math displays correctly in the WordPress preview (check subscripts).
- [ ] The AI authorship note is at the top.
