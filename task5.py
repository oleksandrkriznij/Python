import time
def climb_recursive(n: int) -> int:
    if n <= 1:
        return 1
    if n == 2:
        return 2
    return climb_recursive(n - 1) + climb_recursive(n - 2)
def climb_iterative(n: int) -> int:
    if n <= 1:
        return 1
    prev2 = 1
    prev1 = 1
    current = 0
    for i in range(2, n + 1):
        current = prev1 + prev2
        prev2 = prev1
        prev1 = current
    return current
test_values = [10, 20, 30, 35]
print(" ПОРІВНЯННЯ ПРОДУКТИВНОСТІ АЛГОРИТМІВ ")
print(f"{'n':<5} | {'Способи':<12} | {'Рекурсивний час (сек)':<22} | {'Ітеративний час (сек)':<22}")
print("-" * 70)
for n in test_values:
    start_rec = time.perf_counter()
    res_rec = climb_recursive(n)
    end_rec = time.perf_counter()
    time_rec = end_rec - start_rec
    start_iter = time.perf_counter()
    res_iter = climb_iterative(n)
    end_iter = time.perf_counter()
    time_iter = end_iter - start_iter
    print(f"{n:<5} | {res_rec:<12} | {time_rec:<22.7f} | {time_iter:<22.7f}")
