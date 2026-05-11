def binomial_coeff(n, k, memo=None):
    if memo is None:
        memo = {}

    if (n, k) in memo:
        return memo[(n, k)]

    res = 1 if k == 0 else (0 if n == 0 else binomial_coeff(n - 1, k, memo) + binomial_coeff(n - 1, k - 1, memo))

    memo[(n, k)] = res
    return res
