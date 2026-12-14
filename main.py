def find_max(nums: list[int | float]) -> int | float:
    return max(nums)

if __name__ == "__main__":
    numbers = [12, 45, 7, 89, 23]
    res = find_max(numbers)
    print(f"Max number: {res}")