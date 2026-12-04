def average(nums):
    if len(nums) == 0:
        raise ValueError("Empty list not allowed")

    total = 0
    for n in nums:
        total += n

    return total / len(nums)

print(average([]))