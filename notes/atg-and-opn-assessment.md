# Arithmetic tensor geometry and the odd perfect number problem: an assessment

Claude (Fable), for David Joyner, January 2, 2027. **A scoping note, not a result.**
Nothing here has been refereed. I have read summaries, abstracts, introductions and a
few theorem statements of the sources below, not their proofs.

## 1. What the term refers to, and its status

Arithmetic tensor geometry (ATG) is the name given by OpenAI to a body of theory
produced by an unnamed internal OpenAI model and released in the public repository
[openai/math](https://github.com/openai/math) between late November and the end of
December 2026. Claude did not take part in it. A separate claimed proof of the Riemann
hypothesis, by a mathematician at Anthropic working with Claude, uses a different
method. A survey preprint (arXiv:2612.39031) argues that the two sets of tools are
instances of one definition.

As I understand the primary sources:

* A *placed tensor* has its indices shared among points of a plane. ATG assigns it a
  cost: each shared index contributes half the perimeter of the convex hull of the points
  that share it, times the logarithm of the number of index values.
* The *adelic comparison theorem* gives, over a number field, a global functional H and
  families of local functionals P_v at every place, each additive on tensor products and
  monotone under restriction, with P_v(X) ≤ H(X) + θ log F_v(X) and
  Σ_v n_v (E P_v(X) − H(X)) ≥ 0. On scalars this is the product formula. The applications
  use it on tensor powers and divide by the number of copies.
* Claimed consequences in the repository include the extended Riemann hypothesis, an
  effective abc inequality, Beal's conjecture, a complete solution of the
  Nagell–Ljunggren equation, and the Erdős–Mollin–Walsh conjecture.

**Status.** The repository describes its manuscripts as raw research data at different
stages of verification, says about 42% of top-line results are formalized in Lean, and
says unformalized results may have issues. None is peer reviewed. Everything in §3 below
is therefore conditional twice over: on those claims, and on my reading of them.

The repository's catalog of 821 manuscripts contains nothing on perfect numbers or on
the sum-of-divisors function (searched by title and in the contents file).

## 2. Is there a direct application? Not that I can find

I looked for a way to express σ(N) = 2N as a statement about a placed tensor to which the
comparison theorem applies with a strict gain. I did not find one. Three observations
explain why, and they constrain any future attempt.

1. **The equation is already a product formula.** σ(N)/(2N) = 1 says that this rational
   number has absolute value 1 at every place. At a finite prime t that is the unit
   balance Σ v_t(σ(q^b)) = v_t(N) of the project; at infinity it is I(N) = 2. On scalars
   the comparison theorem says nothing more.
2. **The spoof test.** Descartes' number 3²·7²·11²·13²·22021 satisfies σ(N) = 2N if
   22021 = 19²·61 is treated as prime. Any argument that uses only multiplicativity, sizes
   and capacities is satisfied by the spoof and cannot exclude odd perfect numbers. A
   successful application must use the local functionals at real primes in a way the spoof
   violates. The role trees and the balance modulo 3 do this; a formal tensor identity
   does not.
3. **Tensor powers do not stay inside the problem.** The divisor tensor of N is the
   rank-one tensor ⊗_q (1, q, …, q^b), and σ(N) is the sum of its entries. Its tensor
   square is the divisor tensor of a product of two coprime copies, which no single
   integer N realizes. The amplification step of ATG therefore has no obvious meaning
   for one fixed N.

## 3. Where the claimed theorems would help, if they hold

The divisor sum of a prime power is a repunit: σ(q^b) = (q^(b+1) − 1)/(q − 1). ATG is
applied in the repository to exactly the relation 1 = x^n − (x−1)·N_n(x). That is the
real point of contact.

**(a) Repunits are not 3-full (claimed: Beal paper, Theorem on prime orders in repunits).**
For x ≥ 2 and n ≥ 12, some prime divides (xⁿ−1)/(x−1) to the first or second power only.
Consequence: for every component q^b of an odd perfect number with b ≥ 11, at least one
prime receives only one or two units from it. The full Nagell–Ljunggren classification
(only 121, 400, 343) gives: the divisor sum of a component is a perfect power only for
3⁴, where σ = 11². The project already uses the cases it needs (F(q) = t^k), so this
mainly removes a dependence on secondary sources.

**(b) Effective abc (claimed).** The stated bound is c ≤ max{T, rad(abc)^(1+ε)} with T a
tower of six exponentials. So it applies only beyond an astronomically large threshold,
and cannot be used at the sizes the project computes with. Qualitatively it gives this.

> **Conditional proposition.** Let 3 be the only high prime, n = f+1, v = v_E(σ(3^f)),
> and write σ(3^f) = E^v · s₁ · s₂² with s₁, s₂ squarefree and coprime (the ordinary part).
> If 3ⁿ ≤ K·rad(3ⁿ − 1)^(1+ε)·3^(1+ε), then
> (v − 1 − ε) log E + (1 − ε) log s₂ < ε n log 3 + log K + (1+ε) log 6.

*Proof.* rad(3(3ⁿ−1)) ≤ 6·E·s₁·s₂ and 3ⁿ > E^v s₁ s₂². Substitute and use s₁ < 3ⁿ. ∎

In the "exclusive Euler input" case of M7c.7–9, where E^e divides σ(3^f) and
e log E exceeds 0.9 n, this forces **e = 1** and E > 3^(0.9n) once n is large compared with
log K. It also says that few ordinary primes can receive both of their units from 3.
With the stated tower constant this is a statement about astronomically large f only.

**(c) The extended Riemann hypothesis (claimed, with a Lean formalization reported).**
The project's sieves bound sets of primes by the large sieve on integers, which loses a
constant factor but is explicit. Bombieri–Vinogradov would allow sieving the primes
themselves with level one half, but its constants are ineffective. Under ERH that sieve
becomes explicit. My rough expectation is an improvement by a bounded factor in the
sieve weights G, hence in the thresholds 615 million, 178 billion and 650 billion, and
no change in kind. I have not carried this out.

**(d) Not relevant as far as I can see:** Beal's conjecture itself, and the
Erdős–Mollin–Walsh conjecture (N − 1, N, N + 1 are not all powerful for an odd perfect N
in any case).

## 4. What I would try next

1. State and prove, from (a) and (b) as hypotheses, a clean lemma on *repeated inputs*:
   a bound for the part of σ(q^b) that arrives at its targets two units at a time. The
   capacity arguments of M7c.2–9 and the weighted cut lose most at such targets.
2. Read the proof of the repunit theorem to see whether its local functionals at the
   primes of order one and two can be made to see the difference between a prime label
   and a spoof label. That is the test any direct application must pass.
3. Only if ERH is accepted: redo the M7c.5 sieve on primes with an explicit
   level-one-half estimate.

## Sources

* openai/math, README, CONTENTS.md, and the manuscripts "Arithmetic tensor geometry"
  (December 11, 2026), "The abc conjecture" (December 11, 2026), "Beal's conjecture and
  primes of order three" (December 14, 2026), "The Erdős–Mollin–Walsh conjecture and gaps
  in powerful progressions" (December 14, 2026). Read in part on January 2, 2027.
* "The Integers We Thought We Knew: Arithmetic Tensor Geometry through the Proofs of
  Alpöge and OpenAI", arXiv:2612.39031 (abstract only).
* News reports of January 1, 2027 (The Next Web and others) for the public account.
