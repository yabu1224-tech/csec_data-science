def compute_factorial(n):
    if n < 0:
        return "it cannot be negative"
    if n == 0:
        return 1
    result = 1
    for i in range(1, n + 1):
        result = result * i
    return result
print(compute_factorial(5))