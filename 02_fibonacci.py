# Fibonacci Sequence Generator
def fibonacci(n):
    """Generate Fibonacci sequence up to n terms"""
    fib_list = []
    a, b = 0, 1
    for _ in range(n):
        fib_list.append(a)
        a, b = b, a + b
    return fib_list

if __name__ == "__main__":
    num_terms = int(input("Enter number of Fibonacci terms: "))
    result = fibonacci(num_terms)
    print(f"Fibonacci sequence: {result}")
