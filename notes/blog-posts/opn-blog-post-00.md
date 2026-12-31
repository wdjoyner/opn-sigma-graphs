# Twelve Ways to See a Perfect Number: An Introduction

When I was a teenager, many years ago, the odd perfect number (OPN) conjecture was the first serious mathematical question that grabbed my attention, and it led to a lifelong love of mathematics. This series is written with teens in mind, in the hope that it inspires some of them in the same way.

*These blog posts are based on an unpublished, AI-written [expository paper](https://github.com/wdjoyner/opn-sigma-graphs/blob/main/notes/graph-equivalences-draft4.tex), with significant edits by David Joyner. The paper collects several statements equivalent to the OPN conjecture, some known and some possibly new. The posts were drafted with the help of AI.*

Some numbers are exactly the sum of their parts.

Take 28. The smaller numbers that divide it evenly are 1, 2, 4, 7 and 14. Add them up and you get 28 again. Most numbers aren't like this. For 10 the smaller divisors add up to only 8, and for 12 they add up to 16.

![Bars comparing three numbers with the sum of their smaller divisors. For 10 the sum is 8, too little. For 12 it is 16, too much. For 28 it is exactly 28.](post0-perfect-means-complete.png)

The ancient Greeks called numbers like 28 [*perfect*](https://en.wikipedia.org/wiki/Perfect_number). The first four are 6, 28, 496 and 8128. They are the subject of one of the oldest unsolved problems in mathematics, and of the twelve posts that follow this one.

## Origins of the word "perfect"

Why "perfect"? It is natural to wonder whether the name came from religion, because 6 and 28 both have a place in the scriptures of the Abrahamic faiths.

In Genesis the world is made in 6 days, and in the Quran, too, the heavens and the earth are [made in six days](https://quran.com/7/54). In Exodus the linen curtains of the tabernacle, the dwelling place of God, are each [28 cubits long](https://www.biblegateway.com/verse/en/Exodus%2026:2). The Quran speaks of the [stages of the moon](https://quran.com/36/39), which commentators traditionally count as 28. If these numbers belong to the work of God, what better name could there be?

I have always suspected a connection. As far as we know, though, the name has a different source. Euclid was already using it around 300 BC, and his Greek word, *teleios*, also means "complete". A perfect number is exactly the sum of its parts, with nothing missing and nothing left over. We know of no evidence that scripture suggested the word.

But the two ideas did meet, and people of faith found meaning there. In the first century the Jewish philosopher [Philo of Alexandria](https://en.wikipedia.org/wiki/Philo_of_Alexandria) connected the 6 days of creation, and the 28 days he gave the moon to go around, with the perfection of those numbers. Some four centuries later the Christian bishop [Augustine](https://bkv.unifr.ch/en/works/cpl-313/versions/the-city-of-god/divisions/331) went further: creation took six days *because* six is perfect.

Whatever one believes, it is a reminder of how long these numbers have held people's attention.

## The unsolved problem

Every perfect number anyone has ever found is even. Is there an *odd* one?

Nobody knows. In 2012 Pascal Ochem and Michaël Rao [proved](https://www.ams.org/mcom/2012-81-279/S0025-5718-2012-02563-4/) that an odd perfect number must have more than 1,500 digits, and Ochem has since [reported](https://mathworld.wolfram.com/OddPerfectNumber.html) pushing that past 2,200. Yet nobody has proved that there isn't one. The *odd perfect number conjecture* says that there are none. Most of this series is about that question.

## What this series does

When mathematicians get stuck, they often say the same problem in a different language. A question about numbers may turn into a question about pictures, or walks, or games. The new version is no easier just because it is new. But it may bring new tools with it, or show why an old idea was bound to fail.

We will do this twelve times. Each post turns "is this number perfect?" into a question of another kind, usually about a network of dots and arrows. Then it asks what we gained, what we lost and what is still unknown.

We won't solve the problem. Nothing here proves that odd perfect numbers do or don't exist.

## A road map

**Part I. Drawing a number**

1. **Balancing the Books.** The pieces of a number are suppliers. A number is perfect when supply meets demand.
2. **A Number Drawn as a Grid.** The divisors of a number make a neat grid. What can its shape tell us, and what can't it?
3. **One Infinite Catalog.** A single endless network contains every number at once. Finding an odd perfect number means making the right finite choice from it.

**Part II. Discovering hidden structures**

4. **Perfect Numbers as Arrows That Add Up.** Each piece of a number becomes an arrow. In a perfect number, the arrows end up in a very particular place.
5. **Who Supplied You?** We take a random walk among the primes, following deliveries backward.
6. **Counting the Ways News Can Spread.** The same answers appear again with no randomness at all, just by counting trees.

**Part III. Changing the language**

7. **The Shape of a Perfect Number.** Why 6 is a hollow triangle and 10 is a solid one.
8. **A Road Map with Every Odd Number on It.** Each odd number is a round trip, like changing money and changing it back. A perfect one would bring you home with exactly what you started with.
9. **Keeping Two Ledgers at Once.** A second set of books makes the test from Part 4 cleaner.

**Part IV. Testing the limits**

10. **A Chip Game That Is Almost Right.** A game with poker chips accepts every perfect number, and also thousands of numbers that are not perfect.
11. **No Group Can Stand Alone.** One extra rule repairs the game.
12. **Descartes's Impostor.** In 1638 Descartes found a number that would be an odd perfect number, if only 22021 were prime. We use it to test everything that came before.

## How to read it

You will need high-school algebra: prime factorizations, exponents and formulas with letters in them. You won't need any graph theory or college number theory, because we'll introduce those ideas as they come up. Each post starts with an example worked out by hand, builds the general idea from it, and then tries the idea on something new.

Later posts sometimes refer to earlier ones, but each explains the terms it needs. If you want only a taste, try Parts 1, 7 and 12.

The programs and notes behind the series are in the [opn-sigma-graphs](https://github.com/wdjoyner/opn-sigma-graphs) repository.

**Next time:** we split 28 into two pieces, turn them into suppliers, and see what "perfect" means to a bookkeeper.
