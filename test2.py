def calc_average(numbers: list[float]) -> float:
    if not numbers:
        return 0.0
    return sum(numbers) / len(numbers)

avg = calc_average([10, 20, 30, 40])
print("•½‹Ï’l:", avg)