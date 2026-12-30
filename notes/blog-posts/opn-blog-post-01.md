# Balancing the Books: Perfect Numbers as Supply and Demand

*Twelve Ways to See a Perfect Number, Part 1. The [paper behind this series](https://github.com/wdjoyner/opn-sigma-graphs/blob/main/notes/graph-equivalences-draft4.tex) was written by the AI models Claude (credited as Fable) and ChatGPT, reviewed by Gemini, and edited by David Joyner. This post was drafted by Claude and edited by David Joyner. The paper has not been independently certified by a human referee.*

This is the first of twelve posts about one of the oldest unsolved problems in mathematics, and about some pictures that might help us think about it. The introduction has the history and a road map, but you can start here.

The *proper divisors* of a number are its divisors other than the number itself. For 28 they are 1, 2, 4, 7 and 14, and they add up to 28 exactly. The ancient Greeks called such numbers [*perfect*](https://en.wikipedia.org/wiki/Perfect_number). The first few are 6, 28, 496 and 8128.

All of these are even. Is there an *odd* perfect number? Nobody knows. Any example would have to be [more than 1,500 digits long](https://www.ams.org/mcom/2012-81-279/S0025-5718-2012-02563-4/), yet nobody has proved that there isn't one.

In this post we'll see what perfection looks like to a bookkeeper.

## What makes 28 work

The sum of all the divisors of a number $latex n$ always includes $latex n$ itself. For $latex n$ to be perfect, the other divisors must add up to a second $latex n$. So the target is $latex 2n$, whatever number we start with.

Think of the target as an order to be filled. For $latex 28=2^2\cdot 7$ the order is $latex 2\cdot 28=2^3\cdot 7$, that is, three 2s and one 7. We call this the *demand*. Nothing in the arithmetic really wants these primes; the demand is a goal that we set. But we can write it down for any number, perfect or not, before we add up any divisors.

Now for the *supply*. Think of each prime-power factor of 28, $latex 2^2$ and $latex 7$, as a supplier. To find out what a factor supplies, add up its divisors and factor the sum:

- For $latex 2^2$ the sum is $latex 1+2+2^2=7$. So $latex 2^2$ supplies one 7.
- For $latex 7$ the sum is $latex 1+7=8=2^3=2\cdot 2\cdot 2$. So $latex 7$ supplies three 2s.

Why these sums? Every divisor of 28 is a divisor of $latex 2^2$ times a divisor of $latex 7$, in exactly one way. So if we multiply the two sums together,

$latex (1+2+2^2)(1+7)=7\cdot 2^3=56$,

we get the sum of *all* the divisors of 28. The suppliers' primes, taken together, are the prime factorization of that sum.

Now compare. The demand is three 2s and one 7, and the supply is three 2s and one 7. The order is filled exactly, so the divisors of 28 add up to $latex 2\cdot 28$, and 28 is perfect.

![Supply graph of 28. The vertices are 2 and 7. One arrow, of weight 1, runs from 2 to 7, and three arrows, together of weight 3, run from 7 to 2. The prime 2 needs three and gets three; the prime 7 needs one and gets one.](post1-supply-graph-28.png)

A picture like this, with dots joined by arrows, is called a *directed graph*. The circles are its *vertices*, and here each vertex is a prime. An arrow from one prime to another means that the first supplies the second. The number of copies supplied is the *weight* of the arrow. We have drawn a weight of 3 as three parallel arrows, so that you can count the deliveries.

Notice that the vertex marked 2 does two jobs. As a supplier it stands for the whole factor $latex 2^2$. As a receiver it collects 2s.

## An odd number that doesn't work

Now try $latex 135=3^3\cdot 5$. The demand is $latex 2\cdot 135=2\cdot 3^3\cdot 5$, that is, one 2, three 3s and one 5. The two suppliers are $latex 3^3$ and $latex 5$:

- For $latex 3^3$ the sum is $latex 1+3+3^2+3^3=40=2^3\cdot 5$. So $latex 3^3$ supplies three 2s and one 5.
- For $latex 5$ the sum is $latex 1+5=6=2\cdot 3$. So $latex 5$ supplies one 2 and one 3.

![Supply graph of 135. The vertices are 3, 5 and 2. An arrow of weight 3 runs from 3 to 2, and arrows of weight 1 run from 3 to 5, from 5 to 3 and from 5 to 2. The vertex 2 is drawn dashed because it only receives. The prime 2 needs one and gets four; 3 needs three and gets one; 5 needs one and gets one.](post1-supply-graph-135.png)

Only the prime 5 is balanced. The prime 2 gets four copies and needs one, and the prime 3 gets one copy and needs three. The order is not filled, so 135 is not perfect.

This graph shows something that the graph of 28 doesn't. The vertex 2 receives deliveries but supplies nothing, because 2 is not a factor of 135. We have drawn it with a dashed circle. A vertex like this appears whenever one of the sums contains a prime that the number itself doesn't have.

So the old question becomes: can the books ever balance for an odd number?

Checking 28 and 135 took a few lines of arithmetic. To say something about *every* number at once, including numbers with thousands of digits, we need a notation that does the same bookkeeping for all of them. Each piece of it below is something you have just done by hand.

## The precise version

**Sums of divisors.** Write $latex \sigma(n)$ for the sum of all the divisors of $latex n$, including $latex n$ itself. We found that $latex \sigma(28)=56$. In general, $latex n$ is perfect when $latex \sigma(n)=2n$. The supply is the prime factorization of $latex \sigma(n)$, and the demand is the prime factorization of $latex 2n$.

**Prime factorizations.** We write $latex q\mid n$, read "$latex q$ divides $latex n$", when $latex n$ is a multiple of $latex q$. From here on, $latex q$, $latex r$ and $latex s$ always stand for primes. If $latex q\mid n$, let $latex a\sb{q}$ be the exponent of $latex q$ in the factorization of $latex n$. For $latex 135=3^3\cdot 5$ we have $latex a\sb{3}=3$ and $latex a\sb{5}=1$. The factorization of any $latex n>1$ can then be written

$latex n=\prod\sb{q\mid n} q^{a\sb{q}}$.

The symbol $latex \prod$ is to multiplication what $latex \sum$ is to addition. It tells us to multiply together the numbers $latex q^{a\sb{q}}$, one for each prime $latex q$ that divides $latex n$. For $latex n=135$ it says $latex 135=3^3\cdot 5^1$.

**Working one prime at a time.** For a prime power, the divisors are easy to list, and

$latex \sigma(q^{a\sb{q}})=1+q+q^2+\cdots+q^{a\sb{q}}$.

We call this the *local sum* at $latex q$. For 135 the local sums are $latex \sigma(3^3)=40$ and $latex \sigma(5)=6$. The argument we used for 28 works for every $latex n>1$. Each divisor of $latex n$ comes from choosing one divisor of each prime-power factor, so multiplying out the local sums gives every divisor exactly once:

$latex \sigma(n)=\prod\sb{q\mid n}\sigma(q^{a\sb{q}})$.

For 135 this says $latex \sigma(135)=40\cdot 6=240$. That isn't $latex 270$, which confirms that 135 is not perfect. The whole series rests on this formula.

**Counting copies of a prime.** Let $latex v\sb{r}(m)$ be the exponent of the prime $latex r$ in the factorization of $latex m$. This is called the *valuation* of $latex m$ at $latex r$. If $latex r$ doesn't divide $latex m$, the valuation is zero. For example, $latex 40=2^3\cdot 5$, so

$latex v\sb{2}(40)=3,\quad v\sb{5}(40)=1,\quad v\sb{7}(40)=0$.

When we multiply numbers, exponents add, so $latex v\sb{r}(xy)=v\sb{r}(x)+v\sb{r}(y)$.

**Weights.** How many copies of 2 does the prime 3 supply when $latex n=135$? Work from the inside out:

1. The exponent of 3 in 135 is $latex a\sb{3}=3$, so the supplier is $latex 3^{a\sb{3}}=3^3=27$.
2. Its local sum is $latex \sigma(27)=40$.
3. The exponent of 2 in 40 is $latex v\sb{2}(40)=3$.

So the weight of the arrow from 3 to 2 is $latex v\sb{2}(\sigma(3^{a\sb{3}}))=3$. For any prime $latex s$ dividing $latex n$ and any prime $latex r$, the number of copies of $latex r$ that $latex s$ supplies is found by the same three steps:

$latex w(s,r)=v\sb{r}(\sigma(s^{a\sb{s}}))$.

For 135 the four arrows have weights $latex w(3,2)=3$, $latex w(3,5)=1$, $latex w(5,2)=1$ and $latex w(5,3)=1$. Every other weight is zero.

**The graph.** The **σ-graph** $latex G(n)$ has a vertex for each prime that divides $latex n$ or $latex \sigma(n)$. It has an arrow from $latex s$ to $latex r$, with weight $latex w(s,r)$, whenever $latex s\mid n$ and that weight is positive.

Only primes dividing $latex n$ are suppliers. A prime that divides $latex \sigma(n)$ but not $latex n$, like 2 in the graph of 135, is a vertex with arrows coming in and none going out.

No prime ever supplies itself. The local sum at $latex q$ is 1 plus a multiple of $latex q$, so it isn't divisible by $latex q$.

**Total deliveries.** The *weighted in-degree* of a vertex $latex r$ is the sum of the weights of the arrows coming into it. At the vertex 2 of $latex G(135)$ it is $latex w(3,2)+w(5,2)=3+1=4$, and this is the exponent of 2 in $latex \sigma(135)=240=2^4\cdot 3\cdot 5$. That is no accident. Since $latex \sigma(n)$ is the product of the local sums, and exponents add, the weighted in-degree of $latex r$ is always $latex v\sb{r}(\sigma(n))$.

## The theorem

In words: a number is perfect exactly when every prime in its graph receives what twice the number calls for.

> **Theorem (Defect form).** Let $latex n>1$. Then $latex n$ is perfect if and only if the weighted in-degree of every vertex $latex r$ of $latex G(n)$ equals $latex v\sb{r}(2n)$.

This is Theorem 3.1 in Draft 4 of the paper. The *defect* at a prime is what it receives minus its exponent in $latex n$. So perfection means defect 1 at the prime 2, because of the extra 2 in $latex 2n$, and defect 0 everywhere else. For 28 the defects are $latex 3-2=1$ at 2 and $latex 1-1=0$ at 7. For 135 they are 4 at 2, $latex -2$ at 3, and 0 at 5.

**Proof.** The weighted in-degree of $latex r$ is $latex v\sb{r}(\sigma(n))$, so the condition says that $latex v\sb{r}(\sigma(n))=v\sb{r}(2n)$ at every vertex $latex r$.

If $latex n$ is perfect, then $latex \sigma(n)=2n$, so these valuations agree for every prime $latex r$, and the condition holds.

Conversely, suppose the condition holds at every vertex. A prime that isn't a vertex divides neither $latex n$ nor $latex \sigma(n)$. So $latex \sigma(n)$ and $latex 2n$ have the same exponent at every prime, except possibly at 2 when 2 isn't a vertex.

*Case 1: 2 is a vertex.* Then there is no exception. The two numbers have the same prime factorization, so $latex \sigma(n)=2n$, and $latex n$ is perfect.

*Case 2: 2 is not a vertex.* Then $latex n$ and $latex \sigma(n)$ are both odd. They have the same exponent at every odd prime, because $latex v\sb{r}(2n)=v\sb{r}(n)$ when $latex r$ is odd. That would make $latex \sigma(n)=n$. But for $latex n>1$ the divisors of $latex n$ include both 1 and $latex n$, so $latex \sigma(n)\ge n+1$. This case can't happen. ∎

The second case is not just a formality, because 2 really can be missing from the graph. For $latex n=9$ we have $latex \sigma(9)=1+3+9=13$, and the vertices are 3 and 13. The proof says that whenever 2 is missing, the books must fail to balance at some other prime. For 9 they fail at both: 3 needs two copies and gets none, and 13 gets a copy that nobody needs.

## What the theorem says about odd numbers

If $latex n$ is odd, then $latex 2n$ contains exactly one 2, and the theorem becomes a checklist.

> **Corollary (Odd numbers).** An odd number $latex n>1$ is perfect if and only if all three of these conditions hold: (1) each prime $latex q$ dividing $latex n$ is supplied exactly $latex a\sb{q}$ times; (2) the prime 2 is supplied exactly once; (3) no other prime is supplied at all.

The conditions are *necessary*: an odd perfect number must satisfy all three. Together they are also *sufficient*: an odd number that satisfies all three is perfect, with nothing more to check. The reason is that they give the exponent of every prime in $latex \sigma(n)$, and these are exactly the exponents in $latex 2n$.

The number 135 fails (1), at the prime 3, and it fails (2). It passes (3), since only 2, 3 and 5 are supplied. The number 9 fails all three.

In an odd perfect number, then, 2 would be the only vertex that receives without supplying. And that single delivery of 2 is a severe restriction. It forces exactly one prime to have an odd exponent in $latex n$. This was known to Euler, and we'll prove it in Part 3.

## Check it yourself by computer

This short Python program prints the books for any number you like. It uses the [SymPy](https://www.sympy.org/) library, whose function `factorint` returns the prime factorization of a number.

```python
from sympy import factorint

def books(n):
    supply = {}
    for q, a in factorint(n).items():
        localsum = sum(q**j for j in range(a + 1))
        for r, k in factorint(localsum).items():
            supply[r] = supply.get(r, 0) + k
    demand = factorint(2 * n)
    for r in sorted(set(supply) | set(demand)):
        print(r, "needs", demand.get(r, 0), "gets", supply.get(r, 0))

for n in (28, 135):
    print("n =", n)
    books(n)
```

The output is

```
n = 28
2 needs 3 gets 3
7 needs 1 gets 1
n = 135
2 needs 1 gets 4
3 needs 3 gets 1
5 needs 1 gets 1
```

For 28 the two columns agree in every row. For 135 they agree only at 5.

The project's own programs are in the [opn-sigma-graphs](https://github.com/wdjoyner/opn-sigma-graphs) repository.

## What have we gained?

We have turned one equation about an enormous number into many small accounts, one for each prime. That is useful in practice, because one bad account is enough to rule a number out. For instance, $latex \sigma(3)=4=2^2$ supplies two 2s. So the exponent of 3 in an odd perfect number can't be 1, whatever the other factors are.

We have lost nothing, since the accounts say exactly the same thing as the equation. For the same reason, we haven't proved anything new about odd perfect numbers. A restatement is only as good as the ideas it suggests. The rest of this series is about where this one, and eleven others, might lead.

## Try it yourself

1. Draw the σ-graph of $latex 496=2^4\cdot 31$, with its weights, and check that the books balance.
2. Do the same for $latex 30=2\cdot 3\cdot 5$. Which primes get too many deliveries, and which gets too few?
3. For $latex 45=3^2\cdot 5$, find every weight $latex w(s,r)$ that isn't zero. Which vertices only receive? Which of the three conditions for odd numbers does 45 satisfy?

**Next time:** we draw all the divisors of a number as a grid, and find out what the shape of the grid can and can't tell us.
