
# Maximum Sum Subarray of Size K

## Problem Statement

Given an array `arr` of size `n` and an integer `k`, find the maximum sum of a contiguous subarray of size `k`.

## Example 1

**Input:**
```python
arr = [2, 1, 5, 1, 3, 2]
k = 3
```

**Output:**
```text
9
```

**Explanation:**

All possible subarrays of size 3:

- [2, 1, 5] → Sum = 8
- [1, 5, 1] → Sum = 7
- [5, 1, 3] → Sum = 9
- [1, 3, 2] → Sum = 6

The maximum sum is 9.

## Example 2

**Input:**
```python
arr = [2, 3, 4, 1, 5]
k = 2
```

**Output:**
```text
7
```

**Explanation:**

The subarray `[3, 4]` has the maximum sum of 7.

## Constraints

- 1 <= k <= len(arr)
- Subarray must be contiguous.

## Expected Complexity

- **Time Complexity:** O(n)
- **Auxiliary Space Complexity:** O(1)

## Approach

Sliding Window Technique.
