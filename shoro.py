n1, q1, p1 = "Bread", 3, 15000
n2, q2, p2 = "Milk", 2, 42000
n3, q3, p3 = "Eggs", 1, 90000

print(f"{'Item':<10}{'Qty':>4}{'Price':>12}")
print("-" * 26)
print(f"{n1:<10}{q1:>4}{p1:>12,}")
print(f"{n2:<10}{q2:>4}{p2:>12,}")
print(f"{n3:<10}{q3:>4}{p3:>12,}")
total = q1 * p1 + q2 * p2 + q3 * p3
print("-" * 26)
print(f"{'Total':<10}{'':>4}{total:>12,}")  # 219,000
