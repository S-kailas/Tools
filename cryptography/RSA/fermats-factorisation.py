import math

def fermats_method_optimized(e, c, n, max_steps=10_000_000):
    a = math.isqrt(n)
    if a * a < n:
        a += 1

    b2 = a*a - n

    for _ in range(max_steps):
        b = math.isqrt(b2)
        if b*b == b2:
            p = a + b
            q = a - b

            if p * q == n:
                phi_n = (p - 1) * (q - 1)
                d = pow(e, -1, phi_n)
                m = pow(c, d, n)
                return m, p, q

        a += 1
        b2 = a*a - n

    raise ValueError("Fermat failed: p and q not close enough")
