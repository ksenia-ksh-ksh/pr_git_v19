def find_max(nums: list[int | float]) -> int | float:
    return max(nums)

def find_min_max_diff(nums: list[int | float]) -> int | float:
    return max(nums) - min(nums)

if __name__ == "__main__":
    numbers = [12, 45, 7, 89, 23]
    res = find_max(numbers)
    print(f"Max number: {res}")

    diff = find_min_max_diff(numbers)
    print(f"[INFO] Максимальное число в списке: {res}")
