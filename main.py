import sys
from math import gcd, isqrt

# One primorial of every prime up to 2000. A single gcd against it (C speed,
# about two microseconds) reveals every small factor of a case at once, so
# smooth composites never reach Miller-Rabin or Pollard rho at all.
def _primorial(limit=2000):
    sieve = bytearray(b"\x01") * (limit + 1)
    sieve[0:2] = b"\x00\x00"
    for i in range(2, isqrt(limit) + 1):
        if sieve[i]:
            sieve[i * i :: i] = b"\x00" * ((limit - i * i) // i + 1)
    primes = tuple(i for i in range(2, limit + 1) if sieve[i])
    prod = 1
    for p in primes:
        prod *= p
    return primes, prod

SMALL_PRIMES, PRIMORIAL = _primorial()

# Deterministic strong Miller-Rabin, tiered by size: three bases suffice
# below 4.76e9 and five below 1.16e12; above that Sinclair's seven bases
# are deterministic for every integer below 2**64, covering the 2**62 cap.
def is_prime(n):
    if n < 4759123141:
        bases = (2, 7, 61)
    elif n < 1152302898747:
        bases = (2, 3, 5, 7, 11)
    else:
        bases = (2, 325, 9375, 28178, 450775, 9780504, 1795265022)
    d = n - 1
    s = (d & -d).bit_length() - 1
    d >>= s
    nm1 = n - 1
    for a in bases:
        a %= n
        if a == 0:
            continue
        x = pow(a, d, n)
        if x == 1 or x == nm1:
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == nm1:
                break
        else:
            return False
    return True

def rho(n):
    """Brent's Pollard rho: batched gcd, signed differences, fixed restarts.

    The batch product is reduced modulo n each step; keeping the sign of
    each difference (gcd ignores it) removes a branch from the hot loop.
    """
    c = 1
    while True:
        y = c + 1
        r = 1
        q = 1
        g = 1
        ys = y
        x = y
        while g == 1:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                step = r - k
                if step > 128:
                    step = 128
                for _ in range(step):
                    y = (y * y + c) % n
                    q = q * (x - y) % n
                g = gcd(q, n)
                k += step
            r <<= 1
        if g == n:
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = gcd(x - ys, n)
        if g != n:
            return g
        c += 1

def sigma(n):
    factors = {}
    g = gcd(n, PRIMORIAL)
    if g > 1:
        rest = g
        for p in SMALL_PRIMES:
            if rest == 1:
                break
            if rest % p == 0:
                e = 0
                while n % p == 0:
                    n //= p
                    e += 1
                factors[p] = e
                while rest % p == 0:
                    rest //= p
    stack = [n] if n > 1 else []
    while stack:
        m = stack.pop()
        if m == 1:
            continue
        # Every prime factor <= 2000 was stripped above, so a leftover
        # below 2003**2 can only be prime itself.
        if m < 4012009:
            factors[m] = factors.get(m, 0) + 1
            continue
        r = isqrt(m)
        if r * r == m:
            stack.append(r)
            stack.append(r)
            continue
        if is_prime(m):
            factors[m] = factors.get(m, 0) + 1
            continue
        d = rho(m)
        stack.append(d)
        stack.append(m // d)
    total = 1
    for p, e in factors.items():
        total *= (pow(p, e + 1) - 1) // (p - 1)
    return total

def main():
    data = sys.stdin.buffer.read().split()
    if not data:
        return
    nums = list(map(int, data))
    cases = nums[1 : 1 + nums[0]]
    cache = {}
    out = []
    for x in cases:
        v = cache.get(x)
        if v is None:
            v = sigma(x)
            cache[x] = v
        out.append(str(v))
    sys.stdout.write("\n".join(out) + "\n")

if __name__ == "__main__":
    main()
