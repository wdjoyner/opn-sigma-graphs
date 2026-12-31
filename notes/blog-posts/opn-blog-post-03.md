# One Infinite Catalog

*Twelve Ways to See a Perfect Number, Part 3. The [paper behind this series](https://github.com/wdjoyner/opn-sigma-graphs/blob/main/notes/graph-equivalences-draft4.tex) was written by the AI models Claude (credited as Fable) and ChatGPT, reviewed by Gemini, and edited by David Joyner.*

This is the third of twelve posts about perfect numbers, the numbers that equal the sum of their proper divisors. In this one we stop testing numbers one at a time, and set out to *build* an odd perfect number instead.

We will use the idea of Part 1. Each prime-power factor of a number $latex n$ is a supplier. To find out what it supplies, we add up its divisors and factor the sum. The demand is the prime factorization of $latex 2n$, and $latex n$ is perfect when supply and demand agree.

## Why a catalog?

In Part 1 we drew a new graph for every number. That is wasteful, because the same suppliers keep turning up. The factor $latex 3^2$ appears in $latex 45=3^2\cdot 5$, in $latex 63=3^2\cdot 7$, and in infinitely many other numbers. Each time it supplies the same thing, one 13, because $latex 1+3+3^2=13$. What a supplier supplies doesn't depend on the number it is part of.

So we only have to work it out once. Imagine an enormous mail-order catalog, with an entry for every prime power and a list of what it supplies:

- $latex 3^2$ supplies one 13, since $latex 1+3+3^2=13$.
- $latex 5$ supplies one 2 and one 3, since $latex 1+5=6=2\cdot 3$.
- $latex 7$ supplies three 2s, since $latex 1+7=8=2^3$.
- $latex 13^2$ supplies one 3 and one 61, since $latex 1+13+13^2=183=3\cdot 61$.

![A catalog drawn as two columns. On the left are the suppliers 2 squared, 3 squared, 5, 7 and 13 squared. On the right are the primes 2, 3, 7, 13 and 61. Arrows run from each supplier to the primes it supplies. The suppliers 2 squared and 7, which make up 28, are shaded.](post3-one-catalog.png)

The picture shows a small corner of the catalog. The boxes on the left are suppliers, and the circles on the right are the primes they supply. As in Part 1, an arrow is one delivery, so there are three arrows from 7 to 2. The three dots at the bottom of each column are a reminder that the catalog never ends.

Now every number is a *selection* from the catalog. The number 28 is the selection $latex 2^2$ and $latex 7$, which is shaded. Instead of asking whether some number is perfect, we can go shopping: which selections balance?

## The rules of shopping

To make an odd perfect number, a selection has to follow these rules.

1. Choose finitely many suppliers, all of them powers of odd primes.
2. Use each prime at most once. A number can't contain both $latex 3^2$ and $latex 3^4$, because its factorization has only one power of 3.
3. If you choose $latex q^a$, then the prime $latex q$ must be supplied exactly $latex a$ times.
4. The prime 2 must be supplied exactly once, because the demand is *twice* an odd number.
5. Nothing else may be supplied at all.

Here the comparison with a real catalog breaks down. A real customer may leave things out, or buy a little too much. We can't. Every item that arrives has to be wanted, and that makes shopping hard.

## A shopping trip

Let's try. Choose $latex 3^2$ as the first supplier.

- $latex 3^2$ supplies a 13. By rule 5, somebody has to want it, so a power of 13 must be on our list. Let's take $latex 13^2$.
- $latex 13^2$ supplies one 3 and one 61. So a power of 61 must be on the list. Let's take $latex 61^2$.
- $latex 61^2$ supplies one 3, one 13 and one 97, since $latex 1+61+61^2=3783=3\cdot 13\cdot 97$. So a power of 97 must be on the list. Let's take $latex 97^2$.
- $latex 97^2$ supplies one 3 and one 3169, since $latex 1+97+97^2=9507=3\cdot 3169$.

Stop there and look at the prime 3.

![Four chosen suppliers, 3 squared, 13 squared, 61 squared and 97 squared, with arrows to the primes they supply. Three arrows arrive at the prime 3, which needs only two. The prime 13 needs two and gets two. The primes 61 and 97 need two and have one so far. The prime 3169 is dashed because no power of it has been chosen yet.](post3-dead-end.png)

We chose $latex 3^2$, so we need exactly two 3s. We already have three of them, one each from $latex 13^2$, $latex 61^2$ and $latex 97^2$. The bright red arrows in the picture are the ones that cause the trouble.

Could we fix this by choosing more suppliers? No. New suppliers can only add deliveries, and a delivery can never be sent back. So this trip is over, whatever we might have bought next.

That is more than one failed attempt. It proves that no odd perfect number has $latex 3^2$, $latex 13^2$, $latex 61^2$ and $latex 97^2$ among its prime-power factors. With a few lines of arithmetic we have ruled out infinitely many numbers.

It doesn't rule out $latex 3^2$ itself. At each step we made a choice, and we could go back and choose $latex 13$, or $latex 13^4$, or some other power instead. Each choice opens a new branch. Computer searches for odd perfect numbers work much like this, following an enormous number of branches and trying to show that every one of them dies.

Two questions come up right away. How do we state exactly what we are looking for? And are there choices we never need to try? The precise version answers both, and the second answer is a famous theorem.

## The precise version

**The notation.** We need three things from Part 1. The sum of all the divisors of $latex m$ is $latex \sigma(m)$, so $latex \sigma(3^2)=13$. For a prime $latex r$, the exponent of $latex r$ in the factorization of $latex m$ is $latex v\sb{r}(m)$, and it is 0 if $latex r$ doesn't divide $latex m$. For example, $latex \sigma(13^2)=183=3\cdot 61$, so $latex v\sb{3}(183)=1$ and $latex v\sb{5}(183)=0$. Finally, $latex \sigma(n)$ is the product of the numbers $latex \sigma(q^a)$, where $latex q^a$ runs over the prime-power factors of $latex n$.

**The catalog as a graph.** The catalog has two kinds of vertices. A graph like this, whose vertices are split into two groups so that every edge joins one group to the other, is called *bipartite*. We call our graph $latex \mathcal{U}$, for "universal". It has

- a left vertex for every prime power $latex q^a$, with $latex a\ge 1$;
- a right vertex for every prime $latex r$;
- an edge joining $latex q^a$ to $latex r$, with weight $latex v\sb{r}(\sigma(q^a))$, whenever that weight isn't zero.

For example, $latex 7$ is joined to $latex 2$ by an edge of weight $latex v\sb{2}(8)=3$. The graph is infinite, but each left vertex has only finitely many edges, because $latex \sigma(q^a)$ has only finitely many prime factors. We have drawn the edges as arrows to show which way the goods travel.

**Selections.** A selection is a finite set $latex T$ of left vertices. Rule 2 says that no two members of $latex T$ are powers of the same prime. We then say that $latex T$ has *distinct bases*. The number made by the selection is the product of its members. For $latex T=\{2^2,7\}$ it is 28.

**Deliveries.** To check the other rules, we have to count what arrives at each prime. In our shopping trip, $latex T=\{3^2,13^2,61^2,97^2\}$, and the prime 3 received $latex 0+1+1+1=3$ deliveries. In general, the *right-degree* of $latex r$ is the total weight of the edges that join $latex r$ to members of $latex T$. We write it $latex \deg\sb{T}(r)$. So here $latex \deg\sb{T}(3)=3$ and $latex \deg\sb{T}(13)=2$.

## The theorem

In words: an odd perfect number exists exactly when some selection from the catalog balances.

> **Theorem (One fixed graph).** There is an odd perfect number if and only if $latex \mathcal{U}$ has a finite, nonempty set $latex T$ of left vertices, all of them powers of odd primes, with distinct bases, such that (1) $latex \deg\sb{T}(q)=a$ for every $latex q^a$ in $latex T$; (2) $latex \deg\sb{T}(2)=1$; (3) $latex \deg\sb{T}(r)=0$ for every other prime $latex r$.

This is Theorem 3.5 in Draft 4 of the paper.

**Proof.** Every odd number $latex n>1$ gives a selection, the set of its prime-power factors. Every selection that follows rules 1 and 2 gives an odd number $latex n>1$, the product of its members. These two steps undo each other, so odd numbers and selections match up perfectly.

Now let $latex T$ be the selection for $latex n$. Since $latex \sigma(n)$ is the product of the numbers $latex \sigma(q^a)$ for $latex q^a$ in $latex T$, and exponents add when we multiply, we have $latex \deg\sb{T}(r)=v\sb{r}(\sigma(n))$ for every prime $latex r$. So $latex \deg\sb{T}(r)$ is the number of times $latex r$ is supplied in the sense of Part 1. The three conditions are then exactly the three conditions for odd numbers in Part 1, and we proved there that they hold if and only if $latex n$ is perfect. ∎

What is new here is not the arithmetic but the point of view. The graph $latex \mathcal{U}$ is fixed once and for all. One of the oldest questions about *all* odd numbers has become a question about *one* graph.

The even numbers live in the same graph. For $latex T=\{2^2,7\}$ the right-degrees are 3 at the prime 2 and 1 at the prime 7. Since 28 is even, the demand for 2s changes: it is $latex 2+1=3$, the exponent of 2 in $latex 2\cdot 28$. With that change, this selection balances. For $latex T=\{3^2,5\}$, which makes 45, the right-degrees are 1 at 2, 1 at 3 and 1 at 13. The prime 2 is satisfied, but 3 is short by one, 5 gets nothing, and nobody wants the 13.

## Choices we never need to try

Rule 4 looks like the least of the rules, since it is about a single prime. In fact it is the one that tells us most. Let's look up how many 2s are supplied by some small prime powers.

- Powers of 3: $latex 3^1,3^2,3^3,3^4,3^5$ supply 2, 0, 3, 0, 2 copies of 2.
- Powers of 5: $latex 5^1,5^2,5^3,5^4,5^5$ supply 1, 0, 2, 0, 1.
- Powers of 7: $latex 7^1,7^2,7^3,7^4,7^5$ supply 3, 0, 4, 0, 3.
- Powers of 13: $latex 13^1,13^2,13^3,13^4,13^5$ supply 1, 0, 2, 0, 1.

Even exponents always give 0. Odd exponents always give at least 1, so a selection can contain only one of them. And that one has to supply *exactly* one 2, which seems to happen only for certain primes and certain exponents. In our list it happens for 5 and 13, with exponents 1 and 5. Those four numbers have something in common: each leaves the remainder 1 when divided by 4. Leonhard Euler proved in the eighteenth century that this is no coincidence.

> **Theorem (Euler).** Let $latex n>1$ be odd. The prime 2 is supplied exactly once if and only if $latex n=p^e m^2$, where $latex p$ is a prime that doesn't divide $latex m$, and both $latex p$ and $latex e$ leave the remainder 1 when divided by 4. In particular, every odd perfect number has this form.

**Proof.** Let $latex q^a$ be a prime-power factor of $latex n$. Then

$latex \sigma(q^a)=1+q+q^2+\cdots+q^a$

is a sum of $latex a+1$ odd numbers. So it is odd when $latex a$ is even, and even when $latex a$ is odd. In other words, $latex q^a$ supplies no 2s when $latex a$ is even, and at least one when $latex a$ is odd.

Therefore 2 is supplied exactly once if and only if exactly one exponent is odd, and the prime power $latex p^e$ with that exponent supplies exactly one 2. The other exponents are all even, so the other factors multiply together to a perfect square, $latex m^2$. What is left is to find out when $latex p^e$ supplies exactly one 2.

Since $latex e$ is odd, the sum $latex \sigma(p^e)$ has an even number of terms, and we can take them in pairs. For example, when $latex e=5$,

$latex 1+p+p^2+p^3+p^4+p^5=(1+p)+p^2(1+p)+p^4(1+p)=(1+p)(1+p^2+p^4)$.

In the same way, for any odd $latex e$,

$latex \sigma(p^e)=(1+p)(1+p^2+p^4+\cdots+p^{e-1})$.

The first factor, $latex 1+p$, is even. So $latex p^e$ supplies exactly one 2 if and only if $latex 1+p$ is not divisible by 4 and the second factor is odd.

- An odd prime $latex p$ leaves the remainder 1 or 3 when divided by 4. If the remainder is 3, then $latex 1+p$ is divisible by 4. If it is 1, then $latex 1+p$ is not. So the remainder must be 1.
- The second factor is a sum of $latex \frac{e+1}{2}$ odd numbers, so it is odd exactly when $latex \frac{e+1}{2}$ is odd. That means $latex e+1$ is twice an odd number, so $latex e$ leaves the remainder 1 when divided by 4.

Finally, an odd perfect number has 2 supplied exactly once, by the theorem above, so it has this form. ∎

This keeps the promise made in Parts 1 and 2: in an odd perfect number, exactly one prime has an odd exponent. It also divides the catalog into two kinds of suppliers. Those with even exponents supply no 2s, and we may choose as many as we like. We must choose exactly one of the other kind, and its prime is called the *Euler prime*.

The theorem says a lot about our shopping trip. After choosing $latex 3^2$ we needed a power of 13. The possible exponents are not 1, 2, 3, 4 and so on, but only 1, 2, 4, 5, 6, 8, 9 and so on. The exponents 3, 7, 11 and so on are never allowed. And once we have chosen an Euler prime, every other exponent must be even.

## A near miss

Most selections fail badly. Here is one that fails in a remarkable way. Take $latex T=\{3^2,7^2,11^2,13^2\}$, which supplies

- $latex 3^2$: one 13;
- $latex 7^2$: one 3 and one 19, since $latex 1+7+7^2=57$;
- $latex 11^2$: one 7 and one 19, since $latex 1+11+11^2=133$;
- $latex 13^2$: one 3 and one 61.

The prime 3 is balanced, with two needed and two supplied. But two 19s and one 61 arrive that nobody wants. And some things are missing: one 2, one 7, two 11s and one 13.

Multiply the unwanted primes together: $latex 19^2\cdot 61=22021$. Now suppose, just for a moment, that 22021 were a prime number. We could add it to our list as a fifth supplier. It would want one 22021, which is just what the unwanted primes make. And it would supply

$latex 1+22021=22022=2\cdot 7\cdot 11^2\cdot 13$,

which is exactly the list of missing items!

Of course 22021 isn't prime, so it isn't in the catalog, and the sale falls through. But the product $latex 3^2\cdot 7^2\cdot 11^2\cdot 13^2\cdot 22021$ is famous. It is the number that Descartes found in 1638, and we'll come back to it in Part 12.

## Check it yourself by computer

This program prints the accounts for any selection of odd prime powers. A selection is written as a list of primes with their exponents. It uses the [SymPy](https://www.sympy.org/) library, as before.

```python
from sympy import factorint

def accounts(chosen):
    supply = {}
    for q, a in chosen.items():
        localsum = sum(q**j for j in range(a + 1))
        for r, k in factorint(localsum).items():
            supply[r] = supply.get(r, 0) + k
    for r in sorted({2} | set(chosen) | set(supply)):
        needs = 1 if r == 2 else chosen.get(r, 0)
        print(r, "needs", needs, "gets", supply.get(r, 0))

print("dead end")
accounts({3: 2, 13: 2, 61: 2, 97: 2})
print("near miss")
accounts({3: 2, 7: 2, 11: 2, 13: 2})
```

The output is

```
dead end
2 needs 1 gets 0
3 needs 2 gets 3
13 needs 2 gets 2
61 needs 2 gets 1
97 needs 2 gets 1
3169 needs 0 gets 1
near miss
2 needs 1 gets 0
3 needs 2 gets 2
7 needs 2 gets 1
11 needs 2 gets 0
13 needs 2 gets 1
19 needs 0 gets 2
61 needs 0 gets 1
```

The project's own programs are in the [opn-sigma-graphs](https://github.com/wdjoyner/opn-sigma-graphs) repository. One of its papers, "Odd perfect numbers with two large even exponents", carries out searches of this kind, starting from a chosen power of 3.

## What have we gained?

We can now search for an odd perfect number step by step, instead of testing one number after another. When a branch dies, it takes infinitely many numbers with it. Euler's theorem removes many branches before we start.

The price is that the graph is infinite. At each step there are infinitely many exponents to try, and nothing guarantees that a branch will ever end, either in success or in failure. Nobody has found a balanced selection of odd prime powers, and nobody has proved that there isn't one.

## Try it yourself

1. Start a new shopping trip with $latex 3^4$. What does it supply? Choose an even power of that prime, and follow the trip for three more steps.
2. Which of $latex 3$, $latex 5$, $latex 5^3$, $latex 7^2$, $latex 13$ and $latex 17^5$ could be a prime-power factor of an odd perfect number, as far as Euler's theorem can tell?
3. In the dead end, $latex 13^2$, $latex 61^2$ and $latex 97^2$ each supplied a 3. Show that $latex q^2$ supplies at least one 3 whenever the prime $latex q$ leaves the remainder 1 when divided by 3. What does this say about how many such primes can have exponent 2, if 3 has exponent 2?

**Next time:** we turn suppliers into arrows on graph paper, and multiplication into addition.
