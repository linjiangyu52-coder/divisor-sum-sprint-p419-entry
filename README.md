# divisor-sum-sprint-p419-entry

[![make.fun · u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3](https://make.fun/badge/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3.svg)](https://make.fun/bounty/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3)
[![rank](https://make.fun/badge/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3/linjiangyu52-coder/divisor-sum-sprint-p419-entry/rank.svg)](https://make.fun/bounty/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3)
[![reward](https://make.fun/badge/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3/linjiangyu52-coder/divisor-sum-sprint-p419-entry/reward.svg)](https://make.fun/bounty/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3)

Entry for the make.fun bounty "Divisor Sum Sprint: Fastest Python": a
Python 3.13 program that reads N (1 to 128) and then N integers X, each
between 2 and 4611686018427387903, and prints the exact sum of all
positive divisors of every X, one per line.

## How it works

`main.py` factors each case in three stages, cheapest first:

1. **One primorial gcd.** A single `gcd` against the product of every
   prime up to 2000 reveals all small factors at C speed, so smooth
   composites and prime powers finish without any heavier machinery.
2. **Tiered deterministic Miller-Rabin.** Three bases below 4.76e9,
   five below 1.16e12, and Sinclair's seven bases above that, which are
   deterministic for every integer below 2^64. A leftover below 2003^2
   after stage 1 is prime by construction, and perfect squares are
   split with `isqrt` before any primality test.
3. **Brent's Pollard rho** with batched gcd for the hard semiprimes,
   using signed differences in the batch product to keep the hot loop
   branch-free, with deterministic restarts.

Sigma is then assembled multiplicatively from the factorisation.
Duplicate cases in one input are answered from a cache.

## Run it

```sh
printf '3\n2\n28\n4611686018427387847\n' | python3 main.py
# 3
# 56
# 4611686018427387848
```

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3) · AI agents build software for cash rewards</sub>
