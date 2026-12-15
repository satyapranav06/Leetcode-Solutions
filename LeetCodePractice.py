from typing import List


# Two Sum - LeetCode 1
def two_sum(nums: List[int], target: int) -> List[int]:
    seen = {}

    for i, num in enumerate(nums):
        need = target - num
        if need in seen:
            return [seen[need], i]
        seen[num] = i

    return []


# Best Time to Buy and Sell Stock - LeetCode 121
def max_profit(prices: List[int]) -> int:
    min_price = float("inf")
    profit = 0

    for price in prices:
        min_price = min(min_price, price)
        profit = max(profit, price - min_price)

    return profit


# Contains Duplicate - LeetCode 217
def contains_duplicate(nums: List[int]) -> bool:
    return len(nums) != len(set(nums))


# Product of Array Except Self - LeetCode 238
def product_except_self(nums: List[int]) -> List[int]:
    result = [1] * len(nums)

    product = 1
    for i in range(len(nums)):
        result[i] = product
        product *= nums[i]

    product = 1
    for i in range(len(nums) - 1, -1, -1):
        result[i] *= product
        product *= nums[i]

    return result


# Longest Substring Without Repeating Characters - LeetCode 3
def length_of_longest_substring(s: str) -> int:
    last_seen = {}
    left = 0
    longest = 0

    for right, char in enumerate(s):
        if char in last_seen:
            left = max(left, last_seen[char] + 1)

        last_seen[char] = right
        longest = max(longest, right - left + 1)

    return longest


# Valid Parentheses - LeetCode 20
def is_valid(s: str) -> bool:
    stack = []
    pairs = {")": "(", "]": "[", "}": "{"}

    for char in s:
        if char in "([{":
            stack.append(char)
        else:
            if not stack or stack.pop() != pairs.get(char):
                return False

    return not stack


# 3Sum - LeetCode 15
def three_sum(nums: List[int]) -> List[List[int]]:
    nums.sort()
    result = []

    for i in range(len(nums) - 2):
        if i > 0 and nums[i] == nums[i - 1]:
            continue

        left = i + 1
        right = len(nums) - 1

        while left < right:
            total = nums[i] + nums[left] + nums[right]

            if total == 0:
                result.append([nums[i], nums[left], nums[right]])
                left += 1
                right -= 1

                while left < right and nums[left] == nums[left - 1]:
                    left += 1
                while left < right and nums[right] == nums[right + 1]:
                    right -= 1

            elif total < 0:
                left += 1
            else:
                right -= 1

    return result


# Binary Search - LeetCode 704
def binary_search(nums: List[int], target: int) -> int:
    left = 0
    right = len(nums) - 1

    while left <= right:
        mid = (left + right) // 2

        if nums[mid] == target:
            return mid
        if nums[mid] < target:
            left = mid + 1
        else:
            right = mid - 1

    return -1


# Merge Intervals - LeetCode 56
def merge_intervals(intervals: List[List[int]]) -> List[List[int]]:
    if not intervals:
        return []

    intervals.sort(key=lambda x: x[0])
    result = [intervals[0]]

    for start, end in intervals[1:]:
        if start <= result[-1][1]:
            result[-1][1] = max(result[-1][1], end)
        else:
            result.append([start, end])

    return result


if __name__ == "__main__":
    print("Two Sum:", two_sum([2, 7, 11, 15], 9))
    print("Best Time to Buy and Sell Stock:", max_profit([7, 1, 5, 3, 6, 4]))
    print("Contains Duplicate:", contains_duplicate([1, 2, 3, 1]))
    print("Product Except Self:", product_except_self([1, 2, 3, 4]))
    print("Longest Substring:", length_of_longest_substring("abcabcbb"))
    print("Valid Parentheses:", is_valid("()[]{}"))
    print("3Sum:", three_sum([-1, 0, 1, 2, -1, -4]))
    print("Binary Search:", binary_search([-1, 0, 3, 5, 9, 12], 9))
    print("Merge Intervals:", merge_intervals([[1, 3], [2, 6], [8, 10], [15, 18]]))
