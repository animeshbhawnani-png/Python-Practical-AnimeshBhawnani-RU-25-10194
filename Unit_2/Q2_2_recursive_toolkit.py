# Name: Animesh Bhawnani
# Roll Number: RU-25-10194
# Unit: 2 | Question: 2.2 - Functional Data Pipeline and Recursive Toolkit

operations = 0

def fibonacci(n, a=0, b=1):
    if n == 0: return []
    return [a] + fibonacci(n - 1, b, a + b)

def factorial(n):
    if n == 0: return 1
    return n * factorial(n - 1)

def list_sum(nums):
    if not nums: return 0
    return nums[0] + list_sum(nums[1:])

def search(nums, x, low, high):
    if low > high: return -1
    mid = (low + high) // 2
    if nums[mid] == x: return mid
    if x < nums[mid]:
        return search(nums, x, low, mid - 1)
    return search(nums, x, mid + 1, high)

def transform(nums, discount=10):
    clean = list(filter(lambda x: x >= 0, nums))
    even = list(filter(lambda x: x % 2 == 0, clean))
    print("Non-negative:", clean)
    print("Even:", even)
    print("Discounted:", list(map(lambda x: x * (100 - discount) / 100, even)))
    print("Squares:", list(map(lambda x: x * x, even)))

def run(choice):
    global operations  # The counter is shared. n and nums are local.
    if choice not in ("1", "2", "3", "4", "5"):
        print("Invalid choice.")
        return
    if choice in ("1", "2"):
        n = int(input("Enter n (0 to 500): "))
        if not 0 <= n <= 500:
            raise ValueError("Use 0 to 500.")
    else:
        nums = list(map(int, input("Numbers separated by spaces: ").split()))

    if choice == "1":
        print("Fibonacci:", fibonacci(n))
    elif choice == "2":
        print("Factorial:", factorial(n))
    elif choice == "3":
        print("Sum:", list_sum(nums))
    elif choice == "4":
        nums.sort()
        print("Sorted list:", nums)
        x = int(input("Search for: "))
        pos = search(nums, x, 0, len(nums) - 1)
        print("Not found" if pos == -1 else f"Index in sorted list: {pos}")
    else:
        transform(nums, discount=10)
    operations += 1
    print("Operations completed:", operations)

while True:
    print("\n1 Fibonacci  2 Factorial  3 Sum  4 Search  5 Transform  0 Exit")
    choice = input("Choice: ")
    if choice == "0":
        break
    try:
        run(choice)
    except (ValueError, RecursionError, OverflowError) as error:
        print("Input error:", error)
