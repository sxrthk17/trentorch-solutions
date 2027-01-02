def factorial(n: int) -> int:
    """
    n: a non-negative integer

    Returns:
        n! = n * (n-1) * ... * 1, the product of every integer from 1 to
        n. factorial(0) is 1 (the empty-product convention).
    """

    if n == 0:
        return 1
    else:
        return n * factorial(n-1)
    

def n_choose_k(n: int, k: int) -> int:
    """
    n, k: non-negative integers, 0 <= k <= n

    Returns:
        C(n, k) = n! / (k! * (n - k)!), the number of size-k subsets of
        an n-element set, as an integer.
    """
    diff = n  - k
    n_fact = factorial(n)
    k_fact = factorial(k)
    n_k_fact = factorial(diff)

    return n_fact // (k_fact * n_k_fact)
