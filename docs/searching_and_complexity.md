# Searching, Recursion and Complexity

## Big-O Notation
Big-O notation describes how the running time of an algorithm grows as the input size n grows. It ignores constants and focuses on the worst case.

Common complexities, from fastest to slowest:
- O(1): constant time, for example accessing an array element by index.
- O(log n): logarithmic, for example binary search.
- O(n): linear, for example looping over a list once.
- O(n log n): for example merge sort.
- O(n^2): quadratic, for example two nested loops over the same list.

## Linear Search
Linear search checks every element one by one until it finds the target. It works on any list, sorted or not, and takes O(n) time.

## Binary Search
Binary search works only on a sorted list. It compares the target with the middle element:
- If they are equal, the target is found.
- If the target is smaller, search the left half.
- If the target is larger, search the right half.

Each step removes half of the remaining elements, so binary search takes O(log n) time. For a list of 1,000,000 elements it needs at most about 20 comparisons.

## Recursion
A recursive function is a function that calls itself to solve a smaller version of the same problem. Every recursive function needs:
1. A base case: a simple case that returns an answer without calling itself.
2. A recursive case: a call to itself with a smaller input that moves toward the base case.

Example: factorial(n) returns 1 when n is 0 (base case), otherwise n * factorial(n - 1).

Without a base case, the function calls itself forever and Python stops it with a `RecursionError` (maximum recursion depth exceeded).
