def prime_factors(n):
    """Возвращает список простых делителей числа n (с учётом кратности)."""
    factors = []
    d = 2
    while d * d <= n:          # достаточно проверить делители до корня из n
        while n % d == 0:      # вытаскиваем все вхождения делителя d
            factors.append(d)
            n //= d
        d += 1
    if n > 1:                  # оставшееся n — простое
        factors.append(n)
    return factors
