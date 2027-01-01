def calculate_average(numbers):
    total = 0
    for num in numbers:
        total += num
    if len(numbers) == 0:
        return 0
    return total / len(numbers)


scores = [80, 90, 75, 100]
print("Average:", calculate_average(scores))
