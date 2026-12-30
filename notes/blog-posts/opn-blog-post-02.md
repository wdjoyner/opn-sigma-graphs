# A Number Drawn as a Grid

*Twelve Ways to See a Perfect Number, Part 2. The [paper behind this series](https://github.com/wdjoyner/opn-sigma-graphs/blob/main/notes/graph-equivalences-draft4.tex) was written by the AI models Claude (credited as Fable) and ChatGPT, reviewed by Gemini, and edited by David Joyner. This post was drafted by Claude and edited by David Joyner. The paper has not been independently certified by a human referee.*

This is the second of twelve posts about perfect numbers, the numbers that equal the sum of their proper divisors. In Part 1 we treated the prime-power factors of a number as suppliers. This time we'll look at the divisors themselves, and at a pattern they make.

Remember that $latex n$ is perfect when *all* its divisors, including $latex n$ itself, add up to $latex 2n$. Every perfect number we know is even, and nobody knows whether an odd one exists.

## One shape, three verdicts

In Part 1 we found the sum of the divisors of $latex 28=2^2\cdot 7$ by multiplying two smaller sums, $latex (1+2+4)(1+7)$. Let's write out that multiplication as a table, with a column for each term of the first sum and a row for each term of the second:

- the top row is 7 times 1, 2 and 4, which gives 7, 14 and 28;
- the bottom row is 1 times 1, 2 and 4, which gives 1, 2 and 4.

The six entries are the six divisors of 28, so the divisors arrange themselves in a grid. Think of it as the map of a small town, with a divisor at each street corner. Each block east multiplies by 2, and each block north multiplies by 7. The southwest corner is 1, and the northeast corner is 28.

Here is why the grid is worth a closer look. Its *shape*, three columns and two rows, comes only from the exponents in $latex 2^2\cdot 7^1$. The primes 2 and 7 don't matter. If we could recognize perfect numbers by their shape, we could forget about the primes, and one look at a shape would settle infinitely many numbers at once. Can we?

To find out, compare 28 with two other numbers whose exponents are also 2 and 1, namely $latex 12=2^2\cdot 3$ and $latex 45=3^2\cdot 5$.

![Three grids of the same shape, each with three columns and two rows. The first has labels 1, 2, 4 and 3, 6, 12; its total is 28, more than twice 12. The second has labels 1, 2, 4 and 7, 14, 28; its total is 56, exactly twice 28. The third has labels 1, 3, 9 and 5, 15, 45; its total is 78, less than twice 45.](post2-one-shape-three-verdicts.png)

These pictures are graphs, but not of the same kind as in Part 1. Here the vertices are *divisors*, not primes. Two divisors are joined by an *edge* when one is a prime times the other. The edges have no arrowheads and no weights. Instead, each vertex carries a *label*, the divisor itself. We have colored the edges by prime: red for 2 and blue for an odd prime. The edges are there to record the shape. They are what would be left if we erased the labels.

The labels in a grid are all the divisors of the number, and the label in the northeast corner is the number itself. So testing for perfection means adding up the labels and comparing the total with twice the corner:

- For 12 the total is 28, and twice the corner is 24. The total is too big. Such numbers are called *abundant*.
- For 28 the total is 56, and twice the corner is 56. This is a perfect number.
- For 45 the total is 78, and twice the corner is 90. The total is too small. Such numbers are called *deficient*.

If you erase the labels and the colors, the three drawings are identical. One shape has given us all three possible verdicts. So the answer to our question is no: the shape alone can't tell us whether a number is perfect.

## More primes, more directions

The town map works when there are two primes. With three primes we need a third direction. For $latex 30=2\cdot 3\cdot 5$ the divisors form a cube, with a third color, green, for the edges that multiply by 5.

![The divisors of 30 drawn as a cube. The edges in one direction multiply by 2, in the second by 3, and in the third by 5. The labels are 1, 2, 3, 5, 6, 10, 15 and 30. Their total is 72, more than twice 30.](post2-cube-30.png)

The labels add up to 72, and twice 30 is 60, so 30 is abundant.

With four primes we would need a fourth direction, and here the comparison with a town breaks down. We can't draw the picture any more. But a corner of a town can be described without a drawing, by saying how many blocks east and how many blocks north it lies. That description works in any number of directions, and it is all we need.

Since the shape can't pick out the perfect numbers, is it useless? Not quite. The number 28 shares its shape with 45, but 28 is even. By the end of this post we'll see that no *odd* perfect number has this shape. We'll rule out infinitely many numbers at once, which is just what we hoped a shape could do.

## The precise version

**Coordinates.** In the grid of 28, the divisor $latex 14=2^1\cdot 7^1$ is one block east and one block north of the corner 1. Let's call its position $latex (1,1)$. The divisor $latex 4=2^2\cdot 7^0$ is at $latex (2,0)$. In general, the label at $latex (j\sb{1},j\sb{2})$ is $latex 2^{j\sb{1}}\cdot 7^{j\sb{2}}$, where $latex j\sb{1}$ is 0, 1 or 2, and $latex j\sb{2}$ is 0 or 1. The coordinates are just the exponents.

For any $latex n>1$, list the primes dividing $latex n$ as $latex q\sb{1},q\sb{2},\ldots,q\sb{k}$, and write

$latex n=q\sb{1}^{a\sb{1}}q\sb{2}^{a\sb{2}}\cdots q\sb{k}^{a\sb{k}}$.

So $latex k$ is the number of different primes. For 28 we have $latex k=2$, with exponents $latex a\sb{1}=2$ and $latex a\sb{2}=1$. A divisor of $latex n$ is found by choosing an exponent $latex j\sb{i}$ from $latex 0,1,\ldots,a\sb{i}$ for each prime. We put it at the position $latex (j\sb{1},j\sb{2},\ldots,j\sb{k})$, and give that vertex the label

$latex q\sb{1}^{j\sb{1}}q\sb{2}^{j\sb{2}}\cdots q\sb{k}^{j\sb{k}}$.

**The graph.** Two vertices are joined by an edge when their positions differ by exactly 1 in one coordinate and agree in all the others. In terms of divisors, this says that one is a prime times the other.

Along the direction of $latex q\sb{i}$ there are $latex a\sb{i}+1$ positions in a row. A row of $latex m$ vertices, each joined to the next, is called a *path*, written $latex P\sb{m}$. The grid built from several paths is called their *Cartesian product*, written with the symbol $latex \square$. This gives us a name for every shape, including the ones we can't draw. So the grid of 28 is $latex P\sb{3}\,\square\,P\sb{2}$, the cube for 30 is $latex P\sb{2}\,\square\,P\sb{2}\,\square\,P\sb{2}$, and the grid of $latex n$ is

$latex P\sb{a\sb{1}+1}\,\square\,P\sb{a\sb{2}+1}\,\square\cdots\square\,P\sb{a\sb{k}+1}$.

**The top corner.** The vertex $latex (a\sb{1},a\sb{2},\ldots,a\sb{k})$, as far as possible in every direction, has the label $latex n$. We call it the top corner. For 28 it is the vertex $latex (2,1)$.

## The theorem

In words: a number is perfect exactly when the labels in its grid add up to twice the label in the top corner.

> **Theorem (Product of paths).** Let $latex n>1$ have exponents $latex a\sb{1},\ldots,a\sb{k}$, and label the vertices of its grid as above. Then $latex n$ is perfect if and only if the sum of all the labels is twice the label of the top corner.

This is Theorem 3.2 in Draft 4 of the paper.

**Proof.** Each divisor of $latex n$ appears as a label exactly once, because a number has only one prime factorization. So the sum of the labels is $latex \sigma(n)$, the sum of all the divisors of $latex n$. The label of the top corner is $latex n$. The condition therefore says that $latex \sigma(n)=2n$, which is what "perfect" means. ∎

The proof is short because the theorem is mostly a change of picture. What we want to know is what the picture is good for.

## What the shape knows

The unlabeled grid still remembers the exponents of $latex n$, though not which prime each one belongs to. So it knows how many different primes divide $latex n$, which is the number of directions. It also knows how many divisors $latex n$ has, which is the number of vertices. For $latex 28$, $latex 12$ and $latex 45$ that number is $latex 3\cdot 2=6$.

The shape doesn't know the total of the labels, because that depends on the primes. But if we know that the number is odd, perhaps the shape can put a *limit* on the total. If the limit is too small, no odd number with that shape can be perfect.

Totals are hard to compare directly, since bigger numbers have bigger divisors. So we divide the total by the number itself. A number is perfect when the ratio $latex \sigma(n)/n$ is exactly 2, whatever its size. Let's try 45. By the product formula from Part 1, $latex \sigma(45)=\sigma(3^2)\,\sigma(5)=13\cdot 6=78$. Dividing by $latex 45=3^2\cdot 5$, and sharing the division between the two factors, gives

$latex \dfrac{\sigma(45)}{45}=\left(1+\dfrac{1}{3}+\dfrac{1}{9}\right)\left(1+\dfrac{1}{5}\right)=\dfrac{13}{9}\cdot\dfrac{6}{5}=\dfrac{26}{15}$,

which is less than 2. There is one factor for each direction of the grid. So if we can limit each factor, we can limit the whole ratio.

**A bound for each direction.** Look at the factor for the prime 3. If we raise the exponent, it grows: $latex 1+\frac{1}{3}$, then $latex 1+\frac{1}{3}+\frac{1}{9}$, and so on. We want a limit that holds for *every* exponent, because then we can deal with infinitely many numbers together. Here is a trick for finding one. Multiply by $latex 1-\frac{1}{3}$, and almost everything cancels:

$latex \left(1+\dfrac{1}{3}+\dfrac{1}{9}\right)\left(1-\dfrac{1}{3}\right)=1-\dfrac{1}{27}$.

The right side is less than 1. So the sum is less than $latex 1/(1-\frac{1}{3})=\frac{3}{2}$, and the same cancellation works however many terms there are.

In general, take a prime $latex q$ and an exponent $latex a$, and let

$latex S=1+\dfrac{1}{q}+\dfrac{1}{q^2}+\cdots+\dfrac{1}{q^a}$.

Then $latex S$ times $latex 1-\frac{1}{q}$ is $latex 1-\frac{1}{q^{a+1}}$, which is less than 1. Therefore

$latex S<\dfrac{1}{1-\frac{1}{q}}=\dfrac{q}{q-1}$,

however large the exponent $latex a$ is. For $latex q=3$ the bound is $latex 3/2$, and for $latex q=5$ it is $latex 5/4$. Larger primes give smaller bounds.

Now we can keep the promise made above. Call a grid *flat* if it has only one or two directions, so that it can be drawn on a sheet of paper, like the grid of 45.

> **Proposition (No flat grids).** The grid of an odd perfect number has at least three directions. In other words, an odd perfect number has at least three different prime factors.

**Proof.** Suppose that $latex n$ is odd and has only one or two different prime factors. The largest possible bounds come from the smallest odd primes, 3 and 5. So

$latex \dfrac{\sigma(n)}{n}<\dfrac{3}{2}\cdot\dfrac{5}{4}=\dfrac{15}{8}<2$.

Therefore $latex \sigma(n)<2n$, and $latex n$ is not perfect. ∎

So 45 never had a chance, and neither did any other odd number with a flat grid, whatever its size. The even number 28 escapes because the prime 2 allows a much larger factor, up to $latex 2/(2-1)=2$.

This proposition is classical, and much more is known. Pace Nielsen [proved](https://doi.org/10.1090/S0025-5718-2015-02941-X) in 2015, with a great deal of computation, that an odd perfect number has at least ten different prime factors. Its grid would have at least ten directions.

## What the shape can't know

The shape of 28 failed to single out perfect numbers, because 45 has the same shape and is deficient. But that is only one shape. Among the infinitely many others, could there be a special one, so that every number with that shape is perfect? If so, it would be a very good place to look. Unfortunately, there isn't.

> **Proposition (Every shape has a deficient number).** For any choice of exponents $latex a\sb{1},\ldots,a\sb{k}$, there is a deficient number whose grid has that shape.

**Proof.** The idea is to use large primes. When $latex q$ is large, the bound $latex q/(q-1)$ is only slightly more than 1, so the ratio $latex \sigma(n)/n$ can't get as far as 2. We only have to decide how large is large enough. It turns out that primes larger than $latex 2k$ will do, where $latex k$ is the number of directions.

So choose $latex k$ different primes, all larger than $latex 2k$, and give them the exponents $latex a\sb{1},\ldots,a\sb{k}$. By the bound above, $latex \sigma(n)/n$ is less than 1 divided by the product of the numbers $latex 1-\frac{1}{q\sb{i}}$. So it is enough to show that this product is at least $latex \frac{1}{2}$.

If $latex x$ and $latex y$ are between 0 and 1, then $latex (1-x)(1-y)=1-x-y+xy\ge 1-(x+y)$. Using this repeatedly,

$latex \left(1-\dfrac{1}{q\sb{1}}\right)\cdots\left(1-\dfrac{1}{q\sb{k}}\right)\ge 1-\left(\dfrac{1}{q\sb{1}}+\cdots+\dfrac{1}{q\sb{k}}\right)$.

Each of the $latex k$ fractions on the right is less than $latex \frac{1}{2k}$, so their sum is less than $latex \frac{1}{2}$. The product is therefore greater than $latex \frac{1}{2}$, and $latex \sigma(n)<2n$. ∎

For the shape of 28 we have $latex k=2$, so any two primes larger than 4 will do. With 5 and 7 we get $latex 5^2\cdot 7=175$. The labels in its grid add up to 248, well short of $latex 2\cdot 175=350$.

So the shape can help us rule odd numbers out, but by itself it can never tell us that a number is perfect.

## Two previews

The shape will come back twice in this series. Part 3 will prove a theorem of Euler that tells us more about the shape. In an odd perfect number, exactly one prime has an odd exponent. A direction with exponent $latex a$ has $latex a+1$ vertices in a row, so the grid of an odd perfect number would have exactly one direction in which that count is even. The grid of 45 passes this test, with rows of 3 and columns of 2. It fails only because it is flat.

Part 12 is about a number that Descartes wrote down in 1638:

$latex 3^2\cdot 7^2\cdot 11^2\cdot 13^2\cdot 22021$.

If 22021 were prime, the grid would have five directions, and its 162 labels would add up to exactly twice the top corner. But $latex 22021=19^2\cdot 61$. The grid can't tell that one of its directions is a fraud.

## Check it yourself by computer

This program makes the list of labels directly from the coordinates. As in Part 1, it uses the [SymPy](https://www.sympy.org/) library.

```python
from itertools import product
from sympy import factorint

def grid(n):
    primes, exponents = zip(*factorint(n).items())
    labels = []
    for steps in product(*[range(a + 1) for a in exponents]):
        label = 1
        for q, j in zip(primes, steps):
            label = label * q**j
        labels.append(label)
    return labels

for n in (12, 28, 45):
    labels = grid(n)
    print(n, "vertices", len(labels), "total", sum(labels), "twice", 2 * n)
```

The output is

```
12 vertices 6 total 28 twice 24
28 vertices 6 total 56 twice 56
45 vertices 6 total 78 twice 90
```

The project's own programs are in the [opn-sigma-graphs](https://github.com/wdjoyner/opn-sigma-graphs) repository.

## What have we gained?

The grid separates two kinds of information. The shape holds the exponents, and the labels hold the primes. That turned out to be useful: knowing only that a number is odd and that its grid is flat, we could rule it out, along with infinitely many others.

We have also learned a limit. Any argument that uses only the shape will treat 12, 28 and 45 alike, so it can't prove that a number is perfect. And unlike the supply graph of Part 1, the grid doesn't show how the primes depend on one another. Which shapes could belong to an odd perfect number is still an open question.

## Try it yourself

1. Draw the grid of $latex 496=2^4\cdot 31$, with its labels, and check that it is perfect.
2. Find two more numbers whose grids have the same shape as 28, one abundant and one deficient.
3. For the primes 3, 5 and 7, show that the product of the three bounds is greater than 2, so the proof about flat grids doesn't extend to three directions. Then check that $latex 945=3^3\cdot 5\cdot 7$ really is abundant.

**Next time:** instead of drawing a new graph for each number, we put every number into a single infinite one.
